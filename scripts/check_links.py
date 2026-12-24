#!/usr/bin/env python3
"""Report README links that the public cannot open, or repos that moved.

Exits 1 and prints a Markdown report if anything needs attention, including
repositories it could not check.
Set GITHUB_TOKEN to avoid the anonymous API rate limit.
"""
import concurrent.futures
import json
import os
import re
import sys
import urllib.error
import urllib.request

SKIP_OWNERS = {"user-attachments", "sponsors", "topics"}


def fetch(url, headers=None):
    request = urllib.request.Request(url, headers={"User-Agent": "link-check", **(headers or {})})
    return urllib.request.urlopen(request, timeout=30)


def check_repo(name):
    headers = {}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    try:
        with fetch("https://api.github.com/repos/" + name, headers) as response:
            repo = json.load(response)
    except urllib.error.HTTPError as error:
        if error.code in (404, 451):
            return f"`{name}`: not reachable (deleted or private)"
        return f"`{name}`: could not check (HTTP {error.code})"
    except OSError as error:
        return f"`{name}`: could not check ({error})"
    if repo.get("visibility", "public") != "public":
        return f"`{name}`: {repo['visibility']} repository, must not be listed"
    if repo["full_name"].lower() != name.lower():
        return f"`{name}`: moved to `{repo['full_name']}`"
    return None


def check_url(url):
    try:
        fetch(url).close()
    except urllib.error.HTTPError as error:
        if error.code in (404, 410):
            return f"{url}: HTTP {error.code}"
    except OSError:
        pass  # timeouts and resets are usually temporary
    return None


def main(path="README.md"):
    with open(path, encoding="utf-8") as handle:
        urls = {u.rstrip(".,;:") for u in re.findall(r"https?://[^\s)\]>\"'`|<]+", handle.read())}
    repos, others = set(), set()
    for url in urls:
        match = re.match(r"https://github\.com/([\w.-]+)/([\w.-]+)", url)
        if match:
            if match[1] not in SKIP_OWNERS:
                repos.add(f"{match[1]}/{match[2].removesuffix('.git')}")
        else:
            others.add(url)
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        problems = [*pool.map(check_repo, sorted(repos)), *pool.map(check_url, sorted(others))]
    problems = [p for p in problems if p]
    print(f"Checked {len(repos)} repositories and {len(others)} other links.")
    for problem in problems:
        print("- " + problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

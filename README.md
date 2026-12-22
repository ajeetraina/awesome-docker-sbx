

[![Stars](https://img.shields.io/github/stars/ajeetraina/awesome-docker-sbx?style=flat-square&logo=github&color=blue)](https://github.com/ajeetraina/awesome-docker-sbx/stargazers)
[![Discord](https://img.shields.io/discord/1020180904129335379?style=flat-square&logo=discord&color=5865F2&label=Discord)](https://discord.gg/collabnix)
[![Twitter](https://img.shields.io/twitter/follow/collabnix?style=flat-square&logo=x&color=000&label=Follow)](https://twitter.com/collabnix)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](https://github.com/ajeetraina/awesome-docker-sbx/blob/main/CONTRIBUTING.md)
[![Last Updated](https://img.shields.io/github/last-commit/ajeetraina/awesome-docker-sbx?style=flat-square&label=updated)](https://github.com/ajeetraina/awesome-docker-sbx/commits/main)

</div>




<img width="990" height="502" alt="image" src="https://github.com/user-attachments/assets/852c9b6f-1bd8-4110-aa76-e64de3f9b5bc" />


[Docker Sandboxes](https://www.docker.com/products/docker-sandboxes/) is a standalone CLI (`sbx`) that runs AI coding agents like Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, and Kiro inside isolated **microVMs** each with its own kernel, Docker daemon, filesystem, and network. The agent can build images, install packages, and modify files in full autonomy without ever touching the host. This list tracks how the community is using, extending, and building on top of `sbx`.


| | | |
|:---:|:---:|:---:|
| 🔒 **microVM isolation** | 🤖 **Multi-agent support** | 🔌 **Kits & templates** |
| 🌐 **Network governance** | 🔑 **Credential proxy** | 🚀 **One-command setup** |

**Quick start** - your agent runs in a fully isolated microVM in seconds:

```sh
brew install docker/tap/sbx && sbx run claude
```


> [!NOTE]
> This is a community-maintained list and is **not affiliated with or endorsed by Docker**. Many entries are early-stage and experimental, most are personal or demo repositories with few or no stars. Inclusion here is **not** an endorsement; check each project's own status, license, and security posture before use. 

## [💡 Submit your Sandbox Kits](https://github.com/ajeetraina/awesome-docker-sbx/discussions)

Here's a place to suggest new ideas for Docker Sandbox Kits and get new ideas of what to build for the larger Docker community.

## 📋 Contents

- [What people are building with Docker Sandboxes](#-what-people-are-building-with-docker-sandboxes)
- [Featured Kits](#featured-kits)
- [Official](#official)
- [Wrappers & CLIs](#wrappers--clis)
- [Kits](#kits)
- [Templates & Images](#templates--images)
- [GUIs & Dashboards](#guis--dashboards)
- [Agent-Specific Setups](#agent-specific-setups)
- [Security & Demos](#security--demos)
- [Guides & Tutorials](#guides--tutorials)
- [Articles & Deep Dives](#articles--deep-dives)
- [Videos & Talks](#videos--talks)
- [Background & Comparisons](#background--comparisons)
- [Videos](#videos)
- [Docker Sandboxes Related Stuff](#docker-sandboxes-related-stuff)
- [Recently discovered (auto-added, unreviewed)](#-recently-discovered-auto-added-unreviewed)
- [Contributing](#contributing)
- [sbx Cheatsheet](#sbx-cheatsheet)

## 🛠️ What people are building with Docker Sandboxes

Real-world applications and projects that commit an [`sbxenv.yaml`](https://docs.docker.com/ai/sandboxes/) to run their dev/agent environment inside a Docker sandbox. Discovered via public GitHub code search. Ordered by stars; "Last updated" is a point-in-time snapshot (2026-11-21).

| Project | Repo | What it does | sbxenv.yaml | Last updated |
|---|---|---|:---:|---|
| **Calendr** | [pakerwreah/Calendr](https://github.com/pakerwreah/Calendr) | Menu bar calendar app for macOS (RxSwift / AppKit / SwiftUI) | [✅](https://github.com/pakerwreah/Calendr/blob/HEAD/sbxenv.yaml) | 2026-10-19 |
| **chainloop** | [chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop) | Agentic SDLC infrastructure — guardrails, signed records, SBOM/VEX/SARIF/SLSA provenance | [✅](https://github.com/chainloop-dev/chainloop/blob/e484b561c6ba0f9a4d4090615dbbfa5805b6ac9e/sbxenv.yaml) | 2026-10-23 |
| **open-realm** | [corepunch/open-realm](https://github.com/corepunch/open-realm) | Open-source Warcraft III / WoW / StarCraft II game engine in C | [✅](https://github.com/corepunch/open-realm/blob/46fa03323622f0ff22c169580a4f65375817a1d1/sbxenv.yaml) | 2026-10-23 |
| **agentuse** | [agentuse/agentuse](https://github.com/agentuse/agentuse) | Run AI agents on autopilot — any model, local / cron / CI/CD / Docker | [✅](https://github.com/agentuse/agentuse/blob/HEAD/.sbxenv.yaml) | 2026-10-17 |
| **tachyon** | [tachyonmcp/tachyon](https://github.com/tachyonmcp/tachyon) | Framework-agnostic Model Context Protocol (MCP) runtime for Java and Kotlin | [✅](https://github.com/tachyonmcp/tachyon/blob/HEAD/sbxenv.yaml) | 2026-10-24 |
| **station_reach** | [ton-An/station_reach](https://github.com/ton-An/station_reach) | Transit reachability visualizer — "see where transit takes you" | [✅](https://github.com/ton-An/station_reach/blob/67df7cb23e98afef0352037c87aa05e26061498b/.sbxenv.yaml) | 2026-09-11 |
| **unicorn-finance** | [jpmorgan-payments/unicorn-finance](https://github.com/jpmorgan-payments/unicorn-finance) | Sample app showcasing JP Morgan core payments APIs | [✅](https://github.com/jpmorgan-payments/unicorn-finance/blob/bba1d91041142c4fff46c54451c9837eca688c9f/sbxenv.yaml) | 2026-10-25 |
| **puth** | [puth-io/puth](https://github.com/puth-io/puth) | Browser testing tool focused on stability, performance, and feedback | [✅](https://github.com/puth-io/puth/blob/HEAD/sbxenv.yaml) | 2026-10-23 |
| **Mark2** | [mark2-omr/Mark2](https://github.com/mark2-omr/Mark2) | Web app for optical mark recognition (OMR) | [✅](https://github.com/mark2-omr/Mark2/blob/a5cfde48a2e8840e7ca7459b976849a3ba08352d/sbxenv.yaml) | 2026-10-19 |
| **ExploitHunter.app** | [justsml/ExploitHunter.app](https://github.com/justsml/ExploitHunter.app) | Chat-based, LLM-assisted security research, pentest, and training suite | [✅](https://github.com/justsml/ExploitHunter.app/blob/28280c0c8afd0ec4e19eb2bf3000de21f2a1974b/.sbxenv.yaml) | 2026-10-23 |
| **echo** | [clintonbampoe/echo](https://github.com/clintonbampoe/echo) | C# project (sbxenv.yaml shipped as a sandbox skill asset) | [✅](https://github.com/clintonbampoe/echo/blob/HEAD/.agents/skills/docker-sandboxes-env/assets/sbxenv.yaml) | 2026-10-25 |
| **DHI definitions** | [docker-hardened-images/definitions](https://github.com/docker-hardened-images/definitions) | Docker Hardened Images definition files and catalog metadata | [✅](https://github.com/docker-hardened-images/definitions/blob/d5fded4b51b2d589695b0a9951dde0aca25dba9f/.sbxenv.yaml) | 2026-10-25 |
| **forms-deploy** | [govuk-forms/forms-deploy](https://github.com/govuk-forms/forms-deploy) | Infrastructure to deploy GOV.UK Forms to AWS | [✅](https://github.com/govuk-forms/forms-deploy/blob/HEAD/local/sbx/sbxenv.yaml) | 2026-10-23 |
| **personal-reporting-pipelines** | [michaelconan/personal-reporting-pipelines](https://github.com/michaelconan/personal-reporting-pipelines) | Infra and workflows for personal dlt pipelines and dbt models | [✅](https://github.com/michaelconan/personal-reporting-pipelines/blob/HEAD/sbxenv.yaml) | 2026-10-19 |
| **computation-mitigation-ai-native-sdlc** | [BerendCheckpt/computation-mitigation-ai-native-sdlc](https://github.com/BerendCheckpt/computation-mitigation-ai-native-sdlc) | AI-native SDLC experiment (C#) | [✅](https://github.com/BerendCheckpt/computation-mitigation-ai-native-sdlc/blob/HEAD/sbxenv.yaml) | 2026-10-19 |
| **docker-cloud-sandboxes-demo** | [ajeetraina/docker-cloud-sandboxes-demo](https://github.com/ajeetraina/docker-cloud-sandboxes-demo) | Collection of Docker Cloud Sandboxes demos | [✅](https://github.com/ajeetraina/docker-cloud-sandboxes-demo/blob/HEAD/agent-cli/codex-dhi/dhi-mixin/sbxenv.yaml) | 2026-10-20 |
| **ai-engineering-from-scratch** | [mananch1/ai-engineering-from-scratch](https://github.com/mananch1/ai-engineering-from-scratch) | AI engineering learning repo (fork; sbxenv.yaml as a manual fixture) | [✅](https://github.com/mananch1/ai-engineering-from-scratch/blob/HEAD/manuals/docker-sandboxes-101/capture/fixtures/env/sbxenv.yaml) | 2026-10-18 |
| **aibibliotek** | [itk-dev/aibibliotek](https://github.com/itk-dev/aibibliotek) | Library of AI assistants and distributable config for OpenWebUI | [✅](https://github.com/itk-dev/aibibliotek/blob/cda78747cef80d33922181cf68b3a7eca56b3ab7/sbxenv.yaml) | 2026-10-21 |
| **Docker-AI-Governance** | [Raveendiran-RR/Docker-AI-Governance](https://github.com/Raveendiran-RR/Docker-AI-Governance) | SimSpace exercise on Docker AI governance | [✅](https://github.com/Raveendiran-RR/Docker-AI-Governance/blob/dd2468b32928772b619d28458ce64d6a0e82b14d/.sbxenv.yaml) | 2026-09-26 |
| **desktop-nixos** | [ErikBPF/desktop-nixos](https://github.com/ErikBPF/desktop-nixos) | Dendritic NixOS flake — fleet system config and single source of truth | [✅](https://github.com/ErikBPF/desktop-nixos/blob/c00c271d0c2d095d5ecb25c76a23da182698a8bd/.sbxenv.yaml) | 2026-10-25 |
| **Phys.io** | [MynameisKoi/Phys.io](https://github.com/MynameisKoi/Phys.io) | Hack-Nation 7th hackathon project (Python) | [✅](https://github.com/MynameisKoi/Phys.io/blob/e44955b5516bea1d2e9f426b1d996b78b26642ac/sbxenv.yaml) | 2026-10-06 |
| **devenv** | [digigrant/devenv](https://github.com/digigrant/devenv) | Personal development environment setup (Shell) | [✅](https://github.com/digigrant/devenv/blob/e54d49754ef6a27489e854eab7d054454eccc7bb/sbxenv.yaml) | 2026-10-08 |
| **pgn-training-reader** | [caballo111/pgn-training-reader](https://github.com/caballo111/pgn-training-reader) | Chess PGN training reader (Dart) | [✅](https://github.com/caballo111/pgn-training-reader/blob/d69e2ea5c28bd664a8348019d0132394f7369971/sbxenv.yaml) | 2026-10-14 |
| **2g14.com** | [2G14/2g14.com](https://github.com/2G14/2g14.com) | Personal website / project (TypeScript) | [✅](https://github.com/2G14/2g14.com/blob/264cd627b201a4dc0202b733b4002352a5c42ecb/sbxenv.yaml) | 2026-10-25 |
| **bayto** | [Kibrom1/bayto](https://github.com/Kibrom1/bayto) | Python project (team-scoped sbxenv) | [✅](https://github.com/Kibrom1/bayto/blob/5bd8f94e88a7de64807f2a3ebf0049a160170fb9/envs/team.sbxenv.yaml) | 2026-10-25 |
| **filmnotes** | [xela1601/filmnotes](https://github.com/xela1601/filmnotes) | Film notes app (TypeScript) | [✅](https://github.com/xela1601/filmnotes/blob/5dc0f3accecc7a6e7b6d675626c41c20eab5fafe/sbxenv.yaml) | 2026-10-01 |
| **msc-math** | [JoernStoehler/msc-math](https://github.com/JoernStoehler/msc-math) | MSc mathematics project (Rust) | [✅](https://github.com/JoernStoehler/msc-math/blob/01aba0a30829727d41b9a5264193c08ac4b1b6a1/sandbox/sbxenv.yaml) | 2026-10-14 |
| **swimfrancisco** | [cbzehner/swimfrancisco](https://github.com/cbzehner/swimfrancisco) | Swim San Francisco site (HTML) | [✅](https://github.com/cbzehner/swimfrancisco/blob/HEAD/sandbox/sbxenv.yaml) | 2026-10-24 |
| **shosai** | [shakhbanovzurab-beep/shosai](https://github.com/shakhbanovzurab-beep/shosai) | Python project (sbxenv.yaml as a Claude skill asset) | [✅](https://github.com/shakhbanovzurab-beep/shosai/blob/HEAD/.claude/skills/docker-sandboxes-env/assets/sbxenv.yaml) | 2026-10-25 |
| **ai_eng** | [mutassimalzeem/ai_eng](https://github.com/mutassimalzeem/ai_eng) | AI engineering project (sbxenv.yaml as a manual fixture) | [✅](https://github.com/mutassimalzeem/ai_eng/blob/HEAD/manuals/docker-sandboxes-101/capture/fixtures/env/sbxenv.yaml) | 2026-10-22 |
| **vizlify** | [f-ei8ht/vizlify](https://github.com/f-ei8ht/vizlify) | Data visualization app (sbxenv.yaml as a sandbox skill asset) | [✅](https://github.com/f-ei8ht/vizlify/blob/HEAD/.agents/skills/docker-sandboxes-env/assets/sbxenv.yaml) | 2026-10-20 |
| **microduck-docker-sandbox** | [ajeetraina/microduck-docker-sandbox](https://github.com/ajeetraina/microduck-docker-sandbox) | Run the Microduck robot simulator inside an sbx microVM — isolated, network-off | [✅](https://github.com/ajeetraina/microduck-docker-sandbox/blob/HEAD/sbxenv.yaml) | 2026-10-25 |
| **libxmtp** | [xmtp/libxmtp](https://github.com/xmtp/libxmtp) | Shared library bindings & reference implementation of the XMTP messaging protocol (Rust) | [✅](https://github.com/xmtp/libxmtp/blob/HEAD/dev/sbx/sbxenv.yaml) | 2026-11-21 |
| **shopmon** | [FriendsOfShopware/shopmon](https://github.com/FriendsOfShopware/shopmon) | Shopware shop monitoring service (Go) | [✅](https://github.com/FriendsOfShopware/shopmon/blob/HEAD/sbxenv.yaml) | 2026-11-18 |
| **libsodium_dart_bindings** | [Skycoder42/libsodium_dart_bindings](https://github.com/Skycoder42/libsodium_dart_bindings) | Dart bindings for libsodium, for both the VM and JS without Flutter | [✅](https://github.com/Skycoder42/libsodium_dart_bindings/blob/HEAD/sbxenv.yaml) | 2026-11-20 |
| **docs-platform** | [dashpay/docs-platform](https://github.com/dashpay/docs-platform) | Dash Platform documentation site | [✅](https://github.com/dashpay/docs-platform/blob/HEAD/sbxenv.yaml) | 2026-11-09 |
| **gordon** | [docker/gordon](https://github.com/docker/gordon) | Docker's Gordon AI agent (Go) | [✅](https://github.com/docker/gordon/blob/HEAD/sbxenv.yaml) | 2026-11-20 |
| **canton-base-images** | [canton-network/canton-base-images](https://github.com/canton-network/canton-base-images) | Base container images for the Canton Network (Shell) | [✅](https://github.com/canton-network/canton-base-images/blob/HEAD/sbxenv.yaml) | 2026-11-19 |
| **dart_test_tools** | [Skycoder42/dart_test_tools](https://github.com/Skycoder42/dart_test_tools) | Additional tools and helpers for writing Dart unit tests | [✅](https://github.com/Skycoder42/dart_test_tools/blob/HEAD/sbxenv.yaml) | 2026-11-20 |
| **agentic-swag-store** | [ajeetraina/agentic-swag-store](https://github.com/ajeetraina/agentic-swag-store) | AI-agent-ready swag store app based on the Docker Product Catalog sample (JavaScript) | [✅](https://github.com/ajeetraina/agentic-swag-store/blob/HEAD/sbxenv.yaml) | 2026-11-15 |
| **nfl-draft-success** | [ttu/nfl-draft-success](https://github.com/ttu/nfl-draft-success) | Static site that evaluates NFL draft success by team (TypeScript) | [✅](https://github.com/ttu/nfl-draft-success/blob/HEAD/sbxenv.yaml) | 2026-11-11 |
| **collect-play-achieve** | [damirarh/collect-play-achieve](https://github.com/damirarh/collect-play-achieve) | Board-game collection and play tracker (C#) | [✅](https://github.com/damirarh/collect-play-achieve/blob/HEAD/sbxenv.yaml) | 2026-11-17 |
| **links-hackathon-2026** | [hisayan/links-hackathon-2026](https://github.com/hisayan/links-hackathon-2026) | Sample for the LINKS 2026 hackathon (MapLibre / PLATEAU / Amazon Bedrock, TypeScript) | [✅](https://github.com/hisayan/links-hackathon-2026/blob/HEAD/sbxenv.yaml) | 2026-11-17 |
| **simspace-docker-does-that** | [ajeetraina/simspace-docker-does-that](https://github.com/ajeetraina/simspace-docker-does-that) | SimSpace lab for "Docker Does That" (Dockerfile) | [✅](https://github.com/ajeetraina/simspace-docker-does-that/blob/HEAD/.sbxenv.yaml) | 2026-09-23 |

> Every project above commits an `sbxenv.yaml` (✅ links to the file). Some repos ship it as a skill/manual fixture asset rather than a root-level sandbox config — noted inline where that's the case.

## ⭐ Featured Kits

A hand-picked set of kits and setups worth starting with - spanning CI/CD, databases, local-model coding agents, and per-agent isolation. Several also appear in their category sections below.

- [shelajev/tessl-sbx-kit](https://github.com/shelajev/tessl-sbx-kit) - Kit that installs the Tessl CLI, injects credentials via the proxy, and wires the Tessl MCP server into the sandboxed agent.
- [jbradford/sbx-pi-agent](https://github.com/jbradford/sbx-pi-agent) - A personal setup for running the Pi agent in `sbx`.
- [ajeetraina/sbx-kits-litellm](https://github.com/ajeetraina/sbx-kits-litellm) - A standalone Docker Sandboxes kit (kind: mixin) that points a sandbox agent at a LiteLLM proxy running on the host, reachable at host.docker.internal:4000.
- [shelajev/agy-sbx-kit](https://github.com/shelajev/agy-sbx-kit) - Kit for running Google's Antigravity CLI (`agy`) in an isolated sandbox. By a Docker DevRel.
- [dvdksn/sbx-kitty](https://github.com/dvdksn/sbx-kitty) - sbx blueprint for the kitty terminal emulator, by a Docker employee. Good pattern reference for tooling kits.

## 🏛️ Official

Resources maintained by Docker.

- [docker/sbx-releases](https://github.com/docker/sbx-releases) - The home for `sbx` releases, installation instructions, and issue tracking. Start here.
- [Docker Sandboxes Documentation](https://docs.docker.com/ai/sandboxes/) - Official docs: get started, usage, agents, customize, architecture, security, CLI reference, and FAQ.
- [docker/sbx-kits-contrib](https://github.com/docker/sbx-kits-contrib) - Community repository for `sbx` kits, maintained under the Docker org. Each top-level directory is a kit with a `spec.yaml`. Enforces verified commit signatures.
- [dockersamples/sbx-quickstart](https://github.com/dockersamples/sbx-quickstart) - Official quickstart walkthrough: mount a workspace, run an agent, work with branches, and explore the network governance panel.
- [docker/sandbox-kit-spec](https://github.com/docker/sandbox-kit-spec) - The Docker Sandbox Kit Specification v3: kit descriptor grammar, the OCI artifact, the build frontend, and the conformance suites. The reference for kit authors.
- [Product page: Docker Sandboxes](https://www.docker.com/products/docker-sandboxes/) - Overview, supported agents, and install commands for macOS, Windows, and Linux.

## 🔧 Wrappers & CLIs

Tools that wrap `sbx` to streamline per-project or per-task setup. A notable pattern: several independent authors have converged on a **declarative config → bootstrapped sandbox** model, suggesting shared appetite for one-command setup above the base CLI.

- [maxkrivich/sbx-toolkit](https://github.com/maxkrivich/sbx-toolkit) - "Dotfiles for sandboxes." Two tools - `sbx-setup` (run once per machine to bake in agent config, tool versions via `mise`, and packages) and `sbx-start` (one command per project, reads `.sbx.toml`). Shareable templates and a machine-level base image model.
- [HenrikPoulsen/sbxgo](https://github.com/HenrikPoulsen/sbxgo) - Single-binary Go CLI focused on **per-repo reproducibility**. Commits `.sbxgo/config.toml` to the repo so the whole team shares one environment; supports kits/templates, drift detection, and sandbox-scoped allow/deny domains. Ships versioned binaries with SHA-256 verification. Agent-agnostic.
- [tutros/sbxm](https://github.com/tutros/sbxm) - Rust CLI that creates per-project Docker Sandboxes (`sbx`) for Claude Code, Codex, Gemini CLI and Pi from one shared, versioned config, with deny-by-default egress, config drift detection and one-command rebuilds.
- [travisallendotdev/agentbox](https://github.com/travisallendotdev/agentbox) - TypeScript/Bun CLI focused on **per-task bootstrap** for Claude Code. One command (`agentbox up project.yaml`) injects secrets, clones repos, loads skills/plugins/hooks, runs lifecycle phases, and fires the agent with an initial prompt. Build from source.
- [lukehedger/sbox](https://github.com/lukehedger/sbox) - Lightweight shell wrapper for launching **one-off Claude Code sandboxes** with opinionated defaults: branch-mode worktrees, `caffeinate` on macOS, Opus + `--dangerously-skip-permissions`, and `acli`/`bun` baked into a snapshotted template. Note: forwards Anthropic and Atlassian credentials into the sandbox via host env vars rather than the `sbx` credential proxy.
- [thewiw/docker-sbx](https://github.com/thewiw/docker-sbx) - Tooling to install the Docker Sandboxes engine and create/manage sandboxes.
- [acomagu/nix-docker-sbx](https://github.com/acomagu/nix-docker-sbx) - A Nix flake for running Docker Sandboxes on Linux.
- [ChrisBoettner/sbx-pi-kit](https://github.com/ChrisBoettner/sbx-pi-kit) - A v2 spec Docker Sandbox kit for the Pi coding agent, updated to the latest sbx spec format.
- [mattjohnson/orca-sbx-recipes](https://github.com/mattjohnson/orca-sbx-recipes) - 🆕 Orca plugin that gives each project its own `sbx` microVM, so coding agents run isolated from the host.
- [dirien/herdr-sbx-plugin](https://github.com/dirien/herdr-sbx-plugin) - 🆕 Herdr plugin that runs coding agents inside `sbx`, one microVM per agent.
- [docker/claude-code-sbx-shell](https://github.com/docker/claude-code-sbx-shell) - 🆕 PoC Claude Code mod that runs Bash tool calls inside local Docker Sandboxes.
- [mbnVertica/opencode-sandbox-info](https://github.com/mbnVertica/opencode-sandbox-info) - 🆕 OpenCode V2 TUI plugin: a sidebar card showing ambient facts about the sandbox the terminal runs in (inert outside sandboxes).
- [Dr-Crow/openclaw-sbx-sandbox](https://github.com/Dr-Crow/openclaw-sbx-sandbox) - 🆕 OpenClaw sandbox backend that runs agent tools in `sbx` microVMs (unofficial).
- [Dr-Crow/hermes-sbx-backend](https://github.com/Dr-Crow/hermes-sbx-backend) - 🆕 Hermes agent terminal backend that runs agent tools in `sbx` microVMs (unofficial).
- [gw0/docker-sbx-offline](https://github.com/gw0/docker-sbx-offline) - 🆕 Offline patch for Docker Sandboxes.
- [andreasbehnke/docker-sbx-debian](https://github.com/andreasbehnke/docker-sbx-debian) - 🆕 Install `sbx` on Debian - Docker ships `docker-sbx` for Ubuntu only.

## 📦 Kits

Declarative YAML artifacts ([kits](https://docs.docker.com/ai/sandboxes/customize/kits/)) that extend a sandbox with tools, skills, credentials, and network rules at runtime. Includes vendor, Docker-team, and community kits.

- [docker/sbx-kits-contrib](https://github.com/docker/sbx-kits-contrib) - The central community kit collection (also under Official). Reference examples for common kit patterns, plus a build-your-own-agent tutorial using the Amp kit.
- [dvdksn/kits-cookbook](https://github.com/dvdksn/kits-cookbook) - A cookbook of example kits for `sbx`, by a Docker docs maintainer. Useful as a pattern reference.
- [dvdksn/sbx-kitty](https://github.com/dvdksn/sbx-kitty) - sbx blueprint for the kitty terminal emulator, by a Docker employee. Good pattern reference for tooling kits.
- [kernel/docker-sbx-kit](https://github.com/kernel/docker-sbx-kit) - Vendor integration from [Kernel](https://www.kernel.sh) (agent browser infrastructure). Mixin kit providing the Kernel CLI, Kernel skills for Claude Code, and proxy-managed Kernel API auth - so `KERNEL_API_KEY` never enters the VM. A clean example of the credential-proxy pattern.
- [HofmeisterAn/docker-sandbox-kit](https://github.com/HofmeisterAn/docker-sandbox-kit) - Minimal kit running the GitHub Copilot agent with .NET SDK 10 pre-installed. The host's `GH_TOKEN` is injected by the sandbox proxy at request time. Loadable directly via `git+https://` reference.
- [shelajev/agy-sbx-kit](https://github.com/shelajev/agy-sbx-kit) - Kit for running Google's Antigravity CLI (`agy`) in an isolated sandbox. By a Docker DevRel.
- [shelajev/vibe-sbx-kit](https://github.com/shelajev/vibe-sbx-kit) - Kit for running Mistral Vibe with `MISTRAL_API_KEY` injected via the host proxy.
- [shelajev/tessl-sbx-kit](https://github.com/shelajev/tessl-sbx-kit) - Kit that installs the Tessl CLI and injects credentials via the proxy.
- [shelajev/little-coder-sbx-kit](https://github.com/shelajev/little-coder-sbx-kit) - Kit for running little-coder with Docker Model Runner.
- [shelajev/sbx-rtk-kit](https://github.com/shelajev/sbx-rtk-kit) - Kit for RTK (Rust Token Killer), which reduces LLM token usage by 60-90% via context compression.
- [shelajev/labspace-demo-sbx-kits-dhi](https://github.com/shelajev/labspace-demo-sbx-kits-dhi) - Labspace wrapper for the sbx kits + Docker Hardened Images demo, featuring a host-backed `ttyd` provider.
- [mikegcoleman/sbx-data-demo](https://github.com/mikegcoleman/sbx-data-demo) - Demo kit that installs a Python data-analysis toolkit, dataset, and demo content into a sandbox.
- [market-dot-dev/docker-sbx-kit](https://github.com/market-dot-dev/docker-sbx-kit) - Kit for Traces.
- [MapuH/sbx-shell-pi](https://github.com/MapuH/sbx-shell-pi) - Kit for running the Pi coding agent in a Docker sandbox.
- [natesilva/sbx-kit-npm-pnpm-hardening](https://github.com/natesilva/sbx-kit-npm-pnpm-hardening) - Mixin kit that hardens npm/pnpm against supply-chain attacks by blocking install scripts and enforcing a 7-day release age gate on packages.
- [protyposis/sbx-kits](https://github.com/protyposis/sbx-kits) - Multi-kit collection: OpenCode with OpenChamber sidecar, GitHub Copilot Enterprise auth, GitLab CLI, OpenCode Go auth, and a traffic-inspection CA (ZScaler) kit.
- [savoisn/sbx-kit-vibe](https://github.com/savoisn/sbx-kit-vibe) - Independent Mistral Vibe sbx kit variant with proxy-managed credential injection.
- [kulla/sbx-kits](https://github.com/kulla/sbx-kits) - Personal kit collection, including an asdf version-manager kit.
- [fgervais/sbx-kit-pyocd](https://github.com/fgervais/sbx-kit-pyocd) - Kit for PyOCD (Open On-Chip Debugger) - useful for embedded/hardware development workflows inside a sandbox.
- [fgervais/sbx-kit-serial-console](https://github.com/fgervais/sbx-kit-serial-console) - Kit providing serial console access inside a sandbox, targeting embedded/hardware use cases.
- [TriticeaeToolbox/sbx-vscode](https://github.com/TriticeaeToolbox/sbx-vscode) - 🆕 Kit that installs VSCode and the Claude Code extension into a Docker Sandbox, then creates a VSCode tunnel so you can connect your local VSCode (or a browser) directly to the sandbox.
- [ajeetraina/sbx-kits-mem0](https://github.com/ajeetraina/sbx-kits-mem0) - 🆕 Mixin kit that adds the Mem0 memory layer to any sandbox agent, pre-wired to a local Docker Model Runner (DMR) for both the LLM and the embedder. Supports OpenAI and Gemini as swappable cloud providers; credentials are proxy-managed.
- [ajeetraina/sbx-kits-firecrawl](https://github.com/ajeetraina/sbx-kits-firecrawl) - 🆕 Mixin kit that adds live web access to any agent via the Firecrawl Python SDK. Gives the agent the ability to search, scrape, and crawl; FIRECRAWL_API_KEY is proxy-managed.
- [ajeetraina/sbx-kits-nanoclaw](https://github.com/ajeetraina/sbx-kits-nanoclaw) - 🆕 Sandbox kit (kind: sandbox) for NanoClaw, a Claude Code-driven AI assistant runtime. Clones and builds the upstream repo at creation time; handles OneCLI bind-address and NO_PROXY quirks specific to the sbx microVM.
- [ajeetraina/sbx-kits-nemoclaw](https://github.com/ajeetraina/sbx-kits-nemoclaw) - 🆕 Mixin kit that installs the NVIDIA NemoClaw CLI (OpenClaw and Hermes variants) into any sbx agent. Defaults to NVIDIA Endpoints inference; the NVIDIA key is injected via a custom sbx secret binding - never baked into the spec.
- [ajeetraina/sbx-kits-dagger](https://github.com/ajeetraina/sbx-kits-dagger) - 🆕 Mixin kit that adds [Dagger](https://dagger.io/), a programmable containerized CI/CD engine, to any sandbox agent. Installs the Dagger CLI as the agent user and allow-lists only the egress Dagger needs; the engine provisions and runs entirely inside the sandbox's own private Docker daemon - no host access, no remote runner. Dagger Cloud is optional and off by default. (Also in [Featured Kits](#featured-kits).)
- [ajeetraina/sbx-kits-surrealdb](https://github.com/ajeetraina/sbx-kits-surrealdb) - 🆕 Mixin kit that embeds [SurrealDB](https://surrealdb.com/) - documents, graph edges, and native vector search in one process - plus the `surrealdb` Python SDK into any agent. SurrealDB runs in-process and persists on disk inside the VM; vector search is pre-wired to a local Docker Model Runner embedder (swappable to OpenAI or Gemini), giving an agent semantic memory with no separate vector database. (Also in [Featured Kits](#featured-kits).)
- [dirien/infrastructure-sandbox-kit](https://github.com/dirien/infrastructure-sandbox-kit) - 🆕 Mixin kit that sets up a Claude Code sandbox for Infrastructure-as-Code work: Pulumi, Terraform, OpenTofu, and the AWS/Azure/Google Cloud CLIs (version-pinned, checksum- or signature-verified), plus language servers and an APM setup (skills, subagents, guardrail hooks, Pulumi MCP) in the agent home. The Pulumi Cloud token is proxy-managed. The same repo ships a matching template image (see Templates & Images).
- [shelajev/ij-lsp-sbx-kit](https://github.com/shelajev/ij-lsp-sbx-kit) - 🆕 Kit providing IntelliJ-powered Java and Kotlin language intelligence (LSP) inside a sandbox.
- [nikcio/docker-sandboxing](https://github.com/nikcio/docker-sandboxing) - 🆕 Collection of Docker sandbox templates, kits, and mixins.
- [yada/reshapr-sbx-poc](https://github.com/yada/reshapr-sbx-poc) - 🆕 Kit giving a sandboxed agent governed access to APIs via a reShapr MCP server.
- [nickorefice/sbx-rules-by-repo](https://github.com/nickorefice/sbx-rules-by-repo) - 🆕 Per-repository rule sets for AI coding agents: a committed `.sbxenv.yaml` plus versioned, signable rule kits.
- [sigaostudios/sandbox-kits](https://github.com/sigaostudios/sandbox-kits) - 🆕 Published Docker sandbox kits for direct use in `sbxenv.yaml` files.
- [nkapatos/sbx-kit](https://github.com/nkapatos/sbx-kit) - 🆕 Collection of templates, kits, and a small CLI to streamline working with `sbx`.

## 🖼️ Templates & Images

Reusable [template](https://docs.docker.com/ai/sandboxes/customize/templates/) images that bake tools and configuration into a sandbox base image.

- [henrybravo/docker-sandbox-run-copilot](https://github.com/henrybravo/docker-sandbox-run-copilot) - Template for running GitHub Copilot CLI in an isolated environment. One of the most-starred community templates.
- [geut/sbx-shell-pi](https://github.com/geut/sbx-shell-pi) - Custom template image for running Pi inside Docker Sandboxes.
- [nicmeriano/claude-sandbox-template](https://github.com/nicmeriano/claude-sandbox-template) - Custom Claude Code template that brings your global config (skills, statusline, etc.) into the sandbox.
- [holbora/dockbox](https://github.com/holbora/dockbox) - Docker sandbox template with MCP Gateway for Claude Code.
- [VeryEvilHumna/claude-bun-docker-sandbox](https://github.com/VeryEvilHumna/claude-bun-docker-sandbox) - Claude template with the Bun runtime preinstalled.
- [ealeyner/nanoclaw-sbx-template](https://github.com/ealeyner/nanoclaw-sbx-template) - Template that pre-bakes NanoClaw's prerequisites (Node, pnpm, build tools).
- [codingforentrepreneurs/opencode-ollama-sbx-template](https://github.com/codingforentrepreneurs/opencode-ollama-sbx-template) - Template for OpenCode + Ollama.
- [travishathaway/docker-sandbox-claude-code-bedrock](https://github.com/travishathaway/docker-sandbox-claude-code-bedrock) - Image for running Claude Code with Amazon Bedrock inside a sandbox.
- [travishathaway/docker-sandbox-opencode-bedrock](https://github.com/travishathaway/docker-sandbox-opencode-bedrock) - Image for running OpenCode with Amazon Bedrock inside a sandbox.
- [alDuncanson/hermit](https://github.com/alDuncanson/hermit) - Custom template for running OpenClaw via Ollama in an isolated sandbox.
- [pavlov-net/sbx-templates](https://github.com/pavlov-net/sbx-templates) - Custom sandbox templates for `sbx`.
- [erkannt/sbx-templates](https://github.com/erkannt/sbx-templates) - Personal collection of `sbx` templates.
- [vskh-docker-images/sandbox-templates](https://github.com/vskh-docker-images/sandbox-templates) - Custom base images for Docker sandboxes.
- [dlorych/docker-ai-sandbox-templates](https://github.com/dlorych/docker-ai-sandbox-templates) - Common sandbox templates reused across projects.
- [GenAI4RSE/sandbox](https://github.com/GenAI4RSE/sandbox) - Enhanced Docker sandbox templates for running AI agents safely (published to Docker Hub).
- [shaftoe/sbx-template-pi](https://github.com/shaftoe/sbx-template-pi) - Template image for the Pi coding agent.
- [caynev/sbx-pi](https://github.com/caynev/sbx-pi) - Template for Pi.
- [trq/pi-sandbox](https://github.com/trq/pi-sandbox) - Minimal template for running vanilla Pi in the `shell` sandbox environment.
- [ajeetraina/sbx-mixins-template](https://github.com/ajeetraina/sbx-mixins-template) - 🆕 Starter template for building mixin kits. Includes a filled spec.yaml, a no-secret example (ruff linter), a push script, and guidance on the proxy-managed credential pattern. The mem0 kit is the reference implementation.
- [dirien/infrastructure-sandbox-kit](https://github.com/dirien/infrastructure-sandbox-kit) - 🆕 Prebuilt Infrastructure-as-Code template for the `claude` agent with Pulumi, Terraform, OpenTofu, the cloud CLIs, and language servers baked in, so sandboxes start in seconds instead of provisioning on first create. Pair it with the kit from the same repo for the network allow-list and the proxy-managed Pulumi credential.

## 🖥️ GUIs & Dashboards

Graphical and desktop tools for managing sandboxes, agents, and worktrees.

- [mdelapenya/biomelab](https://github.com/mdelapenya/biomelab) - Desktop GUI for managing git worktrees and coding agents running in Docker Sandboxes (`sbx`). One sandbox per agent per repo; real-time sandbox lifecycle controls (create/start/stop/remove), worktree cards showing branch, dirty, sync, and PR status, multi-repo dashboard, and agent detection for Claude, Kiro, Copilot, Codex, OpenCode, and Gemini.
- [beachead-dev/beachead](https://github.com/beachead-dev/beachead) - Tauri 2.0 desktop app (Rust/React) for managing Docker Sandbox microVMs. Features: Personas (agent configs), Sessions (terminal windows via xterm.js), Network Policies, and per-persona Memory backed by MCP containers in Docker. SQLite local storage.
- [ainova-systems/code-sandbox-console](https://github.com/ainova-systems/code-sandbox-console) - 🆕 VS Code extension ([Sandbox Console](https://marketplace.visualstudio.com/items?itemName=ainova-systems.sandbox-console) on the Marketplace) that drives `sbx` from inside the editor: a Sandboxes tree with live status and state-gated actions, a form for agent/credentials/ports/env, and one native terminal per agent - terminal-first, no chat panel, no `docker` commands. Per-repo by design: the committed `.sandbox/config.yaml` recipe shares sandbox definitions across the team while a git-ignored local id keeps clones and worktrees conflict-free; custom environments go Dockerfile → `docker build` → `sbx template load`. Secrets are piped over stdin to `sbx secret set` (OS keychain) and never reach the repo, an image, or an env var. Agent-agnostic - the agent list is discovered from your `sbx`. Also generates a `sbx.sh` project CLI so shells and agent skills reuse the same naming and lifecycle rules.
- [MarZab/paddock](https://github.com/MarZab/paddock) - 🆕 Native macOS GUI for `sbx`: one sandbox per project folder with multiple agents in tabs, along with terminals. UI for sbx's network rules, logs, approval requests, port, process, extra shared folders, and kit management in the same window. Take over existing sessions that lost their head or close them down, process monitor. Save agent sessions when sbx gets removed/rebuilt. The sbxenv.yaml is tracked for extra security. Uses A2UI, voice chat, browser tabs, and Playwright tabs for an interactive coding session. Built from source with Xcode; needs macOS 26 on Apple Silicon and sbx 0.51 or newer.

## 🤖 Agent-Specific Setups

Personal and project setups focused on a particular agent or environment.

- [alexdaiii/claude-agent-sbx](https://github.com/alexdaiii/claude-agent-sbx) - Running Claude Code inside Docker Sandboxes with ACP for JetBrains.
- [jbradford/sbx-pi-agent](https://github.com/jbradford/sbx-pi-agent) - A personal setup for running the Pi agent in `sbx`.
- [TheTipTapTyper/little-coder-sbx-setup](https://github.com/TheTipTapTyper/little-coder-sbx-setup) - Setup for running the little-coder AI coding agent with a local LLM.
- [fieryWalrus1002/homelab-pi-sbx](https://github.com/fieryWalrus1002/homelab-pi-sbx) - Getting pi.dev working in `sbx` on Ubuntu 24.04.
- [wluberti/sandbox](https://github.com/wluberti/sandbox) - Project to run agentic agents and harnesses in `sbx`.
- [cuolm/pi-sbx-llamacpp](https://github.com/cuolm/pi-sbx-llamacpp) - Run the Pi coding agent in a Docker Sandbox microVM with a local llama-server as inference backend. Includes architecture diagram, `spec.yaml`, and `models.json` for provider config.
- [wireless25/crush-sandbox](https://github.com/wireless25/crush-sandbox) - Docker sandbox for the Crush CLI (Charmbracelet) with Git worktree support for multi-branch parallel agent work and per-workspace persistent caching.
- [mikeatlas/omp-sbx](https://github.com/mikeatlas/omp-sbx) - 🆕 Full setup for running the oh-my-pi (omp) coding agent in a Docker sbx microVM. Shares `~/.omp` state across restarts, supports parallel worktree-based sandboxes, ships LSP servers, and replaces Puppeteer with a native Rust browser CLI to work around sbx's Chromium constraints.
- [cdr-chakotay/sbx-mistral](https://github.com/cdr-chakotay/sbx-mistral) - 🆕 Docker sandbox for running Mistral Vibe CLI in full isolation. Launches in YOLO mode (auto-approve) by default; switch to confirmation-based modes via Shift+Tab for more controlled execution.
- [methanoya/sandboxed-browser-use](https://github.com/methanoya/sandboxed-browser-use) - 🆕 Run the Claude CLI (or another AI CLI) with a managed browser inside a Docker Sandbox on Apple Silicon.

## 🔐 Security & Demos

Projects exploring the security boundary, threat models, and isolation guarantees of `sbx` - relevant given the product's core purpose.

- [zickgraf-ai/agentic-press](https://github.com/zickgraf-ai/agentic-press) - Reference architecture for secure agentic AI development: MCP injection filtering, audit logging, and more.
- [kiview/you-gotta-keep-the-dogs-away](https://github.com/kiview/you-gotta-keep-the-dogs-away) - Demo code for the JCon 2026 talk "You Gotta Keep the Dogs Away" - sandboxing a malicious MCP server.
- [sebbmn/secure-hermes-sandbox](https://github.com/sebbmn/secure-hermes-sandbox) - Hermes agent in `sbx` with a web-search proxy sanitizer and Firecrawl.
- [tenuo-ai/guestpass](https://github.com/tenuo-ai/guestpass) - 🆕 `@tenuo/guestpass` lets an agent in the sandbox use listed files, exact commands, and local tools on the machine that holds the logins. The logins stay on that machine. The balanced policy blocks the relays and the pairing lookup until `sbx policy allow network --protocol tcp,udp '**.iroh.link'` and `sbx policy allow network --protocol tcp guest.tenuo.ai`. Then `guestpass pair` on that machine and `guestpass join` in the sandbox.

## 📚 Guides & Tutorials

Step-by-step, task-focused walkthroughs.

- [Get started with Docker Sandboxes](https://docs.docker.com/ai/sandboxes/get-started/) - Official first-session guide: install, authenticate, run, branch modes, and cleanup.
- [Customizing sandboxes](https://docs.docker.com/ai/sandboxes/customize/) - How templates and kits work and when to use each.
- [Build your own agent kit](https://docs.docker.com/ai/sandboxes/customize/build-an-agent/) - Walkthrough of building an agent kit (using Amp) from base-image choice to invocation.
- [Run Claude Code in a Docker Sandbox with Docker Model Runner](https://docs.docker.com/guides/claude-code-sandbox-model-runner/) - Point Claude Code at a local model served by Docker Model Runner via `ANTHROPIC_BASE_URL` and a policy rule.
- [Customized templates with Docker sandbox](https://andrewlock.net/running-ai-agents-with-customized-templates-in-docker-sandbox/) - Andrew Lock on building custom templates: adding tools to the default base, or layering `sbx` tooling onto a different base image.
- [ajeetraina/labspace-sbx](https://github.com/ajeetraina/labspace-sbx) - 🆕 Interactive lab for learning Docker Sandboxes: starts a local ttyd terminal alongside step-by-step instructions covering microVM isolation, credential proxy, network policy, git worktrees, parallel agents, Docker Model Runner, and enterprise governance.
- [shelajev/wad-sbx-workshop](https://github.com/shelajev/wad-sbx-workshop) - 🆕 Hands-on Docker Sandboxes workshop: from one agent to a software factory.
- [dockersamples/wad-2026-dev-env-workshop](https://github.com/dockersamples/wad-2026-dev-env-workshop) - 🆕 WeAreDevelopers 2026 dev-environment workshop materials built around `sbx`.
- [mikesir87/2026-08-data-science-dojo-dev-env-workshop](https://github.com/mikesir87/2026-08-data-science-dojo-dev-env-workshop) - 🆕 Presentation and lab materials for a Data Science Dojo workshop on sandboxed dev environments (Aug 2026).
- [kinfey/EnterpriseAgenticWorkshop](https://github.com/kinfey/EnterpriseAgenticWorkshop) - 🆕 One-day enterprise agent workshop covering skill testing and sandboxed multi-agent pipelines.
- [DrewStewart-fd/docker-sbx-slides](https://github.com/DrewStewart-fd/docker-sbx-slides) - 🆕 Slide deck: running AI coding agents safely in Docker Sandboxes.
- [angelpoon77/hello-sbx](https://github.com/angelpoon77/hello-sbx) - 🆕 A small hands-on `sbx` exercise.
- [shelajev/mistral-vibe-sbx-demo](https://github.com/shelajev/mistral-vibe-sbx-demo) - 🆕 Demo of running Mistral Vibe inside a Docker Sandbox.

## 📰 Articles & Deep Dives

Opinion, analysis, and hands-on reports.

### Docker Official Blog

- [A New Approach for Coding Agent Safety](https://www.docker.com/blog/docker-sandboxes-a-new-approach-for-coding-agent-safety/) - Launch post: the problem with running agents in containers vs. microVMs, the four-layer security model, and the roadmap. (Nov 2025)
- [Highlights from AWS re:Invent: Supercharging Kiro with Docker Sandboxes and MCP Catalog](https://www.docker.com/blog/aws-reinvent-kiro-docker-sandboxes-mcp-catalog/) - How the Kiro agent integrates with `sbx` and the MCP Catalog. By Michael Irwin. (Dec 2025)
- [Docker Sandboxes: Run Claude Code and Other Coding Agents Unsupervised (but Safely)](https://www.docker.com/blog/docker-sandboxes-run-claude-code-and-other-coding-agents-unsupervised-but-safely/) - Product deep-dive: YOLO mode, the credential proxy pattern, network policies, and git branch mode. (Jan 2026)
- [Running NanoClaw in a Docker Shell Sandbox](https://www.docker.com/blog/run-nanoclaw-in-docker-shell-sandboxes/) - Walkthrough of running NanoClaw via `sbx shell`, by Oleg Selajev. (Feb 2026)
- [Run OpenClaw Securely in Docker Sandboxes](https://www.docker.com/blog/run-openclaw-securely-in-docker-sandboxes/) - How to use OpenClaw inside `sbx` with credential isolation. (Feb 2026)
- [Secure Agent Execution with NanoClaw and Docker Sandboxes](https://www.docker.com/blog/nanoclaw-docker-sandboxes-agent-security/) - Deeper look at agent security with NanoClaw; covers template customization and policy rules. (Mar 2026)
- [Building AI Teams: How Docker Sandboxes and Docker Agent Transform Development](https://www.docker.com/blog/building-ai-teams-docker-sandboxes-agent/) - Docker Captains Esteban Maya Cadavid and Marco Franzon on orchestrating multiple coding agents with `sbx` and Docker Agent. (Mar 2026)
- [A Virtual Agent Team at Docker: How the Coding Agent Sandboxes Team Uses a Fleet of Agents to Ship Faster](https://www.docker.com/blog/a-virtual-agent-team-at-docker-how-the-coding-agent-sandboxes-team-uses-a-fleet-of-agents-to-ship-faster/) - Inside look at how the `sbx` team uses their own product to parallelize development across branches. By Manuel de la Peña. (May 2026)
- [Comparing Different Approaches to Sandboxing](https://www.docker.com/blog/comparing-sandboxing-approaches-ai-agents/) - Docker Captain Siri Varma Vegiraju compares container isolation, microVMs, and managed sandbox APIs on trust boundary, cold start, and persistence. (May 2026)
- [Docker AI Governance: Unlock Agent Autonomy, Safely](https://www.docker.com/blog/docker-ai-governance-unlock-agent-autonomy-safely/) - How `sbx` network policies, the credential proxy, and audit logging compose into a governance layer for agentic AI. (May 2026)
- [Coding Agent Horror Stories: The Security Crisis Threatening Developer Infrastructure](https://www.docker.com/blog/ai-coding-agent-horror-stories-security-risks/) - Ajeet Raina on real-world credential leak and supply-chain incidents from running agents without proper isolation. (May 2026)
- [The Untrusted Autonomous Workload: How AI Coding Agents Reshape What Isolation Has to Do](https://www.docker.com/blog/untrusted-autonomous-workload-ai-sandboxes/) - Docker Captain Vladimir Mikhalev on the threat model of agentic workloads and why process-level isolation isn't enough. (May 2026)
- [Coding Agent Horror Stories: The rm -rf ~/ Incident](https://www.docker.com/blog/coding-agent-horror-stories-the-rm-rf-incident/) - Second in Ajeet Raina's horror stories series: file-system destruction when agents run without a safety boundary. (Jun 2026)
- [How to Secure AI Agents: A Practical Overview for Development Teams](https://www.docker.com/blog/how-to-secure-ai-agents/) - Srini Sekaran on the full spectrum of controls: network, credential, filesystem, and process isolation in practice. (Jun 2026)

### Community & Independent

- [Stop Running Agents in Containers. Run Them in MicroVMs with Docker sbx](https://www.ajeetraina.com/stop-running-agents-in-containers-run-them-in-microvms-with-docker-sbx/) - A hands-on tour of the full `sbx` experience: install, auth, shell sandbox, Claude Code sandbox, and port publishing, focused on the container-vs-microVM trust boundary.
- [Docker Sandboxes: Running AI Agents in YOLO Mode, Safely](https://www.msbiro.net/posts/docker-sandboxes-ai-agents/) - Matteo Bisi installs, breaks, fixes, and runs GitHub Copilot CLI inside a sandbox on an M4 MacBook - verifying the security claims hands-on, including real-world policy workarounds.
- [Running AI agents safely in a microVM using Docker sandbox](https://andrewlock.net/running-ai-agents-safely-in-a-microvm-using-docker-sandbox/) - Andrew Lock on network policies, direct vs. branch git modes, and the practical implications of `--dangerously-skip-permissions`.
- [Docker Sandboxes (sbx) Quick Start](https://pageai.pro/blog/docker-sandboxes-sbx-quick-start) - The three workflow patterns that separate "tried it once" from "use it daily," including non-interactive prompt runs.
- [How Safe Is Docker Sandbox? Testing AI Agents with Java](https://rabauer.dev/blog/docker-sbx) - Johannes Rabauer and Kevin Wittek (Docker) put `sbx` through its paces against a deliberately vulnerable Java/Maven project designed to leak credentials - covering credential proxying, Docker-in-Docker (Testcontainers), port forwarding, and local LLMs via Docker Model Runner.

## 🎥 Videos & Talks

Recorded demos, conference talks, live sessions, and walkthroughs.

- [How Safe Is Docker Sandbox? Testing AI Agents with Java](https://www.youtube.com/watch?v=I-FqemEnUAc) - ~2h live session by Johannes Rabauer and Kevin Wittek (Docker): running a malicious Java/Maven project through `sbx` in YOLO mode, covering credential proxying, Docker-in-Docker (Testcontainers), port forwarding, local LLMs via Docker Model Runner, and `sbx` kits. Apr 2026.

## 🔍 Background & Comparisons

Context on the architecture and how `sbx` compares to alternatives.

- [Architecture | Docker Docs](https://docs.docker.com/ai/sandboxes/architecture/) - How sandboxes work under the hood: microVM isolation, workspace mounting via filesystem passthrough, storage, networking, and lifecycle.
- [Docker Sandbox: Running AI Agents in Isolated Docker Environments](https://www.morphllm.com/docker-sandbox) - A technical comparison of container isolation vs. `sbx`'s microVM model, the four-layer security model, and how managed sandbox APIs compare on cold start, persistence, and pricing.

## 🎬 Videos

Demo screencasts, live sessions, and tutorials about Docker Sandboxes.

| Thumbnail | Details |
|:---------:|:--------|
| [![Docker Sandboxes Hands-On Guide](https://img.youtube.com/vi/kNGXuIPXR24/hqdefault.jpg)](https://youtu.be/kNGXuIPXR24) | **[Docker Sandboxes Hands-On Guide - A Safe Space for AI Agents!](https://youtu.be/kNGXuIPXR24)** <br> A practical hands-on tour covering YOLO mode, microVM isolation, and network policy tiers - referenced across community write-ups as a key getting-started resource. |
| [![How Safe Is Docker Sandbox? Testing AI Agents with Java](https://img.youtube.com/vi/I-FqemEnUAc/hqdefault.jpg)](https://www.youtube.com/watch?v=I-FqemEnUAc) | **[How Safe Is Docker Sandbox? Testing AI Agents with Java](https://www.youtube.com/watch?v=I-FqemEnUAc)** <br> ~2-hour live session by Johannes Rabauer featuring Kevin Wittek (Docker). Runs a deliberately vulnerable Java/Maven project through Docker Sandbox to test YOLO mode containment, credential-leak blocking, Docker-in-Docker (Testcontainers), port forwarding, and local LLM setup. _(Apr 30, 2026)_ |
| [![Deploying Pi Coding Agents in Docker Sandboxes](https://img.youtube.com/vi/P7AZ-iDbIoc/hqdefault.jpg)](https://youtube.com/watch?v=P7AZ-iDbIoc) | **[Deploying Pi Coding Agents in Docker Sandboxes](https://youtube.com/watch?v=P7AZ-iDbIoc)** <br> Details how to deploy the Pi coding agent inside a secure isolated microVM using the `sbx` CLI, from the Collabnix / Docker and DevOps channel. _(Jun 10, 2026)_ |

## 🐳 Docker Sandboxes Related Stuff

Adjacent Docker resources commonly used with Docker Sandboxes.

- [Docker AI docs](https://docs.docker.com/ai/) - Entry point for Docker AI tooling, including Sandboxes, Agent, and related workflows.
- [Docker Agent docs](https://docs.docker.com/ai/cagent/) - Documentation for Docker Agent used in this repository’s auto-curator workflow.

## 🔎 Recently discovered (auto-added, unreviewed)

- [ChrisBoettner/sbx-pi-kit](https://github.com/ChrisBoettner/sbx-pi-kit) - A v2 spec Docker Sandbox kit for the Pi coding agent, updated to the latest sbx spec format. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [WolfHero/codex-deepseek-sbx-kit](https://github.com/WolfHero/codex-deepseek-sbx-kit) - Sandbox kit based on `docker/sandbox-templates:codex` that keeps the Codex CLI intact while switching the model provider to DeepSeek, with sbx's built-in key injection mechanism for secure API key handling. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-08-21, unreviewed._
- [ZYCGary/sbx-kits](https://github.com/ZYCGary/sbx-kits) - Declarative sbx kits for Docker Sandbox agents. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [bmillerz/sbx-workbench](https://github.com/bmillerz/sbx-workbench) - Docker Sandbox templates and kits including Laravel and WordPress workbench images plus shared mixin kits for web development workflows. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [krisfoster/claude-code-bedrock-sbx](https://github.com/krisfoster/claude-code-bedrock-sbx) - Two working approaches to run Claude Code against AWS Bedrock from inside a Docker Sandbox (sbx): via the claude-bedrock kit or a host-side LiteLLM gateway. _Maturity: 1⭐, no releases. Security: proxy. Auto-added 2026-08-21, unreviewed._
- [qunm00/sbx-opencode-kit](https://github.com/qunm00/sbx-opencode-kit) - Docker Sandbox kit for running the opencode coding agent in an isolated sbx environment. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [raisiqueira/docker-sbx-kits](https://github.com/raisiqueira/docker-sbx-kits) - Personal Docker SBX Kits collection including Grok AI agent support. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [rverchere/sbx-kit-claude-project-host](https://github.com/rverchere/sbx-kit-claude-project-host) - Docker sbx mixin kit that persists Claude Code's memory and transcripts to the host filesystem, surviving sandbox deletion, with hooks and personal settings replication. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [shelajev/dsh-sbx-kit](https://github.com/shelajev/dsh-sbx-kit) - Docker Sandboxes kit for DeepSeek Harness (dsh): Web UI on a published port, headless `--task` runs, and DeepSeek API key injected by the sandbox proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-08-21, unreviewed._
- [shelajev/muse-code-sbx-kit](https://github.com/shelajev/muse-code-sbx-kit) - Docker Sandboxes kit for running Meta's Muse Code CLI in an isolated sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-21, unreviewed._
- [shelajev/neon-sbx-kit](https://github.com/shelajev/neon-sbx-kit) - Docker Sandboxes kit for provisioning and connecting Neon Serverless Postgres databases with proxy-managed authentication inside a sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-08-21, unreviewed._
- [shelajev/yt-transcript-sbx-kit](https://github.com/shelajev/yt-transcript-sbx-kit) - Docker Sandboxes mixin kit that installs yt-dlp and ffmpeg and converts YouTube video captions into clean plain text for use by sandboxed agents. _Maturity: 0⭐, 1 fork. Security: n/a. Auto-added 2026-08-21, unreviewed._

- [opscart/docker-sandbox-devops](https://github.com/opscart/docker-sandbox-devops) - Hands-on exploration of Docker Sandboxes - labs, architecture notes, threat model, and DevOps templates for running AI coding agents in isolated microVMs. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-05-25, unreviewed._
- [bouli/sbx-cline](https://github.com/bouli/sbx-cline) - A collection of scripts to use cline in docker sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-25, unreviewed._
- [shelajev/lapdog-sbx-kit](https://github.com/shelajev/lapdog-sbx-kit) - Docker Sandboxes kit that installs Datadog Lapdog and transparently wraps the sandbox's claude binary so every LLM session is captured locally (and optionally forwarded to Datadog LLM Observability). _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-05-25, unreviewed._
- [kantegamartin/sbx-claude](https://github.com/kantegamartin/sbx-claude) - Containerizing Claude with Docker Sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-05-25, unreviewed._
- [AlekseiKanash/bal-sbx](https://github.com/AlekseiKanash/bal-sbx) - Sandboxing tools for LLM agents. _Maturity: 0⭐, no releases. Security: host-env creds. Auto-added 2026-05-25, unreviewed._

- [ThiagoCarmona/claude-pg-devcontainer](https://github.com/ThiagoCarmona/claude-pg-devcontainer) - Dev Container for Claude: **Claude Code + embedded PostgreSQL + MCPs + dev toolkit**. _Maturity: 0⭐, no releases. Security: host-env creds. Auto-added 2026-06-02, unreviewed._
- [nick22985/sbx](https://github.com/nick22985/sbx) - Sandboxed Docker dev environments with multiple language/runtime presets (npm, bun, rust, java, and more). _Maturity: 0⭐, 5 release(s). Security: n/a. Auto-added 2026-06-02, unreviewed._
- [CauldronDevelopmentLLC/sbx](https://github.com/CauldronDevelopmentLLC/sbx) - A tool for easily sandboxing applications in Linux. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-06-02, unreviewed._
- [SamirSaidani/sbx-claude-kit](https://github.com/SamirSaidani/sbx-claude-kit) - Docker sbx mixin kit for Claude Code: persistent settings.json + PulseAudio tunnel for audio/voice mode. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [kevbot-git/sandbox-kits](https://github.com/kevbot-git/sandbox-kits) - A collection of reusable kits for Docker's `sbx`. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [la-test/sbx1-upptime](https://github.com/la-test/sbx1-upptime) - Sandbox to test and learn Upptime template. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [baby-whales-pod/sbx-claude-code-minio](https://github.com/baby-whales-pod/sbx-claude-code-minio) - Setup for running Claude Code in Docker Sandboxes with MinIO integration. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [wmeints/sbx-tooling](https://github.com/wmeints/sbx-tooling) - My personal customizations for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [kevbot-git/sandboxd](https://github.com/kevbot-git/sandboxd) - Sandbox'd: A light wrapper over Docker's sbx, with quality of life improvements and a kits manager. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [lucatume/sbc](https://github.com/lucatume/sbc) - Docker sbx sandbox system wrapper aimed at Claude Code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [saharshbhansali/docker-sbx-flake](https://github.com/saharshbhansali/docker-sbx-flake) - A flake that packages docker-sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [typisttech/sbx-kits](https://github.com/typisttech/sbx-kits) - Collection of reusable kits for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-05-30, unreviewed._
- [ajeetraina/awesome-docker-sbx](https://github.com/ajeetraina/awesome-docker-sbx) - A curated list of tools, kits, templates, integrations, and resources for Docker Sandboxes (sbx) running AI coding agents in isolated microVMs. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-05-29, unreviewed._

- [aescalera-defenseunicorns/uds-sbx-kit](https://github.com/aescalera-defenseunicorns/uds-sbx-kit) - a kit for docker sbx that has uds, uds-mcp, and some common tools. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [agent-receipts/obsigna-examples](https://github.com/agent-receipts/obsigna-examples) - Clone-and-run demo: an opencode agent in a Docker sbx microVM, with cryptographically signed receipts for every tool call. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [ajeetraina/sbx-kits-vscode](https://github.com/ajeetraina/sbx-kits-vscode) - Docker sbx kits for VS Code. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [alexdaiii/slopify](https://github.com/alexdaiii/slopify) - Docker sandbox kits to help slopify a code base. _Maturity: 1⭐, 2 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [ChristianMoesl/pi-sbx](https://github.com/ChristianMoesl/pi-sbx) - Run Pi coding-agent tool calls inside Docker sbx sandboxes. _Maturity: 0⭐, 2 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [copriso/docker-sbx-with-profiles](https://github.com/copriso/docker-sbx-with-profiles) - A single bash script that provisions Docker Sandboxes from named profiles - network policy, sandbox-scoped secrets, MCP servers and an in-VM repo clone, all applied before the agent attaches. Keeps work and personal Claude accounts fully separate. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-08-04, unreviewed._
- [Danstiv/sbx-dotfiles](https://github.com/Danstiv/sbx-dotfiles) - Personal dotfiles and image build for running Claude Code in Docker Sandbox (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [DockerSolutionsEngineering/ai.gov.sbx-template-and-kit](https://github.com/DockerSolutionsEngineering/ai.gov.sbx-template-and-kit) - SBX Template + Kit to run a Web IDE + Docker Agent + local LLM. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [DockerSolutionsEngineering/ai.gov.sbx-template-kit-docker-agent](https://github.com/DockerSolutionsEngineering/ai.gov.sbx-template-kit-docker-agent) - Demo pairing an sbx template that installs a pinned `docker-agent` with a kit that adds a Go CLI toolchain. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [DockerSolutionsEngineering/sbx-ide](https://github.com/DockerSolutionsEngineering/sbx-ide) - IDE-in-sandbox toolkit: open Curso, VS Code, or Codex inside a Docker Sandbox, safely (sbx-ide). _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [DockerSolutionsEngineering/sbx-with-zed](https://github.com/DockerSolutionsEngineering/sbx-with-zed) - Bridge Docker Sandboxes (sbx) to the Agent Client Protocol (ACP) so editors like Zed, JetBrains, and VS Code can drive a sandboxed Claude agent against the current repo. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [donaldgray/claude_sbx](https://github.com/donaldgray/claude_sbx) - Templates for using Docker sbx with Claude Code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [eycjur/agentsb](https://github.com/eycjur/agentsb) - CLI for running Claude Code, Codex, and other agents in per-directory microVM sandboxes, backed by Docker Sandboxes (sbx). _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [freecoder/sbx-oc-rust](https://github.com/freecoder/sbx-oc-rust) - Docker sbx template for OpenCode with a Rust toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [freecoder/sbx-pi-rust](https://github.com/freecoder/sbx-pi-rust) - Docker sbx template for the Pi (pi.dev) agent with a Rust toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [holon-technologies/sbx-kits](https://github.com/holon-technologies/sbx-kits) - Public Docker Sandbox kits for Holon Technologies. _Maturity: 0⭐, 3 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [humphrey/sand](https://github.com/humphrey/sand) - A tiny CLI that manages git worktrees and Docker Sandboxes (sbx) for parallel AI coding sessions. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [itbm/sbx-sdk](https://github.com/itbm/sbx-sdk) - A SDK for Docker AI Sandboxes (sbx). _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [jamessawle/sbx-kits](https://github.com/jamessawle/sbx-kits) - Reusable Docker Sandbox (sbx) kits for running coding agents in isolated environments. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [jrhender/sbx-claude-code-rc-shim](https://github.com/jrhender/sbx-claude-code-rc-shim) - Shim for the "Remote Control" Claude Code feature in an Docker sbx VM. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [karanverma/sbx-ai-eval-kit](https://github.com/karanverma/sbx-ai-eval-kit) - AI Evaluation Mixin Kit for Docker Sandboxes (SBX). Run reproducible, isolated evaluation, benchmarking, and testing workflows for AI agents and models. _Maturity: 0⭐, 4 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [krisfoster/sbx-claude](https://github.com/krisfoster/sbx-claude) - Launch Claude Code inside a Docker sbx sandbox with per-project MCP servers and speckit baked in. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [krisfoster/sbx-with-zed](https://github.com/krisfoster/sbx-with-zed) - ACP wrapper letting ACP editors (Zed, JetBrains, VS Code) drive Docker Sandboxes (sbx) running Claude. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [Leoo0x1/pi-leo-sbx](https://github.com/Leoo0x1/pi-leo-sbx) - Custom docker sbx kit for Pi. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [manuelseeger/sandcastle-sbx](https://github.com/manuelseeger/sandcastle-sbx) - Docker sbx sandbox provider for sandcastle. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [mechanoid/sbx-kit-claude-deno](https://github.com/mechanoid/sbx-kit-claude-deno) - Docker Sandbox kit for running Claude Code with the Deno runtime (inferred from repo name; README is empty). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [mikesir87/sbx-kit-cloudflare-dns](https://github.com/mikesir87/sbx-kit-cloudflare-dns) - A Docker Sandbox kit that provides an agent skill and credential support for Cloudflare-managed DNS. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-08-04, unreviewed._
- [mikesir87/sbx-kit-youtube-analyzer](https://github.com/mikesir87/sbx-kit-youtube-analyzer) - A Docker Sandbox kit used to fetch and analyze YouTube comments for product feedback. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [N4si/sbx-kits](https://github.com/N4si/sbx-kits) - Docker Sandbox Kits for YugabyteDB and Meko agents. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [natesilva/sbx-kit-uvx](https://github.com/natesilva/sbx-kit-uvx) - Docker Sandboxes (sbx) mixin kit that installs Astral uv, so a sandboxed agent can run Python tools from PyPI with uvx. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [nmarcetic/omp-sandbox](https://github.com/nmarcetic/omp-sandbox) - Run the omp (oh-my-pi) agent inside a hardened Docker sbx microVM. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [praialabs/sbx-kits](https://github.com/praialabs/sbx-kits) - Custom Docker Sandboxes Kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [rberrelleza/okteto-kit](https://github.com/rberrelleza/okteto-kit) - Docker Sandboxes Kit for Okteto. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [shelajev/adhd-sbx-kit](https://github.com/shelajev/adhd-sbx-kit) - Docker Sandboxes kit: installs the ADHD parallel-divergent-ideation skill for any agent (Claude Code, Codex, Gemini CLI, Cursor, …). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [shelajev/apm-sbx-kit](https://github.com/shelajev/apm-sbx-kit) - Docker Sandboxes kit that installs Microsoft's APM (Agent Package Manager) CLI and resolves the workspace apm.yml on boot. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [shelajev/beads-sbx-kit](https://github.com/shelajev/beads-sbx-kit) - Docker Sandboxes kit: installs the Beads (bd) graph issue tracker and wires the Claude Code prime hook so the sandboxed agent boots with its task graph in context. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [shelajev/beans-sbx-kit](https://github.com/shelajev/beans-sbx-kit) - Docker Sandbox kit: installs hmans/beans and wires 'beans prime' into Claude Code hooks so the agent starts each session with the project's open work. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [shelajev/sbx-moderne-kit](https://github.com/shelajev/sbx-moderne-kit) - Docker Sandboxes kit for the Moderne CLI. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [squall-chua/sbx-go-sdk](https://github.com/squall-chua/sbx-go-sdk) - A Go SDK for automating **Docker Sandboxes** (`sbx`) - isolated micro-VM environments provisioned for AI coding agents. Drive sandbox creation, command execution, interactive agent sessions, file transfer, ports, templates, network policy, and the daemon itself, all from Go. _Maturity: 0⭐, 9 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [squall-chua/sbx-swarm-node](https://github.com/squall-chua/sbx-swarm-node) - A decentralized control plane for Docker sandboxes. Each node wraps one host's local `sbx` sandbox daemon and gossips with its peers to place and manage sandboxes across the fleet - there is no central controller, no master, no external database. _Maturity: 1⭐, 8 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [stone/sbx-templates](https://github.com/stone/sbx-templates) - Dev-container images for the Docker sandbox (sbx), built with buildx bake and tested with goss/dgoss. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [thenickfish/docker-ai-sbx](https://github.com/thenickfish/docker-ai-sbx) - Custom sbx templates for AI coding agents, bundling rtk, caveman, and devbox. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [thenvoi/jam-sandbox-kits](https://github.com/thenvoi/jam-sandbox-kits) - Docker Sandbox kits and mixins for Jam-owned agent runtimes. _Maturity: 0⭐, 15 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [tkonsta/docker-sbx-claude-with-intellij-mcp](https://github.com/tkonsta/docker-sbx-claude-with-intellij-mcp) - Creates a Docker Sandbox template for Claude Code including the MCP server for IntelliJ and a CLAUDE.md which tells Claude to use that MCP server to understand the code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [trevorjoesmith/sbx-ask-data](https://github.com/trevorjoesmith/sbx-ask-data) - sbx mixin kit: Snowflake analytics + Google Drive output for customer work, using the claude.ai snowflake-sql MCP connector and the hivemind /ask-data skill. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [TriticeaeToolbox/sbx-bb-templates](https://github.com/TriticeaeToolbox/sbx-bb-templates) - A Docker Sandbox kit that installs the generate-breedbase-templates plugin and useful python modules. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [tschuba/code-cage](https://github.com/tschuba/code-cage) - Secure sandbox launcher for AI coding agents (Claude Code, pi) via Docker sbx. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [Warfront1/ares-ollama-cloud-docker-sbx](https://github.com/Warfront1/ares-ollama-cloud-docker-sbx) - Template that runs the Ares agent with Ollama Cloud as the LLM provider. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [Warfront1/catcode-ollama-cloud-docker-sbx](https://github.com/Warfront1/catcode-ollama-cloud-docker-sbx) - Template that runs Catalyst Code (`catcode`) with Ollama Cloud as the LLM provider. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [Warfront1/junie-docker-sbx](https://github.com/Warfront1/junie-docker-sbx) - Template that runs JetBrains' Junie CLI with usage-based billing via a `JUNIE_API_KEY`. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [Warfront1/opencode-custom-provider-docker-sbx](https://github.com/Warfront1/opencode-custom-provider-docker-sbx) - Template for OpenCode with configurable OpenAI-compatible providers and ready-to-use provider kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [Warfront1/opencode-ollama-cloud-docker-sbx](https://github.com/Warfront1/opencode-ollama-cloud-docker-sbx) - Securely run OpenCode AI agents with Ollama Cloud in a Docker Sandbox. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [ypxing/docker-sbx-kits](https://github.com/ypxing/docker-sbx-kits) - Sandbox templates for AI coding agents (Claude, Copilot) with composable kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._


- [ajeetraina/awesome-docker-sbx](https://github.com/ajeetraina/awesome-docker-sbx) — A curated list of tools, kits, templates, integrations, and resources for Docker Sandboxes (sbx) .... _Maturity: 47⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [Markeli/ai-agents-tooling](https://github.com/Markeli/ai-agents-tooling) — Claude Code in Docker Sandboxes (sbx) as a bot account: template image, kit and launcher. Plus sk.... _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [tutros/sbxm](https://github.com/tutros/sbxm) — Rust CLI that creates per-project Docker Sandboxes (sbx) for Claude Code, Codex, Gemini CLI and P.... _Maturity: 1⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [gnepud/herdr-sbx-box](https://github.com/gnepud/herdr-sbx-box) — Modular Docker Sandbox (sbx) multi-agent workspace managed by Herdr. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [junior/devin-in-a-box](https://github.com/junior/devin-in-a-box) — Hardened Docker Sandbox setup for running Devin CLI non-interactively in containers and CI with controlled egress and runtime credentials. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-10-29, unreviewed._
- [lars20070/sbxagent](https://github.com/lars20070/sbxagent) — Shell-based Docker Sandbox for coding agents. _Maturity: 4⭐, no releases. Security: n/a. Auto-added 2026-10-29, unreviewed._
- [JLugagne/sandwarden](https://github.com/JLugagne/sandwarden) — Desktop control panel for Docker Sandboxes with lifecycle management, policy profiles, secrets, and live egress logging. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-10-29, unreviewed._
- [alex-pezarro-portswigger/aw-docker-sandbox](https://github.com/alex-pezarro-portswigger/aw-docker-sandbox) — Agent Wrangler extension for running Claude Code and Codex sessions inside local Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-10-29, unreviewed._
- [swat9013/sbxr](https://github.com/swat9013/sbxr) — Go CLI that turns a repository declaration into a Docker Sandbox VM for AI coding agents. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-10-29, unreviewed._
- [restuhaqza/sbx-monitor](https://github.com/restuhaqza/sbx-monitor) — Native macOS menu-bar + desktop app to monitor Docker Sandboxes (sbx) cloud sandboxes, with a bui.... _Maturity: 0⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [stone/sbx-templates](https://github.com/stone/sbx-templates) — Dev-container images for the Docker sandbox (sbx), built with buildx bake and tested with goss/dgoss. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [ChrisBoettner/sbx-pi-kit](https://github.com/ChrisBoettner/sbx-pi-kit) — A v2 spec for Docker Sandbox (sbx) for the pi coding agent. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [restuhaqza/deepagents-sbx](https://github.com/restuhaqza/deepagents-sbx) — Docker Sandboxes (sbx) microVM sandbox backend for Deep Agents — Python & JavaScript. _Maturity: 0⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [geut/sbx-shell-pi](https://github.com/geut/sbx-shell-pi) — Custom template image for running pi inside Docker Sandboxes (sbx). _Maturity: 21⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [krisfoster/sbx-with-zed](https://github.com/krisfoster/sbx-with-zed) — ACP wrapper letting ACP editors (Zed, JetBrains, VS Code) drive Docker Sandboxes (sbx) running Cl.... _Maturity: 2⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [cuongtran1984-newjourney/sbx-kits-antigravity](https://github.com/cuongtran1984-newjourney/sbx-kits-antigravity) — . _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [v2p/sbx-kit-pi](https://github.com/v2p/sbx-kit-pi) — . _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [typisttech/sbx-kits](https://github.com/typisttech/sbx-kits) — . _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [maystar/super-productivity-mcp-sbx-kit](https://github.com/maystar/super-productivity-mcp-sbx-kit) — Kit for sbx (Docker Sandboxes) to start and connect the super-productivity-rest-mcp to claude agent. _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [withlogicco/sbx-kit-lambda](https://github.com/withlogicco/sbx-kit-lambda) — . _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [dgsosa/sbx-kits-powerplatform](https://github.com/dgsosa/sbx-kits-powerplatform) — sbx kit for PowerPlatform ( Copilot + Dotnet + NodeJs + PAC ). _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [shelajev/chromium-display-sbx-kit](https://github.com/shelajev/chromium-display-sbx-kit) — Chromium + chrome-devtools MCP (WebMCP) as a Docker Sandboxes v3 mixin kit. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [shelajev/vibe-sbx-kit](https://github.com/shelajev/vibe-sbx-kit) — Docker Sandboxes kit for running Mistral Vibe with MISTRAL_API_KEY injected via the host proxy.. _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [abbbe/sbx-kits](https://github.com/abbbe/sbx-kits) — . _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [shelajev/agy-sbx-kit](https://github.com/shelajev/agy-sbx-kit) — Docker Sandboxes kit for running Google's Antigravity CLI (agy) in an isolated sandbox. _Maturity: 29⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [ajeetraina/sbx-kits-python](https://github.com/ajeetraina/sbx-kits-python) — . _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [ajeetraina/sbx-kits-scout](https://github.com/ajeetraina/sbx-kits-scout) — . _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [shelajev/yt-transcript-sbx-kit](https://github.com/shelajev/yt-transcript-sbx-kit) — Docker Sandboxes mixin kit: yt-dlp + ffmpeg + VTT-to-text for turning YouTube videos into clean p.... _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [protyposis/sbx-kits](https://github.com/protyposis/sbx-kits) — Kits for Docker Sandbox. _Maturity: 1⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [OpenHands/docker-sbx-kit](https://github.com/OpenHands/docker-sbx-kit) — sbx kits for OpenHands. _Maturity: 1⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [pavlov-net/sbx-templates](https://github.com/pavlov-net/sbx-templates) — Custom sandbox templates for Docker's sbx tool. _Maturity: 3⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [codingforentrepreneurs/opencode-ollama-sbx-template](https://github.com/codingforentrepreneurs/opencode-ollama-sbx-template) — Docker Sandbox template for OpenCode & Ollama. _Maturity: 7⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [fluffynuts/vibe](https://github.com/fluffynuts/vibe) — Docker-SBX wrapper with kit setup for safer agentic coding. _Maturity: 0⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [thewiw/docker-sbx](https://github.com/thewiw/docker-sbx) — Tools to install Docker Sandboxes engine + create and manage sandboxes. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [mark-cooper/docker-sbx-aws](https://github.com/mark-cooper/docker-sbx-aws) — . _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [ajeetraina/docker-sbx-deepagents](https://github.com/ajeetraina/docker-sbx-deepagents) — Docker Sandbox kits for DeepAgents. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [sirknigget/docker-sbx-cockpit](https://github.com/sirknigget/docker-sbx-cockpit) — Web UI control plane for Docker Sandboxes. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [thenickfish/docker-ai-sbx](https://github.com/thenickfish/docker-ai-sbx) — . _Maturity: 1⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [izo0x90/antigravity-sandbox](https://github.com/izo0x90/antigravity-sandbox) — Lightweight CLI manager for Docker SBX and AI coding agents (Omp, Agy, Opencode, Prime, Codex, Cl.... _Maturity: 2⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [Freudenjunge/microsandbox-tui](https://github.com/Freudenjunge/microsandbox-tui) — A Docker sbx-style terminal dashboard for microsandbox — manage microVM sandboxes visually.. _Maturity: 1⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [GRoguelon/sandboxes](https://github.com/GRoguelon/sandboxes) — Mise, OpenTofu, Erlang and Elixir sandboxes for Docker sbx. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [j0rg3n/docker-sbx-worker](https://github.com/j0rg3n/docker-sbx-worker) — Simple worker scaffolding for docker-sbx working with github issues. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [jessearmand/kernel-line-research](https://github.com/jessearmand/kernel-line-research) — Interactive comparison of AI agent sandbox architectures (yolobox, Docker sbx, microsandbox, hype.... _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [ChristianMoesl/pi-sbx](https://github.com/ChristianMoesl/pi-sbx) — Run Pi coding-agent tool calls inside Docker sbx sandboxes. _Maturity: 2⭐, not fork, has releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [dlstadther/docker-sbx-poc](https://github.com/dlstadther/docker-sbx-poc) — Proof of Concept setting up and using Docker's sbx. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [itbm/sbx-sdk](https://github.com/itbm/sbx-sdk) — A SDK for Docker AI Sandboxes (sbx). _Maturity: 1⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [Warfront1/opencode-ollama-cloud-docker-sbx](https://github.com/Warfront1/opencode-ollama-cloud-docker-sbx) — Securely run OpenCode AI agents with Ollama Cloud in a Docker Sandbox. _Maturity: 2⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._

- [ajeetraina/sbx-kits-starter](https://github.com/ajeetraina/sbx-kits-starter) — Starter scaffold for building Docker Sandboxes kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/migrate-sbx-kits-v2-to-v3](https://github.com/ajeetraina/migrate-sbx-kits-v2-to-v3) — Tooling to migrate Docker Sandboxes kits from the v2 spec to the v3 kit descriptor. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-kits-box](https://github.com/ajeetraina/sbx-kits-box) — A bundled collection of Docker Sandboxes kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [0GiS0/docker-sandboxes](https://github.com/0GiS0/docker-sandboxes) — Guía progresiva para aprender Docker Sandboxes: desde la instalación básica hasta crear tus propios kits y plantillas personalizadas. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-kits-dynatrace](https://github.com/ajeetraina/sbx-kits-dynatrace) — sbx kits for Dynatrace. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-mem0-kits-v2](https://github.com/ajeetraina/sbx-mem0-kits-v2) — sbx kits for mem0. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-kits-datadog](https://github.com/ajeetraina/sbx-kits-datadog) — sbx kit for Datadog AI Guard. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-kits-box-demo](https://github.com/ajeetraina/sbx-kits-box-demo) — Demo of Docker Sandboxes kits (sbx-kits-box). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-kit-sonar-vortex](https://github.com/ajeetraina/sbx-kit-sonar-vortex) — Docker Sandboxes kit (sonar-vortex). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/docker-whaleness-day](https://github.com/ajeetraina/docker-whaleness-day) — 🐳 The docker/whalesay demo, reimagined with Docker Sandboxes (sbx) instead of docker run. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [arikisonfire/omarchy-sbx-setup](https://github.com/arikisonfire/omarchy-sbx-setup) — Let an AI coding agent tweak Omarchy and build plugins and apps from inside a Docker Sandbox (sbx), with a narrow host bridge for shell restarts, logs, screenshots and test apps. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [cmrigney/sbx-projects](https://github.com/cmrigney/sbx-projects) — My personal sbx orchestration tool. Sandboxes are organized under project repos. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [cmrigney/sbx-kits](https://github.com/cmrigney/sbx-kits) — My personal sbx kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [arikisonfire/omarchy-sbx-enclave](https://github.com/arikisonfire/omarchy-sbx-enclave) — sbxEnclave: Docker Sandboxes in your Omarchy bar. Start AI coding agents in their own microVMs, watch your sandboxes and answer their network requests. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [baby-whales-pod/sbx-nemo-guardrails-docker-agent](https://github.com/baby-whales-pod/sbx-nemo-guardrails-docker-agent) — Docker Sandbox agent setup wiring in NVIDIA NeMo Guardrails. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [aryanmehrotra/homebrew-tap](https://github.com/aryanmehrotra/homebrew-tap) — Homebrew tap for sbx: per-branch sandboxes that sleep when nobody is using them. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [cheungpat/sbx-claude-rc-kit](https://github.com/cheungpat/sbx-claude-rc-kit) — Docker Sandboxes kit for the Claude Code remote-control (rc) feature. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [brlin-tw/agy-docker-sbx-templates](https://github.com/brlin-tw/agy-docker-sbx-templates) — Container image templates to run Antigravity CLI using the Docker Sandboxes utility. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [clutchlabsapp/sbx-kits](https://github.com/clutchlabsapp/sbx-kits) — Docker sbx kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [baby-whales-pod/sbx-vscode-claude](https://github.com/baby-whales-pod/sbx-vscode-claude) — Running VSCode in SBX (Linux) in a macOS window. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [deneblab/sbx-templates](https://github.com/deneblab/sbx-templates) — Custom Docker Sandbox (sbx) templates. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [firecrawl/firecrawl-docker-sandbox](https://github.com/firecrawl/firecrawl-docker-sandbox) — Docker Sandboxes kit that gives any sandboxed agent live web search, scrape and crawl via Firecrawl. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [dvdksn/sbx-herdr](https://github.com/dvdksn/sbx-herdr) — Herdr integration for Docker Sandboxes. _Maturity: 5⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [fabian-dot-run/goversbx](https://github.com/fabian-dot-run/goversbx) — Lets an agent running inside an `sbx`-managed Docker sandbox proactively request outbound network access to a specific host, with a human approving or denying the request. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [dvdksn/hermes-sbx-kit](https://github.com/dvdksn/hermes-sbx-kit) — Hermes Agent kit and prebuilt image for Docker Sandboxes. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [facboy/sbx-junie](https://github.com/facboy/sbx-junie) — my sbx kit for Jetbrains Junie. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ContainerSecurity-dev/sbx-examples](https://github.com/ContainerSecurity-dev/sbx-examples) — Step-by-step sbx and Docker Sandbox Kit walkthrough — companion to Docker Security Dispatch Issue 7. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [dergrossedev/homebrew-sandshell](https://github.com/dergrossedev/homebrew-sandshell) — Bash and Zsh helpers for Docker Sandboxes. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [farijarifriyanto-debug/switchboard](https://github.com/farijarifriyanto-debug/switchboard) — Switchboard: plugin-native agent harness for BotConnector (sbx). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [fpasquet/ai-sdk-harness](https://github.com/fpasquet/ai-sdk-harness) — Community packages for the AI SDK harnesses: a pnpm + Turbo monorepo, starting with ai-sdk-sandbox-sbx (Docker Sandboxes). _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [jaqubowsky/fleet](https://github.com/jaqubowsky/fleet) — Runs Claude Code and pi agents in parallel on your Mac, one Docker sandbox per issue. A host agent hands out the work, watches every sandbox and brings back tested, reviewed pull requests. _Maturity: 13⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [jsimecek/docker-sandboxes](https://github.com/jsimecek/docker-sandboxes) — Quality-of-life add-ons for Docker Sandboxes running Claude Code. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [jamessawle/sbxflow](https://github.com/jamessawle/sbxflow) — sbxflow applies a repository’s declared Docker Sandbox configuration and lifecycle. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [JLugagne/sbx-kits](https://github.com/JLugagne/sbx-kits) — Docker Sandboxes kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [jdewinne/sbx-kits](https://github.com/jdewinne/sbx-kits) — Personal collection of Docker Sandboxes kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [krisfoster/ccusage-sbx](https://github.com/krisfoster/ccusage-sbx) — sbx kit that syncs ccusage usage from Docker Sandboxes to a local hub and dashboard. _Maturity: 3⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [kotarotaniguchi0523/sbx-setup](https://github.com/kotarotaniguchi0523/sbx-setup) — my sbx template for opencode and codex. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [iLittleSheep/sbx-template](https://github.com/iLittleSheep/sbx-template) — Docker Sandbox (sbx) template. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [krisfoster/sbx-cloud-code-server-demo](https://github.com/krisfoster/sbx-cloud-code-server-demo) — Launch a Docker cloud sandbox running VS Code in the browser (code-server) with Claude Code. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [leubedane/docker-sandbox-sbx](https://github.com/leubedane/docker-sandbox-sbx) — Kits for docker sandbox. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [paiml/sbx-c1-isolation-from-zero](https://github.com/paiml/sbx-c1-isolation-from-zero) — Isolation from Zero: tested Rust code for the Sandboxing specialization. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [micahflee/pi-sbx](https://github.com/micahflee/pi-sbx) — simple docker sandbox for the Pi harness. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [lucatirel/opencode-local-sandbox](https://github.com/lucatirel/opencode-local-sandbox) — Run OpenCode + local llama.cpp in a disposable Docker Sandbox microVM with host isolation and verified Git-only handoff. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [NicolasNSSM/sbx-kit](https://github.com/NicolasNSSM/sbx-kit) — Docker Sandbox kits. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [paiml/sbx-c2-agent-sandboxes](https://github.com/paiml/sbx-c2-agent-sandboxes) — Agent-style Sandboxes: bubblewrap, Landlock, seccomp and egress policy (course code). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [nikbucher/sbx-opencode2](https://github.com/nikbucher/sbx-opencode2) — Docker Sandboxes template for OpenCode V2. _Maturity: 6⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [paiml/sbx-c4-microvms](https://github.com/paiml/sbx-c4-microvms) — Course code for MicroVMs (Sandboxing specialization, course 4). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [pranavnandyalam/autonomous-research-lab](https://github.com/pranavnandyalam/autonomous-research-lab) — An autonomous AI research lab on your Mac: Claude Code agents scout, plan, build, review and publish small experiments inside a Docker Sandboxes microVM, watched from Telegram. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [paiml/sbx-c5-capstone-runner](https://github.com/paiml/sbx-c5-capstone-runner) — Capstone code: a Rust sandbox runner for AI-generated code (Sandboxing specialization, course 5). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [shelajev/docker-sandbox-gh-aw-demo](https://github.com/shelajev/docker-sandbox-gh-aw-demo) — Sample project demonstrating GitHub Agentic Workflows with the Docker Sandboxes docker-sbx runtime and Testcontainers. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [shelajev/junie-sbx-kit](https://github.com/shelajev/junie-sbx-kit) — Docker Sandboxes v3 kit for Junie CLI with JetBrains Account login, Junie Lite, and optional redacted OAuth diagnostics. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [slu-it/media-tracker-sbx-kit](https://github.com/slu-it/media-tracker-sbx-kit) — Docker Sandboxes kit for a media-tracker application. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [shelajev/exa-sbx-kit](https://github.com/shelajev/exa-sbx-kit) — Docker Sandboxes kit for Exa search via MCP. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [shelajev/sbx-skill](https://github.com/shelajev/sbx-skill) — A host-agent skill for setting up, operating, configuring, and extending Docker Sandboxes (sbx). _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [stixxert/pi-docker-sandbox](https://github.com/stixxert/pi-docker-sandbox) — Pi extension: a private docker sandbox (sbx microVM with its own daemon) as the agent's deploy target — the host's docker is never exposed. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [slurpyb/pi-sbx-kit](https://github.com/slurpyb/pi-sbx-kit) — Docker Sandboxes kit for the Pi coding agent. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [snyk/evo-ads-sbx-kit](https://github.com/snyk/evo-ads-sbx-kit) — A Docker SBX Kit that pre-installs Evo Agentic Development Security components. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [stijnklomp/local-ai](https://github.com/stijnklomp/local-ai) — Run OpenCode inside an sbx sandbox. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [solutionforest/ephemeral-action-runner](https://github.com/solutionforest/ephemeral-action-runner) — Warm, disposable GitHub Actions runners with Docker Sandboxes microVM isolation across Linux, macOS, and Windows hosts. Designed for teams that want to use their own compute for CI without running GitHub Actions jobs directly on the host. _Maturity: 15⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [soren-labs/sbx-agent](https://github.com/soren-labs/sbx-agent) — AI subscription agent cli running in cloud sandbox. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [z-tb/sbx-kiro](https://github.com/z-tb/sbx-kiro) — Docker SBX for Kiro LLM. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [xmas/sandshell-kits](https://github.com/xmas/sandshell-kits) — sbx kits Sandshell adds to its sandboxes: ACP adapters for native chats (Claude, Codex), Undo and MCP status. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [Zweikaufswagen/codex-sbx-agent](https://github.com/Zweikaufswagen/codex-sbx-agent) — configs for a reproduktiv codex sbx container for docker sbx. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [ajeetraina/sbx-kits-gitguardian](https://github.com/ajeetraina/sbx-kits-gitguardian) — A Docker Sandboxes mixin that adds GitGuardian's ggshield secret scanner to any agent sandbox, installed from a pinned, digest-verified release at sandbox creation. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-06, unreviewed._
- [juntao/omarchy-sandbox](https://github.com/juntao/omarchy-sandbox) — Docker Sandboxes (sbx) template: Omarchy CLI/TUI tools on Arch Linux. _Maturity: 2⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [ilja82/aisbx](https://github.com/ilja82/aisbx) — Run harnesses in Docker Sandboxes (sbx) on your own accounts and LiteLLM gateways, managed from a terminal, desktop or script. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [petterr-n/claude-sbx-vscode](https://github.com/petterr-n/claude-sbx-vscode) — Run the Claude Code VS Code extension with Claude inside an sbx: edits, shell and network happen in the sandbox. Includes a wrapper script and status-bar extension. _Maturity: 1⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [curantes/sbx-config](https://github.com/curantes/sbx-config) — Docker Sandboxes (sbx) configuration: a hardening baseline and templates (Claude Code with Nix flakes, direnv and nix-direnv). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [Ecno92/schepper](https://github.com/Ecno92/schepper) — Declarative manager for Docker Sandboxes (sbx). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [abrose/sbx-instances](https://github.com/abrose/sbx-instances) — Run more than one sbx instance on one Mac: a wrapper that selects the instance from the nearest `.sbx-instance` file. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [sean-reed/sbx-signing-agent](https://github.com/sean-reed/sbx-signing-agent) — Let agents in sbx sign git commits with a dedicated SSH key, isolated from your main SSH agent; fails closed, git signatures only, bounded key lifetime. _Maturity: 0⭐, not fork. Security: proxy. Auto-added 2026-11-21, unreviewed._
- [krisfoster/claude-otel-kit](https://github.com/krisfoster/claude-otel-kit) — Docker Sandboxes (sbx) v3 kit: send Claude Code OpenTelemetry traces, metrics and logs to a local otel-desktop-viewer, tagged with the sandbox name. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [abrose/sbx-stack-base](https://github.com/abrose/sbx-stack-base) — Base image for Docker Sandboxes (sbx): a personal setup built from one folder per layer. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [matteobisi/docker-sbx-command-code-kit](https://github.com/matteobisi/docker-sbx-command-code-kit) — Docker Sandboxes (sbx) v3 kits for the Command Code TUI (cmd), with the GitHub CLI included as a worked example. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [ajeetraina/sbx-kits-n8n](https://github.com/ajeetraina/sbx-kits-n8n) — n8n packaged as a Docker Sandboxes (sbx) v3 kit. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [krisfoster/sbx-copilot-desktop](https://github.com/krisfoster/sbx-copilot-desktop) — Docker Sandboxes (sbx) kit and runner for Microsoft Copilot in a standalone window. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [matthisk/herdr-sbx](https://github.com/matthisk/herdr-sbx) — Herdr mods for sbx: a Sandboxes panel with resource usage, and sandbox badges in the Agents panel. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [abrose/sbx-kit-claude-token](https://github.com/abrose/sbx-kit-claude-token) — Docker Sandboxes (sbx) kit: a Claude subscription token for one sandbox, kept on the host side of the sbx proxy. _Maturity: 0⭐, not fork. Security: proxy. Auto-added 2026-11-21, unreviewed._
- [abrose/sbx-kit-node](https://github.com/abrose/sbx-kit-node) — Docker Sandboxes (sbx) kit: pnpm through corepack, and a node_modules of the sandbox's own. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [matthisk/nix-direnv-kit](https://github.com/matthisk/nix-direnv-kit) — Docker Sandboxes (sbx) mixin kit: Nix + direnv + nix-direnv, loads your project's flake dev shell from `.envrc`. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [TJOLIVA/playw-in-sbx](https://github.com/TJOLIVA/playw-in-sbx) — Playwright tests in Docker Sandboxes (sbx) with Grafana observability. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [mattbv/herdr-sandboxes](https://github.com/mattbv/herdr-sandboxes) — See your sbx sandboxes beside your agents in Herdr: blocked requests, CPU, memory, disk and usage charts. Read-only, no server. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [romancone/sbx-recipes](https://github.com/romancone/sbx-recipes) — Docker Sandbox (sbx) template recipes: agent base images plus language tooling, multi-arch, published to ghcr.io. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [fuentesjr/sbx-orb-provider](https://github.com/fuentesjr/sbx-orb-provider) — Run Amp's self-hosted orbs on your own Linux host, each in its own sbx microVM with an allowlisted network. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [ffroliva/skills](https://github.com/ffroliva/skills) — A project-agnostic agent skill for Docker Sandboxes (sbx): when to use them, for what, and the pitfalls, with measured evidence. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [ffroliva/sbx-team-kit](https://github.com/ffroliva/sbx-team-kit) — Docker Sandboxes (sbx) evaluated for a team of coding agents: kits, benchmarks on a real Java service, measured findings, and upstream issues/PRs. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [Cellular-Semantics/sbx-plugin-guide](https://github.com/Cellular-Semantics/sbx-plugin-guide) — How to use Cellular Semantics Claude Code plugins inside sbx, pinned with cs-plugin. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [Docker-Pro-Serv/docker-docs-kit](https://github.com/Docker-Pro-Serv/docker-docs-kit) — The Docker document SBX kit code. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [DockerSolutionsEngineering/se-skills](https://github.com/DockerSolutionsEngineering/se-skills) — Claude Code plugin with skills for Docker Solutions Engineers (includes sbx-diagnose). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [DockerSolutionsEngineering/okta-fastpass-kit](https://github.com/DockerSolutionsEngineering/okta-fastpass-kit) — Host-side Okta FastPass for Claude Desktop (sbx mixin kit). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [dirkgroot/docker-sbx-kits](https://github.com/dirkgroot/docker-sbx-kits) — Docker Sandbox kits for personal use. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [joaocarmo/sbx-template-cc](https://github.com/joaocarmo/sbx-template-cc) — Custom sbx template for Claude Code. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [drupell/alpine-sbx-shell](https://github.com/drupell/alpine-sbx-shell) — Barebones Alpine-based sbx template comparable to `shell-docker`. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [enriquedacostacambio/wireguard-client-sbx-mixin](https://github.com/enriquedacostacambio/wireguard-client-sbx-mixin) — Docker Sandbox WireGuard client mixin (wireguard-go; userspace). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [enriquedacostacambio/resolvconf-sbx-mixin](https://github.com/enriquedacostacambio/resolvconf-sbx-mixin) — Docker Sandbox resolvconf mixin (openresolv). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._

- [azhukaudev/sbx-vite-plus](https://github.com/azhukaudev/sbx-vite-plus) — Vite+ mixin kit for Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [azhukaudev/sbx-open-code-review](https://github.com/azhukaudev/sbx-open-code-review) — Open Code Review mixin kit for Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [mathieu-benoit/sbx-entire](https://github.com/mathieu-benoit/sbx-entire) — Docker sandbox kit mixin that adds the Entire CLI and skills. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [BRYANN2K/sbx-burner](https://github.com/BRYANN2K/sbx-burner) — Agent recipes for Docker Sandboxes: run Claude, Codex, Cursor, Devin or OpenCode on your own code, images and apps, with a scoped network and evidence-gated reports. _Maturity: 2⭐, 2 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [mgoericke/javamark-agent-sandbox](https://github.com/mgoericke/javamark-agent-sandbox) — IntelliJ plugin & web UI for Docker Sandboxes (sbx): run AI coding agents isolated in microVMs, yet connected to your IDE via filtered MCP. Not a new sandbox; isolation comes from sbx. _Maturity: 0⭐, 11 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [TeqquilaSunset/sbx-studio](https://github.com/TeqquilaSunset/sbx-studio) — Графическое приложение для Docker Sandboxes (sbx): образы, сборка, шаблоны, песочницы и запуск ИИ-агентов — Electron + React + FastAPI. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shaqaruden/agent-sbx](https://github.com/shaqaruden/agent-sbx) — Wrapper around Docker Sandboxes, currently for Pi Agent and GitHub Copilot using NuShell. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ChristopherBull/plasma-sbx-monitor](https://github.com/ChristopherBull/plasma-sbx-monitor) — Lightweight KDE Plasma 6 widget showing how many Docker Sandboxes (sbx) are running, with their allocated CPUs, memory and ports. _Maturity: 0⭐, 13 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [t1/sbx-pi](https://github.com/t1/sbx-pi) — sbx (Docker Sandbox) with a pi agent and tdder plugins. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [chainwright/read-as-seen-sbx-kit](https://github.com/chainwright/read-as-seen-sbx-kit) — Docker Sandboxes kit: an agent reads a PDF the way a person sees it. Hidden text is withheld and reported. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [juliandevelops/sbx_kits](https://github.com/juliandevelops/sbx_kits) — sbx kits for docker sandbox mixin configuration. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [dboeckli/opencode-sandbox-kit](https://github.com/dboeckli/opencode-sandbox-kit) — Docker Sandbox Kit (kit-spec v3) for OpenCode, Claude Code, Mammouth Code, Mistral Vibe & Pi — ctx7 + IntelliJ/Kubernetes/Docker MCP via the sbx MCP Gateway, pre-baked Java/Maven tooling. Tailored for Spring Boot/Java development with IntelliJ integration. _Maturity: 3⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [odonnell-anthony/pi-agent-kit](https://github.com/odonnell-anthony/pi-agent-kit) — Docker Sandboxes v3 kit: run Pi (pi-coding-agent) in an isolated microVM with proxy-managed credentials. _Maturity: 1⭐, 30 release(s). Security: proxy. Auto-added 2026-12-22, unreviewed._
- [watanabe3tipapa/docker-sandboxes-tutorial](https://github.com/watanabe3tipapa/docker-sandboxes-tutorial) — Docker Sandboxes (sbx) を日本語で学ぶ Quarto 製チュートリアル。microVM 隔離、CLI、クラウド実行、セキュリティ、Kits、API/SDK までを順を追って解説します。. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [mcavage/hermes-signal](https://github.com/mcavage/hermes-signal) — Text yourself on Signal. Hermes Agent texts back 24/7 from a hardened Docker Sandbox microVM (zero API keys on disk, nightly DHI updates). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [simonferquel/sbx-gha](https://github.com/simonferquel/sbx-gha) — a github action virtual runner that uses docker cloud sandboxes, and kits to make a scalable fleet of GHA runner. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [alinush/sbx-antigravity](https://github.com/alinush/sbx-antigravity) — Docker Sandboxes (sbx) kit for running Google's Antigravity CLI (agy) in a sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [pawelbbdrozd/sbx-kits](https://github.com/pawelbbdrozd/sbx-kits) — Docker Sandboxes (sbx) kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [aivatoglou/opencode-session-backup](https://github.com/aivatoglou/opencode-session-backup) — Automatic hourly backups of all opencode sessions + global config, with retantion and one-prompt restore. Built for Docker sandbox (sbx) users. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/microsoft-signin-sbx-kit](https://github.com/shelajev/microsoft-signin-sbx-kit) — Sign in to browser apps with Microsoft in Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/teams-sbx-kit](https://github.com/shelajev/teams-sbx-kit) — Catch up on Microsoft Teams chats, find decisions and draft replies in Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/substack-sbx-kit](https://github.com/shelajev/substack-sbx-kit) — Substack network access for Chromium in Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/sessionize-sbx-kit](https://github.com/shelajev/sessionize-sbx-kit) — Review saved Sessionize talks with Codex in Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [Robin-w151/zwinger](https://github.com/Robin-w151/zwinger) — Supervises Docker sbx sandboxes running coding agents on macOS. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [Warfront1/webtop-docker-sbx](https://github.com/Warfront1/webtop-docker-sbx) — Securely run a disposable Linux desktop and Docker containers in a Docker Sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [pavlov-net/sbx-tools](https://github.com/pavlov-net/sbx-tools) — Docker Sandboxes kits: current CLI tools, Rust, Python and Socket Firewall on Docker's Claude Code and Codex kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [LeoVerto/sbx-pi-hetzner](https://github.com/LeoVerto/sbx-pi-hetzner) — Docker Sandboxes v3 mixin for adding Hetzner's models to Pi. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [st0w/sbx-omnigent-launcher](https://github.com/st0w/sbx-omnigent-launcher) — An sbx provider for Omnigent (omnigent-ai/omnigent ): run each Omnigent agent in its own isolated Docker Sandbox microVM, with zero Omnigent source changes. Adds a declarative pipeline layer — compose any multi-stage DAG in one pipeline.yaml (planners, TDD writers, competing implementers, reviewers, judges, etc.), with per-agent model & harness. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ajeetraina/labspace-docker-sandboxes-301](https://github.com/ajeetraina/labspace-docker-sandboxes-301) — Docker Sandboxes 301 — Cloud & the Agentic Platform: a hands-on Labspace for Docker Sandboxes (sbx), tested on a real machine. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ajeetraina/labspace-docker-sandboxes-201](https://github.com/ajeetraina/labspace-docker-sandboxes-201) — Docker Sandboxes 201 — Kits: a hands-on Labspace for Docker Sandboxes (sbx), tested on a real machine. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ajeetraina/labspace-docker-sandboxes-101](https://github.com/ajeetraina/labspace-docker-sandboxes-101) — Docker Sandboxes 101: a hands-on Labspace for Docker Sandboxes (sbx), tested on a real machine. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [soulbah/sbx-orca](https://github.com/soulbah/sbx-orca) — Run agents in Docker Sandboxes from Orca. Start from a Git commit or an empty folder. _Maturity: 1⭐, 7 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ppiova/docker-ai-for-beginners](https://github.com/ppiova/docker-ai-for-beginners) — A beginner course on running coding agents safely in Docker Sandboxes (sbx), in English and Spanish. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [harindaka/sbx-vscode-commandcode](https://github.com/harindaka/sbx-vscode-commandcode) — A Docker Sandbox Kit that installs VSCode and the Command Code VSCode Extension into the Docker sandbox. _Maturity: 0⭐, 12 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [MattConrad/agentbox](https://github.com/MattConrad/agentbox) — Create Docker sbx sandboxes using a script. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [mathieu-benoit/sbx-lab](https://github.com/mathieu-benoit/sbx-lab) — Hands-on lab to go through the concepts and features of Docker Sandboxes with GitHub Copilot. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [D3rAmigo/sandbox-manager](https://github.com/D3rAmigo/sandbox-manager) — Desktop app for Docker Sandboxes (sbx) on Windows, macOS and Linux: sandboxes, agent terminals, access keys, network rules. Not affiliated with Docker, Inc. _Maturity: 2⭐, 19 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shawonashraf/sbx-providers](https://github.com/shawonashraf/sbx-providers) — CRUD CLI for managing Docker Sandboxes (sbx) custom model providers. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [abrose/sbx-kit-github](https://github.com/abrose/sbx-kit-github) — Docker Sandboxes kit: git and gh for the repos of one GitHub owner, with the token on the host side of the sbx proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-22, unreviewed._
- [abrose/sbx-kit-gitlab](https://github.com/abrose/sbx-kit-gitlab) — Docker Sandboxes kit: git over SSH and glab for one GitLab host, with the token kept outside the sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-22, unreviewed._
- [abrose/sbx-kit-atlassian](https://github.com/abrose/sbx-kit-atlassian) — Docker Sandboxes kit: acli and twg for one or two Atlassian Cloud sites, with the API token kept outside the sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-22, unreviewed._
- [abrose/sbx-utils](https://github.com/abrose/sbx-utils) — An agent skill and tools that put a project on Docker Sandboxes (sbx): one sandbox per task. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [piebeach/sbx-voice](https://github.com/piebeach/sbx-voice) — Claude Code /voice in Docker Sandboxes (sbx) on Windows. _Maturity: 0⭐, 2 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [avoinea/sbx-anthropic-claude](https://github.com/avoinea/sbx-anthropic-claude) — Docker Sandboxes (sbx) kit: Claude Code with the Plone / Node / Python / T3 Code toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [zeezali/docker-sbx-templates](https://github.com/zeezali/docker-sbx-templates) — Personal collection of kits for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [scoulet/sbx-skill-gate](https://github.com/scoulet/sbx-skill-gate) — CI admission gate for Agent Skills, built on Docker Sandboxes (sbx). _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ricardodantas/sbx-tools](https://github.com/ricardodantas/sbx-tools) — Toolkit for AI coding agents in Docker Sandboxes (sbx): your config and MCP servers in the sandbox, a mise toolchain kit, extra agent templates (Oh My Pi, Antigravity) and agent-to-agent delegation. _Maturity: 0⭐, 30 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [kennethso168/docker-sbx-safe-opencode-kits](https://github.com/kennethso168/docker-sbx-safe-opencode-kits) — Docker Sandbox workload and mixin kits for OpenCode etc. with focus on security. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [mathieu-benoit/sbx-vscode](https://github.com/mathieu-benoit/sbx-vscode) — Experimental Kit to run VS Code directly from within a Docker Sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [govuk-once/govuk-chat-v2-sbx-env](https://github.com/govuk-once/govuk-chat-v2-sbx-env) — Docker SBX Sandbox for developing GOV.UK Chat V2 with Claude. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [erik-docker/sbx-kits-demo](https://github.com/erik-docker/sbx-kits-demo) — Docker Sandboxes (sbx) kits demo: a Java, Maven and Node toolchain, and an experimental restriction that blocks personal Claude accounts. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [tbwiik/sbx-kits](https://github.com/tbwiik/sbx-kits) — Docker Sandboxes (sbx) mixin kits for coding agents on GitHub-hosted Python projects such as ert. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ContainerSecurity-dev/ruintan](https://github.com/ContainerSecurity-dev/ruintan) — Cross-platform desktop UI for Docker Sandboxes (sbx), Ubuntu first. Project RuinTan. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [1offdev/herdr-docker-sbx](https://github.com/1offdev/herdr-docker-sbx) — Docker Sandboxes for Herdr Desktop: manage sandboxes, network, ports, agents, secrets, MCP and skills. _Maturity: 0⭐, 5 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [cloudsmith-io/cloudsmith-sbx-kits](https://github.com/cloudsmith-io/cloudsmith-sbx-kits) — Docker Sandboxes kits that make Cloudsmith the package source for an agent sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [Mikael-Gustavsson/sbx-i-wsl](https://github.com/Mikael-Gustavsson/sbx-i-wsl) — Docker Sandboxes (sbx) inuti WSL2: instruktion, nätverkspolicy och agentinstruktion. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [cdupuis/sbx-ahp](https://github.com/cdupuis/sbx-ahp) — AHP gateway for local Docker Sandboxes. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ryanmercadante/pail](https://github.com/ryanmercadante/pail) — Native macOS app for Docker Sandboxes (sbx). _Maturity: 0⭐, 6 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [methanoya/sbx-github-runner](https://github.com/methanoya/sbx-github-runner) — Run your local Docker sandbox (sbx) as a GitHub Action runner. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [abrose/sbx-kit-playwright](https://github.com/abrose/sbx-kit-playwright) — Docker Sandboxes kit: a headless Chromium for the sandbox agent through the Playwright MCP server, inside the VM. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [CamielYang/sbx-rust-tui](https://github.com/CamielYang/sbx-rust-tui) — A reimagined terminal UI (TUI) for easily managing Docker Sandboxes. _Maturity: 1⭐, 2 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [exhumea/sbx-opencode-env](https://github.com/exhumea/sbx-opencode-env) — Helper scripts and default environment for OpenCode on Docker sandboxes. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ruhnu/ruhnu-sbx](https://github.com/ruhnu/ruhnu-sbx) — Docker sandbox kit (sbx) for running Claude Code on the ruhnu cdoc2 forks. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [avoinea/sbx-gemini-agy](https://github.com/avoinea/sbx-gemini-agy) — Docker Sandboxes (sbx) v3 workload for Google Antigravity CLI (agy), with the Plone/Node/Python/T3 toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [bortomar/sbx-kits](https://github.com/bortomar/sbx-kits) — Docker Sandboxes (sbx) sbx kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [lohn/sbx-kits](https://github.com/lohn/sbx-kits) — Docker Sandboxes (sbx) sbx kits. _Maturity: 1⭐, 30 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [abrose/sbx-kit-go](https://github.com/abrose/sbx-kit-go) — Docker Sandboxes (sbx) sbx kit go. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/sbx-browser-kits](https://github.com/shelajev/sbx-browser-kits) — Explore the kits, compare sign-in options and copy a command for your first sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/github-signin-sbx-kit](https://github.com/shelajev/github-signin-sbx-kit) — Docker Sandboxes (sbx) github signin sbx kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/reddit-sbx-kit](https://github.com/shelajev/reddit-sbx-kit) — Old Reddit and Reddit in sandbox Chromium with optional Google sign-in. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/linkedin-sbx-kit](https://github.com/shelajev/linkedin-sbx-kit) — A single-app browser for LinkedIn. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/devto-sbx-kit](https://github.com/shelajev/devto-sbx-kit) — Docker Sandboxes (sbx) devto sbx kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [shelajev/advocu-sbx-kit](https://github.com/shelajev/advocu-sbx-kit) — Advocu in sandbox Chromium with a detachable window and optional GitHub or Google sign-in. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [artioms/sbx-kits](https://github.com/artioms/sbx-kits) — Docker Sandboxes (sbx) sbx kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [slu-it/slu-sbx-kits](https://github.com/slu-it/slu-sbx-kits) — Docker Sandboxes (sbx) slu sbx kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [zaubermaerchen/sbx-kits](https://github.com/zaubermaerchen/sbx-kits) — Docker Sandboxes (sbx) sbx kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [yasukei/sbx-kits](https://github.com/yasukei/sbx-kits) — Docker Sandboxes (sbx) sbx kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [hugoazevedo-docker/sbx-kit-reference](https://github.com/hugoazevedo-docker/sbx-kit-reference) — Docker Sandboxes (sbx) sbx kit reference. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [bmoffatt/sbx-kits](https://github.com/bmoffatt/sbx-kits) — Docker Sandboxes (sbx) sbx kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [freecoder/sbx-maki-rust-template](https://github.com/freecoder/sbx-maki-rust-template) — Template for new projects based on sbx-maki-rust. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [freecoder/sbx-pi-rust-template](https://github.com/freecoder/sbx-pi-rust-template) — Template for new projects based on sbx-pi-rust. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ooutofmind/sbx-java-mixin](https://github.com/ooutofmind/sbx-java-mixin) — Docker Sandboxes (sbx) sbx java mixin. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [inflamously/OpenCodeDev](https://github.com/inflamously/OpenCodeDev) — A custom harness configuration with docker sbx as the wall under windows. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [freecoder/sbx-maki-rust](https://github.com/freecoder/sbx-maki-rust) — Docker SBX Maki Rust. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [Imayno85/docker-sbx-test](https://github.com/Imayno85/docker-sbx-test) — Docker Sandboxes (sbx) docker sbx test. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [govuk-one-login/ai-sandbox](https://github.com/govuk-one-login/ai-sandbox) — Run AI agents safely in a MicroVM with sbx. _Maturity: 8⭐, 8 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [ajeetraina/find-sbxenv-yaml](https://github.com/ajeetraina/find-sbxenv-yaml) — Docker Sandboxes (sbx) find sbxenv yaml. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [Trivo25/code-airlock](https://github.com/Trivo25/code-airlock) — Run Claude Code (or another coding agent) unattended, inside a disposable microVM, with its work committed to git so you can review everything from your host. _Maturity: 24⭐, 2 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [docker-studio/narwhal](https://github.com/docker-studio/narwhal) — A Mac app where coding agents do work for you, each in a sandbox of its own. Releases and issues. _Maturity: 16⭐, 13 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [korableg/musher](https://github.com/korableg/musher) — A framework for running autonomous AI agents in isolated Docker Sandboxes. _Maturity: 1⭐, 1 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [dmrtnv/stepwright](https://github.com/dmrtnv/stepwright) — Unattended PR pipeline: Claude Code plans, codes and reviews each step in a Docker Sandboxes microVM; you review and merge. _Maturity: 1⭐, 15 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [Retr0xCC/antigravity-sbx-patched](https://github.com/Retr0xCC/antigravity-sbx-patched) — Готовый образ Google Antigravity с предварительно интегрированным адаптивным region-unlock патчем antigravity-hakimi, собранный на базе официального upstream-образа sbx/antigravity-image:latest. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [brunovicco/ai-agents-on-docker-lab](https://github.com/brunovicco/ai-agents-on-docker-lab) — Hands-on lab of Docker tooling for AI agents: Sandboxes, kits, MCP gateway, Model Runner, Docker Agent, Hardened Images, attestations. Planners propose EV charging hours; a host verifier and an evidence gate decide. Findings measured and recorded. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [soulbah/agent-workspace](https://github.com/soulbah/agent-workspace) — Orca bots and reusable skills for platform engineering. Run isolated workers with sbx-orca, investigate incidents and review Helm changes through Douve. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [aartintelligent/docker-sandbox](https://github.com/aartintelligent/docker-sandbox) — Typed async Rust client for the sandboxd socket of Docker Sandboxes (sbx). _Maturity: 0⭐, 19 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [JakobBonhoeffer/dsh-sbx-client](https://github.com/JakobBonhoeffer/dsh-sbx-client) — Electron desktop client for a DeepSeek Harness web UI running in a Docker Sandbox, with tools for local sandboxes (files, logs, templates). _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [seanh/claude-agent-mixin](https://github.com/seanh/claude-agent-mixin) — A Docker Sandboxes mixin kit for using Claude subscriptions with third-party sandboxed agents, via Claude Agent SDK. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._
- [aartintelligent/fastsandbox](https://github.com/aartintelligent/fastsandbox) — Run code and coding agents in throw-away Docker Sandboxes, from Python. _Maturity: 0⭐, 6 release(s). Security: n/a. Auto-added 2026-12-22, unreviewed._
- [karu31/agent-sandboxes](https://github.com/karu31/agent-sandboxes) — Run Claude Code agents in Docker Sandboxes: one isolated microVM per repo, with a GitHub token scoped to that repo. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-22, unreviewed._

## sbx Cheatsheet

Quick reference for `sbx` - safe, isolated environments for AI agents.

### 🔑 SSH access (experimental) - the new bit

`sbx ssh` is a **provisioning helper, not a connect command** - it configures your normal SSH client to talk to the sandboxd SSH endpoint. After a one-time setup you connect with plain `ssh`, using the **sandbox name as the username** and a single host alias `sbx`.

| Command | What it does |
|---|---|
| `sbx ssh setup` | One-time: writes `~/.ssh/config` alias + managed key (idempotent) |
| `ssh <sandbox-name>@sbx` | Connect (interactive shell) |
| `ssh <sandbox-name>@sbx -- echo hello` | Run a single command |
| `scp ./file.txt <sandbox-name>@sbx:/tmp/` | Copy over the same endpoint |

**How it works**

| Aspect | Detail |
|---|---|
| Host alias | One `sbx` entry in `~/.ssh/config` - no per-sandbox entries, no name prefixes |
| Username | The **sandbox name** - `ssh sbxlab@sbx` connects to sandbox `sbxlab` |
| Key | A **dedicated managed key** (not your personal identity), stored `0600` at `~/Library/Application Support/com.docker.sandboxes/sandboxes/ssh/id_sbx.pub` and registered via `ssh.authorizedKeys` |
| Host-key verification | Live via `KnownHostsCommand` - a rotated daemon key won't break connections, and there are **no host-key prompts** |
| Credential forwarding | `ssh.acceptEnv` forwards these into the sandbox if set in your shell: `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, `CLAUDE_CODE_OAUTH_TOKEN`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `GH_TOKEN`, `GITHUB_TOKEN` |

**`sbx ssh setup` flags**

| Flag | Purpose |
|---|---|
| `--alias <name>` | `ssh_config` `Host` alias to write (default `sbx`) |
| `--regenerate` | Rotate the managed key |

Bring your own keys instead of the managed one: set `ssh.manageKey=false`.

**Testing the SSH flow** - layer it up, verify each step before the next:

| Step | Command | Purpose |
|---|---|---|
| 0 | `cp ~/.ssh/config ~/.ssh/config.bak` | Back up SSH config first (setup edits `~/.ssh/config` and `known_hosts`) |
| 1 | `sbx ssh setup` then `grep -A8 "Host sbx" ~/.ssh/config` | Provision, then inspect what it wrote |
| 2 | `sbx create shell .` then `ssh <name>@sbx -- echo hello` | Smoke test - must print "hello" with **no prompts** |
| 3 | `ssh <name>@sbx` | Interactive shell - auto-starts a stopped sandbox; prompt should be `agent@<name>` |
| 4 | `ssh <name>@sbx -- 'whoami; hostname'` / `ssh doesnotexist@sbx -- echo hi` | Isolation & negative checks - inside the sandbox, not the host; bad names fail cleanly |
| 5 | `sbx ssh setup` (re-run) / `sbx ssh setup --regenerate` | Idempotency (clean no-op) & key rotation (reconnect still works) |

Success looks like landing in `agent@<name>:~/workspace$` with zero prompts.

### 🏗️ Create & run sandboxes

| Command | Description |
|---|---|
| `sbx create claude .` | Create a sandbox for an agent in current dir |
| `sbx create --name my-project claude /path/to/project` | Create with a custom name/path |
| `sbx create claude . /path/to/docs:ro` | Add an extra read-only workspace |
| `sbx create --clone claude .` | Run on a private in-container git clone |
| `sbx run claude` | Create **and** attach in one step |
| `sbx run --name existing-sandbox` | Re-attach to an existing sandbox |
| `sbx run claude -- --continue` | Pass args through to the agent |

**Agents:** `claude`, `claude-bedrock`, `codex`, `copilot`, `cursor`, `docker-agent`, `droid`, `gemini`, `kiro`, `opencode`, `shell`

**Common create/run flags**

| Flag | Purpose |
|---|---|
| `--name` | Name the sandbox |
| `--cpus N` | CPU limit |
| `-m`/`--memory 8g` | Memory limit |
| `-t`/`--template <image>` | Base template image |
| `--clone` | Run on a private git clone |
| `--profile <governance>` | Governance profile |
| `--kit <ref>` | Attach a kit |

### 📋 Manage sandboxes

| Command | Description |
|---|---|
| `sbx ls` | List sandboxes (`--json`, `-q` for names only) |
| `sbx stop <name> [name...]` | Stop without removing (state retained; restart with `sbx run`) |
| `sbx rm <name>` | Remove sandbox + resources (aliases: `remove`, `delete`) |
| `sbx rm --all -f` | Remove everything, skip confirmation |
| `sbx tui` | Interactive TUI dashboard |

### 📂 Run commands & move files

| Command | Description |
|---|---|
| `sbx exec -it <name> bash` | Open a shell (docker-exec semantics) |
| `sbx exec -d <name> npm start` | Run detached |
| `sbx exec -u root <name> apt-get update` | Run as root |
| `sbx cp ./config.json <name>:/home/user/` | Copy host → sandbox |
| `sbx cp <name>:/home/user/output.log ./` | Copy sandbox → host |

### 🔌 Mounts & ports

| Command | Description |
|---|---|
| `sbx mount <name> /Users/me/data` | Allowlist a host path |
| `sbx mount <name> /Users/me/data:/workspace/data` | Bind-mount (rw) |
| `sbx mount <name> /Users/me/data:/workspace/data:ro` | Bind-mount read-only |
| `sbx umount <name> /Users/me/data` | Revoke |
| `sbx ports <name>` | List published ports (`--json`) |
| `sbx ports <name> --publish 8080` | Publish to an ephemeral host port |
| `sbx ports <name> --publish 3000:8080` | Publish to a specific host port |
| `sbx ports <name> --unpublish 3000:8080` | Unpublish a port |

### 🔐 Secrets & policy

| Command | Description |
|---|---|
| `sbx secret ls` | List stored secrets |
| `sbx secret set <service>` | Create/update (e.g. `github`, `anthropic`, `openai`) |
| `sbx secret import` | Import from host env vars |
| `sbx secret rm <name>` | Remove a secret |
| `sbx policy ls` | List access rules |
| `sbx policy allow <rule>` | Add allow rule |
| `sbx policy deny <rule>` | Add deny rule |
| `sbx policy check <request>` | Test whether an access is allowed |
| `sbx policy log` | Policy decision logs |
| `sbx policy init` | Initialize global network policy |
| `sbx policy profile ...` | Manage policy profiles |

### 🧩 Templates & kits (experimental)

| Command | Description |
|---|---|
| `sbx template save <name>` | Snapshot a sandbox as a reusable template |
| `sbx template ls` | List template images |
| `sbx template rm <name>` | Remove a template |
| `sbx template load <file.tar>` | Load a template from file |
| `sbx kit pack <dir>` | Package a directory as a kit artifact |
| `sbx kit add <name> <ref>` | Add a kit to a running sandbox |
| `sbx kit pull` / `push` / `inspect` / `validate` | Manage kit artifacts |

### 🛠️ Setup, auth & maintenance

| Command | Description |
|---|---|
| `sbx login` | Sign in to Docker (`--username`, `--password-stdin`) |
| `sbx logout` | Stop all sandboxes + sign out |
| `sbx setup` | (experimental) Detect host config & prepare sbx |
| `sbx diagnose` | Troubleshoot install (`-o json` or `github-issue`, `--upload`) |
| `sbx reset -f` | Reset to fresh state (`--preserve-secrets`) |
| `sbx version` | Show version |
| `sbx completion <shell>` | Generate shell autocompletion |

### 🧭 Quick mental model

| Concept | Meaning |
|---|---|
| `create` | Make it |
| `run` | Make + attach |
| `exec` | Run inside |
| `ssh` | Configure `ssh <name>@sbx` |
| `stop` | Keeps state |
| `rm` | Deletes |
| `reset` | Wipes everything |
| `mount` / `umount` | Isolation knob: files |
| `ports` | Isolation knob: network in |
| `policy` | Isolation knob: network out |
| `secret` | Isolation knob: credentials |

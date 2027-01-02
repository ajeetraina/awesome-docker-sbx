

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
| **forms-deploy** | [govuk-forms/forms-deploy](https://github.com/govuk-forms/forms-deploy) | Infrastructure to deploy GOV.UK Forms to AWS | [✅](https://github.com/govuk-forms/forms-deploy/blob/HEAD/local/sbx/sbxenv.yaml) | 2026-10-23 |
| **personal-reporting-pipelines** | [coonan-labs/personal-reporting](https://github.com/coonan-labs/personal-reporting) | Infra and workflows for personal dlt pipelines and dbt models | [✅](https://github.com/coonan-labs/personal-reporting/blob/HEAD/sbxenv.yaml) | 2026-10-19 |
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
| **swimfrancisco** | [cbzehner/swimfrancisco](https://github.com/cbzehner/swimfrancisco) | Swim San Francisco site (HTML) | [✅](https://github.com/cbzehner/swimfrancisco/blob/HEAD/sandbox/sbxenv.yaml) | 2026-10-24 |
| **shosai** | [shakhbanovzurab-beep/shosai](https://github.com/shakhbanovzurab-beep/shosai) | Python project (sbxenv.yaml as a Claude skill asset) | [✅](https://github.com/shakhbanovzurab-beep/shosai/blob/HEAD/.claude/skills/docker-sandboxes-env/assets/sbxenv.yaml) | 2026-10-25 |
| **ai_eng** | [mutassimalzeem/ai_eng](https://github.com/mutassimalzeem/ai_eng) | AI engineering project (sbxenv.yaml as a manual fixture) | [✅](https://github.com/mutassimalzeem/ai_eng/blob/HEAD/manuals/docker-sandboxes-101/capture/fixtures/env/sbxenv.yaml) | 2026-10-22 |
| **vizlify** | [f-ei8ht/vizlify](https://github.com/f-ei8ht/vizlify) | Data visualization app (sbxenv.yaml as a sandbox skill asset) | [✅](https://github.com/f-ei8ht/vizlify/blob/HEAD/.agents/skills/docker-sandboxes-env/assets/sbxenv.yaml) | 2026-10-20 |
| **microduck-docker-sandbox** | [ajeetraina/microduck-docker-sandbox](https://github.com/ajeetraina/microduck-docker-sandbox) | Run the Microduck robot simulator inside an sbx microVM — isolated, network-off | [✅](https://github.com/ajeetraina/microduck-docker-sandbox/blob/HEAD/sbxenv.yaml) | 2026-10-25 |
| **libxmtp** | [xmtp/libxmtp](https://github.com/xmtp/libxmtp) | Shared library bindings & reference implementation of the XMTP messaging protocol (Rust) | [✅](https://github.com/xmtp/libxmtp/blob/HEAD/dev/sbx/sbxenv.yaml) | 2026-11-21 |
| **shopmon** | [FriendsOfShopware/shopmon](https://github.com/FriendsOfShopware/shopmon) | Shopware shop monitoring service (Go) | [✅](https://github.com/FriendsOfShopware/shopmon/blob/HEAD/sbxenv.yaml) | 2026-11-18 |
| **libsodium_dart_bindings** | [Skycoder42/libsodium_dart_bindings](https://github.com/Skycoder42/libsodium_dart_bindings) | Dart bindings for libsodium, for both the VM and JS without Flutter | [✅](https://github.com/Skycoder42/libsodium_dart_bindings/blob/HEAD/sbxenv.yaml) | 2026-11-20 |
| **docs-platform** | [dashpay/docs-platform](https://github.com/dashpay/docs-platform) | Dash Platform documentation site | [✅](https://github.com/dashpay/docs-platform/blob/HEAD/sbxenv.yaml) | 2026-11-09 |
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
- [mbnVertica/opencode-sandbox-info](https://github.com/mbnVertica/opencode-sandbox-info) - 🆕 OpenCode V2 TUI plugin: a sidebar card showing ambient facts about the sandbox the terminal runs in (inert outside sandboxes).
- [Dr-Crow/openclaw-sbx-sandbox](https://github.com/Dr-Crow/openclaw-sbx-sandbox) - 🆕 OpenClaw sandbox backend that runs agent tools in `sbx` microVMs (unofficial).
- [Dr-Crow/hermes-sbx-backend](https://github.com/Dr-Crow/hermes-sbx-backend) - 🆕 Hermes agent terminal backend that runs agent tools in `sbx` microVMs (unofficial).
- [gw0/docker-sbx-offline](https://github.com/gw0/docker-sbx-offline) - 🆕 Offline patch for Docker Sandboxes.
- [andreasbehnke/docker-sbx-debian](https://github.com/andreasbehnke/docker-sbx-debian) - 🆕 Install `sbx` on Debian - Docker ships `docker-sbx` for Ubuntu only.
- [mookeyj79/Agent-Sandbox](https://github.com/mookeyj79/Agent-Sandbox) - 🆕 Type `claude`, `opencode` or another agent command as usual and it runs in a fresh, throwaway sandbox.
- [haroldcohen/chol](https://github.com/haroldcohen/chol) - 🆕 Sandboxing as code: one TOML file describes a locked-down sandbox, with Terraform-style plan and apply for network changes.
- [neoighodaro/blvckhole](https://github.com/neoighodaro/blvckhole) - 🆕 Declarative sandbox manager: one YAML config brings up runtimes, packages and an agent.
- [soulbah/sbx-orca](https://github.com/soulbah/sbx-orca) - 🆕 Run agents in Docker Sandboxes from Orca, starting from a Git commit or an empty folder.
- [ngyuki/sbx-claude-relay](https://github.com/ngyuki/sbx-claude-relay) - 🆕 MCP server that lets Claude Code on the host delegate work to a persistent Claude Code sub-agent inside a sandbox.
- [torusJKL/herdr-sbx-agents](https://github.com/torusJKL/herdr-sbx-agents) - 🆕 herdr plugin that shows the status of agents running inside sandboxes on Windows.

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
- [dockersamples/labspace-demo-sbx-kits-dhi](https://github.com/dockersamples/labspace-demo-sbx-kits-dhi) - Labspace wrapper for the sbx kits + Docker Hardened Images demo, featuring a host-backed `ttyd` provider.
- [mikegcoleman/sbx-data-demo](https://github.com/mikegcoleman/sbx-data-demo) - Demo kit that installs a Python data-analysis toolkit, dataset, and demo content into a sandbox.
- [market-dot-dev/docker-sbx-kit](https://github.com/market-dot-dev/docker-sbx-kit) - Kit for Traces.
- [MapuH/sbx-shell-pi](https://github.com/MapuH/sbx-shell-pi) - Kit for running the Pi coding agent in a Docker sandbox.
- [natesilva/sbx-kit-npm-pnpm-hardening](https://github.com/natesilva/sbx-kit-npm-pnpm-hardening) - Mixin kit that hardens npm/pnpm against supply-chain attacks by blocking install scripts and enforcing a 7-day release age gate on packages.
- [protyposis/sbx-kits](https://github.com/protyposis/sbx-kits) - Multi-kit collection: OpenCode with OpenChamber sidecar, GitHub Copilot Enterprise auth, GitLab CLI, OpenCode Go auth, and a traffic-inspection CA (ZScaler) kit.
- [savoisn/sbx-kit-vibe](https://github.com/savoisn/sbx-kit-vibe) - Independent Mistral Vibe sbx kit variant with proxy-managed credential injection.
- [kulla/sbx-kits](https://github.com/kulla/sbx-kits) - Personal kit collection, including an asdf version-manager kit.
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
- [GitGuardian/sbx-kit-ggshield](https://github.com/GitGuardian/sbx-kit-ggshield) - 🆕 Vendor mixin from GitGuardian that preconfigures `ggshield` secret-scanning hooks for AI agents.
- [sonar-solutions/sonarqube-docker-sandbox-kit](https://github.com/sonar-solutions/sonarqube-docker-sandbox-kit) - 🆕 Claude Code with SonarQube Cloud guidance and analysis configured before the agent starts.
- [JakobBonhoeffer/dsh-sbx-kit](https://github.com/JakobBonhoeffer/dsh-sbx-kit) - 🆕 Runs the DeepSeek Harness web UI in a sandbox.
- 🆕 Browser app kits by a Docker DevRel (sandboxed Chromium with its own logins): [advocu](https://github.com/shelajev/advocu-sbx-kit), [bluesky](https://github.com/shelajev/bluesky-sbx-kit), [devto](https://github.com/shelajev/devto-sbx-kit), [docker-forums](https://github.com/shelajev/docker-forums-sbx-kit), [docker-signin](https://github.com/shelajev/docker-signin-sbx-kit), [github-signin](https://github.com/shelajev/github-signin-sbx-kit), [hackernews](https://github.com/shelajev/hackernews-sbx-kit), [linkedin](https://github.com/shelajev/linkedin-sbx-kit), [microsoft-signin](https://github.com/shelajev/microsoft-signin-sbx-kit), [pypi](https://github.com/shelajev/pypi-sbx-kit), [reddit](https://github.com/shelajev/reddit-sbx-kit), [substack](https://github.com/shelajev/substack-sbx-kit), [teams](https://github.com/shelajev/teams-sbx-kit), [x-social](https://github.com/shelajev/x-social-sbx-kit), [youtube-studio](https://github.com/shelajev/youtube-studio-sbx-kit).

## 🖼️ Templates & Images

Reusable [template](https://docs.docker.com/ai/sandboxes/customize/templates/) images that bake tools and configuration into a sandbox base image.

- [henrybravo/docker-sandbox-run-copilot](https://github.com/henrybravo/docker-sandbox-run-copilot) - Template for running GitHub Copilot CLI in an isolated environment. One of the most-starred community templates.
- [geut/sbx-shell-pi](https://github.com/geut/sbx-shell-pi) - Custom template image for running Pi inside Docker Sandboxes.
- [nicmeriano/claude-sandbox-template](https://github.com/nicmeriano/claude-sandbox-template) - Custom Claude Code template that brings your global config (skills, statusline, etc.) into the sandbox.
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
- [mcavage/hermes-signal](https://github.com/mcavage/hermes-signal) - 🆕 Text a Hermes agent on Signal and it answers from a hardened sandbox microVM.
- [mdelapenya/olympus](https://github.com/mdelapenya/olympus) - 🆕 Build and run a team of coding agents with sandboxes, GitHub and Slack; each agent has its own GitHub App.
- [renxiawang/mishu](https://github.com/renxiawang/mishu) - 🆕 Slack bot that runs coding-agent work from a shared thread inside an isolated sandbox.
- [nbsp1221/chat2sbx](https://github.com/nbsp1221/chat2sbx) - 🆕 Gives ChatGPT disposable sandbox computers running on your own hardware.
- [markmaxwell-Docker/aidlc-sbx-kits](https://github.com/markmaxwell-Docker/aidlc-sbx-kits) - 🆕 Kits that run AWS's AI-Driven Development Lifecycle (AI-DLC) workflows.

## 🔐 Security & Demos

Projects exploring the security boundary, threat models, and isolation guarantees of `sbx` - relevant given the product's core purpose.

- [zickgraf-ai/agentic-press](https://github.com/zickgraf-ai/agentic-press) - Reference architecture for secure agentic AI development: MCP injection filtering, audit logging, and more.
- [kiview/you-gotta-keep-the-dogs-away](https://github.com/kiview/you-gotta-keep-the-dogs-away) - Demo code for the JCon 2026 talk "You Gotta Keep the Dogs Away" - sandboxing a malicious MCP server.
- [sebbmn/secure-hermes-sandbox](https://github.com/sebbmn/secure-hermes-sandbox) - Hermes agent in `sbx` with a web-search proxy sanitizer and Firecrawl.
- [tenuo-ai/guestpass](https://github.com/tenuo-ai/guestpass) - 🆕 `@tenuo/guestpass` lets an agent in the sandbox use listed files, exact commands, and local tools on the machine that holds the logins. The logins stay on that machine. The balanced policy blocks the relays and the pairing lookup until `sbx policy allow network --protocol tcp,udp '**.iroh.link'` and `sbx policy allow network --protocol tcp guest.tenuo.ai`. Then `guestpass pair` on that machine and `guestpass join` in the sandbox.
- [chainwright/read-as-seen-sbx-kit](https://github.com/chainwright/read-as-seen-sbx-kit) - 🆕 The agent reads a PDF the way a person sees it: hidden text is withheld and reported.
- [slimslenderslacks/sub-agent-sandboxes](https://github.com/slimslenderslacks/sub-agent-sandboxes) - 🆕 Parent agent delegating to sub-agents that each run in a sandbox with a different policy.

## 📚 Guides & Tutorials

Step-by-step, task-focused walkthroughs.

- [Get started with Docker Sandboxes](https://docs.docker.com/ai/sandboxes/get-started/) - Official first-session guide: install, authenticate, run, branch modes, and cleanup.
- [Customizing sandboxes](https://docs.docker.com/ai/sandboxes/customize/) - How templates and kits work and when to use each.
- [Build your own agent kit](https://docs.docker.com/ai/sandboxes/customize/build-an-agent/) - Walkthrough of building an agent kit (using Amp) from base-image choice to invocation.
- [Customized templates with Docker sandbox](https://andrewlock.net/running-ai-agents-with-customized-templates-in-docker-sandbox/) - Andrew Lock on building custom templates: adding tools to the default base, or layering `sbx` tooling onto a different base image.
- [ajeetraina/labspace-sbx](https://github.com/ajeetraina/labspace-sbx) - 🆕 Interactive lab for learning Docker Sandboxes: starts a local ttyd terminal alongside step-by-step instructions covering microVM isolation, credential proxy, network policy, git worktrees, parallel agents, Docker Model Runner, and enterprise governance.
- [shelajev/wad-sbx-workshop](https://github.com/shelajev/wad-sbx-workshop) - 🆕 Hands-on Docker Sandboxes workshop: from one agent to a software factory.
- [dockersamples/wad-2026-dev-env-workshop](https://github.com/dockersamples/wad-2026-dev-env-workshop) - 🆕 WeAreDevelopers 2026 dev-environment workshop materials built around `sbx`.
- [mikesir87/2026-08-data-science-dojo-dev-env-workshop](https://github.com/mikesir87/2026-08-data-science-dojo-dev-env-workshop) - 🆕 Presentation and lab materials for a Data Science Dojo workshop on sandboxed dev environments (Aug 2026).
- [kinfey/EnterpriseAgenticWorkshop](https://github.com/kinfey/EnterpriseAgenticWorkshop) - 🆕 One-day enterprise agent workshop covering skill testing and sandboxed multi-agent pipelines.
- [DrewStewart-fd/docker-sbx-slides](https://github.com/DrewStewart-fd/docker-sbx-slides) - 🆕 Slide deck: running AI coding agents safely in Docker Sandboxes.
- [angelpoon77/hello-sbx](https://github.com/angelpoon77/hello-sbx) - 🆕 A small hands-on `sbx` exercise.
- [shelajev/mistral-vibe-sbx-demo](https://github.com/shelajev/mistral-vibe-sbx-demo) - 🆕 Demo of running Mistral Vibe inside a Docker Sandbox.
- [kristiyan-velkov/docker-sandbox-workshop-lab](https://github.com/kristiyan-velkov/docker-sandbox-workshop-lab) - 🆕 Six browser-based labs built on Simspace, mirroring a hands-on GitHub workshop.
- [ajeetraina/labspace-docker-sandboxes-101](https://github.com/ajeetraina/labspace-docker-sandboxes-101) - 🆕 Labspace: mental model, first agent, first kit and network rule.
- [ajeetraina/labspace-docker-sandboxes-201](https://github.com/ajeetraina/labspace-docker-sandboxes-201) - 🆕 Labspace: authoring your own kits.
- [ajeetraina/labspace-docker-sandboxes-301](https://github.com/ajeetraina/labspace-docker-sandboxes-301) - 🆕 Labspace: cloud sandboxes, edge network policy and agent tools.
- [Build your first Docker Sandbox kit](https://docs.docker.com/learn/content/build-your-first-sandbox-kit/) - Docker Learn course module.
- [Customize your sandbox with kits](https://docs.docker.com/learn/content/customize-your-sandbox-with-kits/) - Docker Learn course module.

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
- [My 2026 in Agents](https://www.docker.com/blog/my-2026-in-agents/) - Year-in-review including the path to the standalone `sbx` CLI. (Dec 2026)
- [Docker Sandboxes, Local vs. Cloud: Where Each Agent Task Should Run](https://www.docker.com/blog/docker-sandboxes-local-vs-cloud/) - Choosing between laptop and cloud sandboxes. (Dec 2026)
- [How to Sandbox Claude Code: Run It Unattended, Safely](https://www.docker.com/blog/how-to-sandbox-claude-code/) - Running Claude Code without supervision. (Dec 2026)
- [Docker Sandboxes Now Come with Built-in Inference](https://www.docker.com/blog/docker-sandboxes-built-in-inference/) - Open-weight models inside sandboxes without API keys. (Dec 2026)
- [How to Use Docker Sandboxes with Cline](https://www.docker.com/blog/docker-sandboxes-cline/) - Cline setup. (Dec 2026)
- [How to Use Docker Sandboxes with Aider](https://www.docker.com/blog/docker-sandboxes-aider/) - Aider setup. (Dec 2026)
- [How to use Docker Sandboxes with Zed and Claude Code](https://www.docker.com/blog/docker-sandboxes-claude-code-in-zed/) - Zed editor integration. (Dec 2026)
- [Docker Sandboxes vs. Containers: Key Differences](https://www.docker.com/blog/docker-sandboxes-vs-containers/) - Isolation model compared. (Nov 2026)

### Community & Independent

- [Stop Running Agents in Containers. Run Them in MicroVMs with Docker sbx](https://www.ajeetraina.com/stop-running-agents-in-containers-run-them-in-microvms-with-docker-sbx/) - A hands-on tour of the full `sbx` experience: install, auth, shell sandbox, Claude Code sandbox, and port publishing, focused on the container-vs-microVM trust boundary.
- [Docker Sandboxes: Running AI Agents in YOLO Mode, Safely](https://www.msbiro.net/posts/docker-sandboxes-ai-agents/) - Matteo Bisi installs, breaks, fixes, and runs GitHub Copilot CLI inside a sandbox on an M4 MacBook - verifying the security claims hands-on, including real-world policy workarounds.
- [Running AI agents safely in a microVM using Docker sandbox](https://andrewlock.net/running-ai-agents-safely-in-a-microvm-using-docker-sandbox/) - Andrew Lock on network policies, direct vs. branch git modes, and the practical implications of `--dangerously-skip-permissions`.
- [Docker Sandboxes (sbx) Quick Start](https://pageai.pro/blog/docker-sandboxes-sbx-quick-start) - The three workflow patterns that separate "tried it once" from "use it daily," including non-interactive prompt runs.
- [How Safe Is Docker Sandbox? Testing AI Agents with Java](https://rabauer.dev/blog/docker-sbx) - Johannes Rabauer and Kevin Wittek (Docker) put `sbx` through its paces against a deliberately vulnerable Java/Maven project designed to leak credentials - covering credential proxying, Docker-in-Docker (Testcontainers), port forwarding, and local LLMs via Docker Model Runner.
- [Agents at Your Fingertips: My Claude Code Setup with Docker Sandboxes](https://dev.to/crionuke/agents-at-your-fingertips-my-claude-code-setup-with-docker-sandboxes-3330) - A personal Claude Code setup built on sandboxes. (Dec 2026)
- [The Consent Prompt Was Honest. Nothing Read the Answer: CVE-2026-136998](https://dev.to/dohyeontech/the-consent-prompt-was-honest-nothing-read-the-answer-cve-2026-136998-in-docker-sandboxes-3l6f) - How a tampered kit could make the host proxy send a real API key to an attacker; fixed in v0.55.0. (Dec 2026)
- [Docker Sandboxes CVE-2026-136998: Running a Tampered Third-Party Agent Kit Can Leak Credentials](https://dev.to/anoymask/docker-sandboxes-cve-2026-136998-running-a-tampered-third-party-agent-kit-can-leak-credentials-2elf) - Summary of the same vulnerability. (Dec 2026)
- [126,195 Docker management matches do not measure Sandboxes kit trust](https://dev.to/sloanewinterbourne/126195-docker-management-matches-do-not-measure-sandboxes-kit-trust-h1c) - On judging whether a kit can be trusted.
- [The Longest SBX Cheat Sheet](https://dev.to/docker/the-longest-sbx-cheat-sheet-docker-sandboxes-for-yalda-25i1) - Command-by-command reference. (Dec 2026)
- [Docker Sandboxes on Ubuntu: Claude Code, Codex, OpenCode](https://computingforgeeks.com/docker-sandboxes-sbx-ubuntu/) - Ubuntu install and agent setup. (Dec 2026)
- [Run Docker Sandboxes in CI](https://collabnix.com/docker-sandboxes-ci-headless-sbx-exit-codes-json-output/) - Headless login, clone-mode agent jobs, exit codes and JSON output. (Nov 2026)
- [Running the Command Code TUI Inside a microVM](https://www.msbiro.net/posts/docker-sbx-command-code-kit/) - Matteo Bisi builds a kit for Command Code. (Nov 2026)
- [Docker Sandbox Kits: A Hands-On Tutorial](https://containersecurity.dev/blog/docker-sandbox-kits-tutorial) - Compose a published kit, then build a GitHub CLI mixin. (Oct 2026)
- [Standardizing Docker Sandboxes with Kits](https://www.nordhero.com/posts/hacking-gen-ai-agents-docker-kits/) - NordHero on kits. (Jun 2026)
- [Getting Started with the Pi Agent Kit on Docker Sandboxes](https://www.ajeetraina.com/getting-started-with-the-pi-agent-kit-on-docker-sandboxes/) - Pi agent walkthrough. (May 2026)

## 🎥 Videos & Talks

Recorded demos, conference talks, live sessions, and walkthroughs.

- [How Safe Is Docker Sandbox? Testing AI Agents with Java](https://www.youtube.com/watch?v=I-FqemEnUAc) - ~2h live session by Johannes Rabauer and Kevin Wittek (Docker): running a malicious Java/Maven project through `sbx` in YOLO mode, covering credential proxying, Docker-in-Docker (Testcontainers), port forwarding, local LLMs via Docker Model Runner, and `sbx` kits. Apr 2026.
- [Docker Sandboxes: Run AI Agents in YOLO Mode, Safely](https://www.youtube.com/watch?v=4JB-iqtSr_8) - By Docker.
- [Stop Running Agents in Containers. Run Them in MicroVMs with Docker sbx](https://www.youtube.com/watch?v=PucGFHc-RhA) - By Collabnix.
- [Docker Sandboxes: Give Your AI Agent Its Own Computer](https://www.youtube.com/watch?v=OVoAFFD4Bs4) - Setup and first sandbox, by AI AutoBase.
- [Run Claude Code, Codex and OpenCode in a Docker Sandbox](https://www.youtube.com/watch?v=akYbySF-7I0) - By The AI Toolbox.
- [Run Claude, Codex and Open Source LLMs in Docker Sandboxes](https://www.youtube.com/watch?v=b7ThC0eE29E) - By CodingEntrepreneurs.
- [Docker Sandboxes: Isolated environments for AI agents](https://www.youtube.com/watch?v=CI3kL5uNV5A) - Talk by Ihor Aleksandrov.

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

- [Docker AI docs](https://docs.docker.com/ai/sandboxes/) - Entry point for Docker AI tooling, including Sandboxes, Agent, and related workflows.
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
- [donaldgray/claude_sbx](https://github.com/donaldgray/claude_sbx) - Templates for using Docker sbx with Claude Code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [eycjur/agentsb](https://github.com/eycjur/agentsb) - CLI for running Claude Code, Codex, and other agents in per-directory microVM sandboxes, backed by Docker Sandboxes (sbx). _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [freecoder/sbx-oc-rust](https://github.com/freecoder/sbx-oc-rust) - Docker sbx template for OpenCode with a Rust toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [freecoder/sbx-pi-rust](https://github.com/freecoder/sbx-pi-rust) - Docker sbx template for the Pi (pi.dev) agent with a Rust toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [holon-technologies/sbx-kits](https://github.com/holon-technologies/sbx-kits) - Public Docker Sandbox kits for Holon Technologies. _Maturity: 0⭐, 3 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
- [humphrey/sand](https://github.com/humphrey/sand) - A tiny CLI that manages git worktrees and Docker Sandboxes (sbx) for parallel AI coding sessions. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-08-04, unreviewed._
- [itbm-labs/sbx-sdk](https://github.com/itbm-labs/sbx-sdk) - A SDK for Docker AI Sandboxes (sbx). _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-08-04, unreviewed._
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
- [swat9013/sbxr](https://github.com/swat9013/sbxr) — Go CLI that turns a repository declaration into a Docker Sandbox VM for AI coding agents. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-10-29, unreviewed._
- [restuhaqza/sbx-monitor](https://github.com/restuhaqza/sbx-monitor) — Native macOS menu-bar + desktop app to monitor Docker Sandboxes (sbx) cloud sandboxes, with a bui.... _Maturity: 0⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [stone/sbx-templates](https://github.com/stone/sbx-templates) — Dev-container images for the Docker sandbox (sbx), built with buildx bake and tested with goss/dgoss. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [ChrisBoettner/sbx-pi-kit](https://github.com/ChrisBoettner/sbx-pi-kit) — A v2 spec for Docker Sandbox (sbx) for the pi coding agent. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [restuhaqza/deepagents-sbx](https://github.com/restuhaqza/deepagents-sbx) — Docker Sandboxes (sbx) microVM sandbox backend for Deep Agents — Python & JavaScript. _Maturity: 0⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [geut/sbx-shell-pi](https://github.com/geut/sbx-shell-pi) — Custom template image for running pi inside Docker Sandboxes (sbx). _Maturity: 21⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [krisfoster/sbx-with-zed](https://github.com/krisfoster/sbx-with-zed) — ACP wrapper letting ACP editors (Zed, JetBrains, VS Code) drive Docker Sandboxes (sbx) running Cl.... _Maturity: 2⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [cuongtran1984-newjourney/sbx-kits-customs](https://github.com/cuongtran1984-newjourney/sbx-kits-customs) — . _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [v2p/sbx-kit-pi](https://github.com/v2p/sbx-kit-pi) — . _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [typisttech/sbx-kits](https://github.com/typisttech/sbx-kits) — . _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [maystar/super-productivity-mcp-sbx-kit](https://github.com/maystar/super-productivity-mcp-sbx-kit) — Kit for sbx (Docker Sandboxes) to start and connect the super-productivity-rest-mcp to claude agent. _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [withlogicco/sbx-kit-lambda](https://github.com/withlogicco/sbx-kit-lambda) — . _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [dgsosa/sbx-kits-powerplatform](https://github.com/dgsosa/sbx-kits-powerplatform) — sbx kit for PowerPlatform ( Copilot + Dotnet + NodeJs + PAC ). _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [shelajev/chromium-display-sbx-kit](https://github.com/shelajev/chromium-display-sbx-kit) — Chromium + chrome-devtools MCP (WebMCP) as a Docker Sandboxes v3 mixin kit. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [shelajev/vibe-sbx-kit](https://github.com/shelajev/vibe-sbx-kit) — Docker Sandboxes kit for running Mistral Vibe with MISTRAL_API_KEY injected via the host proxy.. _Maturity: 0⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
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
- [ajeetraina/docker-sbx-deepagents](https://github.com/ajeetraina/docker-sbx-deepagents) — Docker Sandbox kits for DeepAgents. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [sirknigget/docker-sbx-cockpit](https://github.com/sirknigget/docker-sbx-cockpit) — Web UI control plane for Docker Sandboxes. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [izo0x90/antigravity-sandbox](https://github.com/izo0x90/antigravity-sandbox) — Lightweight CLI manager for Docker SBX and AI coding agents (Omp, Agy, Opencode, Prime, Codex, Cl.... _Maturity: 2⭐, not fork, no releases. Security: proxy. Auto-added 2026-10-05, unreviewed._
- [Freudenjunge/microsandbox-tui](https://github.com/Freudenjunge/microsandbox-tui) — A Docker sbx-style terminal dashboard for microsandbox — manage microVM sandboxes visually.. _Maturity: 1⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [GRoguelon/sandboxes](https://github.com/GRoguelon/sandboxes) — Mise, OpenTofu, Erlang and Elixir sandboxes for Docker sbx. _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [jessearmand/kernel-line-research](https://github.com/jessearmand/kernel-line-research) — Interactive comparison of AI agent sandbox architectures (yolobox, Docker sbx, microsandbox, hype.... _Maturity: 0⭐, not fork, no releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
- [ChristianMoesl/pi-sbx](https://github.com/ChristianMoesl/pi-sbx) — Run Pi coding-agent tool calls inside Docker sbx sandboxes. _Maturity: 2⭐, not fork, has releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [dlstadther/docker-sbx-poc](https://github.com/dlstadther/docker-sbx-poc) — Proof of Concept setting up and using Docker's sbx. _Maturity: 0⭐, not fork, no releases. Security: host-env creds or risky installer. Auto-added 2026-10-05, unreviewed._
- [itbm-labs/sbx-sdk](https://github.com/itbm-labs/sbx-sdk) — A SDK for Docker AI Sandboxes (sbx). _Maturity: 1⭐, not fork, has releases. Security: n/a. Auto-added 2026-10-05, unreviewed._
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
- [dirkgroot/docker-sbx-kits](https://github.com/dirkgroot/docker-sbx-kits) — Docker Sandbox kits for personal use. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [joaocarmo/sbx-template-cc](https://github.com/joaocarmo/sbx-template-cc) — Custom sbx template for Claude Code. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [drupell/alpine-sbx-shell](https://github.com/drupell/alpine-sbx-shell) — Barebones Alpine-based sbx template comparable to `shell-docker`. _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [enriquedacostacambio/wireguard-client-sbx-mixin](https://github.com/enriquedacostacambio/wireguard-client-sbx-mixin) — Docker Sandbox WireGuard client mixin (wireguard-go; userspace). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [enriquedacostacambio/resolvconf-sbx-mixin](https://github.com/enriquedacostacambio/resolvconf-sbx-mixin) — Docker Sandbox resolvconf mixin (openresolv). _Maturity: 0⭐, not fork. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [pavlov-net/sbx-tools](https://github.com/pavlov-net/sbx-tools) — Docker Sandboxes kits: CLI tools, Rust, Python and Socket Firewall. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [odonnell-anthony/pi-agent-kit](https://github.com/odonnell-anthony/pi-agent-kit) — Docker Sandboxes v3 kit: run the Pi coding agent in an isolated microVM with proxy-managed credentials. _Maturity: 1⭐, 29 release(s). Security: proxy. Auto-added 2026-11-21, unreviewed._
- [mathieu-benoit/sbx-lab](https://github.com/mathieu-benoit/sbx-lab) — Hands-on lab to go through the concepts and features of Docker Sandboxes with GitHub Copilot. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [notvib3coding/sbx-demo](https://github.com/notvib3coding/sbx-demo) — Companion repo for the Not Vibe Coding video on Docker Sandboxes: a small Symfony notes API in Docker. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [danielemiliogarcia/sbxr](https://github.com/danielemiliogarcia/sbxr) — Multiagent + Rust + VS Code IDE + ADE Docker sandbox kit wrapper. _Maturity: 1⭐, 11 release(s). Security: n/a. Auto-added 2026-11-21, unreviewed._
- [cloudsmith-io/cloudsmith-sbx-kits](https://github.com/cloudsmith-io/cloudsmith-sbx-kits) — Docker Sandboxes kits that make Cloudsmith the package source for an agent sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [jimm-uk/hush](https://github.com/jimm-uk/hush) — A simple wrapper for the Docker sbx sandbox with Pi agentic harness and Apple Silicon MLX for local private offline agentic tasks. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [Ponjimon/sbx](https://github.com/Ponjimon/sbx) — Stuff for Docker Sandbox I want to reuse. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [cdupuis/sbx-acp](https://github.com/cdupuis/sbx-acp) — Starts a Docker sandbox's ACP agent on stdio for Zed and other ACP clients. _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [DhyeyMavani2003/sbx-pairing-demo](https://github.com/DhyeyMavani2003/sbx-pairing-demo) — Small Python repo with one failing test, for trying coding agents inside Docker Sandboxes. _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [drungrin/paseo-sbx](https://github.com/drungrin/paseo-sbx) — Run each Paseo workspace's Claude and Codex agents in its own Docker Sandboxes microVM. _Maturity: 5⭐, 5 release(s). Security: n/a. Auto-added 2026-11-21, unreviewed._
- [abrose/sbx-kit-playwright](https://github.com/abrose/sbx-kit-playwright) — Docker Sandboxes kit: headless Chromium for the sandbox agent through the Playwright MCP server inside the VM. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [abrose/sbx-kit-github](https://github.com/abrose/sbx-kit-github) — Docker Sandboxes kit: git and gh for the repos of one GitHub owner, with the token on the host side of the sbx proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-21, unreviewed._
- [atorizva/opencode-sbx-sandbox](https://github.com/atorizva/opencode-sbx-sandbox) — Docker Sandboxes v3 kits: OpenCode agent on Debian with SSH signing + SSH-GitHub mixins, published to ghcr.io. _Maturity: 0⭐, 3 release(s). Security: n/a. Auto-added 2026-11-21, unreviewed._
- [yasukei/sbx-kits](https://github.com/yasukei/sbx-kits) — Docker Sandboxes kits (no public description). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [danielmcstr/sbx-kits](https://github.com/danielmcstr/sbx-kits) — Modular Docker Sandbox Kit v3 packages for Antigravity, Python ML, Google Colab, Kaggle and Playwright MCP. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-11-21, unreviewed._
- [artioms/sbx-kits](https://github.com/artioms/sbx-kits) — Docker Sandboxes kits (no public description). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [nakahararuu/sbx-kits](https://github.com/nakahararuu/sbx-kits) — Docker Sandboxes (sbx) kit/tool. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [kalyanoliveira/docker-sbx-kits](https://github.com/kalyanoliveira/docker-sbx-kits) — Docker Sandboxes (sbx) v3 kits including pi and tuios workloads and mixins, with an OAuth proxy mixin that keeps real tokens out of the sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [fazlan-nazeem/kit-arg-exmple](https://github.com/fazlan-nazeem/kit-arg-exmple) — Example that shows how to use --kit-args with docker sbx. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [OctavianCahyadi/zen-sandbox](https://github.com/OctavianCahyadi/zen-sandbox) — A shared local Docker stack (Postgres, Redis, RabbitMQ, S3, ...) with an sbx CLI and Claude Code plugin for per-project databases and buckets. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [MattConrad/agentbox](https://github.com/MattConrad/agentbox) — Script to create Docker sbx sandboxes. _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [jwbonnell/nightshift](https://github.com/jwbonnell/nightshift) — Runs a design spec overnight: Claude Code works through it in an sbx sandbox, one commit per iteration. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [n2tr0n/sbx_deploy](https://github.com/n2tr0n/sbx_deploy) — Opinionated, modifiable AI coding environment for SBX, OpenCode and Codex with layered network security. _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [exhumea/sbx-opencode-env](https://github.com/exhumea/sbx-opencode-env) — Helper scripts and default environment for OpenCode on Docker sandboxes. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [govuk-one-login/ai-sandbox](https://github.com/govuk-one-login/ai-sandbox) — Run AI agents safely in a MicroVM with sbx. _Maturity: 8⭐, 8 release(s). Security: n/a. Auto-added 2026-11-21, unreviewed._
- [Retr0xCC/antigravity-sbx-patched](https://github.com/Retr0xCC/antigravity-sbx-patched) — Patched Google Antigravity image and Docker Sandboxes (sbx) kits built on sbx/antigravity-image; published as OCI artefacts to GHCR. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [aashish-thapa/dc2kit](https://github.com/aashish-thapa/dc2kit) — Convert devcontainer.json into Docker Sandboxes kits, so coding agents run in your dev environment. _Maturity: 3⭐, 2 release(s). Security: n/a. Auto-added 2026-11-21, unreviewed._
- [CNSteuerwald/agent-terminal](https://github.com/CNSteuerwald/agent-terminal) — Tabbed terminal for agent CLIs (Claude Code, Copilot, Codex, Gemini, OpenCode) with Docker Sandboxes support. _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [fischsil/worki](https://github.com/fischsil/worki) — macOS app that runs Claude Code, Codex and other coding agents in parallel, each in its own sandbox (Docker Sandboxes, Docker or Podman). _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [briefling/agent](https://github.com/briefling/agent) — A coding agent in a Docker Sandboxes microVM, connected to briefling, in one command. _Maturity: n/a. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [abraham-yusuf/evonic-agentic-platform](https://github.com/abraham-yusuf/evonic-agentic-platform) — Docker Sandbox Kit for Evonic Agentic AI Platform. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [Trivo25/code-airlock](https://github.com/Trivo25/code-airlock) — Thin wrapper around Docker Sandboxes (sbx) to run coding agents unattended in disposable microVMs, with work committed back as reviewable git commits; installer uses curl. _Maturity: 24⭐, 2 release(s). Security: curl installer. Auto-added 2026-11-21, unreviewed._
- [dockersamples/band-ai-sbx-demo](https://github.com/dockersamples/band-ai-sbx-demo) — Repo Doctor: a Band remote agent that repairs code inside a Docker Sandbox (official Docker sample). _Maturity: 4⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [karanverma/docker-ai-governance-trust-layer](https://github.com/karanverma/docker-ai-governance-trust-layer) — Engineering companion for Docker AI Governance, covering Sandbox Policies, MCP Tool Governance, Audit + Visibility, and supply-chain trust. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-21, unreviewed._
- [tech4242/aquaman](https://github.com/tech4242/aquaman) — Credential broker for AI agents. API keys stay in the vault you already use (Keychain, 1Password, Bitwarden, HashiCorp Vault) and are injected when a command or request needs them. Works with Claude Code, Codex, OpenClaw, Hermes, Docker Sandboxes and OpenShell. No account, runs locally. _Maturity: 41⭐, 1 release(s). Security: proxy. Auto-added 2026-11-21, unreviewed._
- [zaherg/pi-sbx](https://github.com/zaherg/pi-sbx) — Kit and launcher for the Pi coding agent inside a Docker Sandbox; real credentials stay on the host and are handled via. _Maturity: 0⭐, no releases. Security: host-env creds. Auto-added 2026-11-21, unreviewed._
- [BRYANN2K/sbx-burner](https://github.com/BRYANN2K/sbx-burner) — Agent recipes for Docker Sandboxes: run Claude, Codex, Cursor, Devin or OpenCode with a scoped network and evidence-gated reports. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-11-22, unreviewed._
- [Raveendiran-RR/Kubenetes-Sandbox-Docker-sbx-pod](https://github.com/Raveendiran-RR/Kubenetes-Sandbox-Docker-sbx-pod) — A Simpace lab that runs Docker Sandboxes (sbx) inside a Kubernetes Agent Sandbox, giving each agent its own microVM with default-deny egress and proxy-injected API keys. _Maturity: 2⭐, no releases. Security: proxy. Auto-added 2026-11-22, unreviewed._
- [abrose/sbx-kit-docker](https://github.com/abrose/sbx-kit-docker) — sbx-stack layer kit: Docker Hub images through a pull-through mirror on the Mac. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-22, unreviewed._
- [brunovicco/ai-agents-on-docker-lab](https://github.com/brunovicco/ai-agents-on-docker-lab) — Hands-on lab of Docker tooling for AI agents: Sandboxes, kits, MCP gateway, Model Runner, Docker Agent, Hardened Images. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-22, unreviewed._
- [dmrtnv/stepwright](https://github.com/dmrtnv/stepwright) — Unattended PR pipeline: Claude Code plans, codes and reviews each step in a Docker Sandboxes microVM. _Maturity: 1⭐, 15 release(s). Security: n/a. Auto-added 2026-11-22, unreviewed._
- [goetz-markgraf/sandkasten](https://github.com/goetz-markgraf/sandkasten) — Template for running OpenCode in a Docker sandbox; API keys stay on the host and are injected by the proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-22, unreviewed._
- [matthisk/sbx-kits](https://github.com/matthisk/sbx-kits) — Collection of Docker Sandboxes v3 mixin kits (Nix/direnv, Maven, Gradle, Artifactory); credentials stay on the host and are injected by the proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-22, unreviewed._
- [mkarots/dbox](https://github.com/mkarots/dbox) — Docker Sandboxes playground with an intentionally broken notes API for agent isolation practice. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-22, unreviewed._
- [sadv1r/sbx-kits](https://github.com/sadv1r/sbx-kits) — Docker Sandboxes kits and mixins for running coding agents (Pi, omp, OpenCode) including Codex OAuth and Axon. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-22, unreviewed._
- [cuongtran1984-newjourney/sbx-kits-customs](https://github.com/cuongtran1984-newjourney/sbx-kits-customs) — Docker Sandboxes v3 kit for Google Antigravity CLI (agy) running in YOLO mode, with OAuth managed by the host-side credential proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-22, unreviewed._
- [abrose/sbx-broker](https://github.com/abrose/sbx-broker) — A credential broker on the Mac for Docker Sandboxes (sbx): placeholders in the sandbox, real values swapped on the way out. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-23, unreviewed._
- [st0w/sbx-omnigent-launcher](https://github.com/st0w/sbx-omnigent-launcher) — An sbx provider for Omnigent: run each Omnigent agent in its own isolated Docker Sandbox microVM, with a declarative pipeline layer. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-11-23, unreviewed._
- [juliandevelops/sbx_kits](https://github.com/juliandevelops/sbx_kits) — sbx kits for docker sandbox mixin configuration. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-23, unreviewed._
- [ajeetraina/sbx-kits-okta](https://github.com/ajeetraina/sbx-kits-okta) — Docker Sandboxes v3 kits for Okta, including an Okta CLI mixin. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [AKrugRu/sbx-kits](https://github.com/AKrugRu/sbx-kits) — Personal Docker Sandboxes kits (opencode, pi, flutter, go-nodejs) loadable via git+https://. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [gibenez/sbx-kits](https://github.com/gibenez/sbx-kits) — sbx kits for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [fridgedoorslam/sbx-kits](https://github.com/fridgedoorslam/sbx-kits) — Personal Docker Sandboxes kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [ottojolanki/sbx-claude-kit](https://github.com/ottojolanki/sbx-claude-kit) — sbx kit for Claude Code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [aartintelligent/docker-sandbox](https://github.com/aartintelligent/docker-sandbox) — Typed async Rust client for the sandboxd socket of Docker Sandboxes (sbx). _Maturity: 0⭐, 19 release(s). Security: n/a. Auto-added 2026-11-24, unreviewed._
- [krisfoster/sbx-vscode-agents](https://github.com/krisfoster/sbx-vscode-agents) — Docker Sandbox (sbx env) with .NET, opened from VS Code Remote-SSH, running Copilot, Claude Code and Codex in the sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [fzberlin23/docker-sandboxes-claude](https://github.com/fzberlin23/docker-sandboxes-claude) — Claude Code in Docker Sandboxes (sbx) with a PHP Compose stack. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [sbxhq/sbx](https://github.com/sbxhq/sbx) — Self-hosted orchestration for agent sandboxes: per-task databases, secrets and previews from one recipe, for Claude Code, Amp, Codex and any SSH agent. _Maturity: 39⭐. Security: n/a. Auto-added 2026-11-24, unreviewed._
- [avoinea/sbx-gemini-agy](https://github.com/avoinea/sbx-gemini-agy) — Docker Sandboxes (sbx) v3 workload for Google Antigravity CLI (agy). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-25, unreviewed._
- [abrose/sbx-utils](https://github.com/abrose/sbx-utils) — Agent skill and tools that put a project on Docker Sandboxes (sbx): one sandbox per task. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-25, unreviewed._
- [kakigakki/herdr-sbx](https://github.com/kakigakki/herdr-sbx) — herdr plugin that opens Claude Code inside the sbx sandbox of the current workspace repository. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-11-25, unreviewed._
- [aartintelligent/fastsandbox](https://github.com/aartintelligent/fastsandbox) — Run code and coding agents in throw-away Docker Sandboxes from Python. _Maturity: 0⭐, 6 release(s). Security: n/a. Auto-added 2026-11-25, unreviewed._
- [wokket/sbx-dotnet11](https://github.com/wokket/sbx-dotnet11) — Docker `sbx` kit for pre-configured .NET 11 dev images. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-25, unreviewed._
- [CamielYang/sbx-rust-tui](https://github.com/CamielYang/sbx-rust-tui) — Reimagined terminal UI (TUI) for easily managing Docker Sandboxes. _Maturity: 1⭐, 2 release(s). Security: n/a. Auto-added 2026-11-26, unreviewed._
- [abrose/sbx-kit-gitlab](https://github.com/abrose/sbx-kit-gitlab) — Docker Sandboxes kit: git over SSH and glab for one GitLab host, token kept outside the sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-26, unreviewed._
- [abrose/sbx-kit-repos](https://github.com/abrose/sbx-kit-repos) — Docker Sandboxes kit: clone a task's set of repos from origin into the sandbox workspace. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-26, unreviewed._
- [cdupuis/skills](https://github.com/cdupuis/skills) — Agent skills, and a Docker Sandboxes kit that installs them. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-26, unreviewed._
- [kotarotaniguchi0523/sbxray](https://github.com/kotarotaniguchi0523/sbxray) — A tool that analyzes sbxenv.yaml of Docker Sandboxes before creation, displaying the layered final configuration, source of values, and security boundaries via TUI, text, or JSON. _Maturity: 0⭐, 3 release(s). Security: n/a. Auto-added 2026-11-26, unreviewed._
- [nextexcite/cloud-sandbox-kits](https://github.com/nextexcite/cloud-sandbox-kits) — Reusable development kits for cloud sandboxes, with Docker Sandboxes and Instabox Android support. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-26, unreviewed._
- [perylemke/kaxa](https://github.com/perylemke/kaxa) — kaxa puts isolated execution environments behind one command-line interface for multiple sandbox providers. _Maturity: 8⭐, 1 release(s). Security: n/a. Auto-added 2026-11-26, unreviewed._
- [schoderer/sbx_kits](https://github.com/schoderer/sbx_kits) — sbx v3 mixin kits for Nix (flakes enabled) and Jujutsu, published to GHCR. Repository is AI-generated. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-26, unreviewed._
- [bmoffatt/sbx-kits](https://github.com/bmoffatt/sbx-kits) — My sbx (Docker Sandboxes) kits, one directory per kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-27, unreviewed._
- [khirotaka/sbx-foundry](https://github.com/khirotaka/sbx-foundry) — Docker Sandboxes (sbx) project/kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-27, unreviewed._
- [neoakris/docker_sandbox_sbx_schema_v3_example](https://github.com/neoakris/docker_sandbox_sbx_schema_v3_example) — Example Docker Sandboxes (sbx) kit using schema v3, intended for Mac users. _Maturity: 4⭐, no releases. Security: n/a. Auto-added 2026-11-27, unreviewed._
- [Gepardec/agent-sandbox](https://github.com/Gepardec/agent-sandbox) — Utilities for using Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [Skycoder42/paseo-sbx](https://github.com/Skycoder42/paseo-sbx) — A paseo plugin that enables running a workspace in an sbx sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [agenticlinux/agenticlinux](https://github.com/agenticlinux/agenticlinux) — An agentic distro with OpenClaw, llmman, Docker Sandboxes and Docker Engine pre-installed. _Maturity: 55⭐, 30 release(s). Security: n/a. Auto-added 2026-11-28, unreviewed._
- [charlie-henaff/make-sbx](https://github.com/charlie-henaff/make-sbx) — A Make-based starter for setting up and running sbx environments across projects. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [inematds/docker-do-agente](https://github.com/inematds/docker-do-agente) — A guide (PT/EN/ES) that tests what an AI agent can see from inside a Docker Sandbox, checking for leaked secrets and over-broad egress. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-28, unreviewed._
- [lennca/csb](https://github.com/lennca/csb) — Start Claude Code inside a Docker Sandbox for the current directory with one command; secrets handled by the host proxy. The installer is delivered via curl | bash. _Maturity: 0⭐, 1 release(s). Security: proxy. Auto-added 2026-11-28, unreviewed._
- [nomadicmehul/GCCDFest-Ahm-2026](https://github.com/nomadicmehul/GCCDFest-Ahm-2026) — Demo for running Gemini CLI in a Docker Sandbox microVM with a proxy-managed Vertex AI key, plus CI/CD to Cloud Run. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-28, unreviewed._
- [FooBarWidget/docker-sandbox-ai-harness-improvements-mixin-kit](https://github.com/FooBarWidget/docker-sandbox-ai-harness-improvements-mixin-kit) — Docker Sandbox mixin kit (v3) with quality-of-life improvements for OpenCode. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [FooBarWidget/docker-sandbox-jsdev-mixin-kit](https://github.com/FooBarWidget/docker-sandbox-jsdev-mixin-kit) — Docker Sandbox mixin kit (v3) providing JavaScript development tooling. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [FooBarWidget/docker-sandbox-shell-improvements-mixin-kit](https://github.com/FooBarWidget/docker-sandbox-shell-improvements-mixin-kit) — Docker Sandbox mixin kit (v3) for improving the shell environment. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [FooBarWidget/docker-sandbox-vscode-mixin-kit](https://github.com/FooBarWidget/docker-sandbox-vscode-mixin-kit) — Docker Sandbox mixin kit (v3) providing Microsoft Visual Studio Code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-28, unreviewed._
- [dboeckli/opencode-sandbox-kit](https://github.com/dboeckli/opencode-sandbox-kit) — Docker Sandbox Kit (kit-spec v3) for OpenCode, Claude Code, Mammouth Code, Mistral Vibe & Pi with MCP Gateway and Java/Maven tooling. _Maturity: 3⭐, no releases. Security: n/a. Auto-added 2026-11-29, unreviewed._
- [fj-ramirez/sbx-demo-public](https://github.com/fj-ramirez/sbx-demo-public) — Hands-on demo of a prompt-injected coding agent exfiltrating fake canary secrets on a laptop versus containment inside an sbx sandbox. _Maturity: 0⭐, no releases. Security: n/a (demo; all credentials are fake canaries). Auto-added 2026-11-29, unreviewed._
- [maxvandenhoven/skill-evals](https://github.com/maxvandenhoven/skill-evals) — Framework for evaluating agent skills across models and coding agents using isolated Docker Sandboxes runs and trace-based scoring. _Maturity: 2⭐, 3 release(s). Security: proxy. Auto-added 2026-11-29, unreviewed._
- [shelajev/obscura-sbx-kit](https://github.com/shelajev/obscura-sbx-kit) — Obscura browser kits for Docker Sandboxes. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-11-29, unreviewed._
- [sunbeam-labs/sbx_template](https://github.com/sunbeam-labs/sbx_template) — Template for Sunbeam extensions. _Maturity: 3⭐, 3 release(s). Security: n/a. Auto-added 2026-11-29, unreviewed._
- [zguesmi/sclaude](https://github.com/zguesmi/sclaude) — sclaude: thin wrapper over `sbx run` launching Claude Code in the sandbox for the current directory. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-29, unreviewed._
- [LukasWestholt/ai-sandbox-container](https://github.com/LukasWestholt/ai-sandbox-container) — Remotely controllable Claude Code on Windows 11 isolated with Docker Sandboxes (sbx). Not yet tested on Windows. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-11-30, unreviewed._
- [dblock247/sbx-kits](https://github.com/dblock247/sbx-kits) — Docker Sandbox workloads kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-11-30, unreviewed._
- [MAVRICK-1/docker-sbx-talks](https://github.com/MAVRICK-1/docker-sbx-talks) — Workshop and lab materials for running AI agents in Docker Sandboxes, including v3 OCI kits (e.g. checksum-pinned KubeAid CLI kit). _Maturity: 19⭐, no releases. Security: n/a. Auto-added 2026-11-30, unreviewed._
- [marklechner/artex-sbx](https://github.com/marklechner/artex-sbx) — pinned and sanitized version of ARTEX in a docker sandbox (sbx). _Maturity: 8⭐, no releases. Security: n/a. Auto-added 2026-12-02, unreviewed._
- [laurentvv/docker-sandboxes-skill](https://github.com/laurentvv/docker-sandboxes-skill) — Agent Skill for the sbx CLI: run AI coding agents in isolated local or cloud microVMs; workspace modes, network policy, credentials, kits and MCP gateway. Distilled from the official docs at a pinned commit. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-02, unreviewed._
- [Robin-w151/zwinger](https://github.com/Robin-w151/zwinger) — Supervises Docker sbx sandboxes running coding agents on macOS. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [arquizade/sbx-ui](https://github.com/arquizade/sbx-ui) — A single-binary web UI for Docker Sandboxes: inspect sandboxes, policies, and network activity, and edit settings. Wraps the sbx CLI. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [azhukaudev/sbx-vite-plus](https://github.com/azhukaudev/sbx-vite-plus) — Vite+ mixin kit for Docker Sandboxes (sbx); vp works inside the sandbox after adding the kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [harindaka/sbx-vscode-commandcode](https://github.com/harindaka/sbx-vscode-commandcode) — Docker Sandbox Kit that installs VS Code and the Command Code extension into the Docker sandbox. _Maturity: 0⭐, 12 release(s). Security: n/a. Auto-added 2026-12-03, unreviewed._
- [inflamously/OpenCodeDev](https://github.com/inflamously/OpenCodeDev) — OpenCode harness that runs the agent inside a Docker sandbox (sbx) with a local llama-server model. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [mathieu-benoit/sbx-podman](https://github.com/mathieu-benoit/sbx-podman) — A Docker Sandboxes kit that gives the sandbox rootless Podman for building and running containers, with no Docker engine and no daemon. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [nonuplet/koko-sbx-kits](https://github.com/nonuplet/koko-sbx-kits) — 個人用のsbx v3 kit repo (personal sbx v3 kit repo). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [pixelated-au/herdr-sbx](https://github.com/pixelated-au/herdr-sbx) — Herdr mod: every Docker Sandbox (sbx) on this computer and your other machines, with status and problems such as blocked egress. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [spoike/herdr-quick-docker-sbx](https://github.com/spoike/herdr-quick-docker-sbx) — Docker Sandboxes Switcher, a mod for the Herdr app. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [swvasquez/sbx-agent-kit](https://github.com/swvasquez/sbx-agent-kit) — Docker Sandboxes kit for coding agents. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [Ajifola/ajifola-kits](https://github.com/Ajifola/ajifola-kits) — Docker Sandbox kits developed by Ajifola. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [Ajifola/docker-sandbox-acme-api-security-lab](https://github.com/Ajifola/docker-sandbox-acme-api-security-lab) — Docker Sandbox Kit practical demonstrating network restrictions and proxy-managed API credentials. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-03, unreviewed._
- [Ajifola/go-kit-demo](https://github.com/Ajifola/go-kit-demo) — Custom Go toolchain Docker Sandbox kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [Crawlora-org/crawlora-docker-sandbox](https://github.com/Crawlora-org/crawlora-docker-sandbox) — Docker Sandboxes kit (Kit v3 mixin) giving sandboxed agents structured public web data via Crawlora; the API key is kept out of the sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-03, unreviewed._
- [Flashintelligence/flash-docker-sandbox-kit](https://github.com/Flashintelligence/flash-docker-sandbox-kit) — Official Docker Sandbox Kit (v3) connecting AI coding agents to the public read-only FLASH Venture Intelligence Remote MCP server. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-03, unreviewed._
- [docker-studio/narwhal](https://github.com/docker-studio/narwhal) — Mac app where coding agents such as Claude Code and Codex do work, each in its own Docker Sandbox; offers to install sbx on first run. _Maturity: 16⭐, 12 release(s). Security: n/a. Auto-added 2026-12-04, unreviewed._
- [docker-studio/narwhal-streamdeck](https://github.com/docker-studio/narwhal-streamdeck) — Narwhal on Elgato Stream Deck: open sessions and see your Docker Sandboxes. _Maturity: 1⭐, 1 release(s). Security: n/a. Auto-added 2026-12-04, unreviewed._
- [crionuke/sandboxer](https://github.com/crionuke/sandboxer) — Run Claude Code with no permission prompts in Docker Sandboxes: isolated microVM per project, agent config as code, secrets behind a proxy, network allowlist, multiple accounts. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-04, unreviewed._
- [govuk-once/govuk-chat-v2-sbx-env](https://github.com/govuk-once/govuk-chat-v2-sbx-env) — Docker SBX Sandbox for developing GOV.UK Chat V2 with Claude. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-04, unreviewed._
- [bthomeparsec-ux/sbx-kit](https://github.com/bthomeparsec-ux/sbx-kit) — sbx kit. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-05, unreviewed._
- [LeoVerto/sbx-pi-hetzner](https://github.com/LeoVerto/sbx-pi-hetzner) — Docker Sandboxes v3 mixin for adding Hetzner's models to Pi. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-05, unreviewed._
- [erxonxi/orca-docker-sandboxes](https://github.com/erxonxi/orca-docker-sandboxes) — Orca plugin to run Claude and Codex workspaces inside isolated Docker Sandboxes (sbx). _Maturity: 0⭐, 1 release(s). Security: proxy. Auto-added 2026-12-06, unreviewed._
- [abrose/sbx-kit-java](https://github.com/abrose/sbx-kit-java) — Docker Sandboxes (sbx) kit/tool. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-06, unreviewed._
- [qunm00/sbx-llm-wiki-kit](https://github.com/qunm00/sbx-llm-wiki-kit) — Docker Sandbox (sbx) kit that runs the Pi coding agent against a hosted model for an LLM-maintained wiki. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-06, unreviewed._
- [T-450/sbx-agents](https://github.com/T-450/sbx-agents) — Docker Sandboxes (sbx) kits for GitHub Copilot CLI: pinned binary, shared instructions, agents, skills and a command guard. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-07, unreviewed._
- [jensbech/sbx-kits](https://github.com/jensbech/sbx-kits) — Custom kits for Docker Sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-07, unreviewed._
- [1offdev/herdr-docker-sbx](https://github.com/1offdev/herdr-docker-sbx) — Docker Sandboxes for Herdr Desktop: manage sandboxes, network, ports, agents, secrets, MCP and skills. _Maturity: 0⭐, 5 release(s). Security: n/a. Auto-added 2026-12-07, unreviewed._
- [ppiova/docker-ai-for-beginners](https://github.com/ppiova/docker-ai-for-beginners) — Beginner course on running coding agents safely in Docker Sandboxes (sbx), in English and Spanish; keys never enter the sandbox, added by the proxy. _Maturity: 1⭐, no releases. Security: proxy. Auto-added 2026-12-07, unreviewed._
- [abrose/sbx-kit-python](https://github.com/abrose/sbx-kit-python) — Docker Sandboxes (sbx) kit/tool. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-07, unreviewed._
- [abrose/sbx-kit-dotnet](https://github.com/abrose/sbx-kit-dotnet) — Docker Sandboxes (sbx) kit/tool. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-07, unreviewed._
- [JakobBonhoeffer/dsh-sbx-client](https://github.com/JakobBonhoeffer/dsh-sbx-client) — Electron desktop client for a DeepSeek Harness web UI running in a Docker Sandbox. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-07, unreviewed._
- [stiyyagura0901/paddock](https://github.com/stiyyagura0901/paddock) — Run Claude Code in Docker Sandboxes with your ~/.claude setup (CLAUDE.md, agents, commands, plugins, hooks); read-only, untrusted project hooks blocked. Distinct from MarZab/paddock already listed. _Maturity: 1⭐, 6 release(s). Security: proxy. Auto-added 2026-12-07, unreviewed._
- [mAE7777/codex-api-harness](https://github.com/mAE7777/codex-api-harness) — Codex CLI in Docker Sandboxes with separate API credentials, reviewed model policies, and daily token budgets. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-07, unreviewed._
- [jmanzo/ralph-sandbox](https://github.com/jmanzo/ralph-sandbox) — Run Claude Code or Codex in yolo mode inside a locked-down Docker Sandbox, driven by the Ralph loop until the PRD is done. _Maturity: 2⭐, 1 release(s). Security: n/a. Auto-added 2026-12-07, unreviewed._
- [DuneArchitect/pi-box](https://github.com/DuneArchitect/pi-box) — Docker Sandbox kits and base images for the Pi Coding Harness. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [seeebiii/sbx-kit-github-enterprise](https://github.com/seeebiii/sbx-kit-github-enterprise) — sbx kit for GitHub Enterprise. _Maturity: 0⭐, 1 release(s). Security: proxy. Auto-added 2026-12-08, unreviewed._
- [seeebiii/sbx-kit-gpg-agent](https://github.com/seeebiii/sbx-kit-gpg-agent) — sbx kit for GPG agent. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-08, unreviewed._
- [seeebiii/sbx-kit-scoped-ssh-agent](https://github.com/seeebiii/sbx-kit-scoped-ssh-agent) — sbx kit for scoped SSH agent. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-08, unreviewed._
- [tbwiik/sbx-kits](https://github.com/tbwiik/sbx-kits) — Docker Sandboxes (sbx) mixin kits for coding agents on GitHub-hosted Python projects. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [sabotagebeats/docker-sandbox-mixins](https://github.com/sabotagebeats/docker-sandbox-mixins) — Docker Sandbox Language & Build Mixins (Kit v3): composable tool mixins that add Python, Node.js, and C/C++ build toolchains onto any sbx v3 agent workload without hitting Debian PEP 668 errors. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [GannaChernyshova/ai-gov-policy-example](https://github.com/GannaChernyshova/ai-gov-policy-example) — Apply example Docker AI Governance policies with a Git-sourced Sandbox kit and host-managed credentials. _Maturity: 0⭐, no releases. Security: host-env creds. Auto-added 2026-12-08, unreviewed._
- [paso1studio/sbx](https://github.com/paso1studio/sbx) — Un contenedor Docker por proyecto para los cron y scripts que se repiten, con hooks para Claude Code. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [mikfreedman/sbx-devcontainer](https://github.com/mikfreedman/sbx-devcontainer) — Build a Docker Sandboxes Kit from an existing devcontainer spec. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [chareca/orca-sbx](https://github.com/chareca/orca-sbx) — Orca app module to allow usage of Docker sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [qunm00/sbx-llm-wiki-template](https://github.com/qunm00/sbx-llm-wiki-template) — Image for running the Pi agent inside a Docker Sandbox (sbx) for an LLM-maintained wiki. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [cdupuis/wolfi-kit](https://github.com/cdupuis/wolfi-kit) — Wolfi-based shell workload kit for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [m99coder/claude-software-factory](https://github.com/m99coder/claude-software-factory) — Sandboxed Claude Code Software Factory. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [SvenAndBits/distributed-sbx](https://github.com/SvenAndBits/distributed-sbx) — Isolated microVM sandboxes on your own machines. _Maturity: 2⭐, 1 release(s). Security: n/a. Auto-added 2026-12-08, unreviewed._
- [Priddles/sbx-space-template](https://github.com/Priddles/sbx-space-template) — Launch point for sandboxed workspace wrapper. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [qunm00/sbx-pi-template](https://github.com/qunm00/sbx-pi-template) — Minimal Docker image for running the Pi coding agent inside a Docker Sandbox (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [qunm00/sbx-pi-kit](https://github.com/qunm00/sbx-pi-kit) — Docker Sandbox kit for running the Pi coding agent. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [makpromak/ai-dev-security-kit](https://github.com/makpromak/ai-dev-security-kit) — 2026 AI Dev Security & Portability Kit: runnable Docker Sandboxes CVE scanner, portable multi-model Claude/Grok/Codex skills, Telegram Serverless blueprint. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [lanwen/herdr-sbx](https://github.com/lanwen/herdr-sbx) — Herdr plugin to enable Docker Sandboxes as SSH-connected machines: full agent visibility and plugin sync. _Maturity: 4⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [cbrown1234/sbx-kits](https://github.com/cbrown1234/sbx-kits) — Docker Sandboxes kits (no public description). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [Ajifola/ajifola-docker-sandbox-lab](https://github.com/Ajifola/ajifola-docker-sandbox-lab) — A practical Docker Sandbox configuration lab using reusable kits and network policies. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [siargenius/sbx](https://github.com/siargenius/sbx) — skillbox: one public set of skills, agents, hooks, and scripts for Claude Code and Codex. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-08, unreviewed._
- [shawonashraf/sbx-providers](https://github.com/shawonashraf/sbx-providers) — CRUD CLI for managing Docker Sandboxes (sbx) custom model providers. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-09, unreviewed._
- [mathieu-benoit/sbx-vscode](https://github.com/mathieu-benoit/sbx-vscode) — Experimental kit to run VS Code directly from within a Docker Sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-09, unreviewed._
- [defaultcf/sbx-kits](https://github.com/defaultcf/sbx-kits) — Docker Sandboxes の個人の設定集. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-09, unreviewed._
- [ajeetraina/sbx-kits-composio](https://github.com/ajeetraina/sbx-kits-composio) — sbx kits for Composio. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-09, unreviewed._
- [ryanmercadante/pail](https://github.com/ryanmercadante/pail) — Native macOS app for Docker Sandboxes (sbx). _Maturity: 0⭐, 6 release(s). Security: n/a. Auto-added 2026-12-12, unreviewed._
- [noriix/sandboxed-local-ai-agent](https://github.com/noriix/sandboxed-local-ai-agent) — Architecture (Mermaid) & reproducibility guide for running DeepSeek Harness with a local LLM and Playwright CLI inside Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-12, unreviewed._
- [avoinea/sbx-t3-tools](https://github.com/avoinea/sbx-t3-tools) — Remote access to a T3 Code server inside a Docker Sandbox (sbx): Tailscale Serve on the host, opt-in T3 Connect inside the sandbox. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-12, unreviewed._
- [slu-it/slu-sbx-kits](https://github.com/slu-it/slu-sbx-kits) — sbx kits (no public description). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-12, unreviewed._
- [BruceKangCN/sbx-kits](https://github.com/BruceKangCN/sbx-kits) — Personal Docker Sandboxes kits. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-12, unreviewed._
- [shelajev/freehand-sbx-kit](https://github.com/shelajev/freehand-sbx-kit) — Run Microsoft's Freehand agent harness in Docker Sandboxes with Anthropic, OpenAI, or Gemini. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-12, unreviewed._
- [lohn/sbx-kits](https://github.com/lohn/sbx-kits) — Docker Sandboxes kits adding fonts, Blender, browser libraries and persistent prompt history to Debian 13 workloads (all mixins). _Maturity: 0⭐, 20 release(s). Security: n/a. Auto-added 2026-12-12, unreviewed._
- [D3rAmigo/sandbox-manager](https://github.com/D3rAmigo/sandbox-manager) — Desktop app for Docker Sandboxes (sbx) on Windows, macOS and Linux: create sandboxes, pick Claude Code/Codex/another agent, access keys and network rules; API keys are added by the proxy. _Maturity: 2⭐, 19 release(s). Security: proxy. Auto-added 2026-12-13, unreviewed._
- [just-george/sbx-kit-openspec](https://github.com/just-george/sbx-kit-openspec) — OpenSpec CLI, its skills, and automatic project initialization for any agent. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-13, unreviewed._
- [azhukaudev/sbx-open-code-review](https://github.com/azhukaudev/sbx-open-code-review) — Open Code Review mixin kit for Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-14, unreviewed._
- [kennethso168/docker-sbx-safe-opencode-kits](https://github.com/kennethso168/docker-sbx-safe-opencode-kits) — Docker Sandbox workload and mixin kits for OpenCode with a focus on security. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-14, unreviewed._
- [t1/sbx-pi](https://github.com/t1/sbx-pi) — sbx (Docker Sandbox) with a Pi agent and tdder plugins. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-14, unreviewed._
- [LukasWoodtli/sbx-template](https://github.com/LukasWoodtli/sbx-template) — Docker sbx template. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-15, unreviewed._
- [ricardodantas/sbx-tools](https://github.com/ricardodantas/sbx-tools) — Toolkit for AI coding agents in Docker Sandboxes (sbx): config and MCP servers in the sandbox, mise toolchain kit, extra agent templates. _Maturity: 0⭐, 56 release(s). Security: n/a. Auto-added 2026-12-15, unreviewed._
- [Mikael-Gustavsson/sbx-i-wsl](https://github.com/Mikael-Gustavsson/sbx-i-wsl) — Docker Sandboxes (sbx) in WSL2: instructions, network policy and agent instructions. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-15, unreviewed._
- [jx887/docker-sbx-gui](https://github.com/jx887/docker-sbx-gui) — Native macOS GUI for Docker Sandboxes (sbx): network rules, approvals, activity and settings. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-15, unreviewed._
- [jasonz-ncc42/dsh-sbx](https://github.com/jasonz-ncc42/dsh-sbx) — Run the DeepSeek Harness agent in Docker Sandboxes (sbx); each sbx sandbox becomes a Session Host so bash and file tools run inside a microVM. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-15, unreviewed._
- [piojosnos/claude-best-practices](https://github.com/piojosnos/claude-best-practices) — Standing rules and skills for the sbx sandboxes. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-15, unreviewed._
- [methanoya/sbx-github-runner](https://github.com/methanoya/sbx-github-runner) — Run your local Docker sandbox (sbx) as a GitHub Action runner. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [scoulet/sbx-skill-gate](https://github.com/scoulet/sbx-skill-gate) — CI admission gate for Agent Skills, built on Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [avoinea/sbx-anthropic-claude](https://github.com/avoinea/sbx-anthropic-claude) — Docker Sandboxes (sbx) kit: Claude Code with Plone/Node/Python/T3 Code toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [ContainerSecurity-dev/ruintan](https://github.com/ContainerSecurity-dev/ruintan) — Cross-platform desktop UI for Docker Sandboxes (sbx), Ubuntu first. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [alinush/sbx-antigravity](https://github.com/alinush/sbx-antigravity) — Docker Sandboxes (sbx) kit for running Google's Antigravity CLI (agy). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [lollorenzo2002/ecc-opencode](https://github.com/lollorenzo2002/ecc-opencode) — Docker sandbox kit — ECC mixin for OpenCode sandbox workload. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [bortomar/sbx-kits](https://github.com/bortomar/sbx-kits) — Docker Sandboxes (sbx) kit/tool. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [nickorefice/sbx-vscode-display](https://github.com/nickorefice/sbx-vscode-display) — VS Code inside a Docker Sandbox, shown on the host desktop with --display: kits, sbxenv.yaml environment files and validation scripts. _Maturity: 0⭐, 1 release(s). Security: n/a. Auto-added 2026-12-16, unreviewed._
- [localstack/docker-kit](https://github.com/localstack/docker-kit) — Docker Sandboxes kits that run a coding agent with LocalStack in the sandbox. _Maturity: 3⭐, 1 release(s). Security: n/a. Auto-added 2026-12-16, unreviewed._
- [Jared-Prime/kit](https://github.com/Jared-Prime/kit) — A personal agentic workspace using Docker Sandbox Kit (v3). _Maturity: 0⭐, 30 release(s). Security: n/a. Auto-added 2026-12-16, unreviewed._
- [ruhnu/ruhnu-sbx](https://github.com/ruhnu/ruhnu-sbx) — Docker sandbox kit (sbx) for running Claude Code on the ruhnu cdoc2 forks. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [tho/sbxenv](https://github.com/tho/sbxenv) — sbxenv tooling for Docker Sandboxes (sbx). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [Lichthagel/docker-sandbox-kits](https://github.com/Lichthagel/docker-sandbox-kits) — Minimal Docker Sandbox v3 Alpine workload and mise mixin. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [kartikrustagi/kr-kits](https://github.com/kartikrustagi/kr-kits) — Docker Sandbox kits (V3 spec): claude-kr keeps Claude Code current and ships kr-skills. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-16, unreviewed._
- [Makepad-fr/sbxctl](https://github.com/Makepad-fr/sbxctl) — Go CLI and library for local and SSH Docker Sandboxes contexts. _Maturity: 2⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [cdupuis/sbx-ahp](https://github.com/cdupuis/sbx-ahp) — AHP gateway for local Docker Sandboxes. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [TeqquilaSunset/sbx-studio](https://github.com/TeqquilaSunset/sbx-studio) — Graphical application for Docker Sandboxes (sbx): images, builds, templates, sandboxes and AI agent runs (Electron + React + FastAPI). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [simonferquel/sbx-gha](https://github.com/simonferquel/sbx-gha) — GitHub Action virtual runner that uses Docker Cloud Sandboxes and kits for a scalable runner fleet. _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [ChristopherBull/plasma-sbx-monitor](https://github.com/ChristopherBull/plasma-sbx-monitor) — Lightweight KDE Plasma 6 widget showing how many Docker Sandboxes (sbx) are running, with their allocated CPUs, memory and ports. _Maturity: 0⭐, 6 release(s). Security: n/a. Auto-added 2026-12-17, unreviewed._
- [erik-docker/sbx-kits-demo](https://github.com/erik-docker/sbx-kits-demo) — Docker Sandboxes (sbx) kits demo: a Java, Maven and Node toolchain. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [korableg/musher](https://github.com/korableg/musher) — Framework for running autonomous AI agents in isolated Docker Sandboxes (sbx). _Maturity: 1⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [karu31/agent-sandboxes](https://github.com/karu31/agent-sandboxes) — Run Claude Code agents in Docker Sandboxes (sbx), one persistent microVM per repo, with per-repo GitHub tokens; includes a CLI and sandbox templates (kits). _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-17, unreviewed._
- [shelajev/sessionize-sbx-kit](https://github.com/shelajev/sessionize-sbx-kit) — Docker Sandbox kit: review saved Sessionize talks with Codex. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-18, unreviewed._
- [abrose/sbx-kit-atlassian](https://github.com/abrose/sbx-kit-atlassian) — Docker Sandboxes kit: acli and twg for one or two Atlassian Cloud sites, API token kept outside the sandbox. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2026-12-18, unreviewed._
- [piebeach/sbx-voice](https://github.com/piebeach/sbx-voice) — Claude Code /voice in Docker Sandboxes (sbx) on Windows. _Maturity: 0⭐, 2 release(s). Security: n/a. Auto-added 2026-12-18, unreviewed._
- [zeezali/docker-sbx-templates](https://github.com/zeezali/docker-sbx-templates) — Personal collection of kits for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-18, unreviewed._
- [mgoericke/javamark-agent-sandbox](https://github.com/mgoericke/javamark-agent-sandbox) — IntelliJ plugin and local web UI for Docker Sandboxes (sbx): create/configure/start sbx sandboxes for Claude Code, Codex and OpenCode; isolation comes from sbx. _Maturity: 0⭐, 4 release(s). Security: proxy. Auto-added 2026-12-18, unreviewed._
- [daliendev/sbx-policy](https://github.com/daliendev/sbx-policy) — Project-level network allowlist manager for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-18, unreviewed._
- [shelajev/sbx-browser-kits](https://github.com/shelajev/sbx-browser-kits) — Browser kits for Docker Sandboxes. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-18, unreviewed._
- [ooutofmind/sbx-java-mixin](https://github.com/ooutofmind/sbx-java-mixin) — Codex with Java: Docker's official Codex workload plus a Java mixin (Eclipse Temurin JDK 25/27) for the sandbox. _Maturity: 0⭐, no releases. Security: n/a. Auto-added 2026-12-18, unreviewed._
- [abrose/sbx-kit-go](https://github.com/abrose/sbx-kit-go) — Mixin adding Go versions, govulncheck and golangci-lint. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [aescalera-defenseunicorns/prime-agent-sbx-sandbox](https://github.com/aescalera-defenseunicorns/prime-agent-sbx-sandbox) — Sandbox kit for Prime Agent, a self-improving coding agent. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-blackduck](https://github.com/ajeetraina/sbx-kits-blackduck) — Black Duck AppSec kits. _Maturity: 1⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-chainloop-trace](https://github.com/ajeetraina/sbx-kits-chainloop-trace) — Claude Code with `chainloop trace` wired in. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-clickhouse](https://github.com/ajeetraina/sbx-kits-clickhouse) — Connects a sandboxed agent to a remote ClickHouse warehouse. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-cloudsmith](https://github.com/ajeetraina/sbx-kits-cloudsmith) — Mixin to publish and manage packages on Cloudsmith. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-mend](https://github.com/ajeetraina/sbx-kits-mend) — Two Mend mixin kits. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-openhands](https://github.com/ajeetraina/sbx-kits-openhands) — Sandbox kit that boots into OpenHands. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-panw](https://github.com/ajeetraina/sbx-kits-panw) — Palo Alto Networks endpoint-security and SIEM kits. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/sbx-kits-quickstart](https://github.com/ajeetraina/sbx-kits-quickstart) — Hands-on guide to building kits. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [ajeetraina/simspace-sbx-kits-demo](https://github.com/ajeetraina/simspace-sbx-kits-demo) — Simspace demo of the kit v3 specification. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [Arinono/sbx-kits](https://github.com/Arinono/sbx-kits) — v3 workload kits. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [baby-whales-pod/codex-acp](https://github.com/baby-whales-pod/codex-acp) — Codex and its ACP server in a sandbox, for Zed or other ACP clients on the host. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [bpetetot/sbx-kits](https://github.com/bpetetot/sbx-kits) — Personal kit collection. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [brian-watkins/docker-sandbox-kit](https://github.com/brian-watkins/docker-sandbox-kit) — Dev and Volta mixins for Claude sandboxes. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [cdupuis/sbx-kits](https://github.com/cdupuis/sbx-kits) — Mixin that clones a GitHub repo at create time, plus an environment file. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [Cedware/orca-sbx-wrapper](https://github.com/Cedware/orca-sbx-wrapper) — Connects Orca on the host to agents inside a sandbox (German). _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [christ-off/claude-with-tools](https://github.com/christ-off/claude-with-tools) — v3 Claude Code kit with JDK 25, Maven and Docker Engine. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [Crocogiciel-Studio/docker-sbx-template](https://github.com/Crocogiciel-Studio/docker-sbx-template) — Ready-to-use templates for AI coding agents. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [dajneem23/docker-sbx-templates-deepseek](https://github.com/dajneem23/docker-sbx-templates-deepseek) — Template running Claude Code with DeepSeek models. _Maturity: 1⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [Davidnet/prove2me-sandbox-kits](https://github.com/Davidnet/prove2me-sandbox-kits) — Lean 4 and Mathlib kits. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [devsy-org/devsy-provider-docker-sandbox](https://github.com/devsy-org/devsy-provider-docker-sandbox) — Devsy machine provider for local Docker Sandboxes (releases only). _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [dictybase-docker/crusher](https://github.com/dictybase-docker/crusher) — CLI that builds images, creates Crush sandboxes and packs agent kits. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [fgladisch/sbx-kit-opencode-dev-shell](https://github.com/fgladisch/sbx-kit-opencode-dev-shell) — OpenCode V2 kit with zsh, fnm and Node.js. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [freecoder/sbx-maki-rust](https://github.com/freecoder/sbx-maki-rust) — Maki agent sandbox for Rust development. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [freecoder/sbx-pi-rust-template](https://github.com/freecoder/sbx-pi-rust-template) — Starter template for Rust development with Pi in a sandbox. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [gosukiwi/sbx-muse-kit](https://github.com/gosukiwi/sbx-muse-kit) — Sandbox kit for Muse Code. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [HiroyukiMakita/docker-sbx-codex](https://github.com/HiroyukiMakita/docker-sbx-codex) — Codex development environment (Japanese). _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [iarovyi/DockerSandboxKit](https://github.com/iarovyi/DockerSandboxKit) — General-purpose kit for agent sandboxing. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [inytar/sbx-kits](https://github.com/inytar/sbx-kits) — Personal Claude kits, including a statusline. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [JannekS/docker-sbx-kits](https://github.com/JannekS/docker-sbx-kits) — Composable v3 kits for coding agents. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [Liziloo/opencode-sandbox-kit](https://github.com/Liziloo/opencode-sandbox-kit) — OpenCode kit with host/LAN Ollama, scoped network policy and MCP. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [mathieu-benoit/sbx-entire](https://github.com/mathieu-benoit/sbx-entire) — Mixin adding the Entire CLI and skills. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [Mengsreang-Chhoeung/docker-sandbox-crash-course](https://github.com/Mengsreang-Chhoeung/docker-sandbox-crash-course) — Free one-hour crash course. _Maturity: 1⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [mikegcoleman/sbx-custom-reg](https://github.com/mikegcoleman/sbx-custom-reg) — Run agents with custom tools pulled from your own registry. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [mooserini/agent-sandbox-mailbox](https://github.com/mooserini/agent-sandbox-mailbox) — A sandbox used as a file mailbox between independent agents. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [N-Harish/agentic-docker-builder-harness](https://github.com/N-Harish/agentic-docker-builder-harness) — Streamlit app that runs an agent in a sandbox to containerize a Git repo. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [neoighodaro/lid](https://github.com/neoighodaro/lid) — Declarative sandboxed agents with Docker Sandboxes or Nono. _Maturity: 1⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [njg4ne/sbx-pi-js2-kit](https://github.com/njg4ne/sbx-pi-js2-kit) — Pi agent against Jetstream2 LLM inference. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [NPI-TRUE/husk](https://github.com/NPI-TRUE/husk) — Interactive wrapper with per-project configs, allowlists and skills. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [oljungde/own-sbx-devbox](https://github.com/oljungde/own-sbx-devbox) — One sandbox for many projects, with global agents, skills and commands. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [proxy0x/sbx-claude-kit](https://github.com/proxy0x/sbx-claude-kit) — Central plugin and skill kit for Claude sandboxes. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [pyropix/docker-sbx-kits-custom](https://github.com/pyropix/docker-sbx-kits-custom) — Custom kits and helper scripts. _Maturity: 1⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [rb81/sbx-wrapper](https://github.com/rb81/sbx-wrapper) — Bash script for running OpenCode or Copilot in sandboxes (macOS). _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [RoshanDev/sbx-claude-tokyo](https://github.com/RoshanDev/sbx-claude-tokyo) — WSL2 setup notes for a Claude sandbox with noVNC (Chinese). _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [s0ders/docker-sbx-claude-rtk](https://github.com/s0ders/docker-sbx-claude-rtk) — Claude Code sandbox with RTK preinstalled. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [sbasu107/docker-sandbox-local-qwen](https://github.com/sbasu107/docker-sandbox-local-qwen) — Local Qwen agent that writes and runs code in a sandbox. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [seanh/claude-agent-mixin](https://github.com/seanh/claude-agent-mixin) — Lets third-party agents use a Claude subscription via the Claude Agent SDK. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [SebastianKuehnau/vaadin-claude-sandbox](https://github.com/SebastianKuehnau/vaadin-claude-sandbox) — Kit for Vaadin development with Claude Code. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [shaqaruden/agent-sbx](https://github.com/shaqaruden/agent-sbx) — Rust wrapper for Claude, Codex, Pi and Copilot. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [shelajev/acr-sbx-kit](https://github.com/shelajev/acr-sbx-kit) — Mixin installing Agentic Context Registry. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [shelajev/fx-sbx-kit](https://github.com/shelajev/fx-sbx-kit) — Kit for the fx coding agent with Vercel OAuth. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [shelajev/hermes-sbx-kits](https://github.com/shelajev/hermes-sbx-kits) — Hermes agent kits, including a Telegram setup. _Maturity: 3⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [shelajev/omp-sbx-kit](https://github.com/shelajev/omp-sbx-kit) — omp (oh-my-pi) with OpenRouter. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [simbados/sandbox-templates](https://github.com/simbados/sandbox-templates) — Shell and agent base templates with an `sbx-up` script. _Maturity: 1⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [simonferquel-clanker/pi-agent-mcp-kit](https://github.com/simonferquel-clanker/pi-agent-mcp-kit) — Pi kit that self-registers an MCP gateway. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [slurpyb/sbx-agent](https://github.com/slurpyb/sbx-agent) — Claude Code plugin that teaches Claude to use `sbx`. _Maturity: 1⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [smith-wiki/docker-sandbox-kits](https://github.com/smith-wiki/docker-sandbox-kits) — Wiki-style notes on the kit spec. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [snowfoxHQ/arsenal-builder](https://github.com/snowfoxHQ/arsenal-builder) — Agent skill that runs tests in a sandbox while the host judges results (Chinese). _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [soulbah/agent-workspace](https://github.com/soulbah/agent-workspace) — Orca bots and skills for platform engineering, using isolated sbx workers. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [Synthx/docker-sandbox-kit](https://github.com/Synthx/docker-sandbox-kit) — Claude Code mixin with tools and agent configuration. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [thomd/sbx-kits](https://github.com/thomd/sbx-kits) — Reusable development-environment mixins. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [tobby-lie/claude-sbx](https://github.com/tobby-lie/claude-sbx) — Claude Code in a sandbox with an egress allowlist. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [tungpun/sbx-pi.dev](https://github.com/tungpun/sbx-pi.dev) — Pi as a first-class sandbox agent. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [uozuAho/soc](https://github.com/uozuAho/soc) — Wrapper for sandboxed OpenCode with OpenRouter. _Maturity: 1⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [Warfront1/webtop-docker-sbx](https://github.com/Warfront1/webtop-docker-sbx) — Disposable browser-accessible Linux desktop in a sandbox. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [watanabe3tipapa/docker-sandboxes-tutorial](https://github.com/watanabe3tipapa/docker-sandboxes-tutorial) — Japanese-language tutorial built with Quarto. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [wmeints/omp-agent-kit](https://github.com/wmeints/omp-agent-kit) — oh-my-pi with local models. _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [ypxing/sbx-agent-kits](https://github.com/ypxing/sbx-agent-kits) — Stackable kits for Claude Code, Codex, Copilot, Pi and Cursor. _Maturity: 0⭐. Security: proxy. Added 2026-12-24, unreviewed._
- [zaubermaerchen/sbx-kits](https://github.com/zaubermaerchen/sbx-kits) — Personal v3 mixin kits (Japanese). _Maturity: 0⭐. Security: n/a. Added 2026-12-24, unreviewed._
- [ajeetraina/find-sbxenv-yaml](https://github.com/ajeetraina/find-sbxenv-yaml) — Curated index of public repos that commit an `sbxenv.yaml`, with a regenerate script. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [aivatoglou/opencode-session-backup](https://github.com/aivatoglou/opencode-session-backup) — Hourly backups of opencode sessions and config for sbx users, with retention and one-prompt restore. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [alonbaron/harness](https://github.com/alonbaron/harness) — Runs a Claude Code build loop unattended in sandbox microVMs, with cost/time caps and a run ledger. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [arquizade/sbx-kit](https://github.com/arquizade/sbx-kit) — Create a sandbox with your dev tools installed, usable from a browser or the terminal. _Maturity: 2⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [beardedtim/local-loop](https://github.com/beardedtim/local-loop) — sbx-backed sandboxes for agentic loop engineering. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [ChloeQuignot/ai-pi-kit](https://github.com/ChloeQuignot/ai-pi-kit) — Kit for the Pi coding agent. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [ChrisLasar/pi-sandbox-dev-workflow](https://github.com/ChrisLasar/pi-sandbox-dev-workflow) — Agentic workflow with Pi in sbx sandboxes (German). _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [conoscenza-no/sbx](https://github.com/conoscenza-no/sbx) — Collection of sbx kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [craigbojko/sbx-workbench](https://github.com/craigbojko/sbx-workbench) — Claude Code in a sandbox with your own plugins, skills, settings, memory and MCP servers. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [Cu1ii/sbx-configuration](https://github.com/Cu1ii/sbx-configuration) — Layered `sbxenv` configs: shared base, main sandboxes and capability mixins (Chinese). _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [dblock247/sbx-kit-claude](https://github.com/dblock247/sbx-kit-claude) — v3 workload kit with Claude Code, the Ponytail plugin, and Node.js/.NET tooling. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [dblock247/sbx-kit-pi](https://github.com/dblock247/sbx-kit-pi) — Kit for Pi with MQTT Agents and default extensions (subagents, web access, intercom). _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [deliciosoradha/jayah-sbx-kit](https://github.com/deliciosoradha/jayah-sbx-kit) — v3 mixin packaging fail-closed verification skills. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [dinhkim/my-sbx-kit](https://github.com/dinhkim/my-sbx-kit) — Personal sandbox kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [dwarakaprasad/agent-sandbox](https://github.com/dwarakaprasad/agent-sandbox) — Create Claude Code sandboxes from a reusable profile without real credentials inside. _Maturity: 0⭐. Security: proxy. Added 2027-01-02, unreviewed._
- [fivemk/sbx-kits](https://github.com/fivemk/sbx-kits) — v3 t3shell workload kit with T3 Code dependencies, plus mixins. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [freecoder/sbx-maki-rust-template](https://github.com/freecoder/sbx-maki-rust-template) — Project template based on sbx-maki-rust. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [gene1wood/claude-playwright](https://github.com/gene1wood/claude-playwright) — Template extending `claude-code` with Playwright and Chromium for in-sandbox browser access. _Maturity: 1⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [gleison-touch/touch-sbx](https://github.com/gleison-touch/touch-sbx) — Claude Code sandbox with Java 8, Maven, Chromium and Jira/Gerrit/Confluence MCPs, with Nexus access that doesn't expose the password (Portuguese). _Maturity: 0⭐. Security: proxy. Added 2027-01-02, unreviewed._
- [hakon-engelbrecht-ls/sbx-rex](https://github.com/hakon-engelbrecht-ls/sbx-rex) — Drops you into the sandbox that belongs to the current checkout. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [harshG775/docker-sandbox-kits](https://github.com/harshG775/docker-sandbox-kits) — Opt-in kits, starting with a v3 mixin for the Blood language toolchain. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [hastimal/docker-openclaw-computer-access-lab](https://github.com/hastimal/docker-openclaw-computer-access-lab) — Security lab comparing containers, local and cloud sandboxes and DHI for OpenClaw agents. _Maturity: 1⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [hermesdt/sbx-agy](https://github.com/hermesdt/sbx-agy) — Minimal v3 workload kit for Google Antigravity CLI (agy) with proxy-managed Google OAuth. _Maturity: 0⭐. Security: proxy. Added 2027-01-02, unreviewed._
- [holygrolli/orca-sbx](https://github.com/holygrolli/orca-sbx) — Orca plugin that launches a sandbox per workspace, Pi-first with selectable kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [hugoazevedo-docker/sbx-kit-reference](https://github.com/hugoazevedo-docker/sbx-kit-reference) — Reference kits for DevOps CLIs, .NET SDK, Gradle, Java JDK and Maven. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [HunGarY692571499/agent-harness-docker-computer](https://github.com/HunGarY692571499/agent-harness-docker-computer) — Agent harness with an sbx microVM and a desktop-like web UI (MVP skeleton). _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [inematds/novo-docker](https://github.com/inematds/novo-docker) — Kit and guide to running your AI agent in a sandbox (PT/EN/ES). _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [jdewinne/coder-sbx](https://github.com/jdewinne/coder-sbx) — Sandbox environment running Coder on a single-node k0s cluster. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [JLugagne/perithek](https://github.com/JLugagne/perithek) — sbx wrapper with live network approvals, secrets, folder mounts and instant VM shell. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [jorgepvenegas/pocket-agent](https://github.com/jorgepvenegas/pocket-agent) — Autonomous Pi agents in sandbox microVMs with a mobile-first PWA and Rex remote access. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [josephthf/sbx-harness-kits](https://github.com/josephthf/sbx-harness-kits) — More agent harnesses packaged as sbx kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [kaathewise/pi-sandbox](https://github.com/kaathewise/pi-sandbox) — Lean setup for Pi in sandboxes with Herdr-based subagents. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [mijohansen/sbxkits](https://github.com/mijohansen/sbxkits) — Collection of sbx kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [miran248/multica-sandbox](https://github.com/miran248/multica-sandbox) — One sandbox per run with Pi inside: launcher, pinned harness image, specs and ADRs. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [mumez/st-sbx-kit](https://github.com/mumez/st-sbx-kit) — Run st in a sandbox. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [ngyuki-sandbox/docker-sbx](https://github.com/ngyuki-sandbox/docker-sbx) — Hands-on notes verifying sbx behaviour (Japanese). _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [ngyuki/sbx-claude-channel](https://github.com/ngyuki/sbx-claude-channel) — stdio MCP server letting host Claude Code message an interactive Claude Code inside a sandbox. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [Nikcio-labs/sandy](https://github.com/Nikcio-labs/sandy) — Desktop app for Docker Sandboxes. _Maturity: 5⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [nimeji/sbx-templates](https://github.com/nimeji/sbx-templates) — Claude and Codex template Dockerfiles with a build script. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [oskarskog/pi-sbx](https://github.com/oskarskog/pi-sbx) — Template and agent kit for the Pi coding agent. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [p-hebert/sbx-tools](https://github.com/p-hebert/sbx-tools) — Host-controlled CLI for agent sandboxes: creation, optional T3 Code UI, Git transfer and agent config. _Maturity: 1⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [pawelbbdrozd/sbx-kits](https://github.com/pawelbbdrozd/sbx-kits) — Collection of sbx kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [qw3r/pi-sbx-kit](https://github.com/qw3r/pi-sbx-kit) — Kit based on `sbx/shell` with Node.js for pi-sbx. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [rna2take/SbxMenu](https://github.com/rna2take/SbxMenu) — macOS menu-bar app to approve sandbox network requests and temporary AWS credentials via MCP (Japanese). _Maturity: 0⭐. Security: proxy. Added 2027-01-02, unreviewed._
- [sahmadrizwan-blip/ple-pe-harness](https://github.com/sahmadrizwan-blip/ple-pe-harness) — Physical-Engineering Last Exam benchmark harness with sbx runners. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [seanh/opencode-state](https://github.com/seanh/opencode-state) — Mixin that keeps OpenCode state in a volume so it survives sandbox removal. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [shelajev/ibm-bob-sbx-kit](https://github.com/shelajev/ibm-bob-sbx-kit) — Community kit to run IBM Bob Shell on a local project. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [siba-dev/warden](https://github.com/siba-dev/warden) — Terminal UI to launch and manage agent sandboxes from saved profiles. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [sidequestboy/sbx-kit-pi-deepseek](https://github.com/sidequestboy/sbx-kit-pi-deepseek) — Kit for Pi running DeepSeek. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [sk-shiven/Project_Ironcage](https://github.com/sk-shiven/Project_Ironcage) — AI governance and red-team harness built on sbx. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [Teko012/docker-sbx-kits](https://github.com/Teko012/docker-sbx-kits) — Collection of sbx kits. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [tomhoad/pi-sbx](https://github.com/tomhoad/pi-sbx) — Sandbox for Pi built on sbx. _Maturity: 1⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [ton-An/my-sbx-setup](https://github.com/ton-An/my-sbx-setup) — Experimental personal sbx setup. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [tosun-si/gcp-sandbox-kits](https://github.com/tosun-si/gcp-sandbox-kits) — Kits plus a host-side token broker for BigQuery and GCS without long-lived credentials in the microVM. _Maturity: 2⭐. Security: proxy. Added 2027-01-02, unreviewed._
- [tutros/lathe](https://github.com/tutros/lathe) — Software factory handing issues to agents in sandboxes, reviewing their work and opening PRs. Built on sbxm. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [zubtsov/docker-sbx-my-pi](https://github.com/zubtsov/docker-sbx-my-pi) — Minimal v3 kit (kind: set) for Pi based on `sbx/pi`. _Maturity: 1⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [zubtsov/docker-sbx-pi-web](https://github.com/zubtsov/docker-sbx-pi-web) — v3 mixin that pre-installs @agegr/pi-web in a Pi sandbox. _Maturity: 0⭐. Security: n/a. Added 2027-01-02, unreviewed._
- [wildcircuits/sbx-config](https://github.com/wildcircuits/sbx-config) — Docker sandbox (sbx) config for OpenCode with local LiteLLM and SearXNG; credentials kept on the host and injected via the sbx credential proxy. _Maturity: 0⭐, no releases. Security: proxy. Auto-added 2027-01-02, unreviewed._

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

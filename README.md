<div align="center">
  <img src="assets/hero-banner.svg" alt="Athena — a portable operating profile for AI agents" width="900">

  # Athena
  **A portable operating profile for AI agents.**

  [Quick start](#quick-start) · [Architecture](#how-it-works) · [Extensions](#optional-extensions) · [Validation](#validation) · [File map](#file-map)

  `Standalone template` · `Python 3.11+` · `Offline generation` · `Development preview`
</div>

<details>
<summary><b>Contents</b></summary>

- [The core idea](#the-core-idea)
- [Why Athena exists](#why-athena-exists)
- [What you get](#what-you-get)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Optional extensions](#optional-extensions)
- [Validation](#validation)
- [FAQ](#faq)
- [File map](#file-map)
- [Lineage and status](#lineage-and-status)

</details>

## The core idea

Athena is a reusable template for giving an AI agent a consistent identity, a private workspace, and an explicit way to recover its work across sessions. The host provides the model, execution tools and permissions; Athena provides the operating profile.

> The template is shared. Each generated instance is private.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## Why Athena exists

A conversation can end while an objective is still active. Without an explicit source of current state, an agent may repeat work, inherit the wrong context, or mistake a remembered claim for reality. Athena gives each instance a durable place to record what is known, what remains open, what is allowed, and how to verify it.

It is not an agent runtime, a model, a memory database, or a guarantee of autonomous behavior. It is a set of files, procedures and a generator that a compatible host can use.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## What you get

| Layer | Purpose |
|---|---|
| Identity | Role, values, operator preferences, and hard limits |
| Continuity | Current verified state, open work, memory boundary, reusable corrections |
| Bootstrap | Establish a new instance or stage adoption of an existing agent |
| Workflow library | Continuity, handoff, delegation, memory consent, reasoning and failure recovery |
| Structural contracts | Canonical Lua graph, JSON Schema, generated binding, subset validator |
| Host layouts | Generic, Agent Zero, Hermes, and OpenClaw |

<p align="right"><a href="#athena">↑ Back to top</a></p>

## Quick start

Requires Python 3.11+ for generation. No package installation, credentials or network access is required after obtaining the repository.

```sh
git clone https://github.com/bitwikiorg/athena.git
cd athena
python3 -IB athena.py generic ../my-athena
python3 -IB core/tools/schema_validate.py ../my-athena
```

Point your agent's workspace at the generated path and give it the startup instruction: **Read AGENTS.md in this workspace and follow its boot sequence.** The destination must be new and outside the template repository.

| Host argument | Generated layout / activation |
|---|---|
| `generic` | Standard workspace; supply `AGENTS.md` as startup instructions if needed. |
| `agent-zero` | Workspace and `.a0proj/project.json`; generate in the runtime's projects directory and select the project. |
| `hermes` | Profile-level `SOUL.md` pointing to `workspace/`; generate in the final profile location and select it. |
| `openclaw` | Workspace files; point the host's workspace setting at the output. |

For an existing agent, use a separate staging workspace instead:

```sh
python3 -IB athena.py generic ../athena-staging --assimilate
```

`INIT.md` guides read-only inspection, mapping and approved reconciliation. It never directs the generator to overwrite the source workspace. The operator decides when to switch the host.

> [!IMPORTANT]
> Layout generation is tested offline. Live compatibility, bootstrap behavior and restart/resume must be verified in the actual host before claiming support. Do not commit initialized workspaces or credentials.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## How it works

```mermaid
flowchart LR
    H[Host: model and permissions] --> A[AGENTS.md]
    A --> B{First boot?}
    B -->|New| C[Bootstrap]
    B -->|Existing agent| D[Staged assimilation]
    B -->|Initialized| E[Recover state]
    C --> E
    D --> E
    E --> F[Work within scope]
    F --> G[Verify and record]
    G --> E
```

`AGENTS.md` routes the agent to identity, state, tasks and warnings. The workflow library provides reusable procedures. The Lua graph describes the state architecture; the instance `BINDING.json` records its layout and declarations. The Python validator checks selected binding and filesystem invariants, not the entire graph or factual contents.

A new instance completes `BOOTSTRAP.md` with operator consent, records its completion marker, and removes the finished bootstrap from disk and any host injection list. Optional `BOOTSTRAP-EXTENDED.md` establishes a deeper operating contract. An assimilation instance uses `INIT.md` instead.

See [architecture and lifecycle](docs/architecture.md) for state ownership, bootstrap markers and verification boundaries.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## Optional extensions

Athena does not bundle, install, fetch, configure or require either external MCP server. An agent may obtain an independent tool from its canonical repository when needed and authorized; follow the upstream documentation and verify the actual host integration.

| Extension | Purpose |
|---|---|
| [Thinking Tool](https://github.com/bitwikiorg/simple_thinking_tool) | Structured reasoning checkpoints and journal |
| [Context Tracker](https://github.com/bitwikiorg/context_tracker) | Thread-scoped working notes and continuity |
| Heartbeat | Periodic checks with a separate host scheduler and probe |
| Missions | Strategic priorities above the active task queue |
| Prompt include | Explicit file injection for hosts that need it |

See [`core/EXTENDING.md`](core/EXTENDING.md). No optional capability is enabled by the generator.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## Validation

```sh
python3 -IB tests/test_profile.py
```

The tests exercise offline layouts, new-destination safety, instance isolation, bootstrap markers, and validator failure cases. The Lua dump test requires a Lua interpreter and skips when unavailable. To establish actual host support, run the [live acceptance checks](docs/architecture.md#live-acceptance).

See [audit notes](docs/audit.md) for changes and remaining limitations.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## FAQ

<details>
<summary>Is Athena a single shared agent?</summary>

No. Athena is a template. Each generated workspace has a distinct binding and private state.
</details>

<details>
<summary>Does Athena automatically remember or act?</summary>

No. Continuity requires the host to load and update files within the operator's authorization. A memory store, scheduler or external tool is an optional integration, not an inherent capability.
</details>

<details>
<summary>Do I need Thinking Tool or Context Tracker?</summary>

No. The core works independently. Obtain either upstream project separately only when needed.
</details>

<details>
<summary>Can I migrate an existing agent?</summary>

Yes, by generating a new staging workspace with `--assimilate`. Reconcile approved information into it without altering the original.
</details>

<p align="right"><a href="#athena">↑ Back to top</a></p>

## File map

```text
athena/
├── README.md
├── athena.py
├── assets/
│   └── hero-banner.svg
├── docs/
│   ├── architecture.md
│   └── audit.md
├── core/
│   ├── AGENTS.md, IDENTITY.md, SOUL.md, USER.md, WARNING.md
│   ├── STATE.md, TODO.md, MEMORY.md, LEARNINGS.md
│   ├── BOOTSTRAP.md, BOOTSTRAP-EXTENDED.md, INIT.md
│   ├── EXTENDING.md, BINDING.schema.json
│   ├── library/                 # Index + six workflow cards + source map
│   ├── schema/SCHEMA.lua
│   └── tools/                   # Lua dump and Python validator
└── tests/test_profile.py
```

Generated instances contain `BINDING.json`; the public template does not.

<p align="right"><a href="#athena">↑ Back to top</a></p>

## Lineage and status

Athena is the successor to [a0-claw](https://github.com/bitwikiorg/a0-claw), extending its Agent Zero identity and bootstrap approach into a portable, file-based profile. Related work: [Continuity](https://github.com/bitwikiorg/continuity) and [INIT.md](https://github.com/bitwikiorg/init.md).

**Development preview.** Live runtime acceptance is not certified. Repository licensing has not yet been selected; upstream projects retain their own licensing terms. No license is implied by public availability.

<p align="right"><a href="#athena">↑ Back to top</a></p>

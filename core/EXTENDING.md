# Extending Athena

Athena is a baseline, not a ceiling. External MCP tools are optional and live in their own upstream repositories. Other optional layers are local, host-dependent conventions. Read the upstream README before installing; do not trust the repo name to describe its behavior.

## Core layers shipped here

| Layer | What it gives | Where |
| --- | --- | --- |
| Workspace contract | Boot order, authorization, evidence labels, handoff | `AGENTS.md` |
| State ontology | Typed state files, precedence, invariants | `schema/SCHEMA.lua` |
| Binding contract | Machine-checkable node/tier/bootstrap declaration | `BINDING.schema.json` |
| Bootstrap | Stage 1 identity, stage 2 operational contract | `BOOTSTRAP.md`, `BOOTSTRAP-EXTENDED.md` |
| Assimilation | Stage manual adoption without modifying the existing workspace | `INIT.md` |
| Workflow library | Manual procedures for continuity, delegation, recovery | `library/INDEX.md` |
| Validator | Checks selected binding and filesystem invariants; no full graph or frontmatter validation | `tools/schema_validate.py` |

## Optional MCP layers

Two independently maintained MCP servers can extend the loop. Athena does not bundle, fetch, install, configure, or require them. When needed and authorized, consult the canonical upstream repository and follow its documented installation and host registration instructions, or use a verified existing installation. Record a capability as enabled only after the actual host can use it.

| Server | Role | Repo |
| --- | --- | --- |
| `simple_thinking_tool` | Named reasoning checkpoints and a journal | https://github.com/bitwikiorg/simple_thinking_tool |
| `context_tracker` | One working note per thread, Git-revised, branchable | https://github.com/bitwikiorg/context_tracker |

**License boundary:** Check the applicable upstream license and terms before use. Keep tool installations, runtime state and credentials outside the Athena template.

## Upstream repos worth reading

| Repo | Reader value |
| --- | --- |
| https://github.com/bitwikiorg/continuity | Full tier system, nested state packs, `BINDING.schema.json`, hooks, memory schema. Athena's schema is a compressed descendant. |
| https://github.com/bitwikiorg/init.md | Six-stage target initialization protocol and five templates. Athena's `INIT.md` is a compressed agent-target variant. |

## Optional capability slots

These are **slots**, not files. Enable one only if the host provides the executor and probe it requires.

### Heartbeat

A proactive check loop. Needs a scheduler, a wake context, quiet hours, and an ack token such as `HEARTBEAT_OK`. Without a host executor and a probe it is a slogan, not a mechanism.

### Missions

A strategic layer above `TODO.md`. Only worth adding when the instance routinely has more than one active objective. Otherwise `TODO.md` is enough.

### Prompt include

Some hosts inject files by list (`AGENTS.promptinclude.md`). Harness-dependent. A native file-loading host does not need it.

## Composing without breaking the contract

- A child workspace or project may extend Athena, not weaken it. Parent invariants bind children.
- `schema/SCHEMA.lua` remains the canonical graph. Add nodes and patterns; do not redefine the ontology.
- `BINDING.schema.json` must keep the required shape. Extensions go in `optional_capabilities` or new node declarations.
- Run `python3 -IB tools/schema_validate.py` after any schema or state change.

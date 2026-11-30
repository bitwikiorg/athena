# Architecture and lifecycle

Athena is a template for a private operating profile. The model and permissions live in the host; the profile describes how to recover and update durable records.

## State ownership

| Record | Owns | Write boundary |
|---|---|---|
| `IDENTITY.md`, `SOUL.md`, `USER.md` | Identity, values, operator preferences | Explicit approval |
| `WARNING.md` | Hard limits | Explicit approval |
| `STATE.md` | Current verified facts | Evidence and scoped authority |
| `TODO.md` | Open work | Observable finish condition |
| `MEMORY.md` | Memory boundary | Explicit consent for persistent memory changes |
| `LEARNINGS.md` | Reusable corrections | Evidence and approval |
| `library/` | Procedures | Curated reference, not current facts |

State records answer what is true now. History answers what happened. Library records answer what is known or reusable. Do not keep two competing current owners for the same claim.

## Bootstrap and assimilation

| Mode | Initial checklist | Completion marker |
|---|---|---|
| New instance | `BOOTSTRAP.md` | `BOOTSTRAP-COMPLETE.md` |
| Optional operational contract | `BOOTSTRAP-EXTENDED.md` | `BOOTSTRAP-EXTENDED-COMPLETE.md` |
| Staged adoption | `INIT.md` | `INIT-COMPLETE.md` |

With approval, the agent writes and verifies the marker before removing the corresponding checklist from disk and the host's injection list. The validator reports stale checklists, missing checklist/marker pairs and out-of-order completion. No Python process automatically conducts a conversation or deletes these files.

## Structural contract

`core/schema/SCHEMA.lua` declares the canonical graph, ontology, precedence, evidence states and invariants. `core/BINDING.schema.json` describes the generated instance contract. The standalone Python validator checks selected structure, required and protected declarations, relative paths and bootstrap markers. It does not evaluate factual truth, implement all graph invariants or enforce host permissions.

## Live acceptance

1. Generate one new workspace and configure the real host to use it.
2. Start a fresh session. Confirm the absolute workspace path read and an empty task queue.
3. Complete stage one with the operator. Confirm its marker and removal from the workspace and any injection list. Run `python3 -IB core/tools/schema_validate.py <workspace>` from the template repository, substituting the real path.
4. Record one harmless pending item with approval. Start another session and confirm recovery of that item. Generate a second instance and confirm that it cannot recover the first instance's item from its own files.
5. For any separately enabled extension, verify execution through the actual host and inspect isolation and permission boundaries.

A passing offline test is not evidence of a successful live host deployment. Record the host version, configuration, steps, and observed results before declaring support.

[Back to README](../README.md)

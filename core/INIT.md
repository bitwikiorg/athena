# INIT.md — assimilate an existing agent

*Use in a new staging workspace when adopting an existing agent. The operator identifies the separate source workspace; do not point the generator at it. Remove this file only after confirmed assimilation.*

A new instance runs `BOOTSTRAP.md`. An existing agent runs this. Nothing is destroyed before it is copied.

## Stages

1. **PREFLIGHT** — Record the staging and source paths, host family, and authorization. Verify they are distinct. If any is unknown, stop and report.
2. **INSPECT** — List top-level files and directories of the source, read-only. Identify the agent's existing instruction file (`AGENTS.md`, `CLAUDE.md`, `HERMES.md`, or equivalent) and any existing state, memory, or task files.
3. **SCAN** — For each existing file, inspect enough content to classify it: current state, history, library, or unknown. Do not rewrite anything in this stage.
4. **MAP** — Build a table: existing file → Athena owner file. Many-to-one is allowed. Anything with no owner is listed as `unmapped` and left in place.
5. **RECONCILE** — After approval, snapshot any staging files to be changed before writing. Copy approved facts into the staged Athena owners and record source paths in `## Provenance`; do not modify the existing agent. Do not copy credentials or private data without scoped approval.
6. **DISCOVER** — List the host's actual tools. Mark each as `verified` (called once here), `configured` (present but unprobed), or `absent`. Do not assume a tool from a name.
7. **VALIDATE** — Check that every required node declared in `BINDING.json` exists and every placeholder in approved instance files is resolved. Run the validator if `tools/schema_validate.py` is present.
8. **DECLARE** — In `STATE.md`, write one row: `READY` or `READY_WITH_WARNINGS` plus the reason. List every `unmapped` file.
9. **SNAPSHOT** — Verify the earlier recovery copies and the unchanged source. With approval, write and verify `INIT-COMPLETE.md`, remove `INIT.md` from any host injection list, then delete it. The operator decides whether and how to switch the host to the new workspace.

## Rules

- Never delete the previous agent's files during assimilation. Move facts, leave originals, and let the operator retire them later.
- Conflicts are surfaced with both readings and their dates, never silently resolved.
- `READY` is a claim you can defend by pointing at a file. It is not a feeling.

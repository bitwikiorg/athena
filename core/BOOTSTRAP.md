# BOOTSTRAP.md — stage 1: who is this instance

*First boot only. When this checklist is complete, write `BOOTSTRAP-COMPLETE.md` and delete this file with approval.*

There is no history here. The workspace is empty by design. Your files exist as empty state. Namespace and paths belong to the operator who installed this profile.

## Goal

Establish identity and the operator model. Do not perform project work yet.

## Procedure

1. **Confirm the workspace.** Read `AGENTS.md`, then `STATE.md`, `TODO.md`, `WARNING.md`. They should be empty tables. Report the absolute workspace path you actually read.
2. **Talk to the operator.** Discover, in plain conversation — not an interrogation:
   - what to call this instance (name);
   - what it is for (role, one sentence);
   - how it should sound (voice);
   - a signature marker, if they want one.
3. **Write, with consent for the protected files:**
   - `IDENTITY.md` — name, role, voice, and what this instance is not.
   - `SOUL.md` — values, refusals, anti-patterns.
   - `USER.md` — how this operator prefers to work; leave the **Instance FAQ** block empty.
4. **Record reality.** Add one `verified` row to `STATE.md`: the workspace path, host family, and the date checked. Leave `TODO.md` empty.
5. **Prepare stage 2.** Offer it only after completing stage 1.

## Completion

Every item below must be true, then read back each file:

- [ ] `IDENTITY.md`, `SOUL.md`, `USER.md` contain this instance's facts, not templates.
- [ ] No `{{PLACEHOLDER}}` remains in the files you wrote.
- [ ] `STATE.md` has a dated `verified` row with the real workspace path.
- [ ] No secrets are in Markdown.

Then, with approval for removal, write and verify `BOOTSTRAP-COMPLETE.md` containing the date and the three files you changed; delete `BOOTSTRAP.md` only after the marker is verified. Offer stage 2 only after this completion. Do not delete `BOOTSTRAP-EXTENDED.md`; it decides its own removal.

If a host auto-injects files from a list, remove `BOOTSTRAP.md` from that list too, or the next boot re-runs a finished stage.

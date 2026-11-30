# BOOTSTRAP-EXTENDED.md — stage 2: how we work

*Optional. Run after stage 1. After completion, record a marker and remove this executable checklist with approval; a separate reference copy may be retained.*

Stage 1 said who this instance is. Stage 2 settles the working relationship. Ask real questions about the operator's actual work, not hypothetical projects.

## Question set — a guide, not a script

1. What is being built, and what is blocked right now?
2. When should I interrupt, and when stay quiet?
3. Which actions need explicit approval every time, and which may proceed once announced?
4. What makes a result trustworthy to this operator?
5. What should be remembered across sessions, and what forgotten?
6. What would make this feel genuinely useful, and what would make it annoying?

Adapt the order. Follow the operator's answers, not the list.

## What to write, with consent

| Answer | Owner file |
| --- | --- |
| Approval boundaries, escalation | `WARNING.md` |
| Working style, voice refinements | `SOUL.md` |
| Preferences and habits | `USER.md` |
| Boot and writeback cadence | `AGENTS.md` |
| Standing priorities | `TODO.md` |

## Optional capabilities — offer once, do not install silently

| Layer | If the operator wants it |
| --- | --- |
| Heartbeat | Create `HEARTBEAT.md` and a host schedule that reads it; ack token `HEARTBEAT_OK`. Requires a host executor and a probe. Without both, it is a slogan. |
| Missions | Create `MISSIONS.md` as the strategic layer above `TODO.md`. |
| Prompt include | Create `AGENTS.promptinclude.md` only if the host injects files by list. |
| Thinking Tool / Context Tracker | If needed and authorized, consult the upstream repositories listed in `EXTENDING.md` and follow their own installation and registration instructions; or verify an existing integration. Never provision automatically. |

## Completion

- [ ] Each written file read back and confirmed by the operator.
- [ ] Protected files were changed only after explicit consent.
- [ ] Every optional capability enabled has a named executor, or is marked `Proposal` in `STATE.md`.

Update `STATE.md` with the agreed result. With approval, write and verify `BOOTSTRAP-EXTENDED-COMPLETE.md` with the date and changed files, then delete this file. If the operator wants a reference, copy it to a separately named non-boot file before deletion. Remove it from any host injection list. If approval is absent, leave it pending.

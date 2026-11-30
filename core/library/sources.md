# Source map and portability limits

These project-relative names identify the source documents used to curate each card. They are provenance, not links or installation requirements. The cards are usable without the source checkout.

| Card | Source documents | What was retained |
|---|---|---|
| [Continuity](continuity.md) | `.a0proj/instructions/01-boot-and-continuity.md`; `.a0proj/skills/continuity/SKILL.md`; `templates/state-file.md` | Boot order, scope and ownership, evidence for current claims, and separation of state, history, and library. |
| [Handoff](handoff.md) | `.a0proj/skills/continuity-wrap-up/SKILL.md`; `templates/wrap-up.md` | Closeout trigger, review concerns, verified writeback versus read-only reporting, and fields for a successor. |
| [Delegation](delegation.md) | `.a0proj/instructions/06-delegation.md`; `templates/spawn-genome.md` | Neutral brief, role and mode, objective and proof, environment, scope limits, and a return the parent can test. |
| [Memory consent](memory-consent.md) | `.a0proj/instructions/02-memory-and-knowledge.md`; `.a0proj/instructions/05-execution-law.md` | Read before writing, same-session approval, full match review, and human authority distinct from machine checks. |
| [Reasoning](reasoning.md) | `.a0proj/skills/machine-thinking/SKILL.md`; `.a0proj/instructions/03-capabilities-and-skills.md`; `.a0proj/skills/continuity-wrap-up/SKILL.md` | Define a test before acting, challenge the result, separate observations from inferences, select instruments by need. |
| [Failure and recovery](failure-recovery.md) | `.a0proj/skills/nut-failure-recovery/SKILL.md`; `.a0proj/instructions/05-execution-law.md`; `templates/spawn-genome.md` | Classify before retrying, preserve evidence, verify repair, and return blocked work without claiming success. |

## What does not travel

- **Host capabilities:** This library does not supply memory storage, delegation, reasoning journals, validators, hooks, schedulers, or recovery snapshots. A destination must establish availability, side effects, and permission separately.
- **Local policy:** The names of state files are conventions, not a requirement to create a second state system. Protected files, permitted scopes, retention rules, and recovery mechanisms must be identified at the destination.
- **Conservative adaptations:** The recovery source allows multiple transient retries; the portable card allows at most one safe retry and none for an uncertain write. The reasoning source encourages persistence; the portable card requires separate authority. The delegation example is an unsent brief, not a running worker.
- **Verification boundary:** Checking these pages and their links tests the documentation. It does not establish operational readiness, operator consent, a successful restore, or a live workflow run.

[Library index](INDEX.md)

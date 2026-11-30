# Hand off unfinished or completed work

Use for a real transfer of responsibility or a requested session close. “Finish the guide” names an artifact, not a session close. A handoff authorizes review, not cleanup, archival, or memory writes.

1. Name the scope and intended recipient role. Locate the owner and acceptance condition for each item being handed over.
2. Reopen each claimed output and check it against its condition. Separate what you observed from what another record reports. Keep failed checks and uninspected items visible.
3. Review the remaining work: stale state, completed tasks awaiting archival, proposed cleanup, misplaced files, and reusable lessons. Mark each applicable concern checked, pending, or skipped with a reason. Do not move, archive, or save anything merely to fill the form.
4. For any separately authorized update, verify the current revision, preserve recoverability, make the scoped change, and read it back. Otherwise report a read-only handoff. List any attempted but unverified write separately; never call it read-only or complete.
5. For each open item, give the next reader a starting source, one safe action, its success condition, and any approval still required. Permission does not travel with the handoff.

**Handoff form**

| Field | Fill with |
|---|---|
| Scope and status | Owning work area; `READ_ONLY`, `COMMITTED` (verified writeback, not necessarily a version-control commit), or `BLOCKED` |
| Verified | Result, source location, check, and observation |
| Written | Exact artifacts actually written and read back; say “none” when applicable |
| Worth retaining | Lesson and proposed owner; distinguish proposed from saved |
| Left open | Item, blocker, next owner role, first check, and what would settle it |

**Acceptance:** Someone without the prior conversation can repeat the checks and distinguish a finished deliverable from a pending state update. An optional closeout probe can classify supplied records, not authenticate them. [Source map](sources.md)

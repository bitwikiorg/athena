# Decide whether to change memory

Use when someone proposes remembering, correcting, or forgetting something beyond the present exchange. A document may own a fact; a memory entry points to it. Neither a past entry nor a retrieval score proves a fact is current.

| Request | First check | Gate before mutation |
|---|---|---|
| Save | Is the fact durable, supported, appropriate to retain, and not already owned elsewhere? Read related entries first. | Show the exact text, scope, and owner. Obtain explicit approval for that version in this session. |
| Correct | Compare the current entry with its authoritative source. Identify what would be superseded. | Show old and proposed text. Obtain approval for that specific replacement. Do not silently append a competing fact. |
| Delete or forget | Run the intended selection read-only. Inspect the complete set, not a capped preview. | Show every match with identifier, text, area, and timestamp to the authorized operator. Obtain confirmation of that exact list and the required recovery plan before deletion. |

If the set or wording changes, return to review. If a sensitive match cannot be displayed safely, stop; do not disclose it or proceed with a blind deletion. A preference mentioned in conversation, silence, approval from another agent, or consent from a previous session does not clear the gate.

After a permitted change, retrieve again. For replacement, check that the current version is the intended one. For deletion, verify the confirmed entries are absent and non-targets were preserved. Do not equate a failed search with successful deletion. If nothing qualifies, leave memory unchanged.

**Proposal form:** `Operation | Scope and owner | Evidence | Exact text or reviewed match set | Required approval | Verification method`.

**Optional:** A scoped memory store can perform retrieval and mutation. Without one, return the proposal in the current response. Do not create a substitute store or put the fact in another file to bypass consent. [Source map](sources.md)

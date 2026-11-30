# Specify a bounded delegation

Prepare this brief only when the task has one result another worker could judge without asking what “done” means. In solo mode, use it as a checklist and do not dispatch. Preparing a brief is not permission to send inputs.

1. Separate the result from the expected answer. Give raw, permitted source locations, not the parent's conclusion. Replace “confirm the index is complete” with “compare the index entries with the permitted file list; report omissions and extras.”
2. Name the smallest assignment with an observable pass or fail. If two results can fail independently, split the brief before dispatch.
3. Fill the form below. Omitted locations and actions are out of scope. If sending would exceed authority, return the unsent brief.
4. On return, check each verdict at its cited source against the original win condition. Keep an unresolved item unresolved. Agreement with the parent is not a test. A worker cannot grant the parent permission to repair a defect.

**Reusable brief** (illustrative, read-only):

```markdown
# Index coverage review
self.yml: {role: reviewer, mode: solo}
<logic><objective>Compare an index with its directory listing.</objective><proof>Every permitted document has a verdict with a source location.</proof></logic>
{"inputs":["index text","directory listing"],"outputs":["coverage table"],"permissions":["read supplied inputs"],"constraints":["no writes","no dispatch"]}
Context: Treat the index and listing as separate observations. Neither is presumed complete.
Boundary: Work alone. No further delegation or parallel workers. Stop at unreadable or unauthorized inputs.
Return: Item | verdict | repeatable source check. Include assumptions, absent sections and gap count. UNVERIFIED is valid.
```

**Optional:** A dispatch service is needed to send a brief to another agent, not to prepare or evaluate it. Team work requires a separate explicit mandate with roles, limits, communication boundary, and a common acceptance condition. [Source map](sources.md)

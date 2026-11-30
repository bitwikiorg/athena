# Recover without repeating an uncertain action

Use after an error, timeout, or result that does not meet the acceptance condition. First stop the failing sequence. Capture the attempted operation, expected result, observed error, and last verified output without exposing sensitive data. Preserve good partial evidence without calling the task complete.

| Observation | Safe next step |
|---|---|
| A read failed transiently | Check whether the source is available. If policy permits, retry once after a pause; stop if the same fault persists. |
| A write timed out | Read the target first. It may already have changed. If the outcome cannot be established, do not replay it. |
| Input is malformed or sources disagree | Inspect the original input and its revision. Surface contradictions; do not silently substitute a convenient value. |
| An interface or schema changed | Inspect the current contract. Propose a compatible repair; do not switch systems or change configuration without authority. |
| A calculation gives the wrong result | Reproduce it with the smallest safe case. Define the expected result before proposing a fix. |
| Permission is missing or a security boundary was crossed | Stop. Preserve a safe description of the evidence and escalate to the operator. No retry or workaround. |

After an authorized repair, rerun the original acceptance check on the intended target. A successful retry of a different operation is not proof of recovery. If the result is partial, name the remaining gap. Propose a reusable lesson only if evidence supports it; do not save it automatically.

**Return:** `Attempted` (operation and target); `Observed` (result and evidence); `Unknown` (effect not established); `Preserved` (valid outputs or recovery point); `Next` (safe check, owner, and any approval needed).

**Optional:** Logs and a test runner can help reproduce the failure. Without them, report the direct observation and the check that remains unavailable. [Source map](sources.md)

# Choose a check before drawing a conclusion

Use for a consequential choice, ambiguous request, failed test, or rejected draft. Start from the request and primary evidence, not the most recent answer.

1. State the deliverable and the condition that would make it acceptable. Identify the constraint that limits what may be tested. If an ambiguity changes safety or correctness, resolve that ambiguity first.
2. Separate the available observation from the claim it could support. Pick the smallest check that can distinguish plausible alternatives. For a disputed term, define it. For a count, enumerate the inputs. For a claim about an artifact, inspect the artifact rather than its description.
3. Try one counterexample that could change the outcome. Example: a link target can exist outside the library. Existence alone does not prove portability; check that the resolved target stays inside the library as well.
4. Perform the permitted check. Report its input, result, and limit. A test of a model establishes a result about that model, not a live deployment. After a rejected draft, return to the requirement that failed before generating a replacement.

| Verdict | Use when |
|---|---|
| Verified | Direct observation supports the stated claim under the stated conditions. |
| Documented | A named source says it; the underlying condition was not tested. |
| Inference | The conclusion follows from cited observations but was not itself observed. |
| Proposal | A future action or design is described; it is not implemented. |
| Unknown | The available evidence cannot distinguish the alternatives. |

**Return:** `Claim | Evidence or check | Verdict | Limitation`. Stop when the acceptance condition is tested or the missing observation is named.

**Optional:** A reasoning form can structure a review; a local computation can test a count or simulation; a concept map can clarify disputed meanings. A form is not evidence. Use no instrument that would persist notes contrary to scope. [Source map](sources.md)

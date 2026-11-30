# Athena preview audit

Reviewed the supplied `athena-framework-preview.zip` against the predecessor `bitwikiorg/a0-claw` and the requested standalone-template scope.

## Changes

| Finding | Resolution |
|---|---|
| Optional MCP provisioning coupled Athena to external tools | Removed the five provisioning files and `--with-mcp`; preserved upstream links only. |
| Assimilation risked using an existing destination | Generator now requires a new staging path outside the repository; source stays untouched. |
| Bootstrap markers and binding validation were incomplete | Added required/protected declarations, path/scope checks, stage pairing, missing-marker checks and regression coverage. |
| Documentation overstated automation or validation | Documented host prerequisites, operator consent, manual extension activation and validator scope. |
| Predecessor README referenced missing license and diagram | New README uses local assets, avoids inherited license claims, and separates template from private instances. |

## Verification

Local tests: nine passed; one Lua dump test skipped because no Lua interpreter was available. Test coverage includes four host layouts, offline generation, no external tool provisioning, no overwrite or state inheritance, assimilation markers, and malformed contracts. This is not a live integration test or an exhaustive security review.

## Open release gates

- Select a repository license; the predecessor's README mentioned MIT but its repository did not contain a license file.
- Run Lua dump test with an installed interpreter.
- Test live bootstrap and restart/resume in each intended host and verify actual integration behavior.
- Treat the validator as a dependency-free subset check, not a complete JSON Schema or Lua graph validator.

[Back to README](../README.md)

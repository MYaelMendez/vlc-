# Validation report

**TinyVLC916 specification v0.2 · checked 2026-12-05**

## Checks performed

| Check | Result |
| --- | --- |
| JSON Schema Draft 2020-12 self-check | Passed |
| Example project structural and cross-field validation | Passed |
| Positive/negative contract fixtures | 34/34 passed |
| JSON files parsed | 5 passed |
| Python validator syntax | Passed |
| Specification source-register references | 19 referenced identifiers resolve |
| Repository Markdown relative links | 50 resolved, including 6 heading anchors |
| Studio preparation response | Proposed status, null grant/revision, empty bindings and not_started execution preserved |
| Mermaid/code-fence balance | Passed |
| Independent architecture and handoff review | Completed; nullable draft metadata, finalization state, variant minimum-SDK isolation and Python environment instructions corrected |
| TinyLibVLC916 naming and dependency review | Proposed host-side adapter; feature-owned port and existing player ownership preserved in the documentation |

## Environment

- Python: 3.12.16
- jsonschema: 4.26.0
- Command from repository root: python3 docs/tiny916/validation/validate_contract.py --self-test
- Result detail: validation/contract-validation-results.json

## Repository-document check

The contract suite was rerun from the repository-root layout after the seed moved to docs/tiny916. All 34 fixtures passed. After adding the Studio handoff, all 50 relative links in the seed and the new root README entry resolve, including six heading anchors, and all five JSON files parse. The TinyLibVLC916 naming update rechecked those document links, JSON parsing, code fences and the 19 specification source-register references. The contract schema and validator are unchanged; their earlier fixture and Python syntax results are retained, not presented as a new native integration test. Existing upstream README links were outside this documentation-link check.

The Studio descriptor preserves the preparation tool's original structured response values. It has no attached execution authorization, source revision or bound capabilities. GitHub source evidence is recorded separately in STUDIO.md. This verifies a prepared document, not a connected or executing environment.

The pinned jsonschema package metadata requires Python 3.10 or later; the instructions match that floor. The tests here ran with Python 3.12.16. SHA256SUMS.txt inventories the documentation seed for content comparison; it is not a signature or proof of native execution.

## Meaning of these results

The package validates the declared shape and invariants of a portable project. It does not read actual media or establish identity, authority, provider availability, native security or playback correctness. The illustrative example deliberately has no bundled video and no verified source hash.

## Not executed

Android/Gradle/NDK builds, instrumentation tests, real-device playback, LibVLC or FFmpeg integration, render/AV-sync/thermal/performance tests, signed APK generation, deployment, publishing, and production security/license clearance remain engineering work. Repository documentation delivery is a separate effect recorded by the documentation branch, commit and pull request; it is not a native build or product release.

The specification's acceptance matrix and latency budgets are requirements, not observations. A source-level pin is not a tested or security-cleared binary.

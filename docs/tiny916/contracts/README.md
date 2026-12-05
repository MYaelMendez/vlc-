# Portable project contract

`project.schema.json` defines `tae.motion.v1`; the specification document version is separate. The included project is an **illustrative missing-media draft**, with fictional source metadata and no bundled media or execution receipt.

## Semantics

- The authoring canvas is 1080 × 1920 at 30/1 fps. Export profiles are `portrait-1080p30` (1080 × 1920) and `portrait-720p30` (720 × 1280), MP4/H.264/AAC. Profiles describe desired files; they do not assert that encoders are installed.
- Source and timeline times are integer **microseconds**, within JavaScript's safe-integer range. Source selections use `[inUs, outUs)`. Clip duration is `outUs − inUs`; its project end is `startUs + duration`. Native processing uses rational time conversions rather than floating-point frame accumulation. Source inspection must preserve the original timestamp/timebase data in the device asset record.
- Version 1 supports one ordered video track, hard cuts, and rate 1.0. Overlap is rejected. Gaps mean black video and silence; appending a clip does not shift previous clips implicitly. Project and source duration are capped at 24 hours for this contract.
- `contain` preserves the complete oriented picture. `cover` explicitly permits cropping; an omitted crop means centered cover. A crop rectangle refers to normalized displayed-image coordinates **after** orientation correction. Resolve the exact crop pixels and any rounding in the reviewed render plan.
- Captions are plain-text, ordered, non-overlapping project-time cues. Escape them when generating VTT or filter files. Text and metadata never act as commands, HTML, file paths or authorization.
- Narration starts at project time zero, at rate 1.0. A referenced audio asset must fit the timeline; shorter audio leaves silence after its end. Mix gains, audio ducking, stream selection and channel layout belong in the resolved, reviewed render plan. `tts` requires text and locale; until a real adapter returns an audio file, `assetId` stays null and the project cannot be ready. **Chimera's procedural vowel instrument is a different capability from intelligible TTS.**
- Asset IDs resolve through a **device-local binding table** managed by the application. Portable JSON includes no `content://` grants, absolute paths, credential material or permission tokens. Imports require relinking to accessible media. Display names are untrusted labels.
- `sha256: null` means no content digest is declared. `sizeBytes: null` and `durationUs: null` mean the corresponding metadata is unknown; neither means zero. Drafts and missing-media projects can retain uninspected imports. Source-bound checks defer while duration is unknown; the project remains ineligible for readiness until inspection resolves positive sizes/durations and hashes. Narration with an unresolved source duration can also be saved as a draft. A declared hash must be recomputed against the accessible content before execution. SHA-256 does not establish provenance, legal rights or authorization.
- `principalRef`, `revision` and `status` are descriptive data. Even `status: ready` is untrusted on import and must be recomputed after relinking. Approvals and grants are maintained outside portable documents and bound to an exact executable plan and source identity.

## Validation boundaries

Run from the package root:

```sh
python3 validation/validate_contract.py contracts/example-opensourceware.tiny916.json --self-test
```

Python 3.10+ and `jsonschema` with Draft 2020-12 support are required. This is a development-time contract validator, not an Android runtime component. Structural validation alone does not check cross-field invariants; the script adds references, durations, intervals, crop bounds, narration and profile consistency checks. It rejects duplicate JSON keys and non-finite numbers during import, and applies a 2 MiB document limit.

**Valid JSON does not mean playable, rendered, approved or safe to execute.** The runtime must additionally inspect real bytes, verify permissions and capability availability, enforce memory/time/storage budgets, derive a reviewed execution plan, and recheck its bound approval immediately before side effects. None of those runtime checks is simulated by this package.

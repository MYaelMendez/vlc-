# Decision register

**TinyVLC916 · specification v0.2 · 2026-12-05**

These are selected design decisions, not completed implementations. Source observations and citations are in the [specification](SPECIFICATION.md) and [baseline](baseline.observed.json).

| ID | Decision | Why | Revisit when |
| --- | --- | --- | --- |
| D01 | Begin in the existing Android fork; preserve the VLC engine boundary | Reuse the actual mobile application and upstream maintenance path | A measured requirement cannot be met through the existing engine interface |
| D02 | APK host composes a separate Tiny feature library | Keeps the domain/UI independent of host details and avoids circular dependencies | Actual dependency analysis demonstrates a simpler boundary without duplicated playback |
| D03 | Kotlin/current UI conventions first | Keeps feature work separate from framework migration | A measured UX/performance or maintenance need justifies migration |
| D04 | Tiny product floor API 26; preserve upstream's inherited minimum separately | Bounds the initial device matrix and storage/lifecycle integration | Pilot audience/device evidence requires wider support |
| D05 | 9:16 authoring canvas; adaptive application layout | Preserves the vertical film format without clipping controls | A new output format is explicitly added as a profile/schema revision |
| D06 | Source playback, proposal preview and rendered preview are distinct | Prevents unsupported frame-accuracy and composition claims | Qualified render/proxy implementation can guarantee the stronger preview contract |
| D07 | Asset IDs portable; URI bindings and approvals local | Shared documents must not transfer access or execution authority | Authenticated cross-device execution is designed and tested as a separate protocol |
| D08 | Unknown metadata is null in drafts | Saves work before inspection completes without inventing zero values | A future schema adds a richer inspection-status model |
| D09 | One sequential video track with hard cuts initially | Makes timing, validation and first export tractable | Pilot evidence requires layered compositing or transitions |
| D10 | Procedural voice.perform separate from narration.synthesize | Chimera's vowel instrument is not intelligible TTS | A real TTS capability exists with a durable audio-file contract |
| D11 | Render jobs verify and finalize before overall success | Destination delivery can fail after successful encoding | Delivery becomes a formally separate job with revised receipt semantics |
| D12 | Agent produces typed proposals; human authority remains external to project JSON | Untrusted metadata/model output cannot authorize itself | No relaxation by imported content; revised capabilities still require scoped authority |
| D13 | Rendering and publishing are independent actions | A produced file does not imply permission to distribute | Only an explicit standing grant may combine them within its stated scope |
| D14 | FFmpeg adapter selected through a build/ABI/license gate | Wrapper availability does not prove a shippable mobile runtime | Candidate build/cancellation/device evidence establishes the appropriate adapter |
| D15 | Keep this seed self-contained under docs/tiny916 | Allows immediate reuse without pretending native integration exists | Implementation moves canonical contracts into the production source layout |
| D16 | Name the proposed host-side PlaybackPort adapter TinyLibVLC916; retain TinyVLC916 as the workspace and LibVLC as the upstream engine | Gives the principal's new name a specific responsibility while preserving existing player ownership and dependency direction | Native dependency inspection determines package placement; a separate module requires an additional justified decision |

## Decision-change record

**2026-12-05 · D16:** the principal introduced TinyLibVLC916🛸🛸🛸. This documentation interprets it as the playback integration name. Capability identifiers, project schema, upstream engine and proposed application ID remain unchanged. No native implementation or binding is established by this record.

For a change, record:

1. User or technical problem and measured evidence.
2. Alternatives and compatibility/migration effects.
3. Proposed decision and who owns it.
4. Required tests and release boundary.
5. Resulting revision and remaining uncertainty.

Changing a decision does not silently reinterpret an already-approved render plan. A changed schema/provider/profile requires explicit versioning and validation.

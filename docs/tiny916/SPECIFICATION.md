# Tiny🚧VLC916🤳 × TinyFFMPEG916
## Development specification · v0.2

**TÆ — Tiny Agentic Engineering · æ Laboratory · #OpenSourceware**  
**Document date:** 2026-12-05  
**Product milestone specified first:** 0.1 — Tiny Player  
**Status:** implementation specification; native application changes and Android builds have not been performed for this document.

> Small interface. Massive capability. Many agents. One principal.

### How to read this document

**Observed** means verified in the pinned repository files or cited primary documentation. **Selected design** means the recommended engineering decision for this product. **Planned** means a future capability with no claim of implementation. All release gates below are requirements, not successful test results.

This revision retains the product direction in v0.1 and resolves its implementation gaps: the actual APK host, native versus browser boundaries, asset permissions, timeline timing, narration versus procedural synthesis, preview versus export, cancellation, and evidence.

## 1. Product purpose

TinyVLC916 is a mobile multimedia workspace in which a person can open media, inspect it, compose changes, review a proposed edit and produce a verified result. Its long-term agent helps operate that workspace through constrained capabilities.

The Cursor/VS Code analogy describes the product ambition: make a mature open-source application programmable around its user's work. It is not evidence that VLC already has a nonlinear editor or a cinematic agent.

| Development concept | TinyVLC916 counterpart |
| --- | --- |
| Codebase | Media corpus and project assets |
| Editor | Source player and cinematic timeline |
| Code intelligence | Metadata, transcript and media analysis |
| Code diff | Reviewable timeline and parameter diff |
| Build | Render job and validation |
| Coding agent | Cinematic planning and orchestration agent |

**First useful experience:** import a local film, play it correctly, inspect available metadata, mark a proposed in/out range, choose how it fits a vertical canvas, save a project and reopen it. This experience must work without an account or network connection once the application and media are present.

**Later reference workflow:** “Prepare a 30-second Spanish introduction to #OpenSourceware from these clips.” The agent inspects permitted assets, drafts a timeline and narration, shows changes, obtains execution authority for the concrete plan, renders, verifies and returns files. Publishing through aiPODCAST.me is a separate explicit operation.

## 2. Decisions and scope

| ID | Selected design |
| --- | --- |
| ADR-01 | Android is the first native product. Reuse MYaelMendez/vlc- and the VLC 3 configuration until the baseline and security review justify a change. |
| ADR-02 | Preserve the VLC engine boundary. Use the existing playback service rather than constructing a second independent player per tab. |
| ADR-03 | Add an Android feature library at application/tiny916. The APK host composes it with the existing VLC library through interfaces. |
| ADR-04 | Use Kotlin and the existing Android Views/UI conventions for the first feature. Rust and a Compose migration require a separate demonstrated need. |
| ADR-05 | Tiny's initial support floor is Android 8/API 26, with arm64-v8a delivery and x86_64 test builds. This is a product proposal, distinct from upstream's API 17 baseline. |
| ADR-06 | 9:16 defines the cinematic canvas. The application window adapts to the device, keyboard, insets, rotation and text size. |
| ADR-07 | Local playback and manual editing remain usable when every model/provider is unavailable. |
| ADR-08 | Asset bytes, portable project data, local access grants and execution approvals are separate records. |
| ADR-09 | TinyFFMPEG916 is a bounded processing adapter and build profile, not a new codec implementation. |
| ADR-10 | TinyChimera916 supplies procedural vocal sounds. Intelligible narration has a separate TTS or imported-audio provider. |

**0.1 includes:** local import; source playback; available audio/subtitle selection; inspection; project persistence and relinking; a manual trim/fit proposal; accessibility and lifecycle handling; local event export.

**0.1 excludes:** FFmpeg output, exact edited-composition preview, automatic transcription, model-generated edit plans, remote execution, automatic uploads, WebGL, iOS builds and CPU emulation. The interface may explain a future feature; it must not display an enabled control that pretends the provider exists.

## 3. Verified repository and build baseline

The two fork heads were read on 2026-12-05. Their roles and versions are observations, not build-success claims.

| Repository | Observed master commit | Responsibility |
| --- | --- | --- |
| MYaelMendez/vlc- | b74f263fc053b480eeb071f7e1ab49c7d9dfe66d | Android product foundation [R1] |
| MYaelMendez/NEUROvlc | 96887370e00e1e2e68110dfa6953eee606865d0b | Native engine research; not selected as the Android engine input [R2] |

| Component | Observed configuration |
| --- | --- |
| APK-producing module | :application:app; com.android.application [R3] |
| Existing VLC application library | :application:vlc-android; com.android.library [R4] |
| Media library | :medialibrary at repository root [R5] |
| Kotlin / Android Gradle plugin | 2.1.20 / 8.13.2 [R6] |
| Compile / target SDK; Build Tools | 36 / 36; 36.0.0 [R5] |
| VLC 3 application label | 3.7.1 Beta 2 [R6] |
| LibVLC Android artifact | 3.7.0; VLC 4 alternative 4.0.0-eap24 [R6] |
| MediaLibrary artifact | 0.13.17 for VLC 3 [R6] |
| Upstream minimum SDK | 17 for VLC 3; 23 for VLC 4 [R5] |
| Default native toolchain | NDK 21.4.7075529 for VLC 3; 28.2.13676358 for VLC 4 [R6] |
| Bootstrap Gradle | 9.2.1, with a distribution checksum in compile.sh [R7] |
| JNI revision designated tested by upstream script, VLC 3 | 7cd0c151da4162aa3052fb6949ddab1436d8fafb [R7] |

The LibVLC AAR version is not a substitute for the embedded engine revision. Capture the actual native source/build identity when binaries are resolved.

**Build issue to resolve before feature work:** the repository README still refers to Java 8 and Bintray [R8]. The configured AGP 8.13 family documents JDK 17 and Gradle 8.13 as its minimum/default compatibility baseline [R9], while this fork's bootstrap selects Gradle 9.2.1. Verify that exact combination; do not silently assert compatibility or substitute a version without recording the change.

A fresh checkout requires bootstrap-generated inputs, including local.properties and the JNI source tree. In a disposable build workspace, with the Android SDK/NDK configured, the observed script supports:

~~~sh
buildsystem/compile.sh --init -a arm64
./gradlew --version
./gradlew :application:app:tasks --all
./gradlew :application:app:assembleDebug
~~~

These commands are a source-derived starting procedure, **not commands executed successfully for this specification**. Capture dependency resolution failures separately from compilation failures. Do not use reset/bypass-source-check switches to conceal an unresolved baseline.

BUILD-01 must record the JDK distribution/patch, operating system or build-image digest, Gradle/wrapper checksum, SDK and NDK revisions, dependency verification metadata, resolved JNI/engine commits, exact tasks and ABI, logs, APK SHA-256 and signing-certificate fingerprint. Two clean successful builds establish repeatability. Claim byte-for-byte reproducibility only after artifact comparison and analysis of timestamps/signing inputs.

The native build must pass 4 KB and 16 KB device checks. Android documents separate native ELF and package-alignment requirements; upgrading AGP does not repair incompatible prebuilt native libraries [R10]. A pinned historical engine must also receive an upstream security-delta review before distribution.

## 4. Repository integration and dependencies

This table is the proposed native integration layout. The documentation seed currently keeps its canonical schema and validator together under docs/tiny916/contracts and docs/tiny916/validation. Move those files, and update their consumers, when native integration adopts schemas/tiny916; do not create divergent copies.

| Location | Change |
| --- | --- |
| application/app | Existing executable host; supplies adapters, feature entry point and Tiny packaging configuration |
| application/vlc-android | Existing VLC library; preserve playback functionality and minimize edits |
| application/tiny916 | New feature library: cockpit, domain, projects, proposals, ports and local evidence |
| medialibrary | Existing root module; reference according to existing build variants, do not duplicate |
| schemas/tiny916 | Portable contract files from this package |
| docs/tiny916 | Specification, baseline, decisions, validation and build instructions |
| application/tiny916/src/test | Pure domain, validation and policy tests |
| application/tiny916/src/androidTest | Import, UI, lifecycle and accessibility integration tests |
| buildsystem | Documented, minimal build/bootstrap changes when needed |

Dependency direction is a release invariant:

~~~mermaid
flowchart TD
  Host["application:app"] --> Tiny["application:tiny916"]
  Host --> VLC["application:vlc-android"]
  Host --> Adapters["Host adapters"]
  Tiny --> Ports["Feature ports and domain"]
  Adapters --> Ports
  Adapters --> VLC
~~~

Tiny must not depend on the APK host. The feature defines interfaces; host adapters implement them using the existing VLC components. Avoid a feature-to-host-to-feature cycle.

Proposed ports: **PlaybackPort**, **AssetPort**, **ProjectRepository**, **ProposalService**, **CapabilityRegistry**. Later introduce **RenderPort**, **NarrationPort** and **PublishingPort** when their implementations exist. Domain types must not expose LibVLC objects, Android Views or provider credentials.

### TinyLibVLC916 · playback integration

**TinyLibVLC916🛸** is the proposed name for the host-side playback adapter implementing the feature-owned PlaybackPort. TinyVLC916 remains the mobile workspace; LibVLC remains the upstream engine. The host composes the adapter with the existing VLC playback service, preserving that service's player ownership, media-session, audio-focus and surface lifecycle.

The adapter translates typed playback requests and reports confirmed state, metadata where available, and explicit errors. AssetPort retains responsibility for resolving local asset handles and storage grants. Reuse the existing player boundary; do not create a parallel player merely to satisfy the name. Keep LibVLC-specific types inside the integration boundary.

This naming decision does not introduce a Gradle module, published package, engine fork, new capability identifier or working runtime binding. Keep media.inspect, media.play, media.pause and media.seek stable. Choose the implementation package after baseline reproduction and dependency inspection. TinyFFMPEG916 remains the separately planned transformation/rendering adapter.

### Application packaging

Use the distinct proposed application ID **me.aipodcast.tinyvlc916**, with a debug suffix for developer builds. The packaging task must consistently update application ID-derived provider authorities, intents, resources and output names. The current upstream debug build appends .debug [R3]; a namespace rename alone will not make an independent application.

Choose the Tiny build selector after inspecting the existing variant graph. Its support-floor and branding configuration must not accidentally modify the retained upstream build. Scope the API-26 Tiny feature dependency to Tiny variants, or demonstrate another arrangement that cannot raise the upstream API-17 variant's effective minimum through manifest merging. Record the actual task names in BUILD-02 rather than inventing a runnable variant command here.

## 5. Platform contract

| Surface | Initial promise | Boundary |
| --- | --- | --- |
| Android Tiny app | Native local playback and saved project state | LibVLC-backed, tested device/codec matrix |
| Browser Laboratory | Discover projects and inspect/review portable data | HTML media support is browser-dependent; no claim of embedded native LibVLC |
| aiPODCAST.me | Branded narration/publishing destination | Only adapters actually configured can render or publish |
| Raspberry Pi 500 | Later optional local render worker | Separate Linux build and authenticated transport; no default public listener |
| iPhone/iPad | Later native or browser product | A separate platform integration and release process |
| Three.js/WebGL | Later optional storyboard visualization | Does not supply media decoding, editing or export by itself |

Core UI assets ship locally. No runtime CDN dependency is required for native playback or the future offline review shell. Optional WebGL must have a functional 2D review view and respect reduced motion.

## 6. Mobile 9:16 experience

The default output canvas is **1080 × 1920** at **30/1 fps**. A **720 × 1280** profile supports lower-cost previews/exports. Preserve source proportions by default; cropping is an explicit edit.

The cockpit has four task views:

| View | Required information and actions |
| --- | --- |
| Play | Source preview, confirmed play state, position, duration when known, tracks, fit mode |
| Inspect | Codec/streams/dimensions/rotation, duration or unknown, byte-availability and hash state |
| Edit | In/out markers, fit/crop proposal, source versus project timing, undo/revision history |
| Agent | Provider availability, proposed edits and review; unavailable-provider explanation in 0.1 |

Put import, play/pause, seek and the primary task action within comfortable thumb reach. Show a compact project title at the top and task details in a scrollable sheet below the preview. On wider screens use adjacent inspection/timeline panes. Content must remain reachable at 360 dp width and 200% font scale; never shrink critical text into decorative terminal telemetry.

Use dark surfaces with restrained cyan, orange, green and violet accents. Icons supplement text; status never relies on color alone. Critical actions require at least a 48 dp touch area, meaningful accessibility labels and visible focus. Normal-sized text must meet 4.5:1 contrast; larger text at least 3:1 [R11]. English and Spanish strings are externalized resources.

Playback/processing messages come from actual engine events. “Playing” follows confirmed playback; “Rendered” follows verification. Unknown duration is not displayed as zero. Progress may be indeterminate when the provider cannot estimate it.

No audible auto-resume after process death. Gesture shortcuts have visible alternatives. The keyboard must not cover approval details or the stop control. Respect edge-to-edge insets and system navigation for target SDK 36 [R12].

## 7. Assets, storage and project identity

**ASSET-01 — Import:** request the specific document through the system picker and access its content URI using ContentResolver/descriptors. Do not convert arbitrary content URIs into guessed paths. Persist offered access where appropriate and implement revoked/missing-document recovery. Android's document framework supports API 19+ [R13]; the proposed Tiny API 26 floor avoids an implicit API 17 import promise.

**ASSET-02 — Availability:** distinguish selected reference, readable bytes, inspected metadata and immutable staged input. A selected cloud-backed document is not yet an offline asset. The UI reports local availability before an airplane-mode promise.

**ASSET-03 — Portable identity:** project files contain logical asset IDs, display metadata and optional verified content hashes. A separate device-local binding store maps asset IDs to URI grants or app-managed files. Portable JSON never contains bearer tokens, private filesystem paths or active grants.

**ASSET-04 — Staging:** final rendering consumes immutable staged snapshots. Copy and hash incrementally, off the UI thread, with disk limits and cancellation. Rehash/relink when bytes change. A saved filename, inode or modification time is not an adequate approval binding.

**ASSET-05 — Preservation:** originals are read-only. All previews, proxies, narration and outputs are new assets. Space reclamation affects managed cache only; deleting user-selected originals is outside the capability set.

**ASSET-06 — Recovery:** after restart, relink unavailable inputs by explicit selection and verify their expected identity. An imported project's principal label does not authenticate its author or grant permission.

Large hashes are computed as streams, not by loading the full file into RAM. Hash status is pending until all bytes are read successfully.

## 8. Portable project contract

The executable schema in this package is **tae.motion.v1**, carried in a .tiny916.json descriptor. Its first profile deliberately covers a narrow editor: one sequential video track, hard cuts, trim, contain/cover, optional crop, narration reference and caption cues.

| Record | Meaning |
| --- | --- |
| projectId / revision | Stable project identity and monotonically increasing edit revision |
| principalRef | Display/application reference, not authenticated identity |
| canvas | Dimensions and rational frame rate |
| sources | Asset IDs, media kind, metadata, nullable duration/byte count and nullable full-file hash |
| timeline.clips | Source ranges and their positions in project time |
| narration | None, imported narration audio, or an unrendered TTS request/reference |
| captions | Plain-text, timed caption cues |
| output | A named MP4/H.264/AAC profile |
| status | Editing/readiness declaration; runtime validation remains authoritative |

All resolved times are integer microseconds within the cross-platform safe-integer range. Ranges are half-open: **[inUs, outUs)**. Source time is relative to the normalized source presentation origin; the inspector records the mapping from original stream timestamps. Project time starts at zero. Uninspected source duration and byte count may be null in draft/missing-media projects; null never means zero. Ready/renderable state requires resolved metadata and valid source bounds.

A clip's duration is outUs − inUs; playback rate is 1 in this schema version. Overlap on the single video track is rejected. Gaps deliberately produce black video and silence. Unknown-duration assets can be played when supported but cannot form a bounded final render range until resolved.

The validator checks schema shape and cross-field invariants: unique IDs, valid references, nonnegative time, end after start, source bounds, overlap, normalized crop bounds and profile/canvas consistency. A valid document does **not** establish that its media exists, its provider is available, or a human authorized execution.

A successful project edit creates a new revision. Save through a local transactional/replace mechanism; keep a bounded undo history. Reject unknown schema versions with an informative migration path. Never silently discard unknown operations to make a render “work.”

## 9. Playback, preview and media correctness

**Source playback** is the LibVLC path. **Proposal preview** shows source media with proposed markers/geometry. **Rendered preview** is a derived composition produced by the renderer. The UI states which one the user sees.

Ordinary source seeking must not be marketed as frame-accurate editing. Exact trim verification belongs to a decoded-frame test path. FFmpeg explicitly distinguishes decoded accurate seeking from stream-copy behavior [R14].

For the editor/render milestones, resolve and record:

- Selected video/audio/subtitle stream identities, rather than whichever stream happens to be first.
- Display rotation, pixel aspect ratio and display aspect ratio before fit/crop.
- Input presentation timestamps and VFR-to-project-frame conversion.
- Audio sample rate, channel layout, gain/mute policy and missing-audio behavior.
- Caption timing, font assets, safe placement and escaping.
- Color primaries, transfer characteristics and range.

For the initial exporter, accept SDR sources in the qualified profiles. Do not claim HDR preservation or silently produce an unqualified HDR-to-SDR conversion. Add a tested tone-mapping recipe later, with a visible conversion choice.

There must be only one effective foreground source playback owner. The host manages audio focus, service lifetime, surface attachment and track state. Tab changes do not create duplicate players. Surface loss detaches rendering correctly. View recreation restores paused position; explicit upstream background audio mode can remain separate from Tiny's default foreground-video behavior.

## 10. Typed capabilities

These are **proposed internal API identifiers**, not existing VLC, FFmpeg or MCP endpoints. Each provider advertises version, available operations, input/output formats, locality, limits, cancellation behavior and data egress before use.

| Capability | Provider | Inputs / result | First milestone |
| --- | --- | --- | --- |
| media.inspect | TinyLibVLC916 / Android metadata adapters; FFprobe later | Asset handle → available metadata and warnings | 0.1 |
| media.play / media.pause | TinyLibVLC916 → existing VLC playback boundary | Resolved handle / player session → confirmed state | 0.1 |
| media.seek | TinyLibVLC916 playback adapter | Session and positionUs → acknowledged seek/state | 0.1 |
| project.save | Local repository | Validated revision → persisted project reference | 0.1 |
| timeline.compose / timeline.diff | TÆ domain | Base revision and typed edits → proposed revision and diff | Manual 0.1; agent 0.4 |
| media.render | TinyFFMPEG916 | Frozen approved plan → job and verified artifacts | 0.2 |
| voice.perform | Chimera adapter | Bounded procedural score → audio asset | 0.3 |
| narration.synthesize | Real TTS adapter | Text, locale, selected voice → durable audio asset | 0.3 |
| caption.compose | Manual/local/connected provider | Transcript/audio references → reviewable timed cues | Manual 0.2; assisted 0.3+ |
| witness.export | Local evidence service | Selected records → portable evidence | Events 0.1; render evidence 0.2 |
| media.publish | Destination adapter | Verified artifact and destination-specific grant → observed result | 1.0 |

Operations carry requestId, projectId, revision and cancellation identity. Provider-side idempotency applies to renders and external publication: after an ambiguous timeout, query job/remote state before retrying. Playback seeks are not deduplicated as if they were immutable render jobs.

Errors are structured: code, stage, recoverable flag and safe human-readable detail. Initial codes include missing_asset, permission_revoked, unsupported_media, unknown_duration, invalid_range, stale_plan, provider_unavailable, budget_exceeded, cancelled and verification_failed. Do not expose private paths or credentials in user-exported diagnostics.

## 11. Authority, execution and agent behavior

The runtime owns permissions. Editable project policy is descriptive and cannot elevate those permissions. Imported metadata, captions, transcripts, filenames and model output are untrusted content, never instructions for the executor.

A **RenderPlan** is a frozen, versioned object containing the exact project revision, normalized edit operations, input hashes and selected streams, resolved output profile, provider/build identity, destination binding, egress scope and resource ceilings. The approval record is stored locally outside the project and binds to a deterministic serialization/hash of this plan. Its lifetime is explicit; it expires or is invalidated when any bound field changes.

The default workflow is:

~~~mermaid
flowchart TD
  Inspect["Inspect permitted assets"] --> Plan["Compose and validate plan"]
  Plan --> Review["Review concrete diff"]
  Review --> Grant["Record scoped approval"]
  Grant --> Execute["Run bounded job"]
  Execute --> Verify["Verify artifacts"]
  Verify --> Return["Return files and receipt"]
  Execute --> Failure["Cancel or fail record"]
  Verify --> Failure
~~~

A direct play or pause gesture does not require a second approval dialog. Saving a draft and local inspection are routine authorized actions. A render approval can be the single explicit “Render this plan” action after the concrete preview/diff. Existing scoped approval is reused only while its payload, destination and budget remain valid.

A natural-language goal alone does not authorize arbitrary file access, shell execution, external uploads or spending. Network-dependent analysis/TTS must disclose provider, transmitted content and cost ceiling before execution. The manual local path remains available.

For 0.4, the agent receives only permitted metadata and requested media representations. It emits typed proposals with reasons, assumptions and unresolved questions. It cannot invent a successful provider result. Schema rejection returns an actionable validation error; retry count and inference budget are bounded.

MCP, if later added, is a transport over these contracts. Tool discovery does not carry user authority. Remote clients need authentication and per-session scopes; cross-device sharing sends context without copying active grants.

## 12. TinyFFMPEG916 processing specification

TinyFFMPEG916 compiles validated media operations into an allowlisted FFmpeg invocation/native call graph. User/model strings never become unrestricted command lines, filtergraphs or protocols. Text enters caption/narration data channels with format-appropriate escaping.

**Packaging decision gate:** evaluate a pinned source build of FFmpegKitNext against a maintained in-house JNI adapter. The former currently provides source builds rather than ready Maven packages [R15]. Choose only after testing required codecs/filters, cancellation, Android URI/descriptors, ABI/16 KB compatibility and complete license inventory. Record its exact FFmpeg revision, configuration and dependency checksums.

Avoid duplicate native-library/SONAME collisions with LibVLC's dependencies and libc++ runtime. Do not resolve collisions by blindly selecting the first .so. Compare symbol/ABI compatibility and packaging; isolate or rename incompatible libraries when necessary.

**Execution:** initially permit one active render per device. Use a dedicated job process/service with a typed IPC boundary, private job workspace and brokered file access. A separate process provides failure containment; the same application UID is not a full security sandbox. Enforce permitted protocols/IO, destinations and egress in the adapter, including nested inputs. Never rely solely on hiding a URL field.

**Initial product limits:** up to 60 seconds per first export, 30 fps, at most 1080 × 1920, one video track, no arbitrary effects/plugins, no simultaneous render and inference job by default. Later limits may be expanded through explicit profile revisions. The project's larger validation envelope is not a render entitlement.

**Default output:** MP4 container, H.264 video, square pixels, zero residual display rotation, SDR BT.709 only for qualified source conversion, 30/1 constant frame rate. Audio uses AAC-LC, 48 kHz and an explicit mono/stereo mix policy. Hardware encoding is selected only when the pinned build and device expose a qualified encoder. A software encoder is a separately licensed/tested fallback, not assumed available. Provider selection cannot silently alter a reviewed quality/resource profile.

**Transform order:** normalize timestamps and orientation; trim/decode; apply selected crop or contain; scale/pad; convert to project frame cadence; composite approved text; mix audio; encode and mux. Default contain uses visible padding. Cover never silently cuts a face without showing the crop rectangle.

**Progress and cancellation:** use real provider timestamps/byte counters. Progress remains below complete until verification and finalization succeed. Cancellation sets an interrupt flag, stops scheduling and asks the native operation to finish cleanup. If it cannot stop within its deadline, terminate the dedicated job process; never kill an arbitrary thread inside the UI process.

**Background behavior:** a visible render requires a notification/stop path when allowed by the platform. Android applies time limits to background mediaProcessing services [R16]. Handle timeout, app termination, thermal pressure and disk exhaustion as explicit outcomes. Recovery restarts from an immutable plan; it must not pretend a partially encoded file resumes frame-exactly without a supported checkpoint mechanism.

**Output:** render to an app-private temporary file, verify, then expose an immutable artifact. Atomic rename is appropriate only where the local filesystem supports it. Copying to a user document provider has a separate finalization state and may fail partway; do not claim universal atomic writes. Never overwrite source media.

## 13. Narration, Chimera and captions

The supplied tinyChimera916 source-filter instrument produces vowel/effect/music-like sounds. Its vowel-letter mode is not arbitrary-language speech recognition or intelligible text-to-speech. Keep this distinction in the provider name, interface and marketing.

| Audio pathway | Contract |
| --- | --- |
| voice.perform | Procedural score → rendered PCM/WAV; no word-accuracy claim |
| narration.synthesize | Text + locale + voice → file, metadata and actual timing where available |
| narration.import | User-selected audio → inspected immutable asset |

The aiPODCAST.me workflow needs durable narration assets for mixing and export. Browser speech playback alone is not an audio-file export contract. A provider must explicitly support file output; an unavailable local model or voice pack is displayed as unavailable. Installing a voice pack is a separate, visible download.

For the first narration release, support imported WAV/audio plus one qualified TTS provider. English and Spanish are product requirements only when their selected voices are installed and tested. Record provider/model/voice version and script hash. Regeneration creates a new asset and invalidates downstream render approval.

Caption text is editable. TTS sentence boundaries are not automatically word-aligned captions. If alignment is unavailable, label estimated timing and require review. Escape markup/control characters; restrict styling to supported attributes and locally shipped fonts. Burn-in and sidecar WebVTT are explicit output choices.

Audio mixing must prevent unexpected overload and honor the user's gain settings. Any loudness normalization has a named target and measured result. Do not claim broadcasting/podcast normalization merely because an oscillator or gain node exists.

## 14. Jobs, receipts and truthful state

Persist render state transitions:

**draft → awaiting_approval → queued → running → verifying → finalizing → succeeded**

For this contract, succeeded means the entire requested render and destination finalization completed. With an app-local destination, finalizing seals/registers the verified local artifact. With a document-provider destination, finalizing includes the copy and its result. A copy failure records a failed delivery stage and may retain a separately identified verified local artifact for recovery; it must not mark the whole job succeeded.

Terminal alternatives are **rejected**, **failed** and **cancelled**. An interrupted process is **interrupted/unknown** until reconciliation; it is never inferred successful from a timeout or the existence of a file.

Each render receipt contains:

- Receipt/job/request IDs and schema version.
- Project revision and approved plan digest.
- Input artifact hashes; resolved provider/build identity.
- Start/end timestamps plus monotonic elapsed duration.
- Outcome, stage, cancellation/failure reason and resource measurements actually available.
- Output size/hash, stream inspection and verification results.
- Local authority-reference identifier, without exporting reusable grants.
- Explicit attestation status: unsigned unless a real signature and verification scheme exist.

A hash verifies byte identity against a reference. It does not prove human authorship, legal ownership, narration accuracy, subjective cinematic quality or external publication.

For 0.1, export an **event record** of import, playback requests, engine events and project saves. Do not mint a “task completed” or render receipt because a button was touched.

Publishing uses a new destination-specific action. A successful local render does not imply upload. A remote timeout records an uncertain result and provider transaction ID for reconciliation; retry must not create duplicate posts.

## 15. Release stages and exit gates

| Product milestone | Shippable capability | Exit gate |
| --- | --- | --- |
| 0.1 Tiny Player | Local playback, inspection, project save/relink, manual proposal | Approved fixture corpus plays offline; lifecycle, accessibility and preservation tests pass; reviewable APK |
| 0.2 Tiny Editor | Hard-cut timeline, trim, fit/crop, captions, render | Qualified 720p/1080p exports; cancellation, verification and receipt tests pass |
| 0.3 Tiny Voice | Imported/TTS narration, procedural audio, mixing | Durable audio output; reviewed caption timing; stopped synthesis releases all producers |
| 0.4 Tiny Agent | Optional natural-language plans through typed tools | Malformed/prompt-injected proposals cannot bypass scopes; stale approvals fail; manual path remains usable |
| 0.5 Tiny Spatial | Optional 3D storyboard/timeline | Same project semantics as 2D; no required WebGPU/CDN; functional accessible fallback |
| 1.0 Tiny Cinema Studio | Integrated production and destination adapters | Full reference workflow, release compliance and separately authorized publishing |

These are dependency milestones, not calendar promises. Do not make a speculative model, rendering provider or browser feature a dependency of the first native player.

## 16. Acceptance matrix

A versioned test corpus must include redistributable fixtures and full content hashes. Tests run on API 26, a current mainstream Android version, API 36 and a 16 KB configuration; at least one real arm64 phone is required. Emulators alone do not establish hardware decoder, thermal or audio behavior.

| ID | Test | Passing result |
| --- | --- | --- |
| B01 | Clean checkout and repeat build | Same recorded inputs build twice; dependency/native identities and APK hashes attached |
| B02 | Separate installation | Tiny installs alongside upstream VLC with distinct application/provider identity |
| B03 | Native packaging | Every shipped ABI/library passes packaging and ELF checks; smoke playback on 16 KB device/emulator |
| P01 | Airplane-mode source playback | Portrait and landscape H.264/AAC fixtures play to completion with working audio/video |
| P02 | Orientation/aspect | Pixel-rotated and metadata-rotated clips display correctly; contain does not crop |
| P03 | Tracks and unsupported media | Silent/multi-track fixtures handled correctly; unsupported inputs report real errors |
| P04 | Lifecycle | Rotation, tab changes, background/foreground and recreation produce one player, no duplicate audio, no unrequested restart |
| A01 | Storage grant recovery | Reopen succeeds with access; revoked or deleted asset offers relink without crash |
| A02 | Preservation | Input bytes/hash unchanged after import, proposal and project save |
| A03 | Parser constraints | Invalid IDs, bounds, overlap, crops, unsafe numbers and injected permission fields are rejected |
| U01 | Small screen/accessibility | 360 dp/200% text, TalkBack and keyboard paths retain every essential control and review detail |
| U02 | Adaptive window | Keyboard, system insets and resized/wide windows do not hide primary actions |
| R01 | Render fidelity | Exact profile, rotation, stream layout and expected frames on numbered synthetic fixture |
| R02 | Render timing | Qualified constant-rate output duration differs by no more than one video frame; AV sync within 50 ms on clap/flash fixture |
| R03 | Failure/cancel | Cancel before start, mid-job and finalize; disk-full/timeout; no false success or completed artifact |
| R04 | Approval identity | Changing input hash, revision, operation, provider, destination or budget rejects stale approval |
| R05 | Finalization | Local verified file copied to destination; provider failure remains distinct from render success |
| V01 | Narration | Provider produces a playable durable file; missing voice/failed synthesis cannot produce success |
| W01 | Evidence | Failed/cancelled jobs record those outcomes; unsigned receipts never claim cryptographic attestation |
| X01 | Publishing | No upload on render; ambiguous external outcome reconciled without duplicate publication |

**Initial performance targets, not measurements:** on a recorded midrange arm64 reference device with a local 1080p/30 H.264/AAC fixture, p95 first frame within 2 seconds after an already-granted open; visible control response within 100 ms; no ANR during import/hash; cancel request acknowledged within 250 ms and native job stopped or contained within 3 seconds. Run at least 20 opens, record cache state, device/OS/thermal conditions, and report median/p95 and failures. Revise budgets explicitly if baseline measurement proves them unrealistic.

Prefer targeted tests that exercise meaningful failures. Do not measure a decorative animation as playback FPS. Track native/PSS memory over repeated open-close cycles, dropped frames and thermal degradation on the same corpus; report actual results.

## 17. Open-source maintenance and release obligations

The Android application README states GPLv2-or-later and explains that Android dependencies make the application effectively GPLv3 [R8]. LibVLC's separate LGPL licensing does not relicense the application fork. VideoLAN's engine relicensing announcement identifies LGPLv2.1-or-later [R17]. Preserve per-file and per-component notices; confirm the licenses of the exact shipped builds.

FFmpeg's effective license depends on enabled components. Ship corresponding source, patches, configuration and notices matching the binary [R18]. If a software H.264 path uses libx264, include its GPL implications in the chosen build profile [R19]. Do not introduce a nonredistributable/nonfree build into public releases. Review codec/patent obligations for the actual distribution model.

Generate an SBOM for the app, native engines, wrappers, model/voice assets and fonts. Retain build/source archives and upstream provenance. Review security updates against a named maintainer and response process. Keep product changes small enough to merge upstream patches; isolated engine research stays in NEUROvlc until a specific change is justified and tested.

**Tiny🚧VLC916 and TinyFFMPEG916 are working titles.** Review release name/icon usage and attribution before distributing a branded binary; avoid suggesting VideoLAN/FFmpeg endorsement. FFmpeg's own legal page identifies the FFmpeg trademark [R18]. Source-code permission and product-brand permission are separate concerns.

No telemetry, model upload or publishing integration is required for local playback. Public build/evidence bundles exclude credentials, signing keys, private media and reusable authorization data.

## 18. First engineering backlog

Proposed branch: **feat/tinyvlc916**. These items are specification work orders; the branch is not claimed created.

| Work item | Deliverable | Dependency / definition of done |
| --- | --- | --- |
| BUILD-01 | Pinned baseline build manifest and original debug APK | Resolve bootstrap; B01 evidence; identify outstanding toolchain issues |
| BUILD-02 | Distinct Tiny packaging and app entry | BUILD-01; independent install; authorities/version/output naming; B02 |
| CORE-01 | tiny916 feature, domain and host ports | No dependency cycle; host supplies actual playback adapter |
| MEDIA-01 | Document import and asset resolver | Content URI/descriptors, persisted access/relink; P01/A01 |
| UI-01 | Play/Inspect/Edit cockpit | Real state, accessible responsive controls; U01/U02 |
| PROJECT-01 | Schema, persistence and revisions | Contract validation, corruption recovery and stable round-trip |
| EDIT-01 | Manual trim/fit proposal and diff | Does not modify originals or pretend to export; A02/A03 |
| LIFE-01 | Playback lifecycle/resource ownership | P02–P04 on real device and emulator |
| EVIDENCE-01 | Event export and release report | Observed events, exact environment, clear failures/skips |
| RELEASE-01 | Reviewable development APK and PR | Acceptance evidence attached; native/notice review; no automatic merge or publication |

The first PR should describe the concrete behavior, how to build it, the fixture/device results and any remaining blockers. Split build fixes from product feature changes when doing so makes review and upstream maintenance clearer.

Build artifacts include APK checksum, test results, device matrix, screen recording of the verified first workflow, source/dependency manifest and known limitations. A checklist with unchecked boxes is not evidence.

## 19. Repository contents and validation boundary

The reusable seed lives under docs/tiny916. This specification is accompanied by:

- README.md — start-here navigation for engineers and entrepreneurs.
- PROCESS.md — how the specification was developed and how to repeat the engineering cycle.
- ENGINEER_GUIDE.md — setup, first native workflow, evidence and review handoff.
- ENTREPRENEUR_GUIDE.md — audience validation, pilot design, business hypotheses and unit costs.
- DECISIONS.md — selected tradeoffs and conditions for revisiting them.
- CONTINUITY.md — current evidence and the next bounded work item.
- baseline.observed.json — exact observed repository/build facts and unresolved checks.
- contracts/project.schema.json — portable project schema.
- contracts/example-opensourceware.tiny916.json — synthetic draft to relink, not an executed film.
- validation/validate_contract.py — structural/semantic contract checks and focused fixtures.
- contracts/README.md — invocation, time semantics and schema limitations.
- validation/requirements.txt — the development-time validator dependency used for this package.
- validation/contract-validation-results.json — actual fixture output.
- VALIDATION.md — actual documentation/contract checks, distinct from Android tests.
- SHA256SUMS.txt — integrity inventory of the seed files, excluding the inventory itself.

The repository-root README links to these entry points. Documentation delivery is recorded in Git history and its review PR; it does not complete the native feature backlog.

The first production story can explain **#OpenSourceware** under aiPODCAST.me. Its transcript and voice should be approved as content; neither this specification nor a synthetic example demonstrates a rendered episode.

## 20. Source register

Primary sources were inspected on 2026-12-05. Repository references use immutable commits when available; official documentation may change.

- **R1:** [Android fork commit](https://github.com/MYaelMendez/vlc-/commit/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d).
- **R2:** [Native research fork commit](https://github.com/MYaelMendez/NEUROvlc/commit/96887370e00e1e2e68110dfa6953eee606865d0b).
- **R3:** [APK host build](https://github.com/MYaelMendez/vlc-/blob/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d/application/app/build.gradle).
- **R4:** [VLC library build](https://github.com/MYaelMendez/vlc-/blob/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d/application/vlc-android/build.gradle).
- **R5:** [Android settings](https://github.com/MYaelMendez/vlc-/blob/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d/settings.gradle).
- **R6:** [Root build configuration](https://github.com/MYaelMendez/vlc-/blob/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d/build.gradle).
- **R7:** [Bootstrap/build script](https://github.com/MYaelMendez/vlc-/blob/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d/buildsystem/compile.sh).
- **R8:** [Pinned Android README](https://github.com/MYaelMendez/vlc-/blob/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d/README.md).
- **R9:** [Android Gradle plugin 8.13 compatibility](https://developer.android.com/build/releases/agp-8-13-0-release-notes).
- **R10:** [Android 16 KB page-size support](https://developer.android.com/guide/practices/page-sizes).
- **R11:** [Android accessibility guidance](https://developer.android.com/guide/topics/ui/accessibility/apps).
- **R12:** [Android 16 target behavior changes](https://developer.android.com/about/versions/16/behavior-changes-16).
- **R13:** [Android document access](https://developer.android.com/training/data-storage/shared/documents-files).
- **R14:** [FFmpeg command documentation](https://ffmpeg.org/ffmpeg.html).
- **R15:** [FFmpegKitNext source repository](https://github.com/arthenica/ffmpeg-kit-next).
- **R16:** [Android foreground-service timeouts](https://developer.android.com/develop/background-work/services/fgs/timeout).
- **R17:** [VideoLAN engine relicensing announcement](https://images.videolan.org/press/lgpl-libvlc.html).
- **R18:** [FFmpeg licensing and legal considerations](https://ffmpeg.org/legal.html).
- **R19:** [FFmpeg component licenses](https://ffmpeg.org/doxygen/7.0/md_LICENSE.html).

---

**Engineering status:** fork inspection and specification/contract preparation, preserved as a documentation change. No Android source modifications, native builds, device playback tests, APK releases or site deployments are represented by this document.

**TÆ · Context may propagate; authority does not. Measured, not declared.**

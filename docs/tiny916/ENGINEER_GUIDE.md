# Codex 🚧 — engineering the first native Tiny Player

**Goal:** make the first working Android increment from the [specification](SPECIFICATION.md).  
**Current state:** documentation and contract-validation seed; native integration and APK/device gates are unrun.

## Copy the engineering prompt

~~~text
>_ Codex 🚧#buildfromhere
Read docs/tiny916/CONTINUITY.md and applicable repository instructions.
Resume the next authorized engineering task from current evidence.
Verify the actual result; save the process, evidence and next handoff.
~~~

Codex is the lead engineering collaborator for this handoff. The human remains the principal. This copyable prompt uses the existing task authorization and does not install a command or an in-app agent runtime.

## 1. Get the documentation and isolate implementation

This guide's review branch is docs/tinyvlc916-process. Once merged, the same paths remain on the default branch.

~~~sh
git clone --branch docs/tinyvlc916-process https://github.com/MYaelMendez/vlc-.git
cd vlc-
git switch -c feat/tinyvlc916
~~~

If a Tiny implementation branch already exists, inspect its diff and continuity before creating a competing branch. Read applicable repository instructions at the revision you use.

The source baseline inspected for this specification is b74f263fc053b480eeb071f7e1ab49c7d9dfe66d. Treat [baseline.observed.json](baseline.observed.json) as an observation snapshot, not permission to discard newer upstream fixes.

## 2. Run the portable-contract checks

The validator requires Python 3.10+ and jsonschema 4.26.0. These are development-time dependencies, not requirements of the planned Android app.

From the repository root, an isolated setup is:

~~~sh
python3 -m venv ../tiny916-validator-venv
../tiny916-validator-venv/bin/python -m pip install -r docs/tiny916/validation/requirements.txt
../tiny916-validator-venv/bin/python docs/tiny916/validation/validate_contract.py --self-test
~~~

Or use an existing environment that meets those requirements. Expected fixture count at this revision: **34**, all passing. The [result file](validation/contract-validation-results.json) records the checks already run while preparing the seed.

To validate a project, pass its path:

~~~sh
../tiny916-validator-venv/bin/python docs/tiny916/validation/validate_contract.py docs/tiny916/contracts/example-opensourceware.tiny916.json
~~~

Use your existing environment's Python instead if you skipped the isolated setup. The example intentionally has missing media. A successful result does not authorize or perform a render. See [contract semantics](contracts/README.md).

## 3. Reproduce the native baseline before changing UI

**Work item BUILD-01.**

Use a disposable clean checkout/worktree of the pinned baseline. Install the Android SDK/NDK and compatible JDK, then set the build script's documented ANDROID_SDK and ANDROID_NDK variables to those installations.

The inspected source selects Kotlin 2.1.20, AGP 8.13.2, SDK/Build Tools 36, VLC-3 NDK 21.4.7075529 and bootstrap Gradle 9.2.1. Verify compatibility rather than assuming the older README's Java-8/Bintray instructions remain correct.

The source-derived starting commands are:

~~~sh
buildsystem/compile.sh --init -a arm64
./gradlew --version
./gradlew :application:app:tasks --all
./gradlew :application:app:assembleDebug
~~~

These native commands were not executed for the documentation seed. The bootstrap obtains generated/configuration inputs and native sources; a checkout without them is not a complete build environment.

Record the JDK vendor/patch, SDK/NDK, Gradle checksum, source/JNI/native revisions, dependency checksums, ABI, task, logs, APK hash and signing-certificate fingerprint. Record a toolchain failure as a blocker; do not bypass source checks or silently swap versions to turn the checklist green.

Repeat the clean build before asserting repeatability. Bit-for-bit reproducibility is a stronger claim requiring artifact comparison. Assess upstream security changes before shipping a historical pin.

**Exit:** real baseline debug APK and build report, or a precise reproducible blocker with the smallest proposed fix.

## 4. Add the smallest native feature boundary

**Work items BUILD-02 and CORE-01.**

- application/app is the executable host.
- application/vlc-android is the existing VLC library.
- application/tiny916 is the proposed feature library.
- The host supplies PlaybackPort/AssetPort implementations to the feature.
- TinyLibVLC916 is the proposed name for the host-side PlaybackPort adapter over the existing VLC service. It does not require an additional module or player instance.
- The feature must not depend on the APK host.
- Preserve the existing service's player ownership and surface/audio-focus lifecycle.

Use the proposed Tiny application ID me.aipodcast.tinyvlc916 consistently with provider authorities and debug suffixes. Keep existing upstream behavior available. Audit manifest merges, variant dependencies and packaged native libraries.

The proposed Tiny floor is API 26; upstream's VLC-3 baseline is API 17. Scope the new feature dependency to the Tiny build so the higher minimum does not leak into retained upstream variants. Document actual variant task names after inspecting the build graph.

Use the existing UI toolkit initially. A Compose migration, Rust layer or native engine fork is not a prerequisite for the cockpit.

## 5. Implement the first complete user journey

| Work item | Behavior to implement |
| --- | --- |
| MEDIA-01 | System document selection; ContentResolver/descriptors; local asset binding; revoked-grant relink |
| UI-01 | Adaptive portrait cockpit, real playback state, metadata, accessible controls |
| PROJECT-01 | Validated project save/load, revisions, corruption recovery and unknown-metadata handling |
| EDIT-01 | Manual in/out and contain/cover proposal; reviewable diff; source unchanged |
| LIFE-01 | One player across tabs/recreation; correct surface cleanup; no unrequested audible restart |
| EVIDENCE-01 | Actual import/playback/project events; no fabricated render-completion receipt |

Source playback can preview a proposal; it is not a guaranteed frame-accurate rendered timeline. Do not wire an export button until a real render provider and its release gate exist.

## 6. Test against media and devices

Use a redistributable, hashed corpus: portrait/landscape H.264/AAC, rotation-metadata video, silent clip, multiple tracks, invalid file and revoked/deleted document cases.

Run the specification's 0.1 gates on API 26, a current mainstream version, API 36 and a 16 KB configuration. Include a real arm64 phone; emulator results do not establish hardware decoding or thermal behavior.

Verify source hashes before/after the workflow, storage grant recovery, 360 dp/200% text, screen-reader access, keyboard/inset behavior, tab/rotation/background transitions and independent installation alongside VLC. Check every shipped native library's ABI/alignment, not only app packaging.

Record performance against a named device, corpus and cache/thermal conditions. The specification's latency values are targets until measured.

## 7. Prepare a reviewable engineering result

A PR must contain:

- Concrete user behavior and why the change is needed.
- Exact base/result revision and build procedure.
- Meaningful unit/instrumentation/device results with failures and skips.
- APK checksum and a reviewable artifact location.
- Short recording of the verified local-media workflow.
- Dependency/source/notice inventory and remaining blockers.
- Updated [continuity](CONTINUITY.md).

Open the PR without automatically merging or publishing an app release. A future maintainer must be able to reproduce your evidence.

## 8. Later provider gates

Follow the [specification](SPECIFICATION.md) before adding FFmpeg, TTS, agentic planning or publishing. Each provider needs a real build/version identity, typed input, limits, cancellation, trustworthy outcome and its own acceptance checks.

When integrating the seed contract into schemas/tiny916, move the canonical file and update validator/UI imports. Do not fork a second incompatible schema.

**Next action:** BUILD-01. Keep the [process handoff](PROCESS.md#handoff-template) beside the implementation evidence.

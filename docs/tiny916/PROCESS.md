# Process: from mobile idea to a buildable media product

**TinyVLC916 · TÆ · recorded 2026-12-05**  
This is the reusable engineering process behind [specification v0.2](SPECIFICATION.md). It preserves the reasons for the work, the evidence obtained and what another team must do next.

## Lead with Codex 🚧

The principal's direction is to lead this project's engineering handoff with **Codex 🚧**. Use the copyable prompt `>_ Codex 🚧#buildfromhere` to connect human intent to the repository's current state, the next authorized increment, verification and a saved handoff.

Keep the roles explicit: the human is the principal; Codex is the engineering collaborator; TinyVLC916 is the product under development; the media engines and future cinematic-agent adapters are product capabilities. Naming Codex as the engineering lead does not establish an embedded runtime integration.

## Entry prompt: 🚧#buildfromhere

The principal named **🚧#buildfromhere** as the command prompt for this process. It gives the repository's start-here page an actionable meaning: resume from what is actually present and carry the next bounded increment through verification and handoff.

1. Read the current repository instructions, branch state, continuity and evidence.
2. Select the next task that serves the stated human objective and fits the established authorization.
3. Perform the work, preserving existing assets and unrelated changes.
4. Verify the actual outcome with checks appropriate to that task.
5. Save the result, process, limitations and next bounded step in the repository.

This is a natural-language command contract. It does not install a shell command or trigger a native build by itself. A documentation task needs documentation checks; a playback claim needs playback evidence. A blocked task produces an explicit blocker and required next input, not a completion claim.

## 1. Start with a human task

The product direction grew from mobile 9:16 cockpit experiments, the tinyChimera916 vocal instrument, and the aiPODCAST.me goal of narrating #OpenSourceware. The larger ambition became a programmable media workspace built on VLC, with TinyFFMPEG916 for transformations.

Those experiments establish a direction, not a native media engine or a completed film workflow. The first task was narrowed to something testable: a person opens a local clip, understands it, proposes a trim/fit and saves a project.

**Reusable artifact:** a short problem statement naming the person, media inputs, desired output and constraints. The [entrepreneur guide](ENTREPRENEUR_GUIDE.md) includes a brief template.

## 2. Inspect the application that actually exists

Read the repository rather than infer its architecture from branding.

| Observation | Consequence |
| --- | --- |
| The Android fork and native VLC research fork are different repositories | Keep application work and engine research separate |
| application/app uses com.android.application | It is the APK composition point |
| application/vlc-android uses com.android.library | Treat it as the existing player library |
| medialibrary lives at repository root | Do not duplicate it under application |
| README build instructions lag configured dependencies | Use the pinned source/build configuration and verify it |
| The bootstrap selects its own JNI revision and Gradle distribution | Capture these, not just the application version |

The exact commits, file blob identities and configuration values are in [baseline.observed.json](baseline.observed.json). The [specification source register](SPECIFICATION.md#20-source-register) links the primary evidence.

**Reusable artifact:** a baseline manifest separating observed configuration from successful build evidence. A source pin is neither a tested binary nor a security clearance.

## 3. Define boundaries before adding features

The review produced explicit separations:

- Native source playback, proposed edit preview and rendered composition.
- Chimera procedural synthesis and intelligible TTS narration.
- Portable project data, local asset bindings and execution grants.
- APK host, feature library and provider adapters.
- A verified local output and delivery to the selected destination.
- Product requirements, business hypotheses and measured results.

These boundaries reduce accidental promises and give contributors a stable place to work. The [decision register](DECISIONS.md) records the choices and conditions for reconsidering them.

**Reusable artifact:** small architecture decisions with a reason, tradeoff and evidence needed to change the decision.

## 4. Define one complete milestone

The first release is Tiny Player 0.1: local import, playback, inspection, project save/relink and a manual edit proposal.

Rendering belongs to 0.2; narration to 0.3; agent-generated plans to 0.4. The ordering makes the local application useful even when model providers are unavailable.

Do not attach a calendar estimate before reproducing the native baseline and measuring the selected device/corpus. Fund and schedule the next testable increment, with its actual dependencies.

**Reusable artifact:** a milestone with entry conditions, a real user journey, explicit exclusions and an acceptance matrix.

## 5. Write contracts that survive handoff

The portable project records logical asset IDs, nullable metadata, integer microsecond timing, a sequential clip track, explicit fit/crop, captions and an output profile. It does not carry credentials or approval.

Unknown size/duration remain null. Values are checked again against real bytes before execution. The source ranges use [inUs, outUs); overlap on the single video track is rejected.

For future execution, the reviewed plan also binds provider identity, selected streams, input hashes, destination and resource limits. Changes invalidate the corresponding approval.

**Reusable artifact:** [JSON Schema](contracts/project.schema.json), a [clearly illustrative project](contracts/example-opensourceware.tiny916.json), and semantic validation beyond schema shape.

## 6. Review edge cases, not just the happy path

The final architecture review caught two defects in the initial handoff:

1. Requiring numeric metadata prevented saving a draft before inspection completed. The contract now permits unknown metadata and prevents unresolved inputs from being declared ready.
2. The render lifecycle skipped finalization even though a destination copy can fail. It now separates verification, finalization and success.

It also clarified that the proposed API-26 feature must not raise the retained upstream API-17 variant's effective minimum through manifest merging.

The repository handoff review caught a setup mismatch: the pinned jsonschema 4.26.0 requires Python 3.10+, and commands following the isolated environment setup must use that environment's interpreter. Both instructions were corrected before committing the seed.

**Reusable artifact:** a short review record showing the issue, correction and affected test or requirement. Preserve these reasons when an agent or another engineer resumes the work.

## 7. Validate only what the evidence supports

The development-time validator passed **34/34** fixtures. They include valid drafts, unresolved metadata, invalid ranges, overlaps, unknown assets, malformed hashes, unsafe numbers, crop bounds and extra permission/path fields.

This tests declared JSON invariants. It does not prove media availability, authentic identity, native playback, rendering, authorization enforcement or Android packaging.

The [validation report](VALIDATION.md) names checked and unchecked work. The specification's APK/device/render tests remain required engineering gates.

**Reusable artifact:** command, environment, fixture/version, result, limitations and output references. Never report a proposed acceptance checklist as a completed test.

## 8. Save the process beside the product

The repository handoff includes a root README entry, this process, the specification, engineer/entrepreneur guides, decision register, contract, example and validation evidence. A reader should be able to begin without reconstructing the chat.

This documentation change does not implement the native feature, modify the media engine or activate a publishing service. Git history records the exact saved revision. The review branch is docs/tinyvlc916-process; native implementation is proposed on feat/tinyvlc916.

**Reusable artifact:** a focused commit and reviewable pull request with links to the build entry points and evidence.

## 9. Repeat the loop for every implementation increment

| Stage | Question | Required output |
| --- | --- | --- |
| Intent | Whose task are we completing? | Bounded objective and success criterion |
| Inspect | What code, assets and permissions exist? | Current baseline and dependencies |
| Compose | What exact changes or plan are proposed? | Diff, contract and limits |
| Execute | Is this action within the established scope? | Actual operation/job identity |
| Verify | Did the intended behavior happen? | Tests or provider observations |
| Witness | What can the next person independently check? | Revision, artifacts, outcomes and limitations |

Routine authorized work should proceed without repeated approval prompts. A new external effect, payload change or budget change must satisfy the actual permission boundary. A process document never grants a future agent unrestricted authority.

## Handoff template

Copy this into a work item or PR description and replace every placeholder with a real value.

~~~text
Objective:
User and workflow:
Repository / base commit:
Milestone and work-item ID:
Permitted changes and effects:
Required assets/providers:
Acceptance criteria:
Commands executed:
Observed results:
Artifacts / hashes / revision:
Failures, skips and unresolved questions:
Next bounded work item:
~~~

Keep secrets, private media and reusable permission tokens out of public handoffs. Link governed/private evidence by its appropriate access boundary.

**Next native work:** BUILD-01 — reproduce the pinned baseline and attach the real build manifest and debug-APK evidence. See [Engineering guide](ENGINEER_GUIDE.md).

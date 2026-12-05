# Codex 🚧 · Build TinyVLC916🤳

**TÆ · Tiny Agentic Engineering · æ Laboratory · #OpenSourceware**  
Specification v0.2 · first native product milestone 0.1 · documented 2026-12-05

**Codex 🚧 leads the engineering workflow. The human directs and retains authority.** TinyVLC916 is the proposed mobile 9:16 multimedia workspace built on this VLC Android fork. This directory preserves the product specification, the process that produced it, a portable project contract, validation evidence and practical handoffs.

Codex is the engineering collaborator working on the repository. TinyVLC916 is the product being developed. **TinyLibVLC916🛸** names its proposed playback integration with the upstream LibVLC engine; TinyFFMPEG916 names the planned transformation/rendering adapter. These names identify architectural responsibilities, not completed native integrations or an embedded Codex runtime.

**Current evidence:** repository files inspected; schema and 34 contract fixtures validated. No Tiny Android feature, native build, real-device playback or rendered episode is demonstrated by this documentation seed.

## Command prompt

**🚧#buildfromhere** is the natural-language entry prompt. Lead the engineering handoff with Codex:

> Inspect the current repository, applicable instructions, continuity and evidence. Complete the next bounded task within the user's established authorization, verify the actual result, and save the outcome, process and next handoff.

~~~text
>_ Codex 🚧#buildfromhere
Repository: MYaelMendez/vlc-
Objective: Continue from the current verified state.
~~~

The prompt names the workflow; it is not an installed shell executable or API. Current repository state determines the next task. The prompt does not expand permissions or replace newer work with an old checklist. If blocked, record the concrete blocker and the next required input.

For the current engineering handoff, the next assignment is BUILD-01. Entrepreneurs can begin with the audience and pilot brief. Use the guides below and recheck CONTINUITY.md before proceeding.

## Choose your starting point

| You want to… | Start here |
| --- | --- |
| Continue through æ Studio · Agentic Environments | [Studio proposal and Codex handoff](STUDIO.md) |
| Implement the first native player | [Engineering guide](ENGINEER_GUIDE.md) |
| Build a product or service around it | [Entrepreneur guide](ENTREPRENEUR_GUIDE.md) |
| Understand how the decisions were reached | [Process and handoff](PROCESS.md) |
| Read all requirements and release gates | [Development specification](SPECIFICATION.md) |
| Understand key tradeoffs | [Decision register](DECISIONS.md) |
| Define or validate a portable project | [Project contract](contracts/README.md) |
| See measured checks and unrun tests | [Validation report](VALIDATION.md) |
| Resume the next work item | [Continuity](CONTINUITY.md) |

## The first useful product

Import local media → play and inspect → mark a trim/fit proposal → save → reopen/relink.

This first milestone is a native player with inspectable project state. Rendering, durable narration, natural-language edit proposals and publishing are later milestones with separate acceptance gates. The 9:16 film canvas does not force every device into a fixed-size application window.

## Source and authority

- Product foundation: this repository, pinned at [b74f263f](https://github.com/MYaelMendez/vlc-/commit/b74f263fc053b480eeb071f7e1ab49c7d9dfe66d).
- APK host: application/app. Existing player library: application/vlc-android.
- New feature library: application/tiny916 — proposed, not implemented by this seed.
- Native engine research: [MYaelMendez/NEUROvlc](https://github.com/MYaelMendez/NEUROvlc).
- Current observations and unresolved checks: [baseline.observed.json](baseline.observed.json).

**Many agents. One principal. Context may propagate; authority does not.**

Project JSON is portable data. It cannot authenticate a person, grant device access, authorize uploads or turn a proposal into an executed result.

## Run the contract checks

From the repository root, with Python 3.10+ and the pinned development dependency installed:

~~~sh
python3 docs/tiny916/validation/validate_contract.py --self-test
~~~

See the [engineering guide](ENGINEER_GUIDE.md) for an isolated setup. The command validates declared project data only; it neither opens media nor builds Android.

The [example project](contracts/example-opensourceware.tiny916.json) is deliberately missing media. Its illustrative size/duration declarations are not measurements. It is a starting template, not a rendered #OpenSourceware episode.

## Contribute a bounded increment

Use the [process](PROCESS.md) to choose one milestone and record its outcome. Keep engineering requirements, business hypotheses and observed results distinct. Bring the next change as a focused, reviewable diff with the exact validation evidence.

The contracts are colocated here so this seed can be reused as a single directory. When native integration begins, move them to the source layout selected in the specification and update imports/links; do not maintain divergent copies.

This is an independent fork. Preserve upstream attribution, applicable licenses and the release naming review. See [open-source obligations](SPECIFICATION.md#17-open-source-maintenance-and-release-obligations).

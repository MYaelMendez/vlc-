# Build a business from Tiny916

**Audience:** founders, educators, publishers and implementation teams.  
**Status:** product-development guide. The specification and project contract exist; a Tiny Android build, rendered pilot and commercial offering have not been demonstrated by this documentation.

Start with the [project overview](README.md), follow the [development process](PROCESS.md), and use the [specification](SPECIFICATION.md) for engineering requirements.

## 1. Choose one person and one recurring task

Write a specific problem before choosing features:

> For **[one audience]**, completing **[a recurring media task]** is difficult because **[an observed constraint]**. We will test whether **[one workflow]** improves **[a measurable outcome]** on **[their actual device and connectivity]**.

Possible starting audiences include an educator reviewing classroom clips, a community publisher preparing vertical explainers, or a field team inspecting recordings without reliable connectivity. These are candidate audiences, not validated demand.

Observe the present workflow. Record the steps, time, errors, connectivity requirements and who approves the result. Ask participants to show their own process with media they are allowed to use. Separate the buyer, daily operator and audience; they may be different people.

## 2. Match the promise to the milestone

| Milestone | What a pilot can promise after its engineering gate passes |
| --- | --- |
| 0.1 Tiny Player | Import, play, inspect, propose trim/fit, save and reopen local media |
| 0.2 Tiny Editor | Produce a qualified vertical edit with verified output |
| 0.3 Tiny Voice | Add durable imported/TTS narration and reviewed caption timing |
| 0.4 Tiny Agent | Propose edits from language through bounded tools |
| 1.0 Studio | Integrate production with separately authorized publishing |

For 0.1, demonstrate the source player and saved proposal. Describe exporting as a later milestone. A browser concept, schema test or animated receipt is not evidence of native playback.

Reuse VLC playback, the portable project contract and the documented process. Customize the audience workflow, accessible interface, templates, onboarding and service. Engine changes, new codecs and cross-platform parity need their own engineering justification. Read the [module boundaries](SPECIFICATION.md#4-repository-integration-and-dependencies) and [acceptance gates](SPECIFICATION.md#16-acceptance-matrix).

## 3. Run a small, measurable experiment

Use an agreed cohort and a fixed task. Set success thresholds before testing; adapt them to the audience rather than presenting them as market facts.

| Measure | Capture |
| --- | --- |
| Completion | Participants completing the whole task / participants attempting it |
| Effort | Median task time, plus individual times and interruptions |
| Independence | Tasks completed without facilitator intervention |
| Reliability | Failed imports, crashes, lost projects and failed reopen attempts |
| Comprehension | Whether users can distinguish a proposal from a rendered file |
| Repeat value | Voluntary repeat use and requests tied to an actual recurring task |
| Purchase evidence | Explicit procurement steps or paid commitments, with context |

Keep failures and withdrawals in the denominator. Compare with the observed existing workflow on similar media and devices. Record consent for research recordings and use anonymized findings in public documentation.

**Continue** when the task works and participants demonstrate repeat value. **Revise** when the task succeeds technically but solves the wrong problem. **Stop or narrow** when the engineering cost exceeds the value participants can explain. Record the decision and the evidence.

## 4. Proposed aiPODCAST.me pilot

Prepare a **30-second Spanish introduction to #OpenSourceware** using licensed or participant-owned clips. This is a proposed pilot, not a published episode.

At 0.1, the operator imports media, inspects it, selects ranges and saves a proposal. After the 0.2/0.3 gates pass, add an approved script, an actual narration audio file, reviewed captions and a verified 9:16 render. The operator then decides whether and where to publish.

Evaluate both production effort and audience understanding. Ask viewers to explain the idea in their own words; record confusion rather than treating view counts as proof of learning.

## 5. Test a business model as a hypothesis

| Hypothesis | Evidence needed |
| --- | --- |
| Workshops and onboarding | An organization values a repeatable training outcome enough to procure it |
| Implementation services | A customer has a defined workflow and pays for integration/customization |
| Maintenance and support | Users need ongoing support, updates and a documented response commitment |
| Managed rendering or narration | Convenience justifies the measured processing cost and acceptable data handling |
| Templates and production services | Customers repeatedly need a specific deliverable, with usable content rights |

A hypothetical model is not a pricing recommendation or revenue forecast. Price the service actually delivered, disclose recurring provider costs and define support limits. Offer local operation where it satisfies the task; connected processing must have explicit data and spending boundaries.

## 6. Keep a unit-cost worksheet

Choose a reporting period and record:

- **J:** accepted deliverables.
- **V:** all variable costs, including failed attempts: processing, narration/model usage, transfers, review labor and per-job support.
- **F:** fixed period costs: engineering/maintenance, hosting subscriptions and allocated equipment costs.
- **P:** realized revenue per accepted deliverable, when that model applies.

**Variable cost per accepted deliverable = V / J**  
**Fully allocated cost = (F + V) / J**  
**Contribution per deliverable = P − V / J**

When J is zero, report totals without dividing. Record provider quantities and actual charges; local compute still consumes equipment time, energy and support. Avoid counting the same equipment expense in both F and V. Compare local and connected paths using the same output-quality requirements.

## 7. Give engineering a one-page brief

Copy this into the first pilot issue:

- **Audience / buyer / operator:**
- **Observed task and present alternative:**
- **Device, connectivity and accessibility constraints:**
- **Media supplied and permission to use it:**
- **Single workflow and selected product milestone:**
- **Required output and human reviewer:**
- **Success thresholds and measurement method:**
- **Budget ceiling, owner and review date:**
- **Allowed providers, data egress and publication destination:**
- **Known exclusions and unresolved decisions:**

Fund the next step against evidence: baseline build → useful player → verified export → repeatable customer outcome. Each stage needs its own acceptance record.

Before distributing binaries or offering branded services, complete [specification section 17](SPECIFICATION.md#17-open-source-maintenance-and-release-obligations): exact dependency/source obligations, attribution, release branding and ongoing maintenance. This guide does not replace that review.

**Many agents. One principal. Build the service around work the human can inspect and control.**

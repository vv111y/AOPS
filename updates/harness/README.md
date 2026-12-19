# Weekly harness briefings

[All dated files](https://github.com/vv111y/AOPS/tree/main/updates/harness) · [Engineering guide](../../research/harness.md) · [Publication rules](../README.md)

## Decisions to revisit

| Decision | Evidence and next step |
| --- | --- |
| Which model should coordinate? | [Compare coordinator and worker roles separately](2026-12-11.md). Include escalation, rejected tasks and review in the [accounting check](../../lab/effort.md). |
| Should a session switch to a cheaper model? | [Measure cache reuse and reconstruction](2026-09-25.md) before assuming the new price applies to the same amount of work. |
| How short can the context be? | [Compare across models](2026-11-06.md), [check for lost authority information](2026-10-23.md) and [recover omitted evidence](2026-10-16.md). |
| Can another worker resume the task? | [Check dependencies beyond the checkout](2026-10-09.md), [match the workspace to the session](2026-12-04.md) and [reconcile side effects](../../lab/interruptions.md). |
| When should the supervisor expand the team? | [Check planner quality with a fixed executor](2026-11-13.md) before [testing the timing of delegation](2026-12-18.md). |

## Historical coverage through 18 December 2026

The review recovered subject matter for 14 Fridays and retained 47 dated findings. The count describes this review. New files join search immediately. Dates identify the briefing. A publication or later correction can have a different date. The review used report excerpts, dated claim records for 30 October through 4 December, and the December 18 report. These sources do not establish delivery or the full text of every edition.

| Friday | Dated findings | Focus | Material already covered elsewhere |
| --- | ---: | --- | --- |
| [18 Sep](2026-09-18.md) | 4 | Component changes, refusals, persistent constraints, batching | [Compaction incident](../daily/2026-09-17.md#b20260917-02--context--keep-the-agents-summary-separate-from-its-authority) |
| [25 Sep](2026-09-25.md) | 4 | Pi observations, inference checks, procedures, cache pricing | [Routing context](../../evidence/delegation.md#p012) |
| [2 Oct](2026-10-02.md) | 5 | Fork state, editable history, evaluation and repair | |
| [9 Oct](2026-10-09.md) | 4 | Counterexamples, dependencies, memory and interaction cost | |
| [16 Oct](2026-10-16.md) | 5 | Retry authority, compaction, worker continuity and regression tests | |
| [23 Oct](2026-10-23.md) | 5 | Provenance, handoffs, orchestration and memory lifetime | |
| [30 Oct](2026-10-30.md) | 3 | Model routing, permission boundaries and extension provenance | |
| [6 Nov](2026-11-06.md) | 2 | Task switching and compaction | [Partial telemetry rejection](../../research/harness.md#keep-telemetry-failures-separate-from-job-results) |
| [13 Nov](2026-11-13.md) | 1 | Planner choice | [Scheduler signals](../../research/harness.md#recover-a-ci-wait-after-a-crash), [corrected cost comparison](../../research/harness.md#give-the-controller-custody-of-the-budget) |
| [20 Nov](2026-11-20.md) | 2 | Environment repairs and tool location | [Durable waits](../../research/harness.md#recover-a-ci-wait-after-a-crash) |
| [27 Nov](2026-11-27.md) | 2 | Restore checks and procedural learning | [Log persistence](../../research/harness.md#make-the-shells-behavior-testable), [usage coverage](../../research/harness.md#give-the-controller-custody-of-the-budget) |
| [4 Dec](2026-12-04.md) | 2 | Compaction cost and workspace recovery | [Usage API](../../research/harness.md#give-the-controller-custody-of-the-budget), [delegation cost](../../evidence/delegation.md#p086) |
| [11 Dec](2026-12-11.md) | 4 | Policy checks, model pairing, actual costs and shutdown | |
| [18 Dec](2026-12-18.md) | 4 | Shell tools, parallelism, budget control and snapshots | |

The tests in these entries are proposals. Local results are recorded in the [experiment register](../../lab/experiments.md). Check for later revisions of a source before acting on version-specific claims.

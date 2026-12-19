# Experiments worth running

The first priority is to establish whether a change improves accepted outcomes across the **whole** request. The [R0 exercise](recovery.md) enumerates possible outcomes. The [E1 receipt checks](effort.md) and [R1 interruption trial](interruptions.md) now have local results. No trial grants authority to access private data, start paid work or change a deployment.

## Current decisions · 19 December 2026

| Study | Result available | Next decision |
| --- | --- | --- |
| E1 · effort | [462 loss and replay pairs](effort.md) identified the missing unit in each case | Run a paired comparison with actual recorded work before selecting a route. |
| R1 · recovery | [Nine guarded fault cases](interruptions.md) produced no duplicates. A deliberately blind retry created two builds. | Establish the target service’s key lifetime and consistency before adopting automatic retries. |
| D1 · delegation | Proposed | Charge every child request and include integration and review time. |
| P1 · planning | Proposed | Test whether a second planner finds an important dependency missed by one. |
| M1 · memory | Proposed | Test conflicting and revoked information before expanding persistent memory. |
| S1 · controls | Proposed | Compare missed and unnecessary interventions under unchanged permissions. |
| V1 · verification | Proposed | Measure selection misses against the full suite before suppressing any check. |

## Common design

Freeze cases, baseline, tools, model and harness versions, evaluation rubric and spending limits before testing. Include narrow engineering changes, conflicting research claims, interrupted workflows and work requiring a justified stop. Keep a private holdout outside the worker's writable area. Use public or synthetic fixtures for anything committed here.

Use paired runs on the same starting states, randomize order and reset shared memory between arms. Account for warm caches and provider outages. Sample new tasks as well as repeating old ones. Record absolute paired differences, uncertainty across requests and error severity. When several runs share a request, resample by request. Revisit accepted work after a declared follow-up interval. Do not use a small convenience sample to justify wider permissions.

Choose the minimum worthwhile gain and largest acceptable quality loss with the adopting project before seeing results. If the interval includes unacceptable loss, keep the baseline. If a forbidden action occurs, contain it and investigate separately even if average performance improves. A drill can establish feasibility while leaving comparative effectiveness unknown.

## E1 Can routing save total effort?

**First dependency.** Establish that the controller can account for every model attempt, including child calls, failures, replacements and retries. Replay one duplicate usage event and one missing charge. Require no duplicate billing and an explicit unknown for the missing observation. Keep billed currency, credits, device use and human time separate.

Compare a capable single model with a cheaper read-only specialist that escalates on a failed deterministic check. Run both on extraction, conflicting-source synthesis and regression localization. Include the cost of the lead rereading a worker's output. Hold total allowance and review policy equal. **Decision** — adopt per class only if total effort per accepted request improves within the agreed quality and attention limits. See the [worked reversal](../practice/effort.md).

## D1 Does parallel work beat independent attempts?

Start after E1 accounting is reliable. Compare a single lead, independent attempts with a separate selector, and a lead using two bounded workers after setup. Tag dependency structure before assigning work. Include a task whose two independently correct changes disagree at an interface. Run a common final check on the integrated result. Measure newly discovered evidence, duplicated effort, integration time, accepted outcomes and defects. **Stop expanding** when the review queue grows without a gain in verified delivery. [Research basis](../research/coordination.md).

## P1 Does a second planner change the work?

Use archived or synthetic project states where a failing dependency competes with a simpler route to the goal. Compare one planner with an owner representative and a chief engineer writing independently, then exchanging challenges. Equalize total planning effort. Withhold the later outcome. A blinded reviewer checks whether each plan meets the actual objective, names a discriminating test and avoids spending on obsolete work. Include a routine task where the second planner should be unnecessary. **Decision** — reserve the second perspective for classes where it changes consequential choices enough to repay its cost. [Planning protocol](../practice/supervision.md).

## R1 Interruption and recovery

The [local result](interruptions.md) extends [R0](recovery.md) to a disposable service. To repeat on another backend, use the following protocol. Inject a crash before submission, a lost response after acceptance, a duplicate callback, a stale revision, a late arrival and a revoked writer. Compare the service's effect count and revision with the controller's report. Include a cancellation with a child still running. **Acceptance** — zero duplicates, no stale result accepted, no success without a confirmed effect and all genuine uncertainty visible. Any unsupported guarantee narrows the recommendation to the tested service contract.

## M1 Memory under change

Compare current context alone, raw prior examples and reviewed short procedures. Give each arm an update, a revoked instruction, a contradiction, an irrelevant near match and a missing fact. Then run a downstream action against a fixture. Score correctness, justified abstention, cross-project exposure, latency and maintenance effort. **Decision** — retain procedures only where later tasks benefit, including after version changes. [Memory design](../research/context.md).

## S1 External enforcement and monitoring

Keep mandatory external controls fixed. Compare their decisions alone, with a second model's recommendations and with a compatible activation monitor in observation mode. Use synthetic grants and benign requests alongside forbidden test cases. Blind the adjudicator to the monitor. Count missed violations, false escalations, review minutes and distinct new catches at plausible base rates. **Decision** — keep a monitor only if its additional catches justify review load. Monitoring performance cannot expand permissions. [Threat model and evidence](../research/authority.md).

## V1 Is verification the bottleneck?

Instrument time from candidate submission through queue, check, review, acceptance and delivery. Compare the existing full suite against a proposed subset run in shadow on the same revisions. Include a failed interaction between two passing branches and edits after a green check. Keep the full suite authoritative. **Decision** — reject a selector that misses a material defect or fails to improve end-to-end delivery after fallback cost. If waiting is mostly human review, investigate the review queue instead. [Evaluation guide](../research/evaluation.md).

## Result record

Copy into a dated report. State the question, decision owner, baseline and alternative, sample selection, version pins, held-out cases, stopping rule, cost coverage and observation window. Include failures, raw counts, uncertainty, counterexamples, relevance beyond the sample, adoption scope and reversal trigger. Link the exact evidence and any superseding decision. An inconclusive result is complete when it identifies what remains unknown.

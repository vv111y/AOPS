# Experiments and decisions

All seven studies now have local results. The five linked reports below cover the latest round. The [R0 exercise](recovery.md), [E1 accounting check](effort.md) and [R1 interruption trial](interruptions.md) establish the earlier baselines. These experiments can rule out a bad shortcut or expose a missing test. They cannot authorize paid work, private data access or a deployment change.

See the [decision register](../DECISIONS.md) for recommendations and the [project plan](../PROJECT_PLAN.md) for who can act on them.

## Current decisions · 19 December 2026

| Study | What happened | Decision and remaining evidence |
| --- | --- | --- |
| E1 · effort | [A strict parser](routing.md) resolved 3/12 without asking the lead. All 12 passed after escalation. | Restrict the parser to structured exports. Compare pinned models with complete price and time records before switching. |
| D1 · delegation | [Single, independent and split](routing.md) all passed 12/12. Limiting reports to one fact reduced delivery to 10/12. | Start with one lead. Try a split when workers can supply distinct evidence and the acceptance check can see it all. |
| P1 · planning | [Two blinded reviewers](planning.md) accepted 5/8 solo and 4/8 paired plans. Both approaches missed the same test. | Ask for a specific failure check. Measure rework on unseen project decisions before staffing a standing pair. |
| M1 · memory | [Reviewed procedures](memory.md) passed 14/16. A follow-up using all exact matches passed 16/16 on the same requests. | Filter by project and version before retrieval. Test longer histories, future changes and maintenance time. |
| S1 · controls | [An advisory reviewer](controls.md) flagged nine violations beyond five hard denials. None of 14 benign cases were flagged. | Preserve enforcement. Measure real review load and compare a compatible internal monitor in observation mode. |
| V1 · verification | [A shortcut](verification.md) missed an index defect. Both the repaired shortcut and old full suite missed a changed receipt unit in another test. | Retain full checks and the new regression. Measure queue, review and escaped defects over consecutive revisions. |
| R1 · recovery | [Nine guarded cases](interruptions.md) produced no duplicates. A blind retry created two builds. | Establish the target service’s key lifetime and consistency before adopting automatic retries. |

## Scope of the results

The pilots used public or constructed inputs. The model exercises used separate default-model sessions with role-specific inputs. The stored decisions can be rescored offline. They do not reproduce the original inference. The cases are now public and cannot double as a fresh blind sample. Treat the following design as the standard for adoption. Each report states where the pilot fell short.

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

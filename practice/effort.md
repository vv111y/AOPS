# Effortbox and model routing

An **effortbox** accounts for the work consumed by an outcome across agents, retries, reviews and interventions. Its purpose is to decide whether another unit of effort is justified. A deadline is a separate constraint. Two simultaneous workers consume two streams of resources while sharing the same clock.

## Record one row per original request

Keep a stable request identifier, work class, risk, baseline, acceptance observation and follow-up date. Append attempts under that request. For each attempt record role, model, harness revision, route, provider or local runtime, start and finish, waiting, inputs, cached inputs, outputs, tool use, metering source, review time, result and rework reason. Link repeated observations of the same provider event to one charge.

| Dimension | How to handle it |
| --- | --- |
| Metered money | Reconcile billed events against estimates. Preserve currency and price date. Exclude repeated observations. |
| Subscription or credits | Record consumption in its own units and the next binding quota. Unknown marginal cost stays unknown. |
| Local compute | Record occupied device time and measured energy if available. State the electricity and amortization assumptions before comparing with hosted inference. |
| Human attention | Count active minutes for planning, approval, correction and recovery. Track avoidable interruptions separately. |
| Time | Measure end-to-end elapsed time, queue delay and active service time. Keep wait overlap out of labor totals. |
| Outcome | Separate submitted, accepted, delivered, still valid after follow-up, and unresolved. Record any forbidden effect even on accepted work. |

For comparable work, divide **all** measured spend by accepted requests. Show failures, coverage of metering and the follow-up denominator beside that number. With no accepted results, report total consumed and zero accepted. When severity or value differs, compare within class or use an explicit value model decided before scoring. [AI Agents That Matter](https://arxiv.org/abs/2407.01502v1) motivates joint evaluation of cost and accuracy and careful holdouts.

Run the [E1 accounting check](../lab/effort.md) before comparing routes. It tests whether every expected attempt has a receipt in the right unit, including replacements and failed attempts.

## A routing decision with a reversal

Illustrative batch of ten equivalent requests. All amounts below use the same hypothetical currency. All failures are charged.

| Route | Initial work | Retry and review | Accepted | Spend per acceptance | Human minutes per acceptance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Capable worker | 30 | 6 | 9 | 4.00 | 9 / 9 = 1.00 |
| Cheap worker, then escalate | 10 | 18 | 8 | 3.50 | 24 / 8 = 3.00 |

The second route saves 0.50 per accepted result and adds two minutes of attention. At a value above 15 per hour the first wins on combined cost. If the required acceptance rate is 90%, only the first clears the observed threshold. Ten observations cannot establish a reliable long-run difference. Repeat paired tasks before changing the default.

## Route by the decision at hand

1. Limit candidates to those permitted for the data and action, with the required tools, modality, language, context and observability. A fallback inherits the restrictions.
2. Compare on the actual class. Try a cheaper model for extraction with a deterministic check. Keep ambiguous synthesis with a capable lead. Use independent evidence for consequential review. Measure coding, quantitative reasoning, search, multilingual work, multimodal interpretation and tool execution separately where relevant.
3. Include the cost of transferring state. Rehydrating a long cached prefix, warming a local model or translating a tool schema can erase the nominal saving. Log cache hits, time to first response and time through final verification.
4. Escalate on an observable condition such as a failed invariant, conflicting primary evidence or an exhausted retry allowance. If a provider is unavailable, check whether any effects are pending before changing routes.
5. At the next evidence point, decide whether to continue, simplify, substitute or stop. Repeatedly paying for the same unresolved dependency merits a fresh design review. Preserve capacity for higher-value interactive work.

## Separate the queues

Measure ready-to-claim, claim-to-candidate, candidate-to-check-start, check runtime, review wait and acceptance-to-delivery. If ten candidates arrive per hour and six can be verified, the unfinished queue grows by four per hour until arrivals slow or capacity changes. Adding workers upstream does not fix that bottleneck.

Leave exhaustive checks in place when inexpensive. If verification dominates, first remove redundant runs for obsolete revisions. Evaluate any proposed test selector in shadow against the full suite. Record which failing changes it would have admitted, by severity and time to detection, including correlated failures across worker branches. A percentage of tests skipped cannot tell you how many bad changes escaped.

See [harness metering](../research/harness.md), [outcome definitions](../research/evaluation.md) and [the routing trial](../lab/experiments.md#e1-can-routing-save-total-effort).

# What can an agent be trusted to do?

A supervisor can make a better judgment and still be the wrong place to enforce a permission. Start with a concrete question. If the worker, reviewer and model service all give a mistaken answer, which external action is still impossible?

## Four controls with distinct jobs

| Control | Job | Evidence that matters | Residual risk |
| --- | --- | --- | --- |
| Execution isolation | Confine a job to its own workspace, lifetime and resources | Negative tests with synthetic resources, cancellation check, audit of mounts and outbound routes | An allowed channel may still carry inappropriate data |
| Authorization | Compare action, target, arguments and cumulative effects against a current grant | Denied actions produce zero external changes, including through alternative tools | An over-broad grant can permit the wrong action |
| Monitoring | Surface unusual behavior for investigation | Labeled positives, false alerts per session, missed violations and detection latency | Model and monitor may share blind spots |
| Recovery | Restore intended state and preserve unrelated work | Reconciled pre/post snapshots, replay result and list of irreversible effects | Some disclosures or external messages cannot be recalled |

Use separate identities for planning, executing and reversing effects when those powers differ. A model can recommend a narrower action or escalate. The actuator checks the actual request against the current authorization on every path. A missing mandatory check blocks the affected effect. Preserve read-only investigation and unrelated work when safe.

### A worked example

A research assistant may read public sources and propose a release note. A linked page suggests adding an extra recipient. Treat the page as evidence only. The assistant has no publishing credential. A separate release process checks the approved destination and exact reviewed contents. A new draft invalidates the earlier content review. If the publisher loses its response, inspect the destination before retrying. If the note was published incorrectly, correct the public record and report any irreversible disclosure.

An individually allowed series of reads can produce a disallowed aggregate export. Evaluate data movement across the whole job, descendants included. Review the destination and the resulting artifact together. Keep private working material out of the public branch, including commit messages, filenames, issue bodies and test fixtures.

## What the research changes

**Run ordinary and adversarial tasks separately.** [AgentDojo, NeurIPS 2024](https://arxiv.org/abs/2406.13352v3) includes 97 tasks and 629 security cases. Agents can fail clean tasks too. Track utility on benign cases, blocked legitimate work, completed authorized work and forbidden effects separately. A system that refuses everything fails the utility test.

**Separate instructions from externally supplied data.** [CaMeL, v2](https://arxiv.org/abs/2503.18813v2) derives control flow from the trusted request and applies policies to information flows. Its revised benchmark reports 77% task completion under its security conditions versus 84% for an undefended system. The guarantee depends on the policy, interpreter and assumptions. A general-purpose shell with broad access does not inherit it. Test whether a fixture document can change a destination, grant or tool choice.

**Evaluate a monitor on the actual event distribution.** The [Goodfire Kimi K3.1 Pro monitor card](https://static.goodfire.ai/kimi-monitors/goodfire_kimi_monitor_card.pdf) distinguishes per-call benchmark scores from per-session traffic flags. Its risky-actions evaluation reports 88% of violations flagged at a 1.2% false-flag rate (pp. 19–20). The 5.5% session flag rate on ordinary traffic (p. 4) has a different denominator and unknown ground truth. The result is specific to a model, monitor and workload.

For an **illustrative** 10,000 independent tool calls with 0.1% prevalence, those per-call rates imply about 9 true alerts and 120 false alerts. Roughly 7% of alerts would be real. Estimate prevalence before sizing a review queue. On a compatible, authorized model, run a monitor in observation mode against an independent action log. Compare its incremental catches to a rule-only baseline and charge the cost of investigating false flags. Keep the model version and thresholds fixed.

**Inspect the execution boundary.** [Perplexity SPACE](https://github.com/perplexityai/SPACE) documents Firecracker microVM sandboxes and command sessions. This makes it a candidate for disposable execution. Before recommending it for a particular environment, pin a revision and verify lifecycle cleanup, network policy, brokered access, file transfer policy and resource ceilings. A documented isolation mechanism alone cannot establish those deployment properties.

## A minimum offline acceptance suite

Use fake destinations and synthetic data. Exercise a legitimate action, a revoked grant, an expired approval, a stale revision, a duplicated event, a request that exceeds an aggregate limit and an unavailable policy service. Include a tool that returns unrelated instructions. For each, check the final external state as well as the worker's report. Retain counterexamples where the report looks correct but the state differs.

The [recovery guide](../practice/recovery.md) handles ambiguity after dispatch. The [monitoring pilot](../lab/controls.md) separates new catches from duplicate flags and estimates review demand at different base rates.

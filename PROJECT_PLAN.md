# AOPS project plan

Updated 19 December 2026 · [Decisions](DECISIONS.md) · [Study results](lab/experiments.md) · [Evidence policy](METHOD.md) · [Intake](updates/README.md)

**Objective.** Improve how agents deliver verified work across projects. AOPS should be able to show which decision changed, why, what the change cost and whether the benefit lasted. The next milestone is to follow one recommendation from a source through use and independent follow-up. Start with AOPS's own intake process.

## What the audit established

At the [opening revision](https://github.com/vv111y/AOPS/commit/4def960a50126b8cebcd775834df26e075f026e0) there were 405 findings and 25 owner contributions. The audit added the whole-project review requirement, bringing the total to 431 records. These are entries, not independent replications. Seven studies have bounded results. None establishes that a different project has adopted a method or realized a saving.

| Area | Evidence on 19 December | Unresolved risk |
| --- | --- | --- |
| Research intake | [144 founding findings](evidence/README.md), 22 later podcast entries, [47 weekly findings](updates/harness/README.md) and [192 daily findings](updates/daily/README.md). The latest available outputs were compared with the corresponding files. | Historical report access is partial. Four daily dates are unconfirmed. Podcast coverage from 21 November through 4 December remains uncertain. The Friday record is a backfill through 18 December. |
| Recurring operation | One recent podcast finding was traced from a report to its saved UTC slot. The daily research report, reconciliation and weekly publication are distinct responsibilities. | A saved configuration or successful scheduler status cannot prove a complete transfer. The first daily reconciliation and the first subsequent Friday publication still need observation. |
| Editorial quality | [A02](DECISIONS.md#a02--preserve-new-evidence-without-double-counting) connects new detail to an existing interview. Original evidence and corrections stay visible. | Text comparison can miss a repeated claim expressed differently. A link check cannot establish source support. |
| Experiment quality | The [seven studies](lab/experiments.md) exposed information loss, approval gaps and a defect missed by two checks. | Small synthetic batches, shared model families and reused cases limit transfer. The studied workloads do not cover the full capability range. |
| Application | The [decision register](DECISIONS.md) assigns each recorded owner input to a question, a responsible role and a reopening condition. | The first receiving project still needs to report a measured outcome. An open proposal remains a proposal. |

## Responsibility and scope

- **Owner** sets objectives, spending boundaries and acceptable risk. Escalate a material authority change, irreversible commitment, new spend or unresolved objective conflict.
- **AOPS research lead** selects decisions, evaluates sources, freezes trials and publishes methods, examples, counterexamples, limitations and recommendations. One integrator maintains the shared plan.
- **Independent reviewer** checks the result against a requirement and challenges the supervisor's own choice of metric and evidence. Separate outcome correctness, process compliance and effort.
- **Coordinating team** assigns operational ownership and capacity, resolves cross-project dependencies and records adoption, adaptation or rejection. The infrastructure team retains runtime and identity controls. Collection and long-lived storage stay with their respective services.
- **Receiving project** owns its private data, task mix, tests, live authority, rollback and eventual outcome. A method can move between projects without transferring those responsibilities.

## Ordered work

Dates below are proposed review points in Toronto time. They do not create schedules or imply that a run succeeded. Continue other ready work when one dependency is unavailable.

| Order | Work and accountable role | Completion evidence | If blocked |
| --- | --- | --- | --- |
| 1 · Now | Intake editor checks the first reconciliation after 19 December at 20:05 and the next Friday report after 25 December at 08:00. Observe the next podcast correction or extension. | Compare source content, eligibility and saved records. Distinguish a new entry, an existing match, a reviewed no-change, an unavailable source and a failed or unverified write. Resolve a lost acknowledgement by reading the destination first. | Preserve the unresolved source and date privately. Continue the other streams. An absent file alone is inconclusive. |
| 2 · In parallel | AOPS lead tests whether the intake process transfers accurately. Reviewer builds fresh cases covering a correction, syndication, independent replication, a missing report and interrupted publication to a disposable destination. | Compare ordinary review with an independent second check on the same cases. Count missed changes, false holds, duplicate effects, review time and confirmed saves. No unsafe publication. | Run offline. Defer frequency and cost claims until real eligible reports can be compared. |
| 3 · Next | Supervisor tests a finite queue with approved successors and compares scoped retrieval against compact procedures. | On unseen tasks, record accepted requests, idle time with feasible work, unsafe expansion, wrong writes, foreign records and cost of maintenance. Include non-coding work and a changed tool version. | Prefer the simpler policy if evidence is inconclusive. Keep later batches independent of the first scoring key. |
| 4 · As inputs arrive | Runtime owner and research lead reconcile observed usage, then compare single, routed and delegated work. | Match original requests to actual routes, all children, failures and final outcomes. Reconcile credits, subscription usage, currency, machine time and review time separately. Agree on quality and effort limits before the comparison. | Do not infer savings from byte counts or unpriced calls. Maintain the current route and withhold budget automation. |
| 5 · Transfer | Coordinating team selects one reversible receiving workflow, preferably read-only evidence review. Run the candidate alongside current practice before changing behavior. | Record recipient, baseline revision, expected improvement, acceptance rule, decision and rollback. Check after one operating cycle and again after a relevant change. Record regressions and unresolved observations. | A closed research trial can remain unadopted. Defer live changes when authority or follow-up is missing. |

## Additional resources and what each unlocks

| Needed from | Smallest useful input | Decision unlocked |
| --- | --- | --- |
| Report owner | Missing dated output or a traceable source for 28, 30 and 31 October and 5 December, plus the uncertain podcast interval. Original chat evidence for disputed authorship. | Close historical gaps. Current work can proceed without them. |
| Receiving team | Sanitized consecutive requests across work classes, versioned starting states, later outcomes, human decisions and review times. Reserve unseen examples and failed attempts. | Independent validation of planning, memory, handoffs and oversight. Set tolerable loss by severity before opening the holdout. |
| Runtime and metering owners | At least two approved, identifiable model routes, dispatch and settlement receipts, retry and fallback links, local timing and a defined spending allowance. | Cost per accepted request, actual fallback behavior and the case for a cheaper route. Start with ordinary authorized usage. |
| Service maintainer | Disposable integration target with stated key expiry, consistency, revocation and retry behavior. Comparable CI, review and delivery timestamps. | Test recovery beyond the local fixture and decide whether checks actually delay delivery. |
| Model operator, optional | Authorized instrumented model, compatible monitor, fixed observation point, independent labels and review budget. | Compare internal signals with external review in observation mode. This is independent of the intake, planning and accounting work. |

No additional hardware or paid service is a prerequisite for steps 1–3. The plan assumes existing capacity and makes no purchase or access commitment.

## Review and revision

At the first review after **26 December**, reconcile the first week of transfers and check for unassigned owner contributions. At the first review after **19 January 2027**, revisit the queue, resource gaps, comparative cost evidence and one receiving workflow. Review earlier after an unsafe outcome, material contradiction, repeated publication failure or changed project objective. These checkpoints are planning targets.

1. Recover current main, open issues and active work. Run `python3 kb.py --check` and `python3 kb.py --decisions`. A new proposal can remain pending without blocking ingestion.
2. Compare eligible items with actual saved content. Keep unknown coverage separate from reviewed no-change. Revisit the best supported external findings and search independently for contrary evidence when a decision depends on a single source.
3. For each material change, update the affected decision with the date, source, prediction, result, confidence, remaining uncertainty and next owner. Preserve prior observations. Record an explicit reason when a promising method is retired.
4. Judge progress by verified outcomes per original request, additional defects or exposure, complete cost per accepted request and owner attention. Report missing denominators. Do not optimize the number of articles or tasks generated.
5. Reorder the next finite queue, separate resource-dependent work and update this plan in the same review. Publish only public evidence and safe summaries. Keep operational traces and detailed dependency records with their owners.

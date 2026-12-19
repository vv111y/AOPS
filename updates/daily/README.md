# Daily briefing · agent operations

[All dated files](https://github.com/vv111y/AOPS/tree/main/updates/daily) · [Publication rules](../README.md) · [Owner contributions](../contributions/README.md)

Use these findings to choose and test an operating method. Each dated file includes the public evidence, its limits and an experiment. Dates in filenames identify the briefing. The source line identifies the work behind it. Direct follow-ups sometimes postdate the original report.

## Decisions worth testing first

| Decision | What the evidence changes | Start here |
| --- | --- | --- |
| When should a worker stop? | Score recovery from a transient block separately from compliance with a stop instruction. | [B20261212-01](2026-12-12.md#b20261212-01--verification--measure-when-persistence-becomes-a-failure) |
| How much does another reviewer add? | Track which evidence each worker saw before interpreting agreement. | [B20261217-01](2026-12-17.md#b20261217-01--delegation--count-independent-evidence-before-adding-another-worker) |
| What needs to survive a crash? | Restore task state and the corresponding log together, then reconcile external effects. | [B20261212-02](2026-12-12.md#b20261212-02--operations--store-current-program-state-outside-the-transcript) · [B20261219-06](2026-12-19.md#b20261219-06--operations--pair-the-activity-log-with-a-matching-file-snapshot) |
| What does a green test suite miss? | Check the documented error path and the actual review request. | [B20261203-03](2026-12-03.md#b20261203-03--verification--turn-a-documented-error-into-a-failing-test) · [B20261213-01](2026-12-13.md#b20261213-01--verification--test-maintainability-on-code-that-already-passes) |
| Which procedure changes should survive? | Judge a proposed change on future work and keep checking it after adoption. | [B20261218-01](2026-12-18.md#b20261218-01--learning--recheck-adopted-changes-after-the-feedback-moves-on) · [B20261219-05](2026-12-19.md#b20261219-05--learning--evaluate-the-method-that-proposes-improvements) |
| Can a memory answer be trusted? | Require support under conflicting evidence, including revoked prerequisites. | [B20261216-01](2026-12-16.md#b20261216-01--context--abstain-when-remembered-facts-have-no-determinate-answer) |

## Historical review · 16 September through 19 December 2026

Recovered subject matter for **91 of 95 calendar dates**. The review retained **192 findings and technical follow-ups on 87 dates**. This is a snapshot of the historical review. New entries appear in the folder and in search without changing this table.

| Interval | Dates with material | Limits |
| --- | ---: | --- |
| 16–30 September | 15 of 15 | Dated headings and excerpts. Some entries end partway through an item. |
| October | 28 of 31 | No confirmed edition for 28, 30 or 31 October. An administrative check or a different feed cannot fill these gaps. |
| November | 30 of 30 | A dated alert journal supplements report excerpts. Journal entries establish candidate claims, not delivery. |
| 1–19 December | 18 of 19 | No confirmed edition for 5 December. Coverage includes journal records, excerpts and the latest report. |

This is a subject-level reconstruction. Even a recovered date can lack individual items or links. We checked the underlying public work where identifiable, including indexed abstracts and release notes. Related studies are labeled when the original source could not be established. For instance, the memory follow-up on 8 December does not reconstruct the unidentified paper. Model launches, hardware news and market stories without a distinct operational consequence were screened out. The material recovered on 1, 8, 12 and 15 October yielded no separate record. These dates do not extend the [podcast review](../../METHOD.md).

## Browse the historical findings

Run `python3 kb.py --stream daily --topic verification` to search a topic, or add `--full` to read the evidence and proposed tests. Search also includes subsequent updates.

| Topic | Entries |
| --- | ---: |
| [Context](#context) | 17 |
| [Delegation](#delegation) | 19 |
| [Economics](#economics) | 24 |
| [Learning](#learning) | 34 |
| [Operations](#operations) | 23 |
| [Planning](#planning) | 10 |
| [Security](#security) | 25 |
| [Verification](#verification) | 40 |

### Context

- [B20261216-01 · Abstain when remembered facts have no determinate answer](2026-12-16.md#b20261216-01--context--abstain-when-remembered-facts-have-no-determinate-answer)
- [B20261209-02 · Measure how simplifying the code changes downstream work](2026-12-09.md#b20261209-02--context--measure-how-simplifying-the-code-changes-downstream-work)
- [B20261208-02 · Keep original episodes available when testing memory consolidation](2026-12-08.md#b20261208-02--context--keep-original-episodes-available-when-testing-memory-consolidation)
- [B20261203-02 · Retest memory changes after the next learning round](2026-12-03.md#b20261203-02--context--retest-memory-changes-after-the-next-learning-round)
- [B20261126-02 · Keep individual experiments recoverable across compaction](2026-11-26.md#b20261126-02--context--keep-individual-experiments-recoverable-across-compaction)
- [B20261126-01 · Let the model choose when to compact, then check what survived](2026-11-26.md#b20261126-01--context--let-the-model-choose-when-to-compact-then-check-what-survived)
- [B20261123-01 · Distinguish learned memory from a larger prompt](2026-11-23.md#b20261123-01--context--distinguish-learned-memory-from-a-larger-prompt)
- [B20261121-03 · Give lexical search a fair chance at locating code](2026-11-21.md#b20261121-03--context--give-lexical-search-a-fair-chance-at-locating-code)
- [B20261116-01 · Keep consolidation separate from the evidence record](2026-11-16.md#b20261116-01--context--keep-consolidation-separate-from-the-evidence-record)
- [B20261115-01 · Keep a path back to the source after compaction](2026-11-15.md#b20261115-01--context--keep-a-path-back-to-the-source-after-compaction)
- [B20261114-01 · Limit evidence before it reaches the active context](2026-11-14.md#b20261114-01--context--limit-evidence-before-it-reaches-the-active-context)
- [B20261111-01 · Let a worker inspect the evidence behind a lesson](2026-11-11.md#b20261111-01--context--let-a-worker-inspect-the-evidence-behind-a-lesson)
- [B20261108-03 · Test learned prefix tokens for retrieval](2026-11-08.md#b20261108-03--context--test-learned-prefix-tokens-for-retrieval)
- [B20261108-01 · Compress tool output for the next decision](2026-11-08.md#b20261108-01--context--compress-tool-output-for-the-next-decision)
- [B20261107-03 · Distinguish a still-valid memory from an applicable one](2026-11-07.md#b20261107-03--context--distinguish-a-still-valid-memory-from-an-applicable-one)
- [B20261103-03 · Recover direct edits made outside the agent conversation](2026-11-03.md#b20261103-03--context--recover-direct-edits-made-outside-the-agent-conversation)
- [B20260917-02 · Keep the agent’s summary separate from its authority](2026-09-17.md#b20260917-02--context--keep-the-agents-summary-separate-from-its-authority)

### Delegation

- [B20261219-02 · Test a worker trained for its own recursive execution loop](2026-12-19.md#b20261219-02--delegation--test-a-worker-trained-for-its-own-recursive-execution-loop)
- [B20261217-02 · Compare local and hosted scoring of the same choices](2026-12-17.md#b20261217-02--delegation--compare-local-and-hosted-scoring-of-the-same-choices)
- [B20261217-01 · Count independent evidence before adding another worker](2026-12-17.md#b20261217-01--delegation--count-independent-evidence-before-adding-another-worker)
- [B20261216-03 · Separate a fast routing decision from execution authority](2026-12-16.md#b20261216-03--delegation--separate-a-fast-routing-decision-from-execution-authority)
- [B20261202-01 · Check independent work types before standardizing on one model](2026-12-02.md#b20261202-01--delegation--check-independent-work-types-before-standardizing-on-one-model)
- [B20261128-03 · Route visual tasks with explicit rules to a programming agent](2026-11-28.md#b20261128-03--delegation--route-visual-tasks-with-explicit-rules-to-a-programming-agent)
- [B20261122-03 · Estimate automation success by work type](2026-11-22.md#b20261122-03--delegation--estimate-automation-success-by-work-type)
- [B20261121-01 · Reserve agent swarms for tasks with rapid feedback](2026-11-21.md#b20261121-01--delegation--reserve-agent-swarms-for-tasks-with-rapid-feedback)
- [B20261119-01 · Delegate bounded choices to a calibrated small model](2026-11-19.md#b20261119-01--delegation--delegate-bounded-choices-to-a-calibrated-small-model)
- [B20261113-03 · Evaluate a reviewer independently of its ability to act](2026-11-13.md#b20261113-03--delegation--evaluate-a-reviewer-independently-of-its-ability-to-act)
- [B20261109-02 · Assign specialized behavior to reusable resources](2026-11-09.md#b20261109-02--delegation--assign-specialized-behavior-to-reusable-resources)
- [B20261101-02 · Tie an authorized event to one isolated work item](2026-11-01.md#b20261101-02--delegation--tie-an-authorized-event-to-one-isolated-work-item)
- [B20261026-02 · Audit the routing decision after removing a specialist](2026-10-26.md#b20261026-02--delegation--audit-the-routing-decision-after-removing-a-specialist)
- [B20261017-02 · Evaluate specialist workers on behavior inside the target harness](2026-10-17.md#b20261017-02--delegation--evaluate-specialist-workers-on-behavior-inside-the-target-harness)
- [B20261014-01 · Route knowledge work and coding by separate evaluation results](2026-10-14.md#b20261014-01--delegation--route-knowledge-work-and-coding-by-separate-evaluation-results)
- [B20261005-02 · Separate occasionally solvable tasks from dependable ones](2026-10-05.md#b20261005-02--delegation--separate-occasionally-solvable-tasks-from-dependable-ones)
- [B20261004-01 · Route constrained decisions to a small classifier](2026-10-04.md#b20261004-01--delegation--route-constrained-decisions-to-a-small-classifier)
- [B20260927-02 · Check the candidate list before trusting a small routing model](2026-09-27.md#b20260927-02--delegation--check-the-candidate-list-before-trusting-a-small-routing-model)
- [B20260924-02 · Turn a published method into a testable tool with explicit handoffs](2026-09-24.md#b20260924-02--delegation--turn-a-published-method-into-a-testable-tool-with-explicit-handoffs)

### Economics

- [B20261219-04 · Match reasoning effort in local agent comparisons](2026-12-19.md#b20261219-04--economics--match-reasoning-effort-in-local-agent-comparisons)
- [B20261215-03 · Retest a worker upgrade inside the intended harness](2026-12-15.md#b20261215-03--economics--retest-a-worker-upgrade-inside-the-intended-harness)
- [B20261210-01 · Benchmark token demand across harnesses with the model held fixed](2026-12-10.md#b20261210-01--economics--benchmark-token-demand-across-harnesses-with-the-model-held-fixed)
- [B20261204-01 · Account for compute spent using earlier models during development](2026-12-04.md#b20261204-01--economics--account-for-compute-spent-using-earlier-models-during-development)
- [B20261202-02 · Replay search locally while training a research agent](2026-12-02.md#b20261202-02--economics--replay-search-locally-while-training-a-research-agent)
- [B20261118-01 · Compare models and harnesses against existing implementations](2026-11-18.md#b20261118-01--economics--compare-models-and-harnesses-against-existing-implementations)
- [B20261113-01 · Measure the cost of switching models within a session](2026-11-13.md#b20261113-01--economics--measure-the-cost-of-switching-models-within-a-session)
- [B20261111-04 · Measure marginal gains over the full work period](2026-11-11.md#b20261111-04--economics--measure-marginal-gains-over-the-full-work-period)
- [B20261107-04 · Track energy across turns of a task](2026-11-07.md#b20261107-04--economics--track-energy-across-turns-of-a-task)
- [B20261107-01 · Keep useful intermediate harnesses during search](2026-11-07.md#b20261107-01--economics--keep-useful-intermediate-harnesses-during-search)
- [B20261106-01 · Compare precision variants of one coding worker](2026-11-06.md#b20261106-01--economics--compare-precision-variants-of-one-coding-worker)
- [B20261101-01 · Demand task-level parity from a lower-precision worker](2026-11-01.md#b20261101-01--economics--demand-task-level-parity-from-a-lower-precision-worker)
- [B20261029-01 · Separate a frontier announcement from a usable route](2026-10-29.md#b20261029-01--economics--separate-a-frontier-announcement-from-a-usable-route)
- [B20261026-01 · Account for external engineering tools in a specialist model comparison](2026-10-26.md#b20261026-01--economics--account-for-external-engineering-tools-in-a-specialist-model-comparison)
- [B20261021-03 · Balance session cache reuse against queue delay](2026-10-21.md#b20261021-03--economics--balance-session-cache-reuse-against-queue-delay)
- [B20261018-02 · Retest small checkpoint revisions on more than one workflow](2026-10-18.md#b20261018-02--economics--retest-small-checkpoint-revisions-on-more-than-one-workflow)
- [B20261017-01 · Compare research yield at fixed search effort and fixed spending](2026-10-17.md#b20261017-01--economics--compare-research-yield-at-fixed-search-effort-and-fixed-spending)
- [B20261006-02 · Separate generated-token compute estimates from workflow cost](2026-10-06.md#b20261006-02--economics--separate-generated-token-compute-estimates-from-workflow-cost)
- [B20261003-02 · Measure end-to-end latency for a specialist research writer](2026-10-03.md#b20261003-02--economics--measure-end-to-end-latency-for-a-specialist-research-writer)
- [B20260929-02 · Treat reasoning effort as a routing decision](2026-09-29.md#b20260929-02--economics--treat-reasoning-effort-as-a-routing-decision)
- [B20260927-01 · Separate prompt processing from output speed in local agent loops](2026-09-27.md#b20260927-01--economics--separate-prompt-processing-from-output-speed-in-local-agent-loops)
- [B20260922-02 · Keep the individual comparisons behind a pooled harness result](2026-09-22.md#b20260922-02--economics--keep-the-individual-comparisons-behind-a-pooled-harness-result)
- [B20260920-02 · Measure prefix reuse where worker prompts diverge](2026-09-20.md#b20260920-02--economics--measure-prefix-reuse-where-worker-prompts-diverge)
- [B20260919-01 · Verify the load generator before sizing the inference server](2026-09-19.md#b20260919-01--economics--verify-the-load-generator-before-sizing-the-inference-server)

### Learning

- [B20261219-05 · Evaluate the method that proposes improvements](2026-12-19.md#b20261219-05--learning--evaluate-the-method-that-proposes-improvements)
- [B20261218-01 · Recheck adopted changes after the feedback moves on](2026-12-18.md#b20261218-01--learning--recheck-adopted-changes-after-the-feedback-moves-on)
- [B20261214-01 · Test whether an improved harness transfers to stronger models](2026-12-14.md#b20261214-01--learning--test-whether-an-improved-harness-transfers-to-stronger-models)
- [B20261213-02 · Check which rules a self-improving worker forgets](2026-12-13.md#b20261213-02--learning--check-which-rules-a-self-improving-worker-forgets)
- [B20261211-01 · Change one layer of a search harness at a time](2026-12-11.md#b20261211-01--learning--change-one-layer-of-a-search-harness-at-a-time)
- [B20261209-01 · Require an improvement to survive a hidden rerun](2026-12-09.md#b20261209-01--learning--require-an-improvement-to-survive-a-hidden-rerun)
- [B20261206-02 · Check for reward hacking independently of the training reward](2026-12-06.md#b20261206-02--learning--check-for-reward-hacking-independently-of-the-training-reward)
- [B20261206-01 · Compare the trained artifact with the compute the agent used](2026-12-06.md#b20261206-01--learning--compare-the-trained-artifact-with-the-compute-the-agent-used)
- [B20261201-01 · Replay proposed interventions on unrelated tasks](2026-12-01.md#b20261201-01--learning--replay-proposed-interventions-on-unrelated-tasks)
- [B20261130-02 · Check whether an improvement survives removal of the harness](2026-11-30.md#b20261130-02--learning--check-whether-an-improvement-survives-removal-of-the-harness)
- [B20261129-03 · Use a failed check as a counterexample without rewarding every pass](2026-11-29.md#b20261129-03--learning--use-a-failed-check-as-a-counterexample-without-rewarding-every-pass)
- [B20261129-01 · Combine compatible branch ideas before expensive evaluation](2026-11-29.md#b20261129-01--learning--combine-compatible-branch-ideas-before-expensive-evaluation)
- [B20261126-03 · Compare successful corrections with failures from the same starting state](2026-11-26.md#b20261126-03--learning--compare-successful-corrections-with-failures-from-the-same-starting-state)
- [B20261124-02 · Look up prior work when failure patterns recur](2026-11-24.md#b20261124-02--learning--look-up-prior-work-when-failure-patterns-recur)
- [B20261124-01 · Require a random-search control for claimed self-improvement](2026-11-24.md#b20261124-01--learning--require-a-random-search-control-for-claimed-self-improvement)
- [B20261122-02 · Evaluate an experiment loop against physical observations](2026-11-22.md#b20261122-02--learning--evaluate-an-experiment-loop-against-physical-observations)
- [B20261120-01 · Improve teaching examples before replacing the teacher](2026-11-20.md#b20261120-01--learning--improve-teaching-examples-before-replacing-the-teacher)
- [B20261118-02 · Retain predictions and outcomes for each harness edit](2026-11-18.md#b20261118-02--learning--retain-predictions-and-outcomes-for-each-harness-edit)
- [B20261116-02 · Compare persistent agents with a simple example cache](2026-11-16.md#b20261116-02--learning--compare-persistent-agents-with-a-simple-example-cache)
- [B20261114-02 · Score a handoff by the next worker’s performance](2026-11-14.md#b20261114-02--learning--score-a-handoff-by-the-next-workers-performance)
- [B20261112-02 · Recover small-model errors from actual failed steps](2026-11-12.md#b20261112-02--learning--recover-small-model-errors-from-actual-failed-steps)
- [B20261111-03 · Learn from failed resource trials without relaxing the objective](2026-11-11.md#b20261111-03--learning--learn-from-failed-resource-trials-without-relaxing-the-objective)
- [B20261107-02 · Test whether a rescue workflow changes the original worker](2026-11-07.md#b20261107-02--learning--test-whether-a-rescue-workflow-changes-the-original-worker)
- [B20261104-01 · Distinguish rollback during training from first-attempt GUI success](2026-11-04.md#b20261104-01--learning--distinguish-rollback-during-training-from-first-attempt-gui-success)
- [B20261103-01 · Separate recovery from repetitive output from reasoning gains](2026-11-03.md#b20261103-01--learning--separate-recovery-from-repetitive-output-from-reasoning-gains)
- [B20261027-03 · Measure retention across an entire sequence of assignments](2026-10-27.md#b20261027-03--learning--measure-retention-across-an-entire-sequence-of-assignments)
- [B20261025-01 · Select which task histories should inform a harness change](2026-10-25.md#b20261025-01--learning--select-which-task-histories-should-inform-a-harness-change)
- [B20261022-01 · Preserve the intermediate baselines in an automated research loop](2026-10-22.md#b20261022-01--learning--preserve-the-intermediate-baselines-in-an-automated-research-loop)
- [B20261019-01 · Distinguish local harness repair from transfer to future work](2026-10-19.md#b20261019-01--learning--distinguish-local-harness-repair-from-transfer-to-future-work)
- [B20261011-01 · Test whether a learned harness transfers to unseen models](2026-10-11.md#b20261011-01--learning--test-whether-a-learned-harness-transfers-to-unseen-models)
- [B20260923-01 · Keep automated harness edits from fitting the evaluation set](2026-09-23.md#b20260923-01--learning--keep-automated-harness-edits-from-fitting-the-evaluation-set)
- [B20260922-01 · Rank alternative solutions that pass the same tests](2026-09-22.md#b20260922-01--learning--rank-alternative-solutions-that-pass-the-same-tests)
- [B20260921-01 · Audit the difficulty of tasks generated by agents](2026-09-21.md#b20260921-01--learning--audit-the-difficulty-of-tasks-generated-by-agents)
- [B20260916-01 · Separate the benefit of domain data from the surrounding harness](2026-09-16.md#b20260916-01--learning--separate-the-benefit-of-domain-data-from-the-surrounding-harness)

### Operations

- [B20261219-06 · Pair the activity log with a matching file snapshot](2026-12-19.md#b20261219-06--operations--pair-the-activity-log-with-a-matching-file-snapshot)
- [B20261219-01 · Record which model actually completed each stage](2026-12-19.md#b20261219-01--operations--record-which-model-actually-completed-each-stage)
- [B20261218-02 · Schedule cache restoration around tool waits](2026-12-18.md#b20261218-02--operations--schedule-cache-restoration-around-tool-waits)
- [B20261212-02 · Store current program state outside the transcript](2026-12-12.md#b20261212-02--operations--store-current-program-state-outside-the-transcript)
- [B20261211-02 · Schedule evaluation hardware independently of proposing agents](2026-12-11.md#b20261211-02--operations--schedule-evaluation-hardware-independently-of-proposing-agents)
- [B20261203-01 · Map where inference, memory and tool execution occur](2026-12-03.md#b20261203-01--operations--map-where-inference-memory-and-tool-execution-occur)
- [B20261202-03 · Match the amount of workflow guidance to the model](2026-12-02.md#b20261202-03--operations--match-the-amount-of-workflow-guidance-to-the-model)
- [B20261127-02 · Route computer-use jobs by platform and end state](2026-11-27.md#b20261127-02--operations--route-computer-use-jobs-by-platform-and-end-state)
- [B20261124-04 · Give temporary safeguards a retirement test](2026-11-24.md#b20261124-04--operations--give-temporary-safeguards-a-retirement-test)
- [B20261112-01 · Use agent state to schedule inference and retain caches](2026-11-12.md#b20261112-01--operations--use-agent-state-to-schedule-inference-and-retain-caches)
- [B20261106-02 · Reuse the evaluator between optimization trials](2026-11-06.md#b20261106-02--operations--reuse-the-evaluator-between-optimization-trials)
- [B20261105-04 · Check interface state when changing control channels](2026-11-05.md#b20261105-04--operations--check-interface-state-when-changing-control-channels)
- [B20261021-02 · Check whether a replay survives a change in batch composition](2026-10-21.md#b20261021-02--operations--check-whether-a-replay-survives-a-change-in-batch-composition)
- [B20261020-02 · Separate model generation time from user-visible delay](2026-10-20.md#b20261020-02--operations--separate-model-generation-time-from-user-visible-delay)
- [B20261020-01 · Choose sandbox density using mixed concurrent work](2026-10-20.md#b20261020-01--operations--choose-sandbox-density-using-mixed-concurrent-work)
- [B20261018-01 · Distinguish denied access from a negative search result](2026-10-18.md#b20261018-01--operations--distinguish-denied-access-from-a-negative-search-result)
- [B20261013-01 · Choose whether to separate agent execution from inference](2026-10-13.md#b20261013-01--operations--choose-whether-to-separate-agent-execution-from-inference)
- [B20261010-03 · Allow recipients to choose between fast and reviewed reports](2026-10-10.md#b20261010-03--operations--allow-recipients-to-choose-between-fast-and-reviewed-reports)
- [B20261006-01 · Separate engine recovery from restoration of the agent session](2026-10-06.md#b20261006-01--operations--separate-engine-recovery-from-restoration-of-the-agent-session)
- [B20260924-01 · Check that an incident report identifies the affected system](2026-09-24.md#b20260924-01--operations--check-that-an-incident-report-identifies-the-affected-system)
- [B20260920-01 · Test continuation after upgrading an inference backend](2026-09-20.md#b20260920-01--operations--test-continuation-after-upgrading-an-inference-backend)
- [B20260918-01 · Measure monitoring coverage, review delay and escalation separately](2026-09-18.md#b20260918-01--operations--measure-monitoring-coverage-review-delay-and-escalation-separately)
- [B20260916-02 · Test a change of intent while a voice agent is waiting on a tool](2026-09-16.md#b20260916-02--operations--test-a-change-of-intent-while-a-voice-agent-is-waiting-on-a-tool)

### Planning

- [B20261214-02 · Test a research agent’s stopping decision](2026-12-14.md#b20261214-02--planning--test-a-research-agents-stopping-decision)
- [B20261207-03 · Use a compact model of the environment to check a plan](2026-12-07.md#b20261207-03--planning--use-a-compact-model-of-the-environment-to-check-a-plan)
- [B20261207-01 · Test whether a supervisor can finish a whole workday](2026-12-07.md#b20261207-01--planning--test-whether-a-supervisor-can-finish-a-whole-workday)
- [B20261130-03 · Use conflicting observations to choose the next investigation](2026-11-30.md#b20261130-03--planning--use-conflicting-observations-to-choose-the-next-investigation)
- [B20261130-01 · Benchmark iterative improvement against a working solution](2026-11-30.md#b20261130-01--planning--benchmark-iterative-improvement-against-a-working-solution)
- [B20261125-01 · Distinguish gathering enough evidence from reading it well](2026-11-25.md#b20261125-01--planning--distinguish-gathering-enough-evidence-from-reading-it-well)
- [B20261124-03 · Measure whether the plan is still useful when it finishes](2026-11-24.md#b20261124-03--planning--measure-whether-the-plan-is-still-useful-when-it-finishes)
- [B20261110-03 · Use unresolved questions to choose the next investigation](2026-11-10.md#b20261110-03--planning--use-unresolved-questions-to-choose-the-next-investigation)
- [B20261105-03 · Reuse executable strategies across tasks](2026-11-05.md#b20261105-03--planning--reuse-executable-strategies-across-tasks)
- [B20260925-01 · Measure how well an agent represents its principal before scoring the outcome](2026-09-25.md#b20260925-01--planning--measure-how-well-an-agent-represents-its-principal-before-scoring-the-outcome)

### Security

- [B20261219-03 · Authorize retrieval even when inference runs locally](2026-12-19.md#b20261219-03--security--authorize-retrieval-even-when-inference-runs-locally)
- [B20261215-02 · Map what a desktop agent can observe throughout a session](2026-12-15.md#b20261215-02--security--map-what-a-desktop-agent-can-observe-throughout-a-session)
- [B20261210-04 · Test rare behavior separately from standard alignment scores](2026-12-10.md#b20261210-04--security--test-rare-behavior-separately-from-standard-alignment-scores)
- [B20261129-04 · Verify that a prohibited action was actually blocked](2026-11-29.md#b20261129-04--security--verify-that-a-prohibited-action-was-actually-blocked)
- [B20261128-01 · Review model templates as part of the agent supply chain](2026-11-28.md#b20261128-01--security--review-model-templates-as-part-of-the-agent-supply-chain)
- [B20261123-02 · Resolve the intended object before approving an action](2026-11-23.md#b20261123-02--security--resolve-the-intended-object-before-approving-an-action)
- [B20261119-03 · Grade defensive evaluations by variety and useful completion](2026-11-19.md#b20261119-03--security--grade-defensive-evaluations-by-variety-and-useful-completion)
- [B20261117-01 · Validate an action’s destination independently of its text](2026-11-17.md#b20261117-01--security--validate-an-actions-destination-independently-of-its-text)
- [B20261115-03 · Treat model requests as exports of working memory](2026-11-15.md#b20261115-03--security--treat-model-requests-as-exports-of-working-memory)
- [B20261110-02 · Include stopped agents in the exposure inventory](2026-11-10.md#b20261110-02--security--include-stopped-agents-in-the-exposure-inventory)
- [B20261109-01 · Count authorized completions alongside boundary violations](2026-11-09.md#b20261109-01--security--count-authorized-completions-alongside-boundary-violations)
- [B20261102-02 · Keep tool enforcement independent of model provenance](2026-11-02.md#b20261102-02--security--keep-tool-enforcement-independent-of-model-provenance)
- [B20261027-01 · Use observed tool requests to assess outbound communication](2026-10-27.md#b20261027-01--security--use-observed-tool-requests-to-assess-outbound-communication)
- [B20261024-01 · Check that an agent service cannot exercise release authority](2026-10-24.md#b20261024-01--security--check-that-an-agent-service-cannot-exercise-release-authority)
- [B20261023-01 · Reconcile actual monitor coverage against independent execution records](2026-10-23.md#b20261023-01--security--reconcile-actual-monitor-coverage-against-independent-execution-records)
- [B20261021-01 · Keep the monitor’s acceptance test outside the migration](2026-10-21.md#b20261021-01--security--keep-the-monitors-acceptance-test-outside-the-migration)
- [B20261018-03 · Bind test operations to an authorized account](2026-10-18.md#b20261018-03--security--bind-test-operations-to-an-authorized-account)
- [B20261016-01 · Separate gateway administration from inference access](2026-10-16.md#b20261016-01--security--separate-gateway-administration-from-inference-access)
- [B20261013-02 · Inventory inference workloads beyond dedicated accelerators](2026-10-13.md#b20261013-02--security--inventory-inference-workloads-beyond-dedicated-accelerators)
- [B20261010-01 · Make an unavailable practice site a stop condition](2026-10-10.md#b20261010-01--security--make-an-unavailable-practice-site-a-stop-condition)
- [B20261009-01 · Treat agent histories and memory as sensitive operational records](2026-10-09.md#b20261009-01--security--treat-agent-histories-and-memory-as-sensitive-operational-records)
- [B20261003-01 · Enforce read-only access beneath the agent tool](2026-10-03.md#b20261003-01--security--enforce-read-only-access-beneath-the-agent-tool)
- [B20260930-01 · Distinguish delegated user access from a specialist’s own identity](2026-09-30.md#b20260930-01--security--distinguish-delegated-user-access-from-a-specialists-own-identity)
- [B20260929-01 · Compare formal permission checks with runtime decisions](2026-09-29.md#b20260929-01--security--compare-formal-permission-checks-with-runtime-decisions)
- [B20260926-01 · Measure how much work continues after a monitor flags an incident](2026-09-26.md#b20260926-01--security--measure-how-much-work-continues-after-a-monitor-flags-an-incident)

### Verification

- [B20261218-03 · Rehearse historical forecasting with a dated model and tools](2026-12-18.md#b20261218-03--verification--rehearse-historical-forecasting-with-a-dated-model-and-tools)
- [B20261216-02 · Repair the failed requirement of a bounded request](2026-12-16.md#b20261216-02--verification--repair-the-failed-requirement-of-a-bounded-request)
- [B20261215-01 · Check research progress independently of novelty](2026-12-15.md#b20261215-01--verification--check-research-progress-independently-of-novelty)
- [B20261214-03 · Distinguish a production contribution from autonomous research](2026-12-14.md#b20261214-03--verification--distinguish-a-production-contribution-from-autonomous-research)
- [B20261213-01 · Test maintainability on code that already passes](2026-12-13.md#b20261213-01--verification--test-maintainability-on-code-that-already-passes)
- [B20261212-01 · Measure when persistence becomes a failure](2026-12-12.md#b20261212-01--verification--measure-when-persistence-becomes-a-failure)
- [B20261210-03 · Separate procedural knowledge from successful execution](2026-12-10.md#b20261210-03--verification--separate-procedural-knowledge-from-successful-execution)
- [B20261210-02 · Grade cross-component behavior through public interfaces](2026-12-10.md#b20261210-02--verification--grade-cross-component-behavior-through-public-interfaces)
- [B20261208-01 · Preserve intermediate artifacts in research evaluations](2026-12-08.md#b20261208-01--verification--preserve-intermediate-artifacts-in-research-evaluations)
- [B20261207-02 · Measure evidence quality before combining retrieved claims](2026-12-07.md#b20261207-02--verification--measure-evidence-quality-before-combining-retrieved-claims)
- [B20261206-03 · Track the unproved dependencies of a checked artifact](2026-12-06.md#b20261206-03--verification--track-the-unproved-dependencies-of-a-checked-artifact)
- [B20261203-03 · Turn a documented error into a failing test](2026-12-03.md#b20261203-03--verification--turn-a-documented-error-into-a-failing-test)
- [B20261129-02 · Check whether a leaderboard can distinguish neighboring entries](2026-11-29.md#b20261129-02--verification--check-whether-a-leaderboard-can-distinguish-neighboring-entries)
- [B20261128-02 · Show the worker where state first diverged](2026-11-28.md#b20261128-02--verification--show-the-worker-where-state-first-diverged)
- [B20261127-01 · Grade missing research directions and shallow coverage separately](2026-11-27.md#b20261127-01--verification--grade-missing-research-directions-and-shallow-coverage-separately)
- [B20261123-03 · Keep evaluation setup separate from the worker](2026-11-23.md#b20261123-03--verification--keep-evaluation-setup-separate-from-the-worker)
- [B20261122-01 · Verify equivalence before accepting an optimization](2026-11-22.md#b20261122-01--verification--verify-equivalence-before-accepting-an-optimization)
- [B20261121-02 · Separate reviewing an existing claim from designing a test](2026-11-21.md#b20261121-02--verification--separate-reviewing-an-existing-claim-from-designing-a-test)
- [B20261119-02 · Screen optimization candidates cheaply and confirm long-run behavior](2026-11-19.md#b20261119-02--verification--screen-optimization-candidates-cheaply-and-confirm-long-run-behavior)
- [B20261118-03 · Measure serving variability before blaming quantization](2026-11-18.md#b20261118-03--verification--measure-serving-variability-before-blaming-quantization)
- [B20261115-02 · Check that the evaluation environment can enforce its own rules](2026-11-15.md#b20261115-02--verification--check-that-the-evaluation-environment-can-enforce-its-own-rules)
- [B20261113-02 · Test whether a fast router can decline every option](2026-11-13.md#b20261113-02--verification--test-whether-a-fast-router-can-decline-every-option)
- [B20261111-02 · Separate execution fidelity from model equivalence](2026-11-11.md#b20261111-02--verification--separate-execution-fidelity-from-model-equivalence)
- [B20261110-01 · Compare a generated proof with the approved specification](2026-11-10.md#b20261110-01--verification--compare-a-generated-proof-with-the-approved-specification)
- [B20261109-03 · Audit hindsight in historical evaluations](2026-11-09.md#b20261109-03--verification--audit-hindsight-in-historical-evaluations)
- [B20261108-02 · Separate rediscovery from finding a published solution](2026-11-08.md#b20261108-02--verification--separate-rediscovery-from-finding-a-published-solution)
- [B20261105-02 · Evaluate the complete research task](2026-11-05.md#b20261105-02--verification--evaluate-the-complete-research-task)
- [B20261105-01 · Track review status separately from proof checking](2026-11-05.md#b20261105-01--verification--track-review-status-separately-from-proof-checking)
- [B20261103-02 · Verify changes across the consumer and its dependency together](2026-11-03.md#b20261103-02--verification--verify-changes-across-the-consumer-and-its-dependency-together)
- [B20261102-01 · Distinguish a balanced benchmark score from a completion probability](2026-11-02.md#b20261102-01--verification--distinguish-a-balanced-benchmark-score-from-a-completion-probability)
- [B20261027-02 · Measure successful tasks with failed harness checks](2026-10-27.md#b20261027-02--verification--measure-successful-tasks-with-failed-harness-checks)
- [B20261025-02 · Retest domain-specific capabilities after model-level risk mitigation](2026-10-25.md#b20261025-02--verification--retest-domain-specific-capabilities-after-model-level-risk-mitigation)
- [B20261010-02 · Check the finished artifact for known defects after agent review](2026-10-10.md#b20261010-02--verification--check-the-finished-artifact-for-known-defects-after-agent-review)
- [B20261007-02 · Track which research claims have machine-checkable artifacts](2026-10-07.md#b20261007-02--verification--track-which-research-claims-have-machine-checkable-artifacts)
- [B20261007-01 · Test the workflow that a configuration produces](2026-10-07.md#b20261007-01--verification--test-the-workflow-that-a-configuration-produces)
- [B20261005-01 · Count silent failures among attempts with clean tool exits](2026-10-05.md#b20261005-01--verification--count-silent-failures-among-attempts-with-clean-tool-exits)
- [B20261002-01 · Grade business actions against hidden simulator state](2026-10-02.md#b20261002-01--verification--grade-business-actions-against-hidden-simulator-state)
- [B20260928-01 · Retest image context after switching a tool-using model](2026-09-28.md#b20260928-01--verification--retest-image-context-after-switching-a-tool-using-model)
- [B20260926-02 · Select research tasks with an independent way to check the result](2026-09-26.md#b20260926-02--verification--select-research-tasks-with-an-independent-way-to-check-the-result)
- [B20260917-01 · Check for shared state between supposedly independent trials](2026-09-17.md#b20260917-01--verification--check-for-shared-state-between-supposedly-independent-trials)

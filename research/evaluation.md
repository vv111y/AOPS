# Evaluating agent work

**Which change earns more autonomy?** Compare the same work under the current workflow and the proposed one. Count a task once, at the level of the original request. A dozen subtasks can still leave the request unfinished. Track what passed, what a reviewer accepted and what survived use.

## A comparison a supervisor can run

1. **Freeze the task set before assigning workers.** Sample real requests by type, risk and repository familiarity. Include prior failures, interruptions and tasks that require a justified stop. Reserve fresh cases for confirmation. Keep each original request in the denominator, including abandoned runs.
2. **Define success outside the worker.** Record the intended end state, forbidden effects, allowed tools, budget and evidence needed. Check the verifier against a known failure and, where feasible, two valid approaches. Keep the scoring checks outside the candidate's writable area.
3. **Run paired trials in isolation.** Start both workflows from identical snapshots with fresh sessions, randomize order and hold total spend and time limits constant. Count retries, planning and review. Replay external writes against fixtures. Compare live workflows by random assignment when replay would duplicate effects.
4. **Inspect disagreements.** A reviewer who cannot see which workflow produced the result checks a sample of passes and failures. Identify the failed requirement or mistaken check. If a check changes, rescore both arms and retain the original result.
5. **Decide prospectively.** Choose a minimum worthwhile gain and tolerable regression risk before looking at scores. Compare paired differences by task, with uncertainty across tasks. Many retries on a few issues give little evidence about new issues. Keep the existing scope if results remain inconclusive. Investigate any unauthorized side effect before expanding access.

| Measure | How to count it | What it reveals |
| --- | --- | --- |
| First-attempt acceptance | Requests independently accepted on attempt one / assigned requests | How much rescue work to expect |
| Eventual acceptance | Requests accepted within budget / assigned requests | Whether the actual retry and selection policy helps |
| Cost per accepted request | All run costs including failures / accepted requests. Report human minutes separately on the same basis | Whether work moved to supervision. With zero accepted, report the loss and no rate |
| Delivery time | Assignment to acceptance, including queueing, verification and rework. Report unfinished count and age beside median and tail times | Where extra workers create a queue |
| Escaped defects | Accepted requests requiring correction or reversal / accepted requests with a full follow-up window | Whether apparent speed survives use. Set the window in advance and list severe incidents separately |

For a research task, an acceptable end state might require that cited primary sources entail each material claim and that an independent check reproduces a reported figure. For a scheduled action, verify the destination state and absence of duplicate effects after interruption. A correct decision to abstain can count as success when the request explicitly requires it.

## Reliability under repetition

Consider three tasks with three isolated trials each. The rows below are **illustrative**, with a fixed set of three trials per task.

| Workflow | Success counts by task | Successful trials | At least one success, `pass@3` | All three succeed, `pass^3` |
| --- | --- | --- | --- | --- |
| A | 3, 3, 0 | 6/9 | 2/3 | 2/3 |
| B | 2, 2, 2 | 6/9 | 3/3 | 0/3 |

B is attractive if a reliable verifier can select a correct candidate. Without that verifier, crediting B with 100% success assumes someone can always pick the right answer. A has one systematic failure worth isolating. Neither table entry measures the damage of a bad attempt. Inspect the action trace even when later retries repair the final state.

- **[Yao et al., τ-bench (2024)](https://arxiv.org/abs/2406.12045)** compared final database states with goals in simulated customer interactions. The agents studied achieved less than 25% all-eight success in retail. Use the distinction between occasional and repeated success. The historical rates do not predict performance on a new domain or model.
- **[Rabanser et al., Towards a Science of AI Agent Reliability (2026)](https://arxiv.org/abs/2602.16666v3)** evaluated 15 models on GAIA and a 26-task airline subset of τ-bench. Reliability improved less than headline capability across their measures. Test a paraphrase, a temporary tool failure and an ambiguous request separately. Record whether the agent recognized uncertainty and how severe any error was. Transfer the method cautiously beyond these two settings.

## Can the checker be trusted?

**A test can reject a good solution or accept an incomplete one.** In [OpenAI's July 2026 SWE-Bench Pro audit](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), two review procedures identified 200 and 249 broken tasks in the 731-task public split. The reviews shared an initial screening stage. These estimates reflect judgments about prompts and tests, with no universal correction factor for model scores. For an important disagreement, first reproduce the intended behavior and then determine whether the test demands an unstated implementation detail or misses a requirement.

**A passing patch may still require substantial changes.** In [Whitfill et al., METR's March 2026 research note](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/), four maintainers from three repositories reviewed 296 agent patches. The automated score exceeded normalized maintainer acceptance by about 24 percentage points. Maintainers would also have reaccepted only 68% of 47 previously merged human patches. These were hypothetical reviews without a feedback round. Record first review, reasons for changes and eventual acceptance separately. Audit the reviewer on known-good work too.

## Does it save work?

| Evidence | Finding in its setting | How to use it |
| --- | --- | --- |
| [Cui et al., three field experiments, February 2025 draft](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf) | Randomized access to code completion across 4,867 developers. The pooled estimate for tool use was about 26% more weekly completed pull requests, with a standard error near 10 percentage points. | Separate assisted coding from autonomous delegation. Track task size and experience before transferring a throughput estimate. |
| [Becker et al., randomized open-source study, July 2025](https://arxiv.org/abs/2507.09089v2) | On 246 tasks, 16 experienced developers took 19% longer with early-2025 AI tools allowed, despite estimating a 20% saving afterward. They knew their repositories well. | Measure elapsed and active time. A developer's impression and a count of completed changes answer different questions from time on an assigned task. |
| [METR, follow-up design update, February 2026](https://metr.org/blog/2026-02-24-uplift-update/) | Estimated time fell 18% for returning developers and 4% for new participants. Both intervals included zero. Reluctance to work without AI affected participation, and concurrent sessions complicated timing. | Log which work was excluded and why. Time one operator across the batch so overlapping agent waits do not inflate labor. The follow-up leaves the size and direction of the effect uncertain. |
| [Demirer, Musolff and Yang, NBER working paper, September 2026 revision](https://www.nber.org/papers/w35275) | In a matched observational study of over 500,000 developers, estimated cumulative gains across tool generations reached about 240% for commits and 30% for releases. Selection remains possible, and releases differ in value. | Track the conversion from accepted work to delivered work. If commits rise and releases stall, measure review, integration and deployment queues before increasing worker count. |

Do not pool these percentages. Each measures a different outcome under different conditions. A useful local finding states which requests benefited, who performed the remaining work, and what failed after acceptance.

The [verification trial](../lab/verification.md) found a defect missed by both the full suite and a proposed shortcut. An independent requirement exposed it.

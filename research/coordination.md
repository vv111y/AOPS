# When should a supervisor delegate?

Start by asking what a worker can discover or complete before the lead must act again. If every step depends on the last edit, keep one writer. If independent investigations can change the plan, try parallel discovery first. If several complete solutions are affordable, compare coordination against independent attempts with a selector.

These are operating hypotheses. The studies below show why each needs a separate comparison. None measures this project's performance.

## Choose the smallest useful team

| Observable condition | First design to try | What would change the choice |
| --- | --- | --- |
| A short fix fits one context and has a reliable check | One agent. If needed, try independent candidate patches in isolated workspaces. | Joint planning catches a recurring dependency that separate attempts miss at the same cost. |
| Requirements are unclear but behavior can be probed | Assign read-only investigations of distinct behaviors. One lead reconciles examples and implements. | Workers keep rediscovering the same facts or integration time exceeds time saved. |
| Interfaces are stable and work products can be checked separately | Give each worker a bounded output. One integrator checks the combined result. | Passing pieces repeatedly fail together. Move the interface and its consumers under one owner. |
| Each action changes the next valid action | Keep one decision maker and one authoritative state. Delegate independent checks on snapshots. | A dependency audit reveals a separable branch with an explicit join point. |
| The review queue is growing | Measure wait time and returns per reviewer before adding workers. | Increase concurrency only when accepted work per hour improves without more escaped defects. |

### An example handoff

A parser must preserve legacy input while accepting a new header. Give one worker a frozen version and ask for the smallest legacy examples that distinguish current behavior from the proposed change. Give another the new specification and ask for ambiguous cases with references. Both return fixtures, expected outcomes and unresolved conflicts. Neither edits the parser.

The lead compares expectations before implementing. If the two formats assign different meanings to identical input, pause that decision for a compatibility ruling. After implementation, run the old and new fixtures together against the exact revision proposed for integration. A successful worker check on an earlier revision cannot establish that the combined change passes.

## What the evidence supports

### 1. Separate parallel discovery from sequential execution

**Kim et al.** · [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296v3) · April 2026 revision, §4.2.

Across 260 configurations, six benchmarks and three model families, the centralized team's mean score rose from the solo baseline of 0.349 to 0.631 on Finance Agent. On PlanCraft it fell from 0.568 to 0.282. All four team designs underperformed the solo baseline on PlanCraft. The benchmarks differ in many ways, so the comparison cannot isolate task dependencies as the sole cause. **Record dependencies before dispatch** and compare outcomes separately for each kind of work.

### 2. Test the supervisor against a credible alternative

**Wang et al.** · [HAI-Agent](https://proceedings.colm.cc/paper_files/paper/2026/file/f77b8a0f769a62fa2d68ddbc884afabb-Paper-Conference.pdf) · COLM 2026, Tables 3–4.

On SWE-bench Pro with Qwen3.5-397B-A17B, a single SWE-Agent attempt resolved 43.2% of issues. At roughly five times that compute, basic delegation resolved 39.9%, structured handoffs 47.2%, and five independent attempts ranked by a verifier 49.6%. The verifier lacked access to hidden tests. The paper reports no dispersion for best-of-five in Table 4. The 2.4-point gap alone cannot establish a reliable winner.

The [AOPS pilot](../lab/routing.md) counted repeated evidence and tested what happened when two workers had too little room to report their findings.

**Test two decisions separately.** Compare handoff checks against basic delegation to improve an existing team. Compare the resulting team against independent attempts to decide whether to use a team at all.

### 3. Spend worker time where uncertainty is highest

**Samway et al.** · [Scaling Inference-Time Compute with Teams of Coding Agents](https://arxiv.org/abs/2610.17471v1) · October 2026 preprint, §§3–5.

On 200 ProgramBench reconstruction tasks, a homogeneous team directed to delegate exploration and planning matched the reward of delegation across all phases at about half the inference cost. Workers could probe different behaviors of a reference executable. The authors varied guidance, allowed actual spending to differ and observed overlap between phases. **Try a discovery-only arm** when behavior is undocumented. Compare it separately on ordinary maintenance tickets.

### 4. Distinguish cheaper runs from cheaper accepted work

**Saad et al.** · [Does Training-Free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems?](https://arxiv.org/abs/2612.02273v1) · December 2026 preprint, §§3–4.

Two lead models received optional access to cheaper read-only workers on 100 sampled tasks per benchmark. Median model cost fell 13.0–13.6% on SWE-bench Pro and 44.8–82.6% on c-CRAB review. A separate agent implemented the review suggestions for grading. Quality remains uncertain. For one lead, the 95% interval for the change in issue resolution spanned −9 to +5 percentage points. For Kimi 2.6 on SWE-bench Pro in Table IV, six newly solved issues and eight newly lost issues across 100 tasks produced a net loss of two. Count both directions. **Measure total cost per accepted result** and specify the tolerable quality loss in advance.

## Diagnose a failed handoff

Start with the failed check and work backward. Preserve the task definition, base revision, worker deliverable, actual input to the integrator, accept or reject decision, final revision and test result. Keep sensitive contents in their authorized environment. A reference to the relevant evidence is usually enough for the incident note.

### 5. Classify the observed failure

**Cemri et al.** · [Why Do Multi-Agent LLM Systems Fail?](https://proceedings.nips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html) · NeurIPS 2025.

The authors derived 14 failure modes from 150 traces and released over 1,600 annotated traces across seven frameworks. Their taxonomy distinguishes system design, coordination between agents and verification. A label describes a symptom without establishing its cause. **Route the investigation** to the assignment, the transfer of evidence or the acceptance decision. Several can fail together.

### 6. Treat automated blame as a hypothesis

**Zhang et al.** · [Which Agent Causes Task Failures and When?](https://proceedings.mlr.press/v267/zhang25cq.html) · ICML 2025.

Who&When drew failure logs from 127 systems. The reported best method identified the labeled agent in 53.5% of cases and the exact step in 14.2%. These scores measure agreement with the benchmark's chosen attribution. **Use a model to shortlist suspect events.** Require a trace or replay before assigning corrective work to a specific component.

### 7. Retain competing explanations

**In et al.** · [Rethinking Failure Attribution in Multi-Agent Systems](https://arxiv.org/abs/2603.25001v1) · March 2026 preprint, §4.3.

Three annotators independently examined 289 logs from 121 configurations. Among steps flagged by at least one annotator, 56.1% were flagged by just one. Their ranking protocol allows multiple plausible diagnoses, so scores cannot be compared directly with exact-step accuracy. **Keep a competing explanation and a check that distinguishes it.** For a missing fixture, inspect whether the worker sent it, whether the lead received it and which revision ran it.

### 8. Check whether the required review actually happened

**Han** · [Where Do Multi-Agent Systems Fail?](https://arxiv.org/abs/2609.38761v2) · October 2026 preprint, Table 3 and §6.1.

In controlled replays, 43 of 72 cases with a deliberately broken rule for admitting evidence still yielded correct answers. With a larger completion allowance, 58 of 72 did. These are induced faults in a controlled suite. Their frequency says little about production incidence. **Audit the process separately from the result.** When a review is required, link its decision to the artifact it covered. Missing records may leave compliance unknown.

## A fair local comparison

1. Freeze representative tasks and acceptance checks before choosing an architecture. Group tasks by dependency structure and score one complete task per observation.
2. Compare one capable agent, independent attempts plus selection, and a lead with bounded workers. Use the same starting revision, tools and evaluator. Give each arm the same total spending limit and deadline. Include orchestration, retries and selection in that limit.
3. Repeat paired runs in isolated workspaces. Hide final checks from the selector. Record actual spending, wall time through review, operator minutes, failures, timeouts and later regressions.
4. Report paired differences with uncertainty by task group. Count unresolved attempts in total spend. If nothing passes, report zero accepted results and the full spend. Change the default only where the gain survives review and the agreed quality limit.

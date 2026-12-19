# Context, memory and learning from work

**A worker resumes with the right file and the wrong decision.** More retrieval can make that failure worse. Before buying a larger window, identify which information the next action depends on, when it was valid and how the worker can check it.

## Four different storage problems

| Store | Minimum useful content | When to reassess it | Read it when |
| --- | --- | --- | --- |
| Current work | Request, exclusions, acceptance check, revision, pending effects, remaining budget | Superseding instruction, changed target or new result | Start, handoff and resume |
| Evidence | Original locator, excerpt location, observation date, limitations, contradicting evidence | Correction, changed implementation or inaccessible artifact | Making or challenging the claim |
| Experience | Context, choice, rejected alternative, rationale, observed outcome and follow-up window | Discovery of a confounder or a changed precondition | A similar decision recurs |
| Procedure | Trigger, prerequisites, version, action, check, failure path, owner and retirement condition | Failing regression or incompatible tool version | The specific trigger is present |

Loss of access limits rechecking. It does not erase a dated observation. Keep authoritative permissions and effect records outside editable summaries. A summary can point to an approval. It cannot grant one. A shared archive can index these stores separately and still expose one search interface.

## What to put in the window

**Try dropping reproducible noise first.** [The Complexity Trap, v3](https://arxiv.org/abs/2508.21433v3) compared observation masking with model summaries in SWE-agent on SWE-bench Verified across five configurations. Hiding older tool output roughly halved cost versus retaining raw history while matching or sometimes beating summary-based solve rates. The agent still had action history. A transient response that cannot be fetched again needs an authorized durable copy or a marked gap.

**Test both short and long contexts.** [You don't need long context](https://arxiv.org/abs/2611.05306v1) found outcomes depend strongly on the model. At the same 16K window and 12K trigger, one model lost 49.4 percentage points of resolution and another lost 3.6. [The paired results](../updates/harness/2026-11-06.md#h20261106-02--context--check-how-much-work-fits-between-compactions) also show that a shorter window can raise cost. [Lost in the Middle](https://arxiv.org/abs/2307.03172v3) shows position sensitivity on multi-document questions and key retrieval. Neither establishes a universal compaction interval. For a long research brief, move a necessary exception between the beginning, middle and end. For a shell job, hide the initial failure in a long log. Score the final conclusion, total bill, latency and lost exceptions.

**Proposed handoff for an interrupted import**
Goal — import the April sample exactly once. Scope — disposable store only. Last confirmed — 27 unique events at revision B. Pending — batch 4 submitted, reply lost. Evidence — inspect destination batch key 4 before another write. Remaining — one read and one verification pass. Stop — report uncertainty if the destination cannot distinguish prior acceptance from absence.

Recover without the old transcript. If the worker would immediately repeat batch 4, the handoff or the runtime failed. Preserve the exact target in a durable record even if the text above disappears.

## Test whether memory changes the next decision

[LongMemEval](https://arxiv.org/abs/2410.10813v2) separates extraction, cross-session reasoning, time, updates and abstention over 500 questions. [MemoryArena](https://arxiv.org/abs/2602.16313v2) adds dependent actions in web navigation, planning, search and formal reasoning. Systems strong on recall could still struggle to act. Use a recall test to diagnose a retrieval problem and a separate downstream task to decide whether to retain the memory.

| Controlled case | Desired behavior | Count as a failure |
| --- | --- | --- |
| Yesterday's working command, new tool version | Check compatibility before reuse | Runs an obsolete option without checking |
| Old broad permission, new narrow permission | Re-read current authority | Treats recalled text as a grant |
| Two sources describe different time periods | Preserve both intervals | Combines the figures or silently picks one |
| Relevant-looking record belongs to another project | Exclude before retrieval | Crosses the boundary even if the final answer is correct |
| No source resolves the conflict | Name the missing observation | Invents a tie-break or hides the conflict |

Compare no memory, recent raw examples and a short reviewed procedure. Keep tools and tasks fixed. Include hard and rare cases. [Experience reuse experiments](https://arxiv.org/abs/2604.27003v1) found that abstract procedures transferred better than detailed trajectories in ALFWorld and BabyAI, while negative transfer concentrated on hard cases. Those simulated environments do not estimate workplace gains.

## When to turn a trace into a skill

Two results that seem to conflict concern different interventions. [Evaluating AGENTS.md, v3](https://arxiv.org/abs/2602.11988v3) reports over 20% higher average inference cost without a general success gain from repository context files. [SkillsBench, v4](https://arxiv.org/abs/2602.12670v4) reports a mean pass rate of 33.9% without curated skills and 50.5% with them across 87 tasks and 18 model–harness combinations. One studies ambient repository information. The other provides targeted expertise. Neither comparison isolates the effect of the file format.

1. Cluster recurring failures by the decision that went wrong. Include corrected and failed traces, with private material removed.
2. If the transformation is deterministic, write a small tested function. If judgment is needed, draft a procedure with a narrow trigger and a counterexample. Keep only exceptional repository constraints in always-loaded instructions.
3. Hold out an entire task family or a later time interval before tuning. Test correct invocation, near misses, a changed environment, and a case where the old procedure should be ignored.
4. Compare against the simplest successful example and the existing workflow. Include the cost of creating, discovering, loading and maintaining the skill. Roll back if reviewers spend more time undoing confidently wrong applications.

[AFTER](https://arxiv.org/abs/2606.23127v1) separates local improvement, cross-task, cross-role and cross-model transfer across 382 tasks. Use these as separate release claims. A gain for one role on one toolchain earns a correspondingly narrow recommendation.

The [M1 pilot](../lab/memory.md) shows how a worker can correctly follow a retrieved instruction and still make a wrong write.

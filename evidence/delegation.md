# Delegation and coordination

Where can a second worker contribute independent evidence? See the [coordination guide](../research/coordination.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P136

**Keep the objective and task board across worker sessions**

2026-12-16 · [Eno Reyes · Factory](https://www.youtube.com/watch?v=KIvriU0LRIA&t=955s) · Source checked ·
Interview · MTS, 15:55–16:55. Audio feed date, video posted Dec 15.

Reyes describes an orchestrator with shared state and says nearly 95% of Factory’s pull requests went through Workstreams, with humans still involved.

**Limit** — The vendor gave no observation window or denominator. His comparison of one person with an earlier team of five or six is a personal estimate. The [52% report](delegation.md#p118) lacks a matched period and denominator. Neither figure measures autonomous merges.

**Test** — Compare persistent objectives with one-off assignments on matched work. Track duplicate effort, forgotten constraints, review time and accepted outcomes per hour.

## P133

**Give reviewers different questions**

2026-12-16 · [Arthur Mensch · Mistral](https://www.youtube.com/watch?v=GJPP6OCKa4U&t=2247s) · Source checked ·
Interview · In Good Company, 37:27–40:46

Mensch describes engineers overseeing continuous code generation with explicit specifications and tests. Agents examine different dimensions such as security, quality and abstraction.

**Limit** — An operating account from a model vendor. Frequency of code generation says little about defect rates or total cost.

**Test** — On matched changes compare a general reviewer with focused passes at equal cost. Measure unique confirmed defects, duplicates and reviewer time.

## P118

**Adjust autonomy using outcomes from each workload**

2026-12-12 · [Luke Alvoeiro · Factory](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=817s) · Source checked ·
Talk · AI Engineer · Earning Autonomy, 13:37

Alvoeiro reported roughly 800 PRs during one October week, 99% written by Droid. Separately he put current Workstreams share at 52% and a bug-remediation stream at 53 merges per week. Review feedback and reverts informed autonomy decisions.

**Limit** — Internal development-branch figures from different windows. PR volume cannot establish independent quality or a safe merge policy. The [other Workstreams estimate](delegation.md#p136) does not establish a trend.

**Test** — Compare delayed defects and reverts for comparable work classes. Require a reversible trial and an explicit stop condition before widening delegated authority.

## P103

**Route cheaper work without changing the whole workflow**

2026-12-09 · [Databricks AI Product and Engineering Team](https://www.databricks.com/blog/how-we-cut-our-coding-agent-costs-50-production-unity-gateway-smart-router) · Source checked ·
Follow-up · Unity Gateway Smart Router engineering report · production crossover

Nearly 800 engineers each spent a week with routing and a week without. Databricks reports costs fell by almost half for its longest sessions and over a third for typical interactive sessions, without measurable deterioration on tracked indicators.

**Limit** — Internal workflow and feedback indicators can miss later defects. The savings vary by session and model availability.

**Test** — Randomize matched workloads between a fixed model and routed subtasks. Record net savings after retries, reviewer time and follow-up defects.

## P102

**Delegate one repeatable migration at a time**

2026-12-08 · [Valerio Panzica, Booking.com](https://www.youtube.com/watch?v=ZOELVoy5hmc) · Source checked ·
Interview · The AI Native Dev, Models Aren’t the Bottleneck Anymore, migration example

Panzica described turning database queries in a Perl application into API calls through a dedicated workflow that checks the change and opens a merge request. A [secondary account](https://www.shippedbyagents.dev/stories/booking-com-agentic-sdlc-perl-monolith-db-queries-to-api-calls-2-days-to-20-minutes-per-mr-600-cloud-agents-1300-skills/) estimates about 20 minutes per request versus two days by hand.

**Limit** — The quoted timing is ambiguous in transcription. It excludes any unreported review, rejected work and subsequent defects.

**Test** — Select a single recurring transformation, verify equivalent results on representative fixtures and measure total elapsed time through acceptance.

## P100

**Match specialist tasks to model capacity**

2026-12-08 · [Mark Sherwood, Nishchaie Khanna and Kevin Swint · Roblox](https://about.roblox.com/en-nz/newsroom/2026/12/scaling-build-for-the-us-and-beyond) · Source checked ·
Follow-up · Roblox Build engineering report · agent fleet

Roblox paired a lead planner with specialists that use different model sizes for retrieval, scripting and scene work. It reported about 90% lower cost per prompt since July.

**Limit** — This measures a changing production system and a per-prompt denominator. It does not isolate the value of specialization.

**Test** — Compare a single-model pipeline with specialist routing on the same briefs. Include retries and charge the entire cost to each accepted result.

## P086

**Charge delegated work to the original task**

2026-12-03 · [Melissa Z. Pan et al.](https://arxiv.org/html/2612.05657v1) · Source checked ·
Follow-up · HarnessTax preprint · Figure 7 and Appendix B.3.4

With GPT-5.6 Sol in Codex, enabling delegation raised cost 3.0× on Terminal-Bench 2.0 at high effort and 14.2× on TB-Science at max effort. Neither success change was statistically detectable.

**Limit** — Different effort settings and tasks prevent a universal multiplier. The authors also flag benchmark-file access in some passing runs.

**Test** — Compare serial and parallel variants at a fixed total spend on isolated and tightly coupled tasks. Include review and reconciliation.

## P060

**Use precedent for repeated decisions**

2026-10-29 · [Jacob Sansbury](https://postcutoff.com/p/2026-10-29-jsnnsa-most-ai-pilled-company/) · Source checked ·
Follow-up · The AI Daily Brief follow-up. Linked copy of the founder’s article.

Spawn reportedly assigns persistent agents separate responsibilities. Over eight days, judges settled 7,296 questions from precedent, returned 2,213 and reserved 1,863 for humans.

**Limit** — Reported volume offers no check on decision quality. Precedent can be stale or out of scope.

**Test** — Replay past decisions with their outcomes hidden. Measure incorrect autonomous approvals, escalation load and time saved.

## P057

**Coordinate through shared artifacts and ownership**

2026-10-29 · [Jacob Sansbury](https://postcutoff.com/p/2026-10-29-jsnnsa-most-ai-pilled-company/) · Source checked ·
Follow-up · The AI Daily Brief follow-up. Linked Spawn founder account.

Sansbury describes moving away from all-to-all updates toward persistent area ownership and coordination through changes to shared state.

**Limit** — Shared state creates conflicts when two workers assume the same version. The account supplies no controlled comparison.

**Test** — Compare direct notifications with versioned handoffs on a coupled task set. Track message volume, stale writes and rework.

## P012

**Route with information about the current task**

2026-10-17 · [Harrison Chase](https://www.bidclub.ai/e/20vc-horizontal-vs-vertical-agents-who-wins-mode) · Source checked ·
Interview · 20VC, routing discussion around 18:49.

Chase argues that the harness can route with knowledge of memory, previous steps, prompt format and cache state that a request-only gateway lacks.

**Limit** — Architectural argument without a controlled comparison.

**Test** — Replay identical workloads with static routing, per-request routing and state-aware routing. Include cache misses and handoff failures.

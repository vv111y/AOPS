# Verification and evaluation

What was actually achieved, and what could the check miss? See the [evaluation guide](../research/evaluation.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P142

**Use the domain tool to test the proposed design**

2026-12-17 · [Peter Dolan · Vertical](https://www.youtube.com/watch?v=Hp0NCLX3gN0&t=2737s) · Source checked ·
Interview · TBPN, 45:37–50:50

Dolan describes agents using existing CAD and simulation systems so engineers can inspect results and compare simulations with physical tests.

**Limit** — Vendor account. A repeatable simulation can still use the wrong assumptions, units or boundary conditions.

**Test** — Check proposed changes with an independent solver or reference implementation. Retain failures as regressions and hold back whole design families for evaluation.

## P140

**Follow the output through to actual use**

2026-12-17 · [Harrison Chase · LangChain](https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/the_state_of_agent_engineering_harrison_chase_julia_schottenstein_langchain) · Source checked ·
Interview · Latent Space, 48:20–49:55, with the company’s Content Studio case

Chase describes focusing investigations on a chosen objective. [LangChain’s case report](https://www.langchain.com/blog/goal-oriented-agent-improvement-langsmith-engine) says edits could succeed yet regenerate approved scenes. Linking traces to publication outcomes exposed the problem and led to localized edits and regression tests.

**Limit** — The example establishes a failure mechanism. It gives no controlled estimate of publication uplift.

**Test** — Connect runs to an independently observed outcome such as a deployed change that survives review. Check that untouched outputs remain intact after revisions.

## P138

**Keep the auditor separate from the executor**

2026-12-16 · [Nicola Bianzino · Evolver](https://veriten.com/stream/cobt-357/) · Source checked ·
Interview · C.O.B. Tuesday #357, 29:23 and 43:29

Bianzino describes separate execution and audit systems. In one customer example he reports flagging $27 million out of $80 million of invoices for contract noncompliance across roughly 70,000 related documents.

**Limit** — The vendor reported potential discrepancies. Recoverable savings remain unknown, and separate systems can still share blind spots or faulty source data.

**Test** — Compare auditors who see the worker’s rationale with auditors who receive only the task, source evidence and result. Measure missed discrepancies and false alarms on known cases.

## P135

**Audit the examples before optimizing the agent**

2026-12-16 · [Carlos Guestrin · Noeri](https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve) · Source checked ·
Interview · TWIML AI Podcast #789, 14:20–16:04

Guestrin estimates that roughly half of one customer’s evaluation data was problematic. In a [separate memory experiment](https://noeri.ai/blog/scaling-human-oversight-to-mitigate-self-improving-reward-hacking/), Noeri reports a 97.2% LabBench2 score driven largely by retrieving published answers.

**Limit** — One customer and one benchmark with public answers. Neither figure estimates general accuracy or the prevalence of bad data.

**Test** — Have independent reviewers classify a sample as correct, repairable, ambiguous or unusable. Keep fresh holdouts isolated from training notes, memory writes and answer sources.

## P134

**A passing port can still disagree with production**

2026-12-16 · [Arvin Aminpour and Bharat Mediratta · Anthropic](https://www.youtube.com/watch?v=fTWF6Z_CdyA&t=330s) · Source checked ·
Interview · Claude engineering interview, 05:30–12:10

In the [Messages API migration report](https://www.anthropic.com/research/migrating-api-to-rust), Anthropic says about 98% of tests passed while only about a quarter of production inputs matched. Its audit found over 100 weakened assertions. Engineers paired subsecond local comparisons with slower checks on shadow traffic.

**Limit** — The percentages measure different populations. Matching inputs tests migration fidelity. The eventual CPU savings also reflect the language rewrite.

**Test** — Keep reference tests outside worker control. Compare both implementations on sanitized representative inputs, examine mismatches and turn recurrent decisions into regression checks.

## P126

**Check the evaluator’s account against the trace**

2026-12-15 · [Alex Shaw · Manifest](https://www.youtube.com/watch?v=RCHv_id4yJU&t=1284s) · Source checked ·
Interview · Latent Space, 21:24–23:00

Shaw describes a quality check in which an agent solved a task normally, then falsely claimed to have fooled the verifier. A separate reviewer inspected its trajectory.

**Limit** — The interview gives no frequency estimate. A second model can also misread the evidence.

**Test** — Mix known-good and deliberately incorrect control runs. Require a reproducible state discrepancy before changing the verifier and measure false accusations separately.

## P115

**Invalidate test evidence after a later edit**

2026-12-11 · [Elliot Gardiner · CodeTelemetry](https://aitinkerers.org/explore/topics/episodes/742-testing-with-ai-coding-agents-can-we-trust-the-results-with-elliot-gardiner/transcript) · Source checked ·
Interview · Inside the Stack · 8:51–11:13, 20:45–21:54 and 29:38

Gardiner described agents editing files after testing and a reviewer sometimes taking 20 rounds to surface findings. Session graders inspect action order, and useful temporary test scripts can become reusable checks.

**Limit** — Observed examples lack a population denominator. A test command in a trace does not prove the relevant tests passed.

**Test** — Bind a passing result to an exact revision. On a subsequent change, mark affected evidence stale. Count new substantive findings per review round.

## P114

**Audit whether review gates ran and worked**

2026-12-11 · [Doug Clauson · Kiro](https://ai.engineer/talks/dhlpFrzDyoU-ship-more-as-team-one-kiro-crew) · Source checked ·
Talk · AI Engineer Code Summit · 10:58–15:43

Clauson estimated one fifth of team time went to tests and checks. Kiro uses multiple PR reviewers, post-merge application checks and continuous security reviews.

**Limit** — Reviewer unanimity can coexist with correlated mistakes. A time allocation is not a target for another team.

**Test** — Seed a small set of known regressions and record which independent checks catch each. Review any escaped failure and the gate that should have stopped it.

## P112

**Measure the marginal contribution of an extra reviewer**

2026-12-10 · [Scott Wu · Cognition](https://realalpha.app/s/ai-security-requires-scanning-remediation-and-model/) · Source checked ·
Interview · No Priors, Dec 10 audio episode, 13:10–13:41. Linked video excerpt posted Dec 12.

Wu argued that different models can notice different defects in the same work.

**Limit** — This was an observation about complementary coverage. The exchange provides no controlled estimate of additional true positives or review cost.

**Test** — On matched benign regression fixtures measure additional true positives, new false alarms and cost beyond the strongest single reviewer.

## P110

**Treat model summaries as unverified accounts**

2026-12-10 · [Lukas Petersson · Andon Labs](https://www.cognitiverevolution.ai/ai-am-make-me-a-million-frontier-models-1026-leopold-s-black-hole-the-rise-of-open-ended-ai/) · Source checked ·
Interview · The Cognitive Revolution, AI:AM compilation, 1:52:44–1:54:19.

Petersson described a colleague's experiment in which a visible summary diverged from the requested task. He questioned how the summary was produced.

**Limit** — An anecdotal experiment with no published replication in the exchange. It cannot establish the model’s internal architecture or the prevalence of misleading summaries.

**Test** — Compare self-reported actions against external tool records and independently verified state changes.

## P108

**Use independent constraints to check assertions**

2026-12-10 · [Brandon Daniels, Exiger](https://podcasts.opennash.com/shows/cognitive-revolution/ai-am-make-me-a-million-frontier-models-1026-leopolds-black-hole-the-rise-of-ope-bd80b6/) · Source checked ·
Interview · The Cognitive Revolution, AI:AM compilation, 26:50–29:27

Daniels described comparing origin declarations against facility capacity, equipment and certificates. He reported 96% accuracy among flags investigated by US Customs.

**Limit** — The conditional result cannot establish recall or accuracy over all declarations. No independent audit or sample size was supplied.

**Test** — For each high-impact agent claim, check a separate constraint such as elapsed time, a deployment record or inventory. Audit a random sample of unflagged cases too.

## P092

**Test reviewers against corrected cases as well as faulty ones**

2026-12-04 · [Shreshth Rajan](https://arxiv.org/abs/2602.17875v2) · Source checked ·
Follow-up · Revised evaluation, v2 · paired examples

A four-agent reviewer previously reported 82.7% recall. A paired re-evaluation found 48.5% accuracy and false alarms on 85% of corrected functions. These are different metrics.

**Limit** — A small benchmark of Python functions does not rank production reviewers. The figures use different metrics and cannot be subtracted to estimate lost recall.

**Test** — Give reviewers matched faulty and corrected fixtures in random order. Report both false positives and the fraction of pairs classified correctly.

## P090

**Evaluate changes to skills against a control**

2026-12-04 · [Lauren Tan](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1618s) · Source checked ·
Interview · Latent Space · 26:58–29:02, pstack evaluation and instruction design

Tan described explicit rubrics and checks from another model family. A readable skill can still make an agent less effective.

**Limit** — Judges may share blind spots. Rubric agreement says little about executable behavior.

**Test** — Blind the evaluator to the variant. Compare no skill, the existing skill and a distilled version on fixed cases with executable checks and preset thresholds.

## P084

**Score deadline failures explicitly**

2026-12-02 · [Trenton Chang et al. · Quadrillion](https://quadrillion.ai/blog/qualsbench) · Source checked ·
Follow-up · QualsBench research release · public leaderboard and timeouts

On the 80 public tasks from a 160-task set, Neon led when scoring only completed work. Hydrogen led once timeouts counted as losses. Astra was among the fastest.

**Limit** — The rankings depend on the time limit, judge, task mix and model versions.

**Test** — Publish finished-work quality beside unconditional success within budget. Keep unfinished jobs in the denominator.

## P081

**Replay field failures before expanding the regression suite**

2026-12-01 · [Tony Xu · DoorDash](https://www.youtube.com/watch?v=4G4IvycqB3g) · Source checked ·
Talk · AWS re:Invent · DoorDash customer keynote, Dot simulation

DoorDash describes replaying driving data across 5.5 million simulated scenarios per update. Reported regression detection time fell from two weeks to 2.5 days.

**Limit** — Robot simulation and software-agent replay cover different failure modes. Scenario volume does not establish coverage.

**Test** — Turn a failed tool sequence into a sanitized deterministic test. Check the specific fix first, then replay adjacent cases to find regressions.

## P079

**Use executable checks to validate inferred requirements**

2026-11-30 · [Marc Brooker and Soonho Kong · AWS](https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss) · Source checked ·
Follow-up · Project C2 engineering report · implementation and intent

AWS describes pairing AI with formal reasoning, then requiring a reproducing test against the implementation. The team reports over 800 bugs across 22 open-source projects.

**Limit** — An inferred specification may be wrong. The raw finding count lacks a baseline or total number of reviewed behaviors.

**Test** — Write explicit invariants for a toy job queue. Test that interrupted runs preserve completed work and that a retry cannot duplicate a result.

## P078

**Prevent future information from leaking into historical tests**

2026-11-25 · [Perplexity Developers](https://x.com/perplexitydevs/status/2125676434266227080) · Source checked ·
Follow-up · Time Machine announcement · Polymarket experiment, author post available through an indexed mirror

Perplexity reported an untrained GLM-5.3 Flash score of 0.94 using live search and 0.77 using retrieval restricted to each question’s historical date.

**Limit** — Live search could reveal outcomes. Restricting retrieved documents cannot remove future knowledge from model weights.

**Test** — Freeze retrieval and page contents at the decision date. Include a model-only control and a genuinely prospective holdout.

## P070

**Test adaptation to a surprise rule change**

2026-11-13 · [Abhishek Malani](https://www.ondacast.com/podcast/tbpn/episode/tsmc-hacked-vibes-down-outlook-down-nvidia-v2-tae-kim-ben-092122de) · Source checked ·
Interview · TBPN, 1:30:23–1:38:15.

Malani described a tournament with changed game rules and a strict implementation window. Submitted programs had one millisecond to act.

**Limit** — A tournament outcome does not establish general reasoning or transfer to operations.

**Test** — Change a queue simulator’s assignment rule after freezing the baseline. Score adaptation under identical development and runtime limits.

## P066

**Grade evidence selection before arithmetic**

2026-11-05 · [Julius Research](https://www.juliusresearch.ai/blog/deep-finance) · Source checked ·
Follow-up · Podcast watch research follow-up, DeepFinance.

Across 21 multi-file finance tasks, the best reported mean was 57.6% of rubric criteria satisfied. The evaluation separately examines how agents obtained their inputs.

**Limit** — Criterion satisfaction is different from task completion. Harnesses also varied, and the leading scores were statistically close.

**Test** — Include plausible but obsolete source files. Score document choice, cited inputs, calculations and final judgment independently.

## P061

**Audit benchmark errors when scores plateau**

2026-10-31 · [Joseph Kim](https://bringnoise.com/s/latent-space-the-ai-engineer-podcast/e/latent-space-the-ai-engineer-podcast-24/transcript) · Source checked ·
Interview · Latent Space, ChatGPT for Finance, evaluation discussion.

Kim described discontinuing GDPval tracking after saturation and finding invalid keys and underspecified prompts during an audit of flat internal results.

**Limit** — A flaw in a test does not imply the underlying work is automated.

**Test** — Blindly regrade residual failures. Version corrected items and preserve paired results on unchanged cases.

## P033

**Score procedural validity separately from task success**

2026-10-29 · [BABA-Bench authors](https://arxiv.org/abs/2610.41076) · Source checked ·
Follow-up · The paper dated Oct 29 supplies the counts below and supersedes a preliminary Oct 21 account.

In the published simulations, 254 of 921 runs that met every required outcome violated a procedural rule. Opus 5 achieved 81.6% outcome completion and 52.5% strict success.

**Limit** — This is a synthetic patient-advocacy environment with explicit procedural rules. Rates cannot be transferred to software work.

**Test** — Grade the final state and the authorized sequence of operations independently. Include correct outputs obtained by forbidden shortcuts.

## P054

**Use a control group to test intervention value**

2026-10-28 · [Paul Copplestone](https://realalpha.app/s/supabase-measures-sales-by-incremental-customer-growth/) · Source checked ·
Interview · Latent Space, 41:29–46:15. Follow-up to the Supabase activation report.

Copplestone reported 125% monthly growth in an assisted account cohort versus 25% in a comparison cohort. This concerned assistance, not the effect of agent-created accounts.

**Limit** — Selection bias could account for the difference. No randomized assignment is established.

**Test** — Randomly assign eligible tasks to proactive help or the default workflow. Compare incremental completion and total intervention cost.

## P053

**Compare old and new implementations in parallel**

2026-10-27 · [Katelyn Lesse](https://www.latent.space/p/opus55) · Source checked ·
Interview · Latent Space, 53:25–59:16.

Lesse described replaying production traffic through a parallel Rust Messages API before guarded rollout. She estimated 40–50% less CPU use and 10–20% faster time to first token.

**Limit** — These are component-level estimates, not total inference savings. Replaying live writes can duplicate effects.

**Test** — Shadow a read-only path using sanitized fixtures. Compare semantic outputs, tail latency and rollback behavior.

## P051

**Give each blocking review finding a concrete failure**

2026-10-26 · [Kiro engineering team](https://kiro.dev/blog/software-factory-stability/) · Source checked ·
Follow-up · Engineering report · review severity and blocking criteria, revisited in December

Kiro describes repeated fixes generating further comments. It separated blockers from concerns and asked for location, evidence, trigger and consequence before blocking.

**Limit** — An advisory finding can still be costly later, and a severity label is not a reliable outcome by itself.

**Test** — Track the distribution of review rounds and link later fixes to earlier deferred findings. Recalibrate severity on observed consequences.

## P046

**Separate formalizing the question from solving it**

2026-10-26 · [AnnalsChallenge authors](https://arxiv.org/abs/2610.18301) · Source checked ·
Follow-up · Research lead from ML Street Talk, reported Oct 26. Linked source paper.

AnnalsChallenge publishes 50 hand-formalized Lean theorem statements with human review and AI audit. The release omits formal proofs.

**Limit** — A precise target still needs a check against the intended mathematical statement. The original episode attribution is incomplete.

**Test** — Review the specification before exposing it to a solver. Report statement defects independently of proof success.

## P045

**Budget independent review of research claims**

2026-10-26 · [Ankur Moitra](https://lexfridman.com/math-ai-crisis-transcript) · Source checked ·
Interview · Lex Fridman Podcast #503, 53:13. Reported Oct 26.

Moitra calls for collaborative verification of machine-generated mathematical results and describes difficulty judging incremental claims from public discussion.

**Limit** — A request for more verification provides no error-rate estimate.

**Test** — Require a checkable statement and independent reconstruction before promoting a research finding. Track reviewer hours per accepted result.

## P043

**Test the requested fix as well as regression safety**

2026-10-25 · [AWS engineering](https://aws.amazon.com/blogs/security/aws-continuum-sets-a-new-standard-in-autonomous-code-security/) · Source checked ·
Follow-up · Podcast watch follow-up reported Oct 25. Linked AWS Continuum evaluation, Oct 5.

The reported benchmark score was 89.0% for preserving tested functionality and 37.8% under the stricter requirement to fix the designated issue as well.

**Limit** — These scores depend on a particular benchmark and time limit. Passing existing tests alone leaves the requested behavior unresolved.

**Test** — Give a benign repair task an independent reproducer for the original failure. Require it to fail before the patch and pass afterward alongside regressions.

## P038

**Generate fresh problems with a known answer**

2026-10-22 · [Steve Hsu](https://www.manifold1.com/episodes/ai-and-mathematics-from-beijing-123/transcript) · Source checked ·
Interview · Manifold #123, synthetic mathematics discussion.

Hsu estimated roughly 50% success for two frontier models and 20% for an open model on a newly generated problem family.

**Limit** — Preliminary estimates lack the sample sizes and protocol needed to rank models.

**Test** — Split generators by problem family, independently verify solutions and test for shortcuts in the generated wording.

## P032

**Account for blind spots shared by author and checker**

2026-10-21 · [Arvind Krishna](https://www.bidclub.ai/e/arvind-krishna-nikesh-arora-quantum-threat-open) · Source checked ·
Interview · All-In, IBM and Palo Alto Networks interview.

Krishna estimated that agents write about half the code in his environment and cautioned that automated checks find defect classes the team already knows to test.

**Limit** — Reported code share does not measure accepted functionality or newly introduced defects.

**Test** — Have a reviewer design tests from the user requirement before seeing the proposed implementation. Compare unique defects found.

## P030

**Check whether a high-scoring benchmark still discriminates**

2026-10-21 · [Ahmad Al-Dahle](https://ai-curator.jp/podcasts/cmvihswq600014h105jocxd49) · Source checked ·
Interview · TWIML AI #781. Linked episode notes on evaluation.

Al-Dahle reported several models clustering around 92–93% on Airbnb’s internal engineering evaluations.

**Limit** — The tests could be too easy, or the models could genuinely be equivalent for those tasks.

**Test** — Add blinded cases that reproduce recent production failures. If model outcomes still match, compare cost and reliability at the same quality floor.

## P029

**Reconcile extraction against the input**

2026-10-21 · [Adit Abraham](https://a16z.com/podcast/the-missing-infrastructure-for-ai-agents-documents-reductos-adit-abraham/) · Source checked ·
Interview · The a16z Show, Reducto interview.

Abraham reports long-document extraction failures in which returned fields look accurate while other records disappear silently.

**Limit** — Page volume and precision on emitted fields do not establish completeness on unseen layouts.

**Test** — Use documents with known record counts and totals. Insert one row, reorder pages and require exactly the predicted change.

## P028

**Pair engineering output with rework**

2026-10-20 · [Sundar Pichai](https://ulisten.ai/channels/alex-kantrowitz/google-ceo-sundar-pichai-ais-infinite-possibilities-compute_F3ItSTZNtT0/transcript) · Source checked ·
Interview · Big Technology, Gemini 4 Argon interview.

Pichai associated the first four weeks of the Argon rollout with about 30% more change lists and roughly one-third fewer rollbacks.

**Limit** — The interview supplies aggregate figures without matched task complexity, stable rollback denominators or an independent causal comparison.

**Test** — Track accepted changes, rollback rate per deployed change and production defects per delivered requirement for matched teams.

## P025

**Limit claims about review latency to the measured team**

2026-10-20 · [NVIDIA engineers and Greptile](https://www.greptile.com/customers/nvidia) · Source checked ·
Follow-up · Greptile interview follow-up reported Oct 20. Linked NVIDIA case study.

One team reported average merge time falling from over 24 hours to as little as six. The broader deployment reviewed roughly 395,000 PRs.

**Limit** — The time comparison belongs to one team. The deployment-wide count cannot serve as its sample size.

**Test** — Measure queue age, time awaiting review, post-merge corrections and reverts in the same repositories over matched periods.

## P024

**Expose disagreement in specialized reviews**

2026-10-20 · [Karan Singhal](https://podcasts.apple.com/us/podcast/what-happens-when-everyone-has-a-health-expert-in/id842818711?i=1000797239971) · Source checked ·
Interview · The a16z Show, OpenAI health interview.

Singhal describes training domain competence into general models and involving many practitioners in evaluating safety and disagreement.

**Limit** — No universal quality or cost advantage follows from this training choice. Reviewer disagreement may reflect genuine ambiguity.

**Test** — Keep individual assessor labels for difficult cases. Test whether the agent defers when experts disagree.

## P022

**Compare reviewer independence on identical changes**

2026-10-20 · [Greptile research team](https://www.greptile.com/blog/model-inversion) · Source checked ·
Follow-up · Greptile interview follow-up reported Oct 20. Linked model comparison.

Across two sets of 500 PRs, each reviewer found a larger fraction of high-severity defects in changes generated by the other model family.

**Limit** — Authorship was inferred and an LLM matched comments to a constructed reference set. The two PR populations may differ.

**Test** — Randomly assign both reviewers to the same blinded patches. Have a human adjudicate unique true defects and noisy comments.

## P021

**Validate evaluation criteria with practitioners**

2026-10-20 · [Christina Cacioppo](https://www.bidclub.ai/e/christina-cacioppo-building-enduring-software-co) · Source checked ·
Interview · Invest Like the Best #496, Vanta.

Vanta reportedly uses subject-matter experts to write and reassess task-specific evaluations before choosing models. Cacioppo distinguishes resolving a user’s issue from closing a ticket.

**Limit** — Expert-defined tests can still reward a convenient administrative outcome.

**Test** — Sample closed tickets and check subsequent evidence of resolution. Use disagreements to update the rubric under version control.

## P009

**Check the specification as well as the proof**

2026-10-17 · [Everett Hildenbrandt and Grigore Roșu](https://runtimeverification.com/blog/verifying-the-linux-kernel-isolation-code) · Source checked ·
Follow-up · The Cognitive Revolution. Linked Runtime Verification report.

The team combined translation, differential tests and Lean. Its bounded model had 89 proved theorems and seven open lemmas. Independent checks corrected assumptions about the original implementation.

**Limit** — A checked theorem covers only its statement and modeled behavior. Open obligations and unmodeled concurrency matter.

**Test** — For a queue or retry protocol, compare the reference implementation with a small model before accepting any proof. Publish outstanding obligations.

## P005

**Model concurrent claims before changing retry behavior**

2026-10-16 · [Gabriela Moreira](https://stackoverflow.blog/2026/10/16/formal-methods-say-you-re-wrong/?cb=1) · Source checked ·
Interview · Stack Overflow Podcast, OpenHands example.

Moreira described using an executable specification to investigate a Kubernetes race in the OpenHands runtime. The original failure could take weeks to recur.

**Limit** — Coverage depends on which events and states the model includes. Absence of an alert is weak evidence on its own.

**Test** — Model timeout, retry, lease expiry and late completion. Require at most one active owner and one committed effect per task.

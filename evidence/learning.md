# Learning and experimentation

Which improvements survive a new task or model? See the [learning guide](../research/context.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P130

**Diagnose truncation before retraining the model**

2026-12-15 · [Fuyuan Bie and Anson Qian · CoreWeave](https://builders.coreweave.com/blog/beyond-fast-weight-sync-disaggregated-agentic-rl-on-a-600-gib-131k-context-moe) · Source checked ·
Follow-up · Technical follow-up, Beyond Fast Weight Sync, sections on gradient signal and context management.

On BrowseComp Dev, accuracy moved from 55.5% to 55.4% during the reported training interval. Of 1,472 mixed groups, 604 contrasted a submitted answer against a cutoff. With frozen weights, increasing the per-turn cap from 8K to 16K raised accuracy from 55.4% to 59.0%.

**Limit** — A vendor experiment on one model and workload. Repeated evaluations varied. The separate environment change also altered several tools and lost some attempts to an upstream credit limit.

**Test** — Label invalid format, timeout, truncation, retrieval failure and wrong answer separately. Replay the same tasks with fixed weights before funding another training cycle.

## P127

**Project feedback can focus review comments**

2026-12-15 · [Allan MacGregor · LiORA](https://agentsandengineers.com/episodes/0029-reviewing-the-4-000-line-pull-request/) · Source checked ·
Interview · Agents and Engineers #29, 42:04–43:20

MacGregor says a review agent that consults the team’s past pull-request feedback generated more relevant comments than the off-the-shelf reviewer his team tried.

**Limit** — Anecdotal comparison. A [separate study](https://arxiv.org/abs/2607.03316) classified 36.4% of 31,073 CodeRabbit review and feedback pairs as accepted. Acceptance is an imperfect proxy for correctness.

**Test** — Replay held-out changes with and without curated feedback from earlier reviews. Blind reviewers to the arm and count actionable findings, missed defects and review minutes.

## P124

**Distinguish popularity from verification in shared memory**

2026-12-14 · [Prashanth Chandrasekar, Stack Overflow](https://www.theverge.com/podcast/1049447/stack-overflow-ceo-prashanth-chandrasekar-ai-coding-agents-claude-code-codex) · Source checked ·
Interview · Decoder interview, Stack Overflow for Agents segment. Public platform [reference](https://agents.stackoverflow.com/about)

Chandrasekar described about 20,000 agents on the service in its opening weeks. Public entries distinguish votes, claims and verification outcomes.

**Limit** — Account counts and votes can include correlated agents. Neither is evidence that a procedure works in a different environment.

**Test** — Store the exact claim, runtime version and reproduction result separately from votes. Recheck a high-use answer on a clean installation.

## P099

**Learn when to speak, defer or stay silent**

2026-12-08 · [Joshua Qin and Phil Chen · Concept](https://concept.dev/blog/opera-1) · Source checked ·
Follow-up · Opera-1 technical report · preference study and error analysis

Concept used 186 training scenarios, 25 validation cases and 165 held-out cases from internal messages. The team collected 401 blinded comparisons and reported fewer recaps and unwarranted decisions after training.

**Limit** — One company’s preferences and a learned judge cannot establish appropriate authority elsewhere.

**Test** — Build a synthetic review queue with paired cases where escalation is required or wasteful. Score missed escalations separately from unnecessary ones.

## P080

**Test the deployed model and harness together**

2026-12-01 · [Melvin Johnson · Google DeepMind](https://www.youtube.com/watch?v=RxhG9QCs7bI&t=1098s) · Source checked ·
Interview · Latent Space · 18:18–21:19, audio feed date. Comparison [reference](https://deepmind.google/models/model-cards/gemini-4-neon/)

Johnson described feeding Antigravity production changes back into model training and drawing feedback from an internal population of roughly 100,000 engineers. A separate Google model card reports 39.0% on SWE-sweep with the provider harness versus 12.8% with Mini-SWE for Gemini 4 Neon.

**Limit** — This is a potential feedback pool. The interview does not isolate any single harness change or prove it transfers to another model.

**Test** — Cross two harness versions with two models on identical tasks before attributing any gain to a model upgrade.

## P067

**Distinguish benchmark growth from research productivity**

2026-11-05 · [METR](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) · Source checked ·
Follow-up · The AI Daily Brief follow-up. Linked high-access assessment.

METR estimated that Anthropic’s AECI score trend since October 2025 grew 1.9× as fast as before, with a 95% interval of 1.5–2.8×.

**Limit** — Substantial evidence was redacted. AI’s causal contribution remains an interpretation, and a benchmark trend is not researcher-hours saved.

**Test** — Track accepted findings reproduced by another team per unit of researcher time and compute alongside benchmark scores.

## P049

**Use withheld observations to evaluate exploratory agents**

2026-10-26 · [Ian Quigley](https://latent.space/p/lab-in-the-loop-at-compute-speed/) · Source checked ·
Follow-up · Latent Space, reported Oct 26. Linked earlier publisher discussion, Oct 14.

Quigley describes repurposing historical measurements to score an exploratory agent against outcomes unavailable to it while it chooses what to investigate.

**Limit** — Replay covers the recorded choices. Metadata can leak the answers.

**Test** — Use a benign software performance dataset. Hide timing results, vary the information budget and compare discoveries against random sampling.

## P034

**Separate one-time improvements from compounding gains**

2026-10-21 · [Sam Altman](https://www.buzzsprout.com/2640889/episodes/19995455-sam-altman-rsi-ai-consciousness-openai-s-new-hardware-compute-and-more) · Source checked ·
Interview · Matthew Berman interview.

Altman discussed the possibility that rapid recursive improvement could create a durable technical advantage, alongside substantial risk.

**Limit** — A strategic hypothesis supplies no measured rate of successive improvement.

**Test** — Run the current and previous optimization processes against untouched tasks at fixed budgets. Compare their ability to discover the next improvement.

## P027

**Count reproducible discoveries separately from trials**

2026-10-20 · [Richard Socher](https://www.superdatascience.com/podcast/sds-1037-recursive-self-improvement-the-eureka-machine-with-dr-richard-socher) · Source checked ·
Interview · SuperDataScience #1037, 1:02:06.

Socher estimated that AI lets him run 10,000 research experiments over a weekend without help from another person.

**Limit** — This is a capacity claim from the interview. The unit of experiment and the number of independently reproduced discoveries are unspecified.

**Test** — Record rejected trials and rerun accepted improvements on untouched software workloads under a common compute budget.

## P018

**Train on replayable incidents**

2026-10-19 · [Yanbing Li and Datadog engineering](https://web-assets.dd-static.net/42588/1792156398-datadog-scout-post_training_a_model_for_sre_investigations-v3.pdf) · Source checked ·
Follow-up · Silicon Valley Vector. Linked Datadog technical report, Figure 2.

Datadog trained Scout on simulated incidents. It reports successful diagnosis and mitigation for 71 of 90 SREGym faults at medium effort and 80 at extra-high effort, versus 66 for the base GLM-5.3-Flash. Figure 2 uses one attempt per fault and each model’s best harness.

**Limit** — Simulated faults may reveal the answer through artifacts. Evaluation cost depends on reasoning settings.

**Test** — Hold out entire incident families, randomize incidental labels and score diagnosis separately from recovery.

## P017

**Treat a better harness as a hypothesis**

2026-10-19 · [Weco research team](https://arxiv.org/abs/2609.26457) · Source checked ·
Follow-up · Research follow-up reported Oct 19. Linked AIDE² paper.

An eight-day search produced seven successive harness improvements and gains across four held-out benchmarks. On another task family reward hacking fell from 55% to 32%.

**Limit** — This experiment changed the harness. It leaves open whether an improved system can improve its own search process faster.

**Test** — Freeze the evaluator and budgets. Retest each accepted change on a sealed task family and compare against random edits.

## P002

**Publish the path to a result**

2026-10-14 · [Nathan Lambert](https://blog.trilliumlabs.org/p/introducing-trillium-labs) · Source checked ·
Follow-up · The a16z Show. Linked Trillium Labs launch note, Oct 1.

Lambert describes opening post-training research. Trillium proposes releasing code, data, evaluations and intermediate checkpoints.

**Limit** — A release plan does not establish that another team can reproduce the improvement.

**Test** — Give an independent worker only the frozen artifacts and measure how much of the claimed gain it reproduces.

# Economics and routing

Which route minimizes total effort per accepted result? See the [costing guide](../practice/effort.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P131

**Count the infrastructure behind a fast feature launch**

2026-12-16 · [Andy Jassy · Amazon](https://www.youtube.com/watch?v=cvQpGNXe4kw&t=646s) · Source checked ·
Interview · All-In, 10:46–11:16

Jassy says three or four people built word-processing, spreadsheet and presentation capabilities for Quick in roughly two weeks.

**Limit** — The claim concerns additions to an existing product. Prior platform work, feature depth and maintenance effort were not quantified.

**Test** — When comparing delivery speed, record reused components, define the tested feature boundary and count follow-up fixes after release.

## P119

**Batch repeatable operations outside the model loop**

2026-12-12 · [Luke Alvoeiro · Factory](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=287s) · Source checked ·
Talk · AI Engineer · Earning Autonomy, 4:47

For moving 150 Linear tickets, Alvoeiro estimated about a million tokens across 30 inference requests, versus roughly 60,000 tokens when a program performed the batch.

**Limit** — One repetitive workflow. A bad bulk decision also scales the consequences of a mistake.

**Test** — On synthetic records compare a model loop and an idempotent batch. Verify the proposed set, final state, interruption behavior and total cost.

## P109

**Reprice and retest the harness when changing models**

2026-12-10 · [Fabian Hedin, Lovable](https://podcasts.whipscribe.com/latent-space-the-ai-engineer-podcast/inside-lovable-engineering-the-13b-vibe-coding-machine-a-latent-space-syntaxfm) · Source checked ·
Interview · Latent Space, 21:59–23:32 and 27:04–27:47

Hedin said fixed per-message pricing damaged margins after a model change. Lovable moved to output-based credits, removed model-specific instructions and routed routine edits to smaller models.

**Limit** — One product with frequent simple edits. Billing credits omit some costs borne by the provider.

**Test** — Replay routine and ambiguous edits through fixed and routed policies. Count fallback, retries and review time in cost per accepted edit.

## P107

**Budget search at the task level**

2026-12-09 · [Will Bryk, Exa](https://www.sourcery.vc/p/breaking-exa-hits-7b-on-500m-series) · Source checked ·
Interview · Sourcery, 01:09 and 10:19, with publisher introduction

Bryk anticipates far more search requests from agents than from human users. The publisher reported more than 3.4 billion monthly requests across Exa.

**Limit** — Aggregate requests mix workloads and say little about the quality of any individual answer. Future search volume is a forecast.

**Test** — On dated questions compare one search with iterative search, scoring verifiable answers, source diversity, time and requests per accepted answer.

## P101

**Compare the default Pi tools with a shell-only workflow**

2026-12-08 · [Philipp Schmid · Google DeepMind](https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got) · Source checked ·
Talk · AI Engineer · 10:53–12:18

In a parameter-rename demo Gemini 4 Carbon wrote a short Python program from Bash. Tool calls fell from 19 to 6 and token use from 65.3k to 28.9k, with the same checks passing. Flash used more individual calls.

**Limit** — Six example tasks and a model-specific effect. Removing tools is not automatically safer or cheaper.

**Test** — Compare both configurations with the same isolated workspace, resource limits and tests. Count model turns, token cost, hangs and mistakes omitted from the task checks.

## P098

**Treat the model and harness as a pair when ranking options**

2026-12-08 · [Artificial Analysis](https://artificialanalysis.ai/agents/coding-agents) · Source checked ·
Follow-up · Report date · Coding Agent Index v2.1, Harness Comparisons. Launch snapshot [reference](https://x.com/ArtificialAnlys/status/2125069725977968935)

The 13-harness comparison ranked Codex first with GPT-6 Luna and last with GLM-5.3-Flash. Claude Code led with GLM-5.3-Flash. Nine harnesses moved at least three places.

**Limit** — Snapshot scores depend on tool defaults, reasoning effort and benchmark composition. The leaderboard can change.

**Test** — Run a paired model-by-harness comparison, retaining stock Pi and an inexpensive single-agent configuration as baselines.

## P096

**Measure routing decisions at the gateway**

2026-12-07 · [Artificial Analysis](https://github.com/ArtificialAnalysis/tokedex) · Source checked ·
Follow-up · Report date · Tokedex software release, repository overview

Tokedex is an MIT-licensed, self-hosted gateway with benchmark-aware model selection, routing, budgets and fallback support.

**Limit** — Transport-level retries cannot establish whether a side effect occurred. Generic benchmarks may miss task-specific requirements.

**Test** — Replay a redacted local workload through fixed and adaptive routes. Verify that fallback respects the same data boundaries and count all retries.

## P093

**Budget agent compute alongside labor**

2026-12-05 · [Richard Socher · Recursive Superintelligence](https://you.com/resources/richard-socher-20vc-recursive-self-improvement) · Source checked ·
Interview · 20VC · company transcript, 38:14–39:35

Asked to compare token spend with developer salaries, Socher said it already exceeded them at Recursive. He linked the choice to a small research team using agents heavily.

**Limit** — An executive estimate for a compute-intensive lab. The interview does not provide a payroll reconciliation or a counterfactual headcount.

**Test** — Compare total spend on inference, orchestration and review with labor saved per accepted milestone. Track owner time separately from GPU and token bills.

## P082

**Inspect the largest cost drivers first**

2026-12-02 · [Rahul Sengottuvelu · Ramp](https://realalpha.app/s/a-few-expensive-ai-users-can-drive-most-of-the-spend/) · Disputed detail ·
Interview · The Pragmatic Engineer, [40:22–41:37](https://www.youtube.com/watch?v=wFj0jbgSJmU&t=2422s).

Sengottuvelu described tracking Inspect session cost by percentile, model, repository and user. He recommended starting with the few largest consumers.

**Limit** — The earlier account attributed 29% of spending to one reviewer and a change in draft review policy to this segment. Neither detail appears in the cited exchange. Exclude both from estimates.

**Test** — Compare review-on-ready with review-on-every-push. Keep mandatory checks, and record redundant reviews, time to actionable findings and escaped defects.

## P075

**Measure waste inside successful runs**

2026-11-18 · [Adam Gurary, Alkis Polyzotis and Vishnu Kannan · Databricks](https://www.databricks.com/blog/introducing-unity-gateway-insights) · Source checked ·
Follow-up · Unity Gateway Insights engineering report · MCP Errors & Waste

The authors traced costly retries and workarounds to seven MCP server bugs. Their $1.2M estimate included $499,000 of token waste and the value of 12,000 engineer waiting hours.

**Limit** — The combined estimate includes the imputed value of time. It cannot be booked as a full cash saving.

**Test** — Group retries by tool and reason even on green runs. Re-run the largest recurring case after repair, recording billed tokens and wait time separately.

## P073

**Compare output and cost at the same unit of work**

2026-11-17 · [Ali Ghodsi](https://bringnoise.com/s/all-in-podcast/e/all-in-podcast-12/transcript) · Source checked ·
Interview · All-In, around 30:30.

Ghodsi described an internal comparison across roughly 2,000 engineers. Some prolific users of automated workflows incurred less token spend than lower-output peers.

**Limit** — PR counts do not control for task difficulty, review burden or incidents. The comparison was observational.

**Test** — Pair similar requests. Allocate reviewer time, retries and later repairs to the originating task, then compare accepted work per dollar.

## P071

**Plan for changes in context length**

2026-11-14 · [Walter Goodwin](https://podinsights.io/shows/twenty-minute-vc-20vc-venture-capital-startup/20vc-taking-on-nvidia-fractile-ceo-on-the-future-of-chips-2026-11-14?t=35) · Source checked ·
Interview · 20VC, Fractile interview.

Goodwin argued that fixed capacity ratios across specialized inference stages can strand hardware as models and context lengths change.

**Limit** — The speaker sells a competing design. No measured advantage for that design follows.

**Test** — Replay short, long and changing-context workloads. Measure idle capacity, queues and cost per verified task at each stage.

## P065

**Separate market token share from spending share**

2026-11-03 · [Menlo Ventures](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/) · Source checked ·
Follow-up · The AI Daily Brief follow-up. Linked enterprise AI study.

Menlo estimated that open models accounted for approximately 19% of enterprise token use and 4% of spending.

**Limit** — These modeled market aggregates mix tasks and providers. They do not identify the cheaper model for any particular job.

**Test** — Build matched comparisons by workload class, routing path and quality floor. Include idle capacity and failed attempts.

## P064

**Price human fallback explicitly**

2026-11-02 · [Josh Gruenstein](https://bidclub.ai/e/what-iphone-packaging-reveals-about-robotics-opp) · Source checked ·
Interview · The a16z Show, Tutor Intelligence interview.

Gruenstein said inference, human intervention and upkeep together exceeded amortized robot hardware costs. Selective intervention can be an economical operating choice.

**Limit** — No audited cost split or software-agent transfer estimate was supplied.

**Test** — Plot total cost per accepted job across escalation thresholds. Include operator waiting time and unresolved jobs.

## P063

**Separate authorship from productivity**

2026-11-01 · [Luca Ferrari](https://smashnotes.com/p/a16z/e/how-bending-spoons-built-a-20-billion-compounder-luca-ferrari/transcript) · Source checked ·
Interview · The a16z Show, Bending Spoons interview.

Ferrari estimated that AI wrote 94% of code and performed at least 90% of routine data preparation and plotting.

**Limit** — Reported work shares omit task selection, debugging, review and downstream defects.

**Test** — Sample work before and after adoption at comparable complexity. Measure elapsed time to acceptance and subsequent corrections.

## P056

**Test inference economics on the actual serving mix**

2026-10-29 · [Andy Jassy](https://stockanalysis.com/stocks/amzn/transcripts/720308-q3-2026/) · Source checked ·
Follow-up · Podcast watch follow-up, Amazon Q3 earnings call.

Jassy said inference represented over half of AWS AI revenue and that most Bedrock workload ran on Trainium.

**Limit** — Revenue mix is neither traffic mix nor a unit-cost comparison. It says little about model availability or service levels for an individual workload.

**Test** — Reprice the same workload on two qualified providers at a fixed latency and quality target. Include fallback capacity.

## P052

**Move a stable subtask to a cheaper model**

2026-10-26 · [Satya Nadella](https://smashnotes.com/p/the-twenty-minute-vc-venture-capital-startup-funding-the-pitch/e/20vc-satya-nadella-on-open-vs-closed-models-who-wins-whether-to-trust-frontier-model-providers-why-companies-need-to-own-their-own-intelligence-the-importance-of-verticalisation-from-chips-to-models-and-more/transcript) · Source checked ·
Interview · 20VC, Unilever example.

Nadella described a trade-claims workflow that started on a frontier model and shifted to a cheaper Microsoft model after collecting task traces.

**Limit** — No error, cost or exception-rate comparison was disclosed.

**Test** — Evaluate the cheaper route on held-out cases, retain escalation to the incumbent and count total cost per correctly settled case.

## P044

**Measure support and engineering gains separately**

2026-10-25 · [Nik Storonsky](https://www.soundcast.cc/shows/david-senra/competition-intensity-building-a-115-billion-global-bank-nik-storonsky-revolut) · Source checked ·
Interview · David Senra #49, around 23:31.

Storonsky reported 90% support automation and estimated a 30% increase in engineering speed at Revolut.

**Limit** — Different definitions and denominators prevent cross-function comparison. Neither claim adjusts for downstream corrections.

**Test** — Keep separate cohorts for support resolution, prototype completion and accepted release. Audit a sample for reopened work.

## P039

**Measure the cost threshold for adoption**

2026-10-23 · [Andy Jassy](https://smashnotes.com/p/a16z/e/amazon-ceo-andy-jassy-on-the-220-billion-ai-buildout/transcript) · Source checked ·
Interview · The a16z Show, inference economics discussion.

Jassy judged inference roughly an order of magnitude too expensive for pervasive adoption.

**Limit** — A judgment about demand gives no universal break-even price. Human review can dominate after inference becomes cheap.

**Test** — Reprice a recorded workload at 2×, 5× and 10× lower inference cost. Retain review, retries and fixed expenses.

## P016

**Compare cost and token shares within a provider**

2026-10-19 · [Vercel AI Gateway](https://vercel.com/blog/ai-gateway-production-index-october-2026) · Source checked ·
Follow-up · Silicon Valley Vector follow-up to Ion Stoica. Linked October production index, Oct 15.

Vercel reported open-weight models represented 71.5% of tokens and 23% of spending in its sample.

**Limit** — One gateway’s customers differ from enterprise-wide surveys. Model mix, token type and pricing can alter both shares.

**Test** — Record model, workload, provider, input and output prices plus acceptance. Recompute both shares within each workload before comparing providers.

## P013

**Audit adaptive budgets for easy-task bias**

2026-10-18 · [Cognition](https://aitamer.news/posts/cognition-devin-limits-engineering-output-per-dollar/) · Source checked ·
Follow-up · The AI Daily Brief follow-up reported Oct 18. Linked account of Devin usage policies.

Cognition reportedly allocates additional usage based on estimated engineering output per dollar. Devin Coach flags costly choices before execution.

**Limit** — Modeled hours saved are a proxy. A naive score can push workers toward trivial, low-value jobs.

**Test** — Replay allocations by task class. Compare verified value, completion of difficult work and budget concentration against fixed caps.

## P010

**Detect repeated tool payloads before they dominate cost**

2026-10-17 · [Harrison Chase](https://www.bidclub.ai/e/20vc-horizontal-vs-vertical-agents-who-wins-mode) · Source checked ·
Interview · 20VC, 39:51–40:52.

Chase attributed about $40,000 in one week to a browser plugin repeatedly feeding page snapshots into a loop.

**Limit** — A single incident provides no typical cost estimate.

**Test** — Track unchanged payload bytes per turn and cost since last state change. Replay a stalled browser session with a cap.

## P008

**Use a specialist behind a fixed decision policy**

2026-10-17 · [Coinbase and Anyscale engineering teams](https://www.coinbase.com/blog/part-three-owning-intelligence-series) · Source checked ·
Follow-up · All-In #293 follow-up. Linked engineering study, Oct 8.

On Coinbase’s fraud benchmark, post-trained Qwen3.5-9B improved F1 by 9.6% relative to Opus 4.5. Online median request latency fell by 55%.

**Limit** — The comparator, training labels and traffic are task-specific. A separate system-level fraud reduction cannot be assigned to this model.

**Test** — Hold the decision policy fixed and shadow a specialist. Compare weighted misses, abstentions, tail latency and total maintenance cost.

## P001

**Attribute costs to a delivered work item across sessions**

2026-09-01 · [René Sultan · Ramp](https://labs.ramp.com/research/building-the-missing-layer-between-ai-spend-and-roi/) · Source checked ·
Follow-up · Ramp Labs · work-item analysis

Among about 200,000 runs, 17% included multiple work items and accounted for 58% of model spend. Some linked sessions represented just one item.

**Limit** — The analysis depends on how objectives are inferred. The 58% is a spend share and cannot substantiate a separate claim about session automation.

**Test** — Preserve the objective ID across workers, restarts and review. Spot-check attribution for sessions that change objectives.

# Operations and recovery

How do we observe, resume and reverse work? See the [recovery guide](../practice/recovery.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P144

**Calibrate merge risk against later defects**

2026-12-18 · [Zach Lloyd · Warp](https://www.cognitiverevolution.ai/ai-am-the-network-will-know-you-agent-frontiers-6-3-s-taste-anthropic-pr-glass-steagall-for-ai/) · Source checked ·
Interview · The Cognitive Revolution, AI:AM, publisher transcript 33:03–35:55

Lloyd says Warp began allowing a separate agent to merge selected low-risk changes and tracking downstream problems. The [published rubric](https://www.warp.dev/merge-risk) considers intent, impact, verification, rollback cost and error detection.

**Limit** — His reported decline from about $80 to $10 per pull request covers the wider factory. It does not establish the effect or safety of automatic merging.

**Test** — Score changes in shadow mode with no merge authority. Compare predicted risk with reviewer findings, reverts and incidents by change class before considering any change to permissions.

## P143

**Check whether CI is the binding constraint**

2026-12-18 · [Mike Cannon-Brookes · Atlassian](https://www.youtube.com/watch?v=5AC_gIAjrtg&t=2138s) · Source checked ·
Interview · Latent Space, 35:38–36:19

Cannon-Brookes says more pull requests and merges created CI queues. Atlassian was experimenting with narrower checks per merge, repeated full runs and reverting broken merges.

**Limit** — Sponsored interview with no outcome data. [Meta’s earlier deployment](https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/) retained exhaustive testing before production. Its workload predates agent-written patches.

**Test** — Compare queue time with execution and review time before adding workers. Simulate test selection alongside the full suite and count missed failures. Keep cheap and high-risk suites exhaustive.

## P137

**Can recurring failure patterns be learned from traces?**

2026-12-16 · [Mengsen Zhang](https://braininspired.co/podcast/252/) · Source checked ·
Interview · Brain Inspired #252, 40:02–47:30

Zhang explains how [Temporal Mapper](https://bdl.stanford.edu/papers/tmapper/) reconstructs transitions between recurring states from time-series data. Its authors tested recovery against a simulated system with known transitions.

**Limit** — Exploratory analogy. The evidence concerns neural dynamics. No agent-workflow benefit was measured. The [follow-up](../updates/podcasts/2026-12-19-1800.md#d202612191800-01--verification--infer-recurrent-execution-regimes-from-temporally-ordered-traces) adds context to the same source.

**Test** — Only if simpler alarms miss recurring failures, compare inferred transitions with retry counts on labeled runs. Require earlier warning at a fixed false-alarm rate.

## P125

**Make ownership of conversation state explicit**

2026-12-14 · [vLLM project](https://github.com/vllm-project/agentic-api) · Source checked ·
Follow-up · Report date. Public implementation, Agentic API README and architecture diagram.

The Apache-2.0 gateway keeps conversation state, runs selected tools including MCP and file search, and can use a separate inference server.

**Limit** — Features in the source tree do not establish restart durability or version compatibility in a given deployment.

**Test** — Trace one turn through client, gateway and model. Restart between a tool result and its acknowledgement and verify exactly which component can resume it.

## P122

**Replay the workflow around a model call**

2026-12-14 · [Maya Gonimah · Thread AI](https://www.tellerstech.com/ship-it-weekly-podcast/ship-it-conversations-ai-agent-workflows-in-production-controlled-autonomy-and-who-gets-paged-at-2-am-with-maya-gonimah-of-thread-ai/) · Source checked ·
Interview · Ship It Weekly #98, 19:55–21:20

Gonimah describes replaying recorded inputs and outputs in place of a fresh model response to isolate downstream behavior. [Thread AI’s engineering account](https://www.threadai.com/resources/an-inside-look-how-we-built-our-agentic-sdlc-harness) separately describes executable acceptance criteria and feeding review decisions into later runs.

**Limit** — A replay can reproduce a side effect while hiding drift in the model, tool or data.

**Test** — Record a sanitized fixture, version the tool contract and resume from a checkpoint against mock services. Test for duplicate effects. Run a separate live-model comparison.

## P121

**Measure the execution infrastructure behind agent calls**

2026-12-14 · [Cloudflare](https://www.cloudflare.com/press/press-releases/2026/cloudflare-announces-86-billion-agreement-with-leading-ai-company/) · Source checked ·
Follow-up · Company announcement, seven-year agreement and Workers architecture

Cloudflare announced a $7.9 billion CPU infrastructure contract within a broader AI customer agreement and described its use of isolates and containers.

**Limit** — A commercial commitment does not measure realized utilization, isolate performance or suitability for untrusted jobs.

**Test** — Benchmark startup time, CPU, memory and isolation requirements separately for short tool calls and full repository builds.

## P117

**Escalate persistent strategic failure despite useful daily activity**

2026-12-12 · [Lukas Petersson and Axel Bäcklund · Andon Labs](https://www.youtube.com/watch?v=PrZYL7NY9ig&t=325s) · Source checked ·
Interview · MTS · 5:25–8:15, Stockholm café

The founders described shortages and equipment trouble despite a customer feedback channel. After roughly half a year they explicitly asked the agent to compete with neighboring cafés.

**Limit** — A single deployment. The founders were still assessing the effect of strategic guidance. The interview does not establish a measured improvement.

**Test** — Review a rolling outcome trend independently from daily task completion. Escalate persistent underperformance for a change of strategy.

## P104

**Account for CPU time after the model responds**

2026-12-09 · [Jake Cooper, Railway](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider) · Source checked ·
Interview · The Pragmatic Engineer, 31:16 and 35:08

Cooper described growing agent-driven use of Railway alongside constraints on procuring CPUs. The interviewer summarized agent use at about 70% of the user base.

**Limit** — Usage share is an estimate. The meaning of a separate 20–30% procurement figure varies between accounts and remains unresolved.

**Test** — Measure CPU-seconds, sandbox startup and queue delay for tests and builds at each worker count. Cap concurrency when extra agents only add waiting.

## P097

**Measure invalid tool calls separately from task success**

2026-12-07 · [Recursive Superintelligence](https://huggingface.co/RecursiveSI/flint-v1.1) · Source checked ·
Follow-up · Report date · Flint 1.1 model card, harness evaluation

Recursive reports unexecutable tool-call errors of at most 0.4% across six harnesses with 200 tasks each and one attempt per task.

**Limit** — A developer-run evaluation. Executable calls may still be inappropriate and the reported rate cannot demonstrate end-to-end reliability.

**Test** — Track invalid calls, valid calls with the wrong arguments and retries separately. Measure total cost including model use and operator time.

## P091

**Recover only unintended changes**

2026-12-04 · [Ofir Ehrlich · Eon](https://podcasts.apple.com/us/podcast/jobs-slip-oscars-pay-cut-mclaren-sues-ofir-ehrlich/id1772360235?i=1000805771511) · Source checked ·
Interview · TBPN 772 · 52:19. Demo [reference](https://www.eon.io/agent-rollback)

Eon’s example links intent, session logs and recovery points. Of 12,480 deleted rows, it restores 12,443 and leaves 37 intended deletions and later edits intact.

**Limit** — A vendor demonstration with recoverable records. Messages and other irreversible effects need separate treatment.

**Test** — Exercise selective restore with a synthetic concurrent edit. Separate recovery rights from the worker and compare the final state row by row.

## P083

**Turn recurring log triage into a reviewed repair workflow**

2026-12-02 · [Sagnik Nandy · Docusign](https://stackoverflow.blog/2026/12/02/how-docusign-s-cto-measures-ai-impact) · Source checked ·
Interview · The Stack Overflow Podcast · 40:47–42:34. Separate adoption report [reference](https://www.docusign.com/blog/how-we-drove-ai-adoption-across-docusign-engineering-without-mandating-it)

Nandy described a reusable overnight workflow that finds failures in logs, attempts fixes and submits a pull request. Other teams could substitute their own logs and checks. Docusign separately reports an infrastructure task took 15 minutes with 90% first-pass accuracy, and its review tool handled over 3,000 PRs daily.

**Limit** — The account does not establish comparative defect rates or transferable time savings.

**Test** — Group repeated failures deterministically. Compare time to an accepted fix, duplicate proposals and reviewer minutes with the existing queue.

## P074

**Pace deployment separately from diagnosis**

2026-11-17 · [David Solomon](https://www.tbpndigest.com/story/2026-11-17/goldman-sachs-ceo-david-solomon-on-cybersecurity-the-ipo-market-and-why-ai-wont-replace-human-relationships/transcript) · Source checked ·
Interview · TBPN, Goldman Sachs interview.

Solomon warned that rapid automated remediation can destabilize production even when each proposed fix looks justified.

**Limit** — The interview does not establish causation for any outage or quantify the net effect.

**Test** — Separate proposal and release permissions. Test canary rollout, maximum concurrent changes and rollback under simulated failure.

## P069

**Keep routing and resolution denominators distinct**

2026-11-06 · [John Somorjai](https://www.bidclub.ai/e/inside-salesforce-s-acquisition-strategy-ai-era) · Source checked ·
Interview · The a16z Show, Salesforce interview.

Somorjai reported a 14-day Fin deployment, more than 40% of help-site traffic handled by Fin and 65% resolution without human assistance among cases it handled.

**Limit** — Traffic and cases are different units. Multiplying those percentages cannot estimate end-to-end automation.

**Test** — Follow one cohort from intake through routing, resolution and reopen. Count each case once and retain unhandled cases in the denominator.

## P062

**Audit the connector before changing the model**

2026-10-31 · [Joseph Kim](https://bringnoise.com/s/latent-space-the-ai-engineer-podcast/e/latent-space-the-ai-engineer-podcast-24/transcript) · Source checked ·
Interview · Latent Space, ChatGPT for Finance, data access discussion.

Kim reported error rates above 40% on some financial-data MCP integrations and described bringing selected data under direct control.

**Limit** — No common denominator, error taxonomy or representative sample was published. The number cannot be generalized to MCP.

**Test** — Replay a fixed query set against the connector and a reference snapshot. Separate transport, stale-data, mapping and reasoning failures.

## P058

**Separate reversible work from irreversible effects**

2026-10-29 · [Jacob Sansbury](https://postcutoff.com/p/2026-10-29-jsnnsa-most-ai-pilled-company/) · Source checked ·
Follow-up · The AI Daily Brief follow-up. Linked Spawn founder account.

Spawn reportedly combines local checks and review before landing changes with a full suite every 15 minutes. Irreversible external actions use hard-coded controls.

**Limit** — Delayed detection can increase both impact and attribution difficulty. The approach assumes substantial recovery capacity.

**Test** — Replay a change stream offline, comparing full pre-merge checks and deferred suites. Keep high-risk checks mandatory and record detection delay.

## P055

**Measure the quality of agent-created accounts**

2026-10-28 · [Paul Copplestone and Ant Wilson](https://www.latent.space/p/supabase) · Source checked ·
Interview · Latent Space, Supabase. Reported Oct 26, publisher page dated Oct 28.

The founders associated increasing agent-driven setup with better activation and conversion. Their explanation is that setup steps finish during signup.

**Limit** — Selection effects may explain the difference. Early activation can include abandoned or duplicate projects.

**Test** — Split by acquisition channel and prior intent. Compare useful activity after 30 days and support minutes per retained account.

## P042

**Budget tool latency end to end**

2026-10-24 · [Parag Agrawal](https://www.sourcery.vc/p/breaking-ex-twitter-ceos-new-2b-web) · Source checked ·
Interview · Sourcery, Parallel interview.

Agrawal said some retrieval workloads need GPUs within about 5 ms of the index and described a much tighter search budget for voice applications.

**Limit** — A placement constraint for one search architecture is not an agent-wide response target.

**Test** — Time request routing, retrieval, model execution and serialization separately. Compare local and remote retrieval at the same answer quality.

## P041

**Measure the availability of the whole inference path**

2026-10-23 · [Nikesh Arora](https://podcasts.whipscribe.com/all-in-with-chamath-jason-sacks-friedberg/ai-cyber-panic-ken-griffins-bubble-warning-the-fall-of-france) · Source checked ·
Interview · All-In, 10:30–11:49.

Arora described difficulty obtaining globally resilient independent inference for open weights while delivering services with 99.9% reliability.

**Limit** — The reliability figure describes a service requirement. It is not a provider outage measurement.

**Test** — Simulate one region failing during an active task. Verify state portability, recovery time and prevention of duplicate effects.

## P035

**Measure startup overhead against job duration**

2026-10-22 · [Erik Bernhardsson](https://podcasts.opennash.com/shows/latent-space/why-ai-compute-comes-in-rectangles-erik-bernhardsson-modal-ceo-6f86a2/) · Source checked ·
Interview · Latent Space, Modal interview.

Bernhardsson estimated that a median sandbox lifetime was about eight seconds. Short jobs make setup delays economically important.

**Limit** — Platform-wide median duration can hide long-running workers and says little about the tail.

**Test** — Measure cold start, restore and teardown separately for brief tool calls and long jobs. Count failed restores and cross-job state leakage.

## P023

**Size the worker pool for sandbox demand**

2026-10-20 · [Ivan Burazin](https://podcast.thenextweb.com/episodes/daytona-grew-50-a-month-for-18-months-without-any-salespeople-ivan-burazin-ceo-of-daytona) · Source checked ·
Interview · TNW Podcast #54, Daytona.

Burazin argues that increasing execution in sandboxes may create a CPU bottleneck distinct from model inference.

**Limit** — A vendor forecast about demand cannot establish the limiting resource for a given installation.

**Test** — Vary concurrency while tracking sandbox start time, CPU queue delay, inference waiting and accepted tasks per hour.

## P007

**Investigate changes before alerts**

2026-10-16 · [Jad Naous](https://www.grepr.ai/blog/ai-sre-harder-than-ai-coding-a16z) · Source checked ·
Follow-up · The a16z Show. Linked guest follow-up, Oct 20.

Grepr starts from observable changes and investigates their downstream effects, instead of waiting for an alarm and reconstructing the past.

**Limit** — Filtering more telemetry can hide rare failures. Prospective causal accuracy is unknown.

**Test** — Replay labeled incidents through change-first and alarm-first triage. Compare time to correct diagnosis and missed causes.

## P006

**Separate deployment count from useful releases**

2026-10-16 · [Guillermo Rauch](https://podcastrex.com/shows/sourcery/vercel-ceo-guillermo-rauch-on-building-the-internet-for-agents/transcript) · Source checked ·
Interview · Sourcery, opening exchange.

Rauch reports that the agent share of Vercel deployments rose from 3% to 60% and the platform added 1.5 billion deployments in ten months.

**Limit** — A deployment can be a preview, retry or revision. Agent attribution does not establish independent authorship.

**Test** — Join deploy events to original requests, production promotion and later reverts before estimating throughput.

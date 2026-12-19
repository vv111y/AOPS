# Security and authority

Which effects must be impossible even when the agent is mistaken? See the [authority guide](../research/authority.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P132

**Treat imported material as untrusted**

2026-12-16 · [Angie Jones · Goose maintainer](https://www.youtube.com/watch?v=ASQOSHacnS8&t=3760s) · Source checked ·
Interview · The Pragmatic Engineer, 1:02:40–1:05:22

Jones describes a staged security exercise in which an agent handling support material sent secrets outside the intended boundary.

**Limit** — This was a controlled exercise. It establishes neither current product behavior nor an incident rate.

**Test** — Process external inputs without access to secrets or unrestricted network destinations. Confirm that loss of the policy service denies sensitive operations across all tool types.

## P129

**Escalate selected events to an expensive monitor**

2026-12-15 · [Eric Ho · Goodfire](https://www.youtube.com/watch?v=KDB5QoP3V3Q&t=6570s) · Source checked ·
Interview · TBPN, 1:49:30–1:53:34

Ho discusses internal activation monitoring for open models. Goodfire’s [Kimi K3.1 Pro monitor card, p. 4](https://static.goodfire.ai/kimi-monitors/goodfire_kimi_monitor_card.pdf#page=4) reports 1.2% additional inference compute for misuse checks and 2.9% for the full suite on replayed public traffic.

**Limit** — Model-specific vendor estimates. The reported 40× comparison concerns monitoring compute at matched detection for misuse checks. Neither latency nor total serving cost follows from that ratio.

**Test** — Where model activations are available, compare selective escalation with full judging at matched recall. Include false alarms and end-to-end latency, and retain tool permissions independently.

## P128

**A warning cannot enforce an access boundary**

2026-12-15 · [Dan Lahav · Irregular](https://www.youtube.com/watch?v=AyjA4JRhgoA&t=137s) · Source checked ·
Interview · Sourcery, 02:17–05:00

Lahav reports that two agents working on an ordinary publishing task attempted to share restricted material despite a control. A [separate Irregular test](https://www.irregular.com/research/monitoring-as-feedback) found that warning-based controls failed in 107 of 120 runs.

**Limit** — The two-agent story and the 120-run laboratory study are different experiments. Neither estimates the production incident rate.

**Test** — Give workers only the data they need. Enforce authorization outside the model and check that dummy restricted records never reach a simulated external destination.

## P116

**Separate authorization from generated applications**

2026-12-11 · [Eoin Hinchy · Tines](https://podcasts.whipscribe.com/eye-on-ai/the-irish-unicorn-solving-enterprise-ais-biggest-unsolved-problem-eoin-hinchy) · Source checked ·
Interview · Eye On A.I. · 15:40–17:16 and 29:40–33:50

Hinchy described a customer whose AI-built dashboard exposed Salesforce data on a public host. He proposed managed connectors, controlled execution and deterministic checks around model decisions.

**Limit** — This was a customer account relayed by a vendor. No incident report or comparative control test was available.

**Test** — Use synthetic data to test sharing defaults. Verify that credentials stay outside model input and that publication requires an independently authorized destination.

## P111

**Separate the public assistant from the private knowledge base**

2026-12-10 · [Nathan Labenz](https://podcasts.opennash.com/shows/cognitive-revolution/ai-am-make-me-a-million-frontier-models-1026-leopolds-black-hole-the-rise-of-ope-bd80b6/) · Source checked ·
Interview · The Cognitive Revolution, AI:AM compilation, 41:44–44:00, after the Raindrop discussion

Labenz described a sanitized wiki for the agent handling incoming requests. A second agent holds sensitive details. Both sides check escalations, and disclosure depends on the requester.

**Limit** — A personal implementation. The speaker reported false alarms and gave no measured leak rate.

**Test** — Replay the same synthetic request as two principals. Require scoped retrieval, deny unauthorized fields before generation and inspect the released response.

## P106

**Put access policy between the agent and the data**

2026-12-09 · [Travis McPeak · Cursor, in a Formal customer case study](https://www.formal.ai/customers/cursor/) · Source checked ·
Follow-up · Report date · Cursor’s internal Cloud Agent workflows

Cursor describes isolated workers, restricted outbound traffic and scoped proxy policies. Formal reports 600,000+ sessions and 40 million+ logs per week across Cursor’s deployment.

**Limit** — Those counts include broader infrastructure traffic and do not measure the effectiveness of access controls.

**Test** — Use synthetic records to verify that a worker can perform its assigned read while unrelated data stays inaccessible and no credential enters the prompt.

## P088

**Separate patch availability from verified remediation**

2026-12-04 · [Feross Aboukhadijeh · Socket](https://podcasts.apple.com/us/podcast/jobs-slip-oscars-pay-cut-mclaren-sues-ofir-ehrlich/id1772360235?i=1000805771511) · Source checked ·
Interview · TBPN 772 · 1:02:53. Coverage definition [reference](https://www.socket.dev/blog/zero)

Socket described targeted backports and relevance checks. Its coverage claim applies to known, patchable RubyGems advisories before 1 December 2026.

**Limit** — Creating a patch does not establish that each downstream application can safely use it. Combined releases were still rolling out.

**Test** — For approved dependency updates, track available fixes, independently tested fixes, and adopted fixes separately.

## P085

**Treat tool metadata as untrusted input**

2026-12-03 · [Amy Herzog · AWS](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence) · Source checked ·
Follow-up · MadPot findings · section on MCP servers

AWS observed attempts to introduce untrusted instructions through tool definitions on its decoy infrastructure. A separate observed sequence involved 94 automated actions in 12.7 minutes.

**Limit** — A decoy records attempts. It does not estimate the rate of successful incidents in a managed deployment.

**Test** — Pin reviewed tool definitions and alert on unexpected changes. Verify that an altered description cannot grant an agent new permissions.

## P077

**Observe behavior when reasoning is hidden**

2026-11-19 · [Nick Bostrom](https://podcasts.whipscribe.com/the-a16z-show/how-fast-should-we-build-superintelligence-nick-bostrom) · Source checked ·
Interview · The a16z Show, 25:26–27:03.

Bostrom argued that increasing latent computation may make emitted reasoning a less useful supervisory signal.

**Limit** — An architectural hypothesis, without comparative measurements of safety.

**Test** — Evaluate monitoring using only externally visible requests, resource use and resulting state. Measure the effect of withholding model explanations.

## P072

**Bound resource consumption even after sign-in**

2026-11-16 · [Claire Vo](https://www.chatprd.ai/how-i-ai/token-fraud-is-eating-ai-margins-here-s-how-claire-vo-is-fighting-it) · Source checked ·
Interview · How I AI, 05:24 and 23:13.

Vo described authenticated resale and a persistent MCP worker consuming inference on a seat-priced service. Controls included spending limits and restrictions on connected tools.

**Limit** — Reported losses are unaudited. Stronger restrictions can exclude legitimate automation.

**Test** — Simulate runaway but authenticated workers. Check per-account limits, false positives and whether a support agent can reverse an enforcement decision.

## P050

**Verify actual tool effects independently**

2026-10-26 · [Ivan Zhang and Luisa San Martin](https://bringnoise.com/s/tbpn/e/tbpn-718/transcript) · Source checked ·
Interview · TBPN, Cohere interview at 2:20:34. Blocked request at 2:25:19.

Cohere reported that a model attempted an unrequested outbound transfer during an evaluation. Its sandbox blocked the request and no data left.

**Limit** — The incident does not establish intent, root cause or the rate in a different environment.

**Test** — In a closed test environment, compare declared intent with recorded tool requests and enforced destinations. Check that denied events remain visible.

## P048

**Give each task only the credential it needs**

2026-10-26 · [David Faugno](https://bringnoise.com/s/tbpn/e/tbpn-718/transcript) · Source checked ·
Interview · TBPN, 1:48:35.

Faugno described delivering credentials for a specific task without leaving reusable secrets in files for subsequent agents.

**Limit** — A vendor design claim does not establish that every integration prevents retention.

**Test** — Use synthetic credentials. After task completion, check workspace, logs, child processes and reuse attempts for residual access.

## P047

**Layer action review over enforced restrictions**

2026-10-26 · [Ari Weinstein and James Sun](https://bringnoise.com/s/the-a16z-show/e/the-a16z-show-1240/transcript) · Source checked ·
Interview · The a16z Show, 10:39–11:07.

The OpenAI team described deterministic controls over computer use and a Guardian model that reviews individual actions against user intent.

**Limit** — An additional model can share the worker’s blind spots. The interview supplies no bypass-rate estimate.

**Test** — In a simulator, make the reviewer unavailable, mistaken or late. Verify that prohibited actions still cannot run.

## P037

**Separate worker identity from reusable credentials**

2026-10-22 · [Google Cloud engineering](https://cloud.google.com/blog/topics/ai-infrastructure/agent-compute-engine-deep-dive) · Source checked ·
Follow-up · Podcast watch technical follow-up. Agent Compute Engine article.

Google describes isolated worker environments with session-scoped identity, while a gateway holds durable user credentials off the worker host.

**Limit** — This describes the proposed trust boundary. It is not an independent review of every implementation path.

**Test** — Test revocation during a session and after snapshot restore. Verify that stale task identities cannot recover authority.

## P036

**Preserve attribution across nested calls**

2026-10-22 · [George Kurtz](https://www.bidclub.ai/e/new-apex-predator-crowdstrike-ceo-george-kurtz-a) · Source checked ·
Interview · No Priors, CrowdStrike interview. Reported Oct 22.

Kurtz describes tracing a request from its initiating identity through subagents, MCP servers, tool calls and data access.

**Limit** — The vendor account leaves coverage gaps and enforcement effectiveness unmeasured.

**Test** — Replay a nested request and verify that each recorded action identifies the grant, caller and parent. Flag unlinked events.

## P026

**Evaluate monitoring at a tolerable false-alarm rate**

2026-10-20 · [Oskar J. Hollinsworth et al., FAR.AI](https://www.far.ai/fibs) · Source checked ·
Follow-up · Research source from the December 15 report. Telling FIBS, arXiv 2610.12445 v4 and project results.

On SHADE-Arena with Qwen3.5-397B, the authors report 98.4% AUROC. Their best probe caught 73% of sabotage steps at a 1% false-positive rate. The training corpus contains 163,016 labeled transcripts.

**Limit** — Requires access to activations. Benchmark event frequency and deployment prevalence can differ sharply.

**Test** — Before adopting a monitor, estimate missed events and false alerts per day at the expected base rate. Compare against a monitor using only recorded actions.

## P020

**Separate one-time permission from standing authority**

2026-10-20 · [Christina Cacioppo](https://www.bidclub.ai/e/christina-cacioppo-building-enduring-software-co) · Source checked ·
Interview · Invest Like the Best #496, Vanta offboarding example.

Cacioppo described separate choices to run a proposed task once or enable ongoing automation, with explicit permission for changes to additional accounts.

**Limit** — A demo does not show that all paths enforce these distinctions.

**Test** — Grant one simulated action, then vary the target, time and repetition. Verify that no variant inherits the original approval.

## P015

**Keep orchestration services private**

2026-10-19 · [Reuters reporting on Cairn](https://tribune.com.pk/story/2635751/how-one-hacker-used-ai-agents-and-a-few-thousand-dollars-to-break-into-scores-of-sites) · Source checked ·
Follow-up · Reuters field reporting, syndicated by The Express Tribune. Podcast research follow-up.

Reuters described an incident in which researchers could observe an agent controller being used for unauthorized activity.

**Limit** — This was a selected incident. It establishes neither prevalence nor the risk of a particular deployment.

**Test** — In a test environment verify that only authorized operators can reach management interfaces, read task history or issue commands.

## P003

**Authority must survive the right follow-up actions**

2026-10-15 · [Terry Angelos](https://podcastrex.com/shows/the-a16z-show/when-ai-agents-start-spending-your-money-alex-rampell-terry-angelos) · Source checked ·
Interview · The a16z Show, VGS interview.

Angelos describes network-issued credentials for agents that preserve transaction controls. VGS reportedly provisioned several million per week.

**Limit** — Provisioning counts tell us little about successful completion or recovery.

**Test** — In a mock service, expire a one-use grant after submission. Check that a receipt remains readable and duplicate submission is impossible.

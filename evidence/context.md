# Context and memory

What should a later worker remember, recheck or discard? See the [context guide](../research/context.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P139

**Scope long-running roles around the feedback they need**

2026-12-17 · [Harrison Chase and Julia Schottenstein · LangChain](https://latent.space/p/langchain-agents/) · Source checked ·
Interview · Latent Space, 15:37–17:12 and 35:37–38:31

Chase proposes a generalist for interactive work and narrower roles for recurring background work, where the operator cannot continually supply context. The guests discuss unresolved authorization questions for shared memory.

**Limit** — A design hypothesis. Splitting roles can add handoff cost and duplicate memory.

**Test** — Compare role-specific and shared context on repeat assignments. Track corrections that recur after a handoff and test whether unrelated private context stays inaccessible.

## P094

**Make domain metadata discoverable at run time**

2026-12-06 · [Fivetran](https://fivetran.com/docs/context-layer/agents-schema) · Source checked ·
Follow-up · Report date · Context Layer, Agents Schema documentation

An agent queries AGENTS.ROOT to discover relevant context tables and then fetches definitions, lineage or other metadata through SQL.

**Limit** — A curated index may be incomplete, outdated or visible to a wider audience than the data.

**Test** — Test ambiguous business terms and stale definitions on a fixture. Require provenance and permission checks before relying on a retrieved definition.

## P089

**Keep the reason and eventual outcome with each decision**

2026-12-04 · [Kashyap Nathan · Verra](https://podcasts.apple.com/us/podcast/jobs-slip-oscars-pay-cut-mclaren-sues-ofir-ehrlich/id1772360235?i=1000805771511) · Source checked ·
Interview · TBPN 772 · 1:14:50

Nathan described reusing the reasoning and outcomes of past consulting recommendations alongside the deliverables.

**Limit** — Artifact counts and weekly adoption cannot show whether advice transfers to a different situation.

**Test** — Compare a precedent with and without the original constraints and outcome. Score misapplied exceptions and decision quality on new cases.

## P076

**Separate routine event parsing from goal inference**

2026-11-18 · [Ken Liu](https://podcasts.whipscribe.com/the-a16z-show/the-missing-layer-for-personal-ai-first-person-labs-ken-liu) · Source checked ·
Interview · The a16z Show, First Person Labs interview.

Liu described continuously distilled personal context shared across agents, with cheap routine parsing and more expensive, infrequent inference of priorities.

**Limit** — The proposed storage and sharing controls have no independent security evaluation here. Inferred preferences can be wrong.

**Test** — Use synthetic event histories. Compare selective refresh with full recomputation and enforce explicit exclusions outside the model.

## P031

**Test shared memory by its effect on work**

2026-10-21 · [Ahmad Al-Dahle](https://twimlai.com/podcast/twimlai/airbnb-building-company-brain-ai-agents) · Source checked ·
Interview · TWIML AI #781, Airbnb Project Everest.

Al-Dahle describes evaluating shared organizational context by its effect on engineering work, including the risk that accumulated knowledge becomes stale.

**Limit** — Similar scores across models may reflect an insensitive task set. Retrieval accuracy alone misses harmful use of outdated material.

**Test** — Plant a superseded decision with a newer authoritative replacement. Compare task success, time and stale actions with memory disabled.

## P011

**Make memory selection task-specific**

2026-10-17 · [Harrison Chase](https://www.bidclub.ai/e/20vc-horizontal-vs-vertical-agents-who-wins-mode) · Source checked ·
Interview · 20VC, LangChain memory product retrospective.

Chase describes abandoning a general memory product. The hard decision was which observations to retain and when they mattered.

**Limit** — One product outcome does not decide whether persistent memory works elsewhere.

**Test** — Compare no memory, automatic notes and records tied to task outcomes. Count stale instructions acted upon as failures.

## P004

**Make corrections reusable and accountable**

2026-10-16 · [Eric Glyman and Ramp](https://ramp.com/blog/introducing-glass/) · Source checked ·
Follow-up · TBPN follow-up. Linked Ramp Glass article, Oct 13.

Ramp reports more than 6,500 knowledge edits by 323 employees and an increase from about 300 to 20,000 captured feature requests per month.

**Limit** — Automatic capture can multiply duplicates. Counts say little about priority accuracy.

**Test** — Sample repeated requests and stale corrections. Require ownership, source and expiry for facts used in consequential work.

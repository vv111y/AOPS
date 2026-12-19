# Planning and priorities

Who decides when to change course? See the [supervision guide](../practice/supervision.md) and [all findings](README.md).

A source check establishes what the linked material supports. The proposed tests are AOPS recommendations.

## P141

**Budget explicitly for refinement**

2026-12-17 · [Jacob Sansbury · Spawn](https://www.youtube.com/watch?v=Hp0NCLX3gN0&t=8770s) · Source checked ·
Interview · TBPN, around 2:26:10–2:27:30

Sansbury estimates an expansion-to-refinement split of 60:40 to 70:30 after monthly token spending first exceeded $1 million. He says agents needed specific direction to find refactoring work.

**Limit** — An informal allocation with an unspecified accounting unit. It does not establish an optimal share for other teams.

**Test** — Compare a bounded, evidence-backed maintenance queue against demand-driven cleanup. Track rework, latency and defects without rewarding unrequested refactors.

## P123

**Size tasks for the reviewer and vary autonomy by risk**

2026-12-14 · [Mitchell Hashimoto](https://www.developing.dev/p/e079-mitchell-hashimoto) · Source checked ·
Interview · The Peterman Pod, 02:24 and 24:07–28:00

Hashimoto described dividing large jobs into more than a hundred reviewable tasks, running agents in separate working trees and having another agent challenge changes. Core library edits received closer review than easily checked integration code.

**Limit** — An experienced maintainer’s practice. No controlled comparison of review time or defect rates.

**Test** — Set a review-time target for each change, measure queue age and return coupled patches for a design review before opening more work.

## P120

**Keep reviewers inside acceptance scope**

2026-12-12 · [Luke Alvoeiro · Factory](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=195s) · Source checked ·
Talk · AI Engineer · Earning Autonomy, 3:15

Alvoeiro described one mission growing from roughly 60 features to over 200 when adversarial review ran at every milestone.

**Limit** — One retrospective. Some scope changes may have resolved real omissions.

**Test** — Require each blocker to cite a failed acceptance condition or concrete risk. Put unrelated improvements in a separate queue and measure review-induced scope growth.

## P113

**Long runs can create a large review backlog**

2026-12-11 · [Claire Vo](https://www.youtube.com/watch?v=L5Hz5RimWWY&t=547s) · Source checked ·
Interview · How I AI · 9:07–11:35

Vo reported about 12 hours and 70 subagents on a monorepo cleanup, with 117,000 lines removed and 64,000 added. The team split the result into nine reviewed PRs and used a suite of roughly 8,000 tests.

**Limit** — One team's cleanup. Agent count is cumulative, and lines deleted are not productivity or evidence of preserved behavior.

**Test** — Limit outstanding unreviewed changes. Stop when the review queue fills or the stated goal is satisfied, and verify each accepted slice against its final revision.

## P105

**Recheck the global objective after local improvement**

2026-12-09 · [OpenAI and Mazda](https://openai.com/index/mazda-openai-automotive-design-astra/) · Source checked ·
Follow-up · Automotive design case study · multi-agent optimization

A local aerodynamic improvement worsened overall drag in a higher-fidelity check. Teams sharing partial results subsequently produced a combined design with an estimated 9.3% drag reduction in simulation.

**Limit** — Simulation results cannot establish real-world performance or isolate the effect of team size.

**Test** — Give the integrator an end-to-end acceptance test. Reject a local gain if the combined result violates the global constraint.

## P095

**Review a reusable configuration before applying it**

2026-12-06 · [Jake Schaeffer · Ode](https://www.ode.com/blog/how-logicgate-accelerated-revenue-growth-by-35-percent) · Source checked ·
Follow-up · Report date · LogicGate case study, Config Newton workflow

Ode describes a coordinator assigning specialist stages to turn client documents into an editable configuration. An implementer approves the proposed changes before application.

**Limit** — The reported 25% year-over-year increase in project count is observational and may include changes to demand or staffing.

**Test** — Record the source requirement for each proposed setting. Reject stale approvals after the plan changes and count corrections per configuration.

## P087

**Separate loss minimization from productive action**

2026-12-04 · [Andon Labs](https://andonlabs.com/evals/mmm-bench) · Source checked ·
Follow-up · Make Me a Million-Bench · aggregate leaderboard

Each model ran five businesses. Across those five, Astra had zero sales and lost $447, Fable had 11 sales and lost $1,013, and Neon had one sale and lost $1,282. None of the 15 businesses was profitable.

**Limit** — Just over three days and five attempts per model. A cautious agent can rank first by doing little.

**Test** — Track useful completions, cost, inactivity and help requests separately. A run that avoids spending while never attempting an eligible task needs explicit review.

## P068

**Challenge a proposal with a prototype and an independent critique**

2026-11-05 · [Praveer Melwani](https://bidclub.ai/e/ai-is-turning-figma-s-finance-team-into-builders) · Source checked ·
Interview · The a16z Show, Figma interview.

Melwani described finance staff prototyping acquisition targets’ features and simulating executives’ objections before presenting an investment memo.

**Limit** — A prototype may miss operational complexity. A simulated stakeholder can repeat the author’s assumptions.

**Test** — Compare an independent review with a role-based critique. Record which new objections survive checking against evidence.

## P059

**Tie new work to observed failures and requests**

2026-10-29 · [Jacob Sansbury](https://postcutoff.com/p/2026-10-29-jsnnsa-most-ai-pilled-company/) · Source checked ·
Follow-up · The AI Daily Brief follow-up. Linked Spawn founder account.

Sansbury estimated that production errors, telemetry anomalies, bug reports or feature requests initiated about 60% of work.

**Limit** — A frequent symptom can generate many duplicate jobs while obscuring a common cause.

**Test** — Group repeated signals by cause before opening tasks. Score durable fixes by recurrence, user impact and queue cost.

## P040

**Distinguish prototype speed from production readiness**

2026-10-23 · [Andy Jassy and the a16z hosts](https://smashnotes.com/p/a16z/e/amazon-ceo-andy-jassy-on-the-220-billion-ai-buildout/transcript) · Disputed detail ·
Interview · The a16z Show, team size and Bedrock discussion.

The hosts cited a six-engineer, 76-day inference rewrite against an estimate that 40 people would have needed a year. Jassy separately described a small team building a near-shippable weekend prototype.

**Limit** — The larger team is a counterfactual estimate. A prototype omits unknown release and maintenance work. The written account gives 76 days. Jassy later recalled about 65 days. See [D202612191500-02](../updates/podcasts/2026-12-19-1500.md#d202612191500-02--verification--reconcile-inconsistent-duration-estimates-for-the-same-migration) before using either figure.

**Test** — Track time to prototype, accepted deployment and stable operation separately, including review effort in each interval.

## P019

**Check workflow consistency before delegating**

2026-10-20 · [Alex Lieberman and CJ Hess](https://www.latent.space/p/tenex) · Source checked ·
Interview · Latent Space, 20:57–22:46.

The Tenex team estimated only about 5% of enterprises in its conversations had production agents beyond engineering. Inconsistent procedures and missing permissions were recurring barriers.

**Limit** — A consultancy’s contacts are a selected sample. Deployment and use differ.

**Test** — Ask two operators to complete the same case independently. Resolve conflicting rules and missing access before automating it.

## P014

**Automate repeatable work before subjective choices**

2026-10-18 · [Jason Zhou and Tianxin Shi](https://elsewhere.news/en/crossing/claude-code-codex-treg) · Source checked ·
Interview · Crossing, reported Oct 18. Linked English edition dated Oct 20.

The Treg team distinguishes support and narrow bug fixes with quick feedback from growth decisions that still need product judgment.

**Limit** — A small startup’s experience may depend on the founders’ skills and distribution channel.

**Test** — Map the queue by the availability and speed of feedback. Require human review for tasks where success can only be judged later.

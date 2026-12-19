# How much oversight is useful?

Give a worker the largest independent decision whose consequences are observable, affordable and reversible. Add a reviewer when that reviewer can detect a consequential failure the existing checks miss. Add a planning review when the team can pass every check and still work on the wrong objective.

## A recurring problem

A team receives a request to produce a weekly research brief. The first run fails on one inaccessible feed. Workers add a retry system, a health dashboard, a schema validator and new logging. Two weeks later the team can explain every failure and has yet to produce a brief. Each patch passed its assigned tests.

The planning error was treating a subsystem failure as the next objective. A better test is whether a reader received a defensible new finding, with the coverage gap disclosed when relevant. A missing source can invalidate a dependent conclusion without invalidating an independently supported one. A mandatory prerequisite for an external action is different. If authority is missing, withhold that action.

## Use the right level of review

| Level | Question | Trigger | Output |
| --- | --- | --- | --- |
| Tactical | Did this edit meet the contract? | Candidate ready, unexpected effect or failing check | Accept the exact revision, return a specific defect or discard |
| Operational | Is the workflow converting effort to accepted results? | Same blocker twice, backlog grows or review costs spike | Reassign, narrow, automate a repeated check, reduce concurrency or stop |
| Strategic | Is this the best objective to pursue? | New planning interval, material assumption change or a run of nominal wins without downstream use | Reconfirm the goal, change approach, replace a dependency or retire the work |

The triggers are starting heuristics. Measure the decisions they change. A supervisor that only repeats a worker's reasoning adds latency and correlated error. Independence can come from different observations, a separately written check, a different reviewer or a downstream user. Different reviewers can still share the same faulty assumptions. Record the evidence each had and the distinct failure each was able to catch.

### Two senior perspectives at a planning boundary

The **owner's representative** states the user-visible change, unacceptable tradeoffs, displacement cost and best competing use of effort. The representative must distinguish an explicit instruction from an inferred preference and cannot invent authority.

The **chief engineer** proposes a minimal end-to-end slice, dependencies, reuse options, failure modes, evidence and reversal plan. Each writes a short position before seeing the other. Exchange one challenge each. Record where the challenge changed the plan. Escalate unresolved choices about objectives, risk or authority to the accountable party. Resolve ordinary design choices within delegation.

For the brief above, the representative asks for one attributable claim that affects a decision. The engineer proposes replaying two archived issues, one genuinely new and one syndicated repeat. They agree to test delivery and duplicate suppression before funding the dashboard. If the result still cannot reach a reader, they reconsider the delivery path.

## Release work in epochs

An epoch is a finite set of assignments released against one objective and a known set of dependencies. A later epoch can be prepared in advance. Its release depends on evidence from the current one. A clock can limit work, but elapsed time alone cannot make a dependency ready.

| Queue | Example for the weekly brief | Release condition |
| --- | --- | --- |
| Ready | R1 identify an original claim and its counterevidence. R2 create duplicate and correction fixtures. | Distinct outputs, both usable before integration |
| Reserve | R3 compare a second independent source for the same claim | R1 shows that attribution is disputed or key evidence is missing |
| Next | R4 test delivery against a disposable destination | R1 and R2 are integrated and the expected brief is frozen |
| Held | Replace the ingestion system | Demonstrate repeated losses that simpler changes cannot fix |

Choose the highest-value unclaimed assignment the worker can complete. Before dispatch check the current branch, existing work, active owners and required inputs. Claim one output once. A claim must have a visible owner and a recovery condition. Expiry authorizes investigation of abandoned work, never an automatic second writer.

**Ready test.** Can another engineer name the one output, the allowed inputs, a failing example, the acceptance observation and when to stop without deciding product policy? If two workers could independently choose incompatible interfaces, decide the interface first. Split assignments with multiple independent acceptance decisions. Keep a tightly coupled change under one owner.

### Copyable work order with a filled example

| Field | R2 |
| --- | --- |
| Objective and base | A correction should reach a reader once. Use the frozen sample set v1. |
| Authority and owner | One fixture author. Synthetic inputs and local checks only. Integrator owns shared state. |
| Output | Three records and an expected classification for each |
| Distinguishing check | Same claim under another show is a repeat. A changed denominator with a corrected source is a correction. |
| Budget and stop | One draft and one correction round. Stop on ambiguity about which original source is authoritative. |
| Return | Artifact, exact command and result, unresolved assumption, and any change outside scope requested for later review |

A worker returns evidence and then stops. Suggested follow-up competes with the entire queue. A single integrator reconciles outputs, reruns checks on the combined revision and records remaining risk. Before an unattended run, prepare [enough authorized successors](../updates/contributions/2026-12-19.md#c20261219-25--planning--prepare-enough-authorized-work-for-unattended-intervals) for a fast completion scenario. Distinguish a lack of approved work from missing resources. If the queue is empty and no approved successor qualifies, end the epoch. Before a long unattended period, reserve enough time for reconciliation and cancellation. Do not begin a task that cannot reach a safe handoff.

## Across projects

A persistent organization can serve several projects without forcing them into the same internal structure. The research function proposes reusable methods. The coordinating function selects and versions them. A shared information service supplies provenance and observations. Project teams own domain decisions. Infrastructure teams own deployed state and credentials.

For a shared interface change, name the provider, consumers, old and proposed behavior, compatibility test, migration owner and reversal path. Keep one decision record and link each project to the exact revision it adopted. An event can wake an interested supervisor after a cheap deterministic filter. A subscription grants visibility only within the consumer's existing scope.

See [delegation evidence](../research/coordination.md), [costing](effort.md), and [the planning experiment](../lab/experiments.md#p1-does-a-second-planner-change-the-work).

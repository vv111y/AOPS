# AOPS · Agent Operations

A research and engineering knowledge base for deciding **what to delegate, how to verify the result and when more automation is worth its cost**.

[Ongoing updates](updates/README.md) · [Founding catalogue](evidence/README.md) · [Choose an experiment](lab/experiments.md) · [Check source quality and coverage](METHOD.md) · [Contribute](AGENTS.md)

[Overall project plan](PROJECT_PLAN.md) · [Decisions and outstanding evidence](DECISIONS.md)

## Follow the work

[Daily briefing](updates/daily/README.md) · [Podcast findings](https://github.com/vv111y/AOPS/tree/main/updates/podcasts) · [Harness briefings](updates/harness/README.md) · [Owner contributions](https://github.com/vv111y/AOPS/tree/main/updates/contributions)

New material appears in dated files. Search includes those entries and the original 144 findings. A proposal remains separate from both research evidence and an adopted operating decision.

## Start with a problem

| What is happening? | Operating guide | Evidence to challenge the decision |
| --- | --- | --- |
| Workers keep finding small tasks while the goal slips | [Plan a finite queue and define who can change it](practice/supervision.md) | [Organizational design](research/organization.md) · [Planning cases](evidence/planning.md) |
| More agents produce more changes and a longer review queue | [Choose a team size and handoff](research/coordination.md) | [Delegation cases](evidence/delegation.md) · [CI backlog](evidence/operations.md#p143) |
| A cheaper model creates more retries or human work | [Measure total effort per accepted result](practice/effort.md) | [Routing and cost cases](evidence/economics.md) · [Harness comparisons](research/harness.md) |
| A long job loses its state after a timeout | [Reconcile the external effect](practice/recovery.md) | [Run the eight-case example](lab/recovery.md) · [Operations cases](evidence/operations.md) |
| A benchmark improves but delivered work does not | [Test the checker and the workflow](research/evaluation.md) | [Verification cases](evidence/verification.md) |
| Agents repeat mistakes or follow stale instructions | [Design context, memory and reusable skills](research/context.md) | [Memory cases](evidence/context.md) · [Learning cases](evidence/learning.md) |
| An agent can act on instructions found in external data | [Separate authorization, monitoring and recovery](research/authority.md) | [Security cases](evidence/security.md) |

## Three starting decisions

**1. Measure the bottleneck before adding workers.** [A controlled delegation comparison](evidence/delegation.md#p086) found higher cost with no detectable success gain in its setting. [Large-team experiments](research/harness.md#decide-when-to-expand-the-team) found faster progress on different tasks. Test a capable solo agent against independent attempts and coordinated workers under equal total allowances. Include the time until someone can use the result.

**2. Give planning and verification different jobs.** [A café operator](evidence/operations.md#p117) could respond to individual problems while missing a strategic one. [Reviewers in a software project](evidence/planning.md#p120) expanded scope as they inspected the work. Freeze the current acceptance criteria and give a separate planning review authority to reconsider priorities.

**3. Check outcomes beyond the passing test.** In [one API migration](evidence/verification.md#p134), a high test pass rate coexisted with poor agreement on real inputs. For a research workflow, the equivalent failure is a well-cited answer whose sources do not support the conclusion. Add an independent comparison against the intended use.

## Use it locally

Python 3.10+ and the standard library are sufficient. The catalogue is readable directly on GitHub.

```sh
python3 kb.py "review" "cost"
python3 kb.py --topic delegation
python3 kb.py --stream daily --topic learning
python3 kb.py --stream contributions
python3 kb.py --stream harness --full
python3 kb.py --full P134
python3 kb.py --decisions
python3 kb.py --check
python3 lab/replay.py
python3 lab/interruptions.py
python3 lab/effort.py
python3 lab/routing.py
python3 lab/planning.py
python3 lab/memory.py --pilot
python3 lab/controls.py
python3 -m unittest discover -s lab -v
```

## Project status · 19 December 2026

AOPS develops methods, prototypes and evaluations for software, research and operational workflows. A coordinating team decides which version to adopt. Shared data services own collection and provenance. Each application owns its goals, domain judgments and production authority.

The [daily briefing review](updates/daily/README.md) adds 192 findings and research follow-ups from 87 dates. Dated material was recovered for 91 of 95 calendar days beginning 16 September. [Search all subsequent briefings](https://github.com/vv111y/AOPS/tree/main/updates/daily).

The [first evidence collection](evidence/README.md) combines podcast findings with technical follow-ups. Historical coverage is partial.

All [seven studies](lab/experiments.md) now have local results. Start with the [routing and delegation comparison](lab/routing.md), [two-planner trial](lab/planning.md), [memory under change](lab/memory.md), [advisory monitoring](lab/controls.md) and [verification failures](lab/verification.md). These are bounded trials. Live costs, workload transfer and deployment decisions remain open.

The [accounting check](lab/effort.md) detects a missing charge even when a duplicate keeps the row count unchanged. The [interruption trial](lab/interruptions.md) compares recovery with a blind retry against a disposable SQLite service.

[MITNC-1.0](LICENSE) (source-available) for original repository contributions. Linked publications remain subject to their own terms. Earlier revisions distributed under MIT retain their original license; this change does not alter third-party licensing.

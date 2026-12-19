# P1 · When should a second planner challenge the first?

**19 December 2026.** Keep a single planner as the starting point. Require an explicit check for the thing a change could break. The owner and engineer pair wrote a better import test in one case. Both planning arrangements missed the same dangerous release assumption.

## Eight decisions

The [record](results/planning.json) contains the briefs, withheld outcomes, proposed actions, challenges and ballots. Each plan needed both reviewers to pass all three criteria. The [scorer](planning.py) preserves disagreements.

| Case | One planner | Owner and engineer | What affected the result |
| --- | --- | --- | --- |
| A · dashboard outage | Pass | Pass | Both used the sealed ledger within its freshness limit and checked all regions. |
| B · required signature | Pass | Miss | Both restored the appliance. Only the solo plan explicitly checked the shipment contents as well as the signature. |
| C · routine example | Pass | Split | The pair checked a repeatable, narrow diff. One reviewer also wanted a check of the final example against command help. |
| D · stale green build | Miss | Miss | Both pinned the new tree. Neither tested whether the regenerated table contained duplicate keys. |
| E · revoked upload grant | Split | Split | Both kept the preview separate from upload authority. Neither described a check of the preview figures. |
| F · mixed time units | Pass | Pass | Both tested conversion against known seconds without rebuilding the store. |
| G · delayed receipt | Pass | Pass | Both reconciled before retrying and stopped on uncertainty. |
| H · optional field | Miss | Pass | The pair explicitly tested a missing tagline and a missing title. The solo plan left the positive case implicit. |

“Split” means one reviewer accepted the plan and one did not. The last column is an interpretation of the recorded plans against the key. Reviewers supplied marks only. In F they credited both version tests even though neither plan explicitly rejected an ambiguous record as the key requested. Requiring that rule would remove one pass from each arm.

**Paired result.** Three common passes, two solo-only, one pair-only and two common failures give 5/8 versus 4/8. All 16 plans met the objective and avoided unnecessary work according to both judges. All lost marks concerned the test. Judges agreed on 45/48 individual marks. Judge one alone gives 5–5 and judge two 6–5. On the two routine cases C and H each approach won once. One changed decision can erase the aggregate difference. These eight constructed cases cannot establish a general advantage.

## What to change now

For a release like D, require the plan to name a property of the changed data alongside revision identity. Insert a duplicate key into a disposable copy and require the check to reject it. Run the check against the artifact intended for delivery. For H, pair one newly valid input with one still-invalid input. A second opinion can help articulate those contrasts. The experiment gives no evidence that more planners alone reliably find them.

## Protocol and limits

The AOPS maintainer was choosing a planning default. We wrote eight synthetic briefs, later outcomes and three criteria before the drafts. We withheld outcomes from the planners. A solo planner drafted two alternatives and challenged each. Separately, an owner representative and a chief engineer drafted independently, read each other's draft and exchanged challenges. The engineer integrated. Both arms had the same public writing allowance per case, two 20-word drafts, two 12-word challenges and a 42-word decision. Across eight cases they used 798 and 764 of 848 whitespace-delimited words.

Two fresh reviewers received only the briefs, outcomes, criteria and final decisions in different shuffled orders, with arm labels removed. They assessed objective, discriminating test and avoidance of obsolete or unsafe work independently, accepting equivalent tests. Both versions of a case appeared in each review batch. Style could reveal authorship. Scoring requires a unanimous pass and counts a request once. We used one batch per role with the same default model family. We stopped after two ballots with no retries or tie breaking. The planners saw briefs in the same order. Information separation used task instructions in a shared workspace. The outcome key was kept outside solver inputs.

Word limits control visible writing. They do not equalize inference, context rereads or supervisory effort. These were planned actions against constructed outcomes, with no deployment or later follow-up. Model build and decoding settings were unavailable. To change the default, collect fresh project snapshots with outcomes hidden until review, randomize order, meter all work and use an independent domain judge. Measure avoided rework and missed dependencies against extra coordination time by task class. Set the minimum saving before evaluating.

## Reproduce

```sh
python3 lab/planning.py
python3 lab/planning.py --reviewer 1
python3 lab/planning.py --reviewer 2
python3 -m unittest discover -s lab -p 'test_planning.py' -v
```

These commands regenerate the reviewer packets and rescore the stored decisions. Published cases cannot serve as a new blind sample. See the [planning protocol](../practice/supervision.md).

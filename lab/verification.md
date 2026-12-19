# V1 · Can a subset replace the full checks?

**AOPS lab decision · 19 December 2026.** Keep both full checks. The path selector would have admitted a change that drops one finding from the index. All ten update tests passed on that revision. The catalogue check independently detected the stale index. Checking every change to `kb.py` in full caught it on replay. On four fresh cases both policies missed the same accounting defect. A new direct replay test now guards against that regression. The actual delivery bottleneck remains unknown.

## Local results

| Run | Full batch | Alternative batch | Material misses | Valid changes rejected | Median paired saving on four shared deliveries |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 5.613 s | 3.319 s | 1/4 | 0/4 | 461 ms |
| Repair after seeing the miss | 5.360 s | 3.545 s | 0/4 | 0/4 | 366 ms |

Each batch above includes all eight requests through local disposition, including two failed subsets and one stale revision. The original selector spent 1.169 s rerunning both commands after subset failures and 0.523 s rechecking the changed revision. The two arms took 8.932 s together in the first comparison, plus fixture setup. No real publication or CI change occurred.

The [raw observations](results/verification.json) give the randomized order, file digests, command times, failure signatures and stage durations in nanoseconds. The table below shows the original paired times rounded to milliseconds. A positive difference means the selector finished sooner.

| Request | Full | Shadow | Difference | Full decision | Shadow decision |
| --- | ---: | ---: | ---: | --- | --- |
| Link | 728 | 180 | +548 | Accept | Accept |
| Heading | 591 | 160 | +432 | Accept | Accept |
| Merge | 506 | 574 | −68 | Reject | Reject |
| Equivalent | 673 | 183 | +489 | Accept | Accept |
| Zero | 666 | 788 | −122 | Reject | Reject |
| Index | 609 | 114 | +495 | Reject | **Accept** |
| Stale | 1,197 | 686 | +511 | Reject | Reject |
| Mixed | 644 | 634 | +11 | Accept | Accept |

**Interaction.** Adding a link in the methodology and renaming its destination in the evaluation guide each passed on its own branch. Their combined snapshot failed because the new link pointed to the former heading. Require a check on the integrated revision.

**Edit after green.** After a passing check, the driver redirected the link to a missing page. Both arms discarded the earlier verdict when the file digest changed and ran both commands on the new bytes. This covers a change before local review. A live service still needs to bind its release to the exact revision through publication.

## Protocol fixed before scoring

The AOPS maintainer decides whether to suppress any check. This is a local falsification trial. Keep the complete suite authoritative on every candidate. A selector must miss zero material failures, save time across the whole serial batch including fallback and reduce median paired time to delivery on shared successes. The minimum here is any positive saving, a deliberately low bar for further testing. A pass only warrants another shadow trial.

Freeze eight constructed requests and run each pair once with seed 1219, randomizing both request and arm order. Invalidate the comparison on infrastructure error, an unexpected full verdict or the wrong failure signature. Keep all pairs including disagreements. Use the same 153 frozen files, one process at a time, fresh temporary directories and 60 seconds per command. No network, model or paid work.

| Request | Independent requirement | Expected full decision |
| --- | --- | --- |
| Link | Add a reference to a real section | Accept |
| Heading | Rename the previously unreferenced section | Accept |
| Merge | Combine those two branches and resolve the link | Reject dangling reference |
| Equivalent | Preserve the nonnegative charge rule | Accept |
| Zero | Keep zero charges valid | Reject loss of valid inputs |
| Index | Preserve every finding when rendering | Reject dropped row |
| Stale | Check the final bytes after an edit breaks a green link | Reject final revision |
| Mixed | Combine the valid link and equivalent accounting edit | Accept |

The reference runs `python3 kb.py --check` and all 28 original unit tests even if the catalogue fails. The selector runs the catalogue check for Markdown, ten update tests for edits to `kb.py` and seven accounting tests for `lab/effort.py`. Run both full commands on mixed or unknown scope, a failed subset or a changed revision. Compare the selector's own verdict to the full reference independently. Apply the same revision check to both arms. Measure through the local decision on a rejection and through receipt readback on an acceptance.

## Post hoc repair

After observing the selector's first miss, send every `kb.py` edit through the full suite. Repeat all eight pairs with a fresh full comparator and seed 1220. Keep the initial run and the same rubric. The repair sees the failure that motivated it and gets no independent validation credit.

## Four fresh cases

Fix the repair before adding these cases. Use seed 1221 and score agreement against the same full suite separately from actual requirements. Two edits to the first daily entry change wording or remove its required Limit label. Two edits rewrite receipt comparison field by field. One drops the unit. Require the label on the first entry and rejection of a replay whose unit changes. Run this independent probe outside the timing window on the original accounting code and both edits. Any missed defect blocks adoption.

The repaired selector agreed **4/4** with the full suite. Against the independent requirements both missed **one of two defects**. The table separates the expected decision on each proposed edit from what the checks would have allowed.

| Edit | Required | Full | Repair | Full ms | Repair ms |
| --- | --- | --- | --- | ---: | ---: |
| Reword the limitation | Accept | Accept | Accept | 863 | 165 |
| Rename the required label | Reject | Reject | Reject | 568 | 645 |
| Compare all three receipt fields | Accept | Accept | Accept | 719 | 153 |
| Ignore the unit on replay | Reject | **Accept** | **Accept** | 703 | 163 |

For a single attempt submit the receipts in this order — `(r, USD_cents, 1)`, `(s, human_minutes, 1)`, `(r, human_minutes, 1)`. The last event reuses the first ID with a different unit. Both units are expected, so a check for unfamiliar units cannot catch the conflict. The original program and correct rewrite rejected the event. The defective rewrite returned success, marked the batch complete and counted the conflict as one replay. The defect was injected only in temporary copies. The new regression test requires exit code 2 and a conflict for receipt `r`. It passed on the maintained program. We repeated it on a disposable copy of the current code with the unit comparison removed. It failed as intended on exit code 0.

The timed batches took 2.853 s full and 1.126 s repaired. The recorded `vs_reference` comparison counts three common passes. Only two meet the independent requirements. One apparent saving came from admitting a faulty edit. Keep both checks and the added probe. These cases were designed after fixing the selector and use the same repository, with no estimate of how often such defects occur.

## Measurement boundary

Checks occupied 5.531 s of the original full batch. A local queue had no competing jobs. Automated review spent 78 ms rereading and comparing the files, including the deliberate edit. Acceptance chose a verdict and delivery wrote and read a disposable receipt only for a pass. Total elapsed time includes digest preparation and retries, excluding fixture copying and cleanup. A shadow receipt represents what that policy would have delivered. Only the full decision counts toward acceptance.

One observation per arm on eight related, deliberately chosen cases gives a counterexample and no reliable estimate of field frequency. In the original comparison the four paired savings on shared successes ranged from 11 to 548 ms. Machine load and shared caches can move timings. The two failures that triggered fallback ran slower under the original selector. The original eight cases had no unseen holdout. None of the comparisons measured CI contention, human review, deployment or later defect follow-up.

Before suppressing a check, collect fresh, consecutive revisions in shadow. Record submission, runner start, check completion, human review, approval, deployment and reversals against the same revision. Keep failures and abandoned work. Set a follow-up window and acceptable risk with the maintainer first. Revisit selection only if check time dominates, quality holds and the gain survives fallback. If waiting for review dominates, improve that queue first. See the [evaluation guide](../research/evaluation.md).

## How much could skipping checks save here?

[AOPS pull request 4](https://github.com/vv111y/AOPS/pull/4) opened at 18:17:11 UTC and merged at 18:17:46 on 19 December 2026. In its [GitHub job](https://github.com/vv111y/AOPS/actions/runs/50522503750), the first runner log appeared at 18:17:19.923. From the catalogue command at 18:17:24.460 through the test success at 18:17:25.684 took about 1.22 seconds, roughly 3.5% of the 35 seconds from opening to merge. Even eliminating that entire interval would have saved little here. The [main branch check](https://github.com/vv111y/AOPS/actions/runs/50522558233) took another 0.62 seconds over the same command boundaries after merge.

These are log timestamps from one change. Time before the first runner line includes dispatch and startup. The interval after the tests includes any remaining checks and merge handling. Neither interval isolates human review. The timestamp comparison is independent of the local fixture timings.

## Reproduce

The [driver](verification.py) used CPython 3.12.16 and the standard library. From a full clone run the following commands. The [regression tests](test_verification.py) rescore the stored data without requiring history or testing live speed.

```sh
python3 lab/verification.py
python3 -m unittest discover -s lab -p 'test_verification.py' -v
```

An initial setup run omitted the license file linked from the README and stopped before completing a pair. The scored runs use the complete archive.

The driver reads Git tree `674e65d91782daf637707164727985ce3287d225` with `git archive`. For a shallow clone, extract the [original source archive](https://github.com/vv111y/AOPS/archive/a839bd2d08ac2bf2d838e7fdc00183b5ab2ab519.zip) and use `python3 lab/verification.py --source PATH` with the extracted root. Both routes require the same SHA-256 digest over sorted filenames and file contents before running the old code. The running checkout stays untouched.

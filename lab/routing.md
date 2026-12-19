# E1 and D1 · What did the extra workers buy?

**19 December 2026.** One lead solved all 12 requests. Two more elaborate workflows matched it. A strict parser handled three requests without a model decision. Test that parser on a stable export format. Keep a single lead for the rest until extra review earns its cost.

## Complete requests

Each task required the right decision and the exact supporting records, including evidence for a justified stop. The last two columns count normalized UTF-8 bytes of case data and answers. A handoff appears once as output and again as input when another model reads it. The last column is already included in the preceding one.

| Route | Accepted | Model batches | Case decisions or reports | Model bytes | Of which reread |
| --- | ---: | ---: | ---: | ---: | ---: |
| Single lead | 12/12 | 1 | 12 | 3,389 | 0 |
| Parser then lead if needed | 12/12 | 1 | 9 | 3,084 | 252 |
| Two independent attempts and selector | 12/12 | 3 | 36 | 10,623 | 324 |
| Two disjoint workers and integrator | 12/12 | 3 | 36 | 8,983 | 1,252 |
| One fact per worker, follow-up | 10/12 | 3 | 36 | 8,494 | 1,004 |

These are **observed answers and payload sizes**. The [receipt checker](effort.md) leaves every monetary allocation unknown. No model price, total token count or cost saving can be inferred from these bytes. The separate parser read and returned 3,558 bytes. Batching still required one model session for the routed arm.

## Where routing helps

The parser accepts a fixed question grammar and a closed export format. Require exactly one matching final count among the choices and reject unrecognized evidence. Zero is valid. The question in X4 included a clause about signed corrections. That put it outside the grammar before the parser examined the records. The lead reread the original evidence and received the rejection reason.

| Four requests per class | Solo bytes | Routed model bytes | Parser completions |
| --- | ---: | ---: | ---: |
| Extraction | 955 | 346 | 3 |
| Conflicting or pooled evidence | 1,242 | 1,394 | 0 |
| Regression and interface diagnosis | 1,192 | 1,344 | 0 |

The extraction saving of 609 model bytes fell to 305 across the batch. Sending unsupported classes through triage added 304 bytes. At equal quality the cost ceiling for triage, upkeep and extra oversight is the measured cost of the solo batch minus the measured cost of the escalation batch, including rereads. Both prices are missing here. A future comparison needs a separately priced specialist, pinned lead, per-attempt receipts and timed human review. Include every failed escalation. Require an agreed improvement per accepted request at matched total allowance before adopting a route.

## Where splitting helps or hurts

The two independent attempts supplied identical answers and the same 24 required citations. The selector had no disagreement to resolve. With disjoint inputs, the second worker supplied 12 new required citations and repeated none. The integrator recovered all 24. Disjoint assignment forces zero overlap by construction. Both arrangements used more model-facing data than solo and delivered zero additional acceptances.

In R2 the producer passed its millisecond tests and the consumer passed its seconds tests. The integrated answer needed division by 1,000. In R3 an ambiguous producer and a strict reader required a hold. The exercise tests diagnosis on provided evidence. It does not measure writing and merging code.

**Post hoc stress test.** Repeating the split with one record allowed per worker instead of two lost four required citations. The integrator explicitly abstained on pooled rates (C4) and the flag interaction (R4). Both require all four records. The proof requirement made success impossible with two citations. This variant explicitly allowed an unknown response. It illustrates an information limit, with no estimate of how often that limit binds in practice. Give the lead access to missing evidence or expand the transfer when the acceptance test needs it.

## Measurement boundary

One batch per role, one pass per case and no retry. The host recorded elapsed seconds between starting the input read and finishing the answer write. The single batch took 4.738 s and the escalations 3.943 s. Worker intervals were 5.301 and 4.174 s before 4.219 s of selection, or 8.056 and 6.871 s before 4.165 s of integration. Workers could overlap. These intervals omit dispatch, case preparation, waiting between agents, initial setup and final checking. They cannot establish delivery latency or speedup.

We fixed the synthetic tasks, dependency tags and literal key before running. The [record](results/routing.json) contains the four extraction, four synthesis and four regression cases. New default-model sessions received only their own packet in shuffled order. The selector saw both full attempts in shuffled order with the original evidence and could only choose unchanged answers. Split workers received records a–b or c–d after a mechanical partition and passed up to two facts of at most twelve words each. The integrator saw the question and those reports. The original checker scored the final decision, required support and citation visibility by identifier. The protocol used role instructions in a shared workspace and kept the initial key outside worker inputs.

The checker records one logical contribution per role and case. Byte counts use sorted compact JSON for each input row and output value, excluding outer keys, shared instructions, transport, tools and hidden model work. There was no equal-token or equal-price enforcement, version pin for the model, independent private holdout, timed human review or later use. All four main arms had zero paired disagreements and no headroom. The cases share a session within each role. A larger blind sample of difficult failures and measured costs could change the decision. No production workflow was changed.

## Handoff audit after the trial

Changing X1's left report from 38 to 99 while keeping citation b and the recorded final answer left the original score at 12/12. The [replay checker](routing.py) now reports 12 `answer_and_support_matches` and 11 `accepted` in that experiment. The `provenance_failures` entry for X1 identifies `left/b`. The unchanged archive still scores 12/12 for split workers and 10/12 for compressed reports.

We compared all 54 statements against the cited records. Of 30 split statements, 19 quote the evidence exactly and 11 use the reviewed wording listed in `SPLIT_PARAPHRASES`. All 24 compressed statements quote the evidence exactly. Each `REVIEWED_CASES` row specifies the expected split letters, compressed letters and SHA-256 digest of the case serialized with `encode`. The digest binds the question, evidence and task metadata. A changed case or any added, missing or changed statement blocks acceptance for the affected handoff, even if the final answer does not cite that statement.

This is a retrospective check of a fixed archive. Even a faithful new paraphrase requires separate review. The check cannot judge new language, detect a byte-identical replay in the same slot or establish what the integrator actually read. For a fresh experiment, retain source records and role inputs separately and assess new paraphrases against their sources before crediting the handoff.

## Reproduce

```sh
python3 lab/routing.py
python3 lab/routing.py --packet left
python3 lab/routing.py --packet integrator
python3 -m unittest discover -s lab -p 'test_routing.py' -v
```

The [driver](routing.py) runs the parser, recreates role inputs, verifies handoff constraints and recomputes the metrics from stored decisions. It does not call a model or remeasure elapsed time. See [delegation evidence](../research/coordination.md) and the [next decision](experiments.md#d1-does-parallel-work-beat-independent-attempts).

# E1 · Can we trust the cost per accepted request?

**Accounting prerequisite · 19 December 2026.** A missing receipt and a repeated receipt can leave the row count unchanged. [The reconciler](effort.py) compares each measurement with an independent list of expected attempts. Its output tells the reviewer which costs are usable and which need more evidence.

## Reproduce the result

From the repository root with Python 3.10+ and no external packages, run

```sh
python3 lab/effort.py
python3 -m unittest discover -s lab -p test_effort.py -v
python3 lab/effort.py --example escalated | python3 lab/effort.py -
```

The default demonstration reconstructs the [worked routing example](../practice/effort.md#a-routing-decision-with-a-reversal). The fixtures assign hypothetical USD cents to make arithmetic explicit. Each route handles ten requests. The first charges ten initial attempts and ten reviews. The second charges ten cheaper starts and six escalations. Both include work on requests that failed acceptance.

| Synthetic batch | Attempts | Accepted | Known USD | USD per acceptance | Active human minutes per acceptance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Capable | 20 | 9 | 36.00 | 4.00 | 1 |
| Escalated | 16 | 8 | 28.00 | 3.50 | 3 |
| Escalated with loss and replay | 16 | 8 | 25.00 | Unknown | 3 |

The damaged batch still has 22 rows. Its first charge repeats and the charge for `10/escalation` is missing. There are 21 distinct receipts, including 15 of 16 expected monetary measurements and all six human-time measurements. Restoring the missing receipt restores the complete result even with the duplicate present and the rows reversed.

[Seven tests](test_effort.py) passed. One enumerated every way to drop one receipt and replay a different one in the second batch, covering **22 × 21 = 462 cases**. Each case identified the missing attempt and replay, kept the exact observed subtotal and withheld both total and rate for the affected unit. The unaffected metric matched the original. Other cases include zero acceptances, conflicting receipts, a replacement, a retry and a child call. These counts describe deterministic test coverage.

## Reconcile a batch

Use `python3 lab/effort.py batch.json` for a file or `-` for standard input. Export separate batches for each comparable work class and route. Generate a full input with `--example capable`, `--example escalated` or `--example interrupted`. This minimal input has one known charge and a missing child measurement.

```json
{
  "requests": [
    {"id": "job", "accepted": true, "attempts": [
      {"id": "lead", "units": ["USD_cents"]},
      {"id": "child", "units": ["gpu_seconds"]}
    ]}
  ],
  "events": [
    {"id": "meter-17", "attempt": "lead", "unit": "USD_cents", "amount": 35}
  ]
}
```

- Register every original request exactly once. Its Boolean acceptance comes from an independent check at a declared cutoff. Keep unsuccessful requests in the batch. Record at least one attempt per request, including failed, retried, replaced and delegated calls under distinct IDs.
- Derive the attempt list from dispatch records independently of the usage stream. Each attempt declares one or more expected units. Use consistent labels and nonnegative integers in fixed units such as `CAD_cents`, `USD_micros`, `provider_credits`, `gpu_seconds` or `human_minutes`. Different labels remain separate. Report an observed zero explicitly.
- Provide one settled measurement per attempt and unit. Combine split charges upstream after checking their identities. Give requests, attempts and measurements stable IDs unique within their respective sets across the batch. For providers sharing an ID space include the provider in the identifier. An identical event replay counts once. Conflicting replays, competing IDs for a single measurement and unexpected receipts invalidate the batch.
- The output lists the expected measurement count, missing attempt IDs, known subtotal, total and rate per accepted original request for each unit. A missing measurement makes the total and rate `null`. With zero acceptances the rate is `null` even with full metering. Totals use integer arithmetic and ratios use floating point.
- File and stdin exit codes are 0 for complete measurement coverage, 1 for missing receipts and 2 for invalid input. The default demonstration exits successfully when it finishes displaying all scenarios, including the deliberately incomplete one.

## Decision boundary

The [E1 routing trial](experiments.md#e1-can-routing-save-total-effort) can use this check on normalized batches. It cannot detect work absent from both dispatch and metering, verify provider prices, adjudicate acceptance, or reserve a live budget. A synthetic saving gives no basis for changing the model mix. Before comparing live routes, verify that the controller records child starts and terminated attempts independently, reconcile a sample against provider records and decide the quality and attention limits in advance.

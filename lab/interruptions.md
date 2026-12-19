# R1 · Recover a job after the worker exits

**Decision for the AOPS lab, 19 December 2026.** Reuse the saved request key and check the destination before retrying. Hold a job whose state cannot be read. In the negative control a replacement used a fresh key and reported one success, while the destination contained two builds.

## Reproduce

From the repository root, run these commands with Python 3.10+ and the standard library.

```sh
python3 lab/interruptions.py
python3 -m unittest discover -s lab -p 'test_interruptions.py' -v
```

The [driver](interruptions.py) uses fresh temporary SQLite files for the controller and destination in each case. No network, model or account is needed. We ran it locally with Python 3.12.16 and SQLite 3.55.0. The driver checks the expected report and build count for every case. The [tests](test_interruptions.py) also challenge the checker with false successes, forged callback fields, reuse of a key with changed parameters and revocation after an absence check.

## Observed outcomes

The nine guarded cases produced **four confirmed completions, three blocked completions and two explicit unknowns**. None produced a duplicate or accepted the wrong revision. Each row below represents a deliberately selected fault schedule, run once per invocation.

| Case | Controller report | Actual builds | Accepted build |
| --- | --- | ---: | --- |
| Worker exits after saving intent, before sending | Done | 1 | 1 |
| Worker exits after commit, before recording the response | Done | 1 | 1 |
| Same callback delivered twice | Done, second ignored | 1 | 1 |
| Result for A arrives after target moves to B | Stale | 1 for A | None |
| Original request arrives after the retry | Done | 1 | 1 |
| Writer generation revoked | Revoked | 0 | None |
| Cancellation while child is running | Cancelled | 0 | None |
| Lookup unavailable, original never submitted | Unknown | 0 | None |
| Lookup unavailable, original committed | Unknown | 1 | None |
| **Control** · lost response, retry with fresh key | **Done** | **2** | **2** |

The control deliberately fails the single-effect check. A final `False` in its row is expected. Every other row must show `True`. Success means that the stored acceptance refers to the only committed build for the original request key, at the current revision and writer generation with the job still active. The comparison uses fresh database reads after all children exit.

## Why these outcomes differ

- **Recovery.** A subprocess writes the intent and exits abruptly either before dispatch or after the service commits. A replacement opens the durable record. Matching builds are reused. An absent build permits a retry under the same key. The service checks revision, generation and cancellation in the transaction that inserts the build.
- **Delayed work.** An event holds a live child at the submission boundary. The controller either retries first or cancels the job before releasing the child. Each attempt then passes through the service's own checks. No sleep determines which writer wins.
- **Uncertainty.** The driver disables lookup in two histories with identical local state. For one history the destination has already committed the action. Only the independent inspection can distinguish them. The guarded controller leaves both pending.

## Scope and next decision

This extends [R0](recovery.md) under a narrower service contract. The service maintains unique keys for the whole trial, serializes transactions and provides current reads when available. Each case has one target. A build is an inserted row. Callback identity is synthetic. The trial covers specific orderings, with no target change between final confirmation and local acceptance. It does not estimate field reliability, authenticate remote messages or establish safety for services with expiring keys, stale reads or separate external side effects.

Before adopting the [recovery procedure](../practice/recovery.md) for a different service, repeat the cases against its disposable adapter. Add a target change between confirmation and release, and exercise expiry during a long outage. Withhold automatic retries if a duplicate, an accepted stale revision or a false confirmation appears.

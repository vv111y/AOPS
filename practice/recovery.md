# Durable work and uncertain effects

A transcript can show what an agent intended. A remote service may already have completed an action whose response the agent never saw. Restart from the destination's state and the durable record of intent.

## A lost response

A worker requests a build for revision B. The service accepts it. The worker times out before recording the build ID. A replacement sees the old conversation and a pending task. A blind repeat may start a second expensive build. A stale success from revision A may incorrectly release B.

| Observation | Safe next step | Required evidence |
| --- | --- | --- |
| No dispatch yet | Persist intent and assign a single writer before sending | Exact target, revision, parameters, grant, request key and budget |
| Destination acknowledges | Record its identifier, then wait outside the reasoning loop | Service identity, build ID, deadline and expected check |
| Reply missing or acknowledgement uncertain | Mark outcome unknown and reconcile by key | Authoritative lookup and its consistency guarantees |
| Matching action already exists | Attach to that action, even after restart | Target and intent agree, writer is current |
| Absence established and safe retry supported | Retry within budget using the original key | Same parameters, valid grant and service deduplication window |
| Absent evidence or contradictory state | Hold the affected write and preserve unrelated work | Missing observation, consequence and next authorized check |
| Completion arrives | Authenticate the source, then match repository, workflow, run, attempt, revision and result. Hold early events until the provider confirms the run ID. | A duplicate leaves state unchanged. A stale event cannot release a new revision. |

Two designs inform this procedure. [Amazon's idempotent API guidance](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) separates repeated intent from a request that reuses a key with different parameters. [Google's SRE chapter on cascading failures](https://sre.google/sre-book/addressing-cascading-failures/) describes how layered retries amplify load. Give one layer responsibility for retries and maintain a shared limit across descendants. Services without reliable deduplication or lookup may require human reconciliation.

## From a single job to several workers

- **Job record.** Bind the assignment to an exact workspace, base revision, allowed effects and owner generation. A newer owner must be able to fence the old one at the writer. A local timer alone cannot do that.
- **Event handling.** Use an event key, resource version, source, observation time and reference to the payload. Persist the wait condition before dispatch. Handle early, duplicated and out-of-order notifications. Reconcile periodically if delivery is uncertain.
- **Shutdown.** Stop new dispatch, revoke the old writer, cancel owned processes and reconcile accepted external actions. A local cancellation cannot undo an external effect. Keep incomplete work distinguishable from a clean stop.
- **Recovery.** Reopen in observation mode. Compare the last confirmed checkpoint with the workspace, destination and active claims. Resume only if the original scope still holds. Save the new evidence before releasing dependent work.
- **Delivery.** Record acceptance, publication and receipt separately. A successful process exit proves none of the other three. A quiet watch may have no qualifying finding. Lost coverage or a failed delivery must remain distinguishable internally.

## Replay and rollback

Replay saved model responses to reproduce the surrounding workflow. Replace external writes with a disposable destination. Rerun just one decision to isolate its effect, then rerun live model decisions in the fixture to estimate variability. A deterministic replay can diagnose an old trace but cannot estimate the next run's reliability.

For a repair, identify the precise affected records, compare their versions with the last valid snapshot and protect concurrent legitimate edits. Rehearse the compensating change on a copy. Verify restored records, untouched records and any effects that cannot be reversed. A wholesale restore can cause a second incident.

The [eight possible histories](../lab/recovery.md) demonstrate ambiguity after dispatch. The [SQLite trial](../lab/interruptions.md) exercises process exits, late submissions and callbacks against persisted state. The [harness chapter](../research/harness.md) gives candidate implementations.

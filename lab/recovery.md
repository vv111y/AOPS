# R0 · Lost acknowledgement

**Question.** Can a controller safely mark a job complete after a lost response? Here is a synthetic example you can inspect without an API, an account or a model.

Run `python3 lab/replay.py` and `python3 -m unittest discover -s lab -v` from the repository root. The [model](replay.py) enumerates eight combinations. The first write either committed or did not. The service either provides a reliable lookup or is unavailable for reads. It either deduplicates the same operation key or has no such protection. The controller cannot observe the first outcome directly.

| Policy | Confirmed exactly once | Duplicate | Unresolved |
| --- | ---: | ---: | ---: |
| Repeat immediately | 6 | 2 | 0 |
| Stop without checking | 0 | 0 | 8 |
| Reconcile and retry only when safe | 6 | 0 | 2 |

The two unresolved histories look identical to the controller. In one, the write landed. In the other, it did not. With no reliable lookup and no deduplication, repeating makes one history worse and reporting success is wrong in the other. The useful next action is to obtain evidence or escalate the affected job.

**Assumptions.** One writer, stable request parameters, no delayed first write after authoritative absence, successful retry with an observed acknowledgement, and a valid key throughout. Reliable lookup includes proof that the earlier operation cannot arrive later. The policy stops on unknowns when neither guarantee holds. This is a deliberately small decision table. Its counts are possibilities, never estimated incident rates or evidence about a real backend.

**What would break it?** A late first arrival, stale negative read, key expiry or two concurrent owners can produce duplicates outside the model. A real adapter must establish those preconditions or refuse to infer absence. The [R1 trial](interruptions.md) tests late arrivals, cancellations and other failure modes in a disposable destination.

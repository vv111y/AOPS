from dataclasses import dataclass
from itertools import product

@dataclass(frozen=True)
class Case:
    committed: bool
    lookup: str
    deduplicates: bool

def run(case, policy):
    effects = int(case.committed)
    result = "unknown"
    if policy == "repeat":
        effects = 1 if case.deduplicates else effects + 1
        result = "done"
    elif policy == "reconcile":
        if case.lookup == "reliable" and case.committed:
            result = "done"
        elif case.deduplicates or case.lookup == "reliable":
            effects = 1
            result = "done"
    elif policy != "stop":
        raise ValueError(policy)
    return effects, result

def classify(effects, result):
    if effects > 1: return "duplicate"
    if result == "unknown": return "unresolved"
    if effects == 1 and result == "done": return "confirmed"
    raise ValueError("Completion without effect")

def census():
    cases = [Case(*c) for c in product((False, True), ("reliable", "unavailable"), (False, True))]
    for policy in ("repeat", "stop", "reconcile"):
        labels = [classify(*run(c, policy)) for c in cases]
        yield policy, *(labels.count(s) for s in ("confirmed", "duplicate", "unresolved"))

if __name__ == "__main__":
    print("policy confirmed duplicate unresolved")
    for row in census(): print(*row)

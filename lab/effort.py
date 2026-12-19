import argparse
import json
import sys
from collections import defaultdict

def key(value):
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError("Expected a nonempty identifier without surrounding whitespace")
    return value

def rows(value):
    if not isinstance(value, list):
        raise ValueError("Expected a list")
    return value

def reconcile(batch):
    requests, attempts, events, observed = set(), set(), {}, {}
    expected = defaultdict(set)
    accepted = 0
    for request in rows(batch["requests"]):
        rid = key(request["id"])
        if rid in requests or type(request["accepted"]) is not bool:
            raise ValueError(f"Duplicate request or invalid acceptance for {rid}")
        requests.add(rid)
        accepted += request["accepted"]
        if not rows(request["attempts"]):
            raise ValueError(f"No attempts registered for {rid}")
        for attempt in request["attempts"]:
            aid = key(attempt["id"])
            if aid in attempts or not rows(attempt["units"]):
                raise ValueError(f"Duplicate attempt or no expected usage for {aid}")
            attempts.add(aid)
            for unit in attempt["units"]:
                if aid in expected[key(unit)]:
                    raise ValueError(f"Duplicate unit {unit} for {aid}")
                expected[unit].add(aid)
    if not requests:
        raise ValueError("Empty request batch")
    for event in rows(batch["events"]):
        eid, aid, unit = (key(event[k]) for k in ("id", "attempt", "unit"))
        amount = event["amount"]
        if type(amount) is not int or amount < 0:
            raise ValueError(f"Expected nonnegative integer quantity for {eid}")
        if aid not in expected.get(unit, ()):
            raise ValueError(f"Unexpected measurement {unit} for {aid}")
        if eid in events:
            if events[eid] != (aid, unit, amount):
                raise ValueError(f"Conflicting replay of {eid}")
            continue
        if (aid, unit) in observed:
            raise ValueError(f"Multiple receipts for {aid} in {unit}")
        events[eid] = aid, unit, amount
        observed[aid, unit] = amount
    metrics = {}
    for unit, ids in sorted(expected.items()):
        missing = sorted(aid for aid in ids if (aid, unit) not in observed)
        known = sum(observed[aid, unit] for aid in ids if (aid, unit) in observed)
        metrics[unit] = dict(expected=len(ids), missing=missing, known=known,
                             total=None if missing else known,
                             per_accepted=known / accepted if accepted and not missing else None)
    return dict(requests=len(requests), accepted=accepted, attempts=len(attempts),
                receipts=len(events), replays=len(batch["events"]) - len(events),
                complete=all(not m["missing"] for m in metrics.values()), metrics=metrics)

def example(route):
    if route not in ("capable", "escalated", "interrupted"):
        raise ValueError("Unknown route")
    capable = route == "capable"
    requests, events = [], []
    for i in range(1, 11):
        attempts = []
        requests.append(dict(id=str(i), accepted=i <= (9 if capable else 8), attempts=attempts))
        def record(role, **quantities):
            aid = f"{i}/{role}"
            attempts.append(dict(id=aid, units=list(quantities)))
            for unit, amount in quantities.items():
                events.append(dict(id=f"{aid}/{unit}", attempt=aid, unit=unit, amount=amount))
        record("initial", USD_cents=300 if capable else 100)
        if capable:
            record("review", USD_cents=60, human_minutes=int(i <= 9))
        elif i > 4:
            record("escalation", USD_cents=300, human_minutes=4)
    if route == "interrupted":
        events = [e for e in events if e["id"] != "10/escalation/USD_cents"]
        events.append(events[0].copy())
    return dict(requests=requests, events=events)

def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result

def main():
    parser = argparse.ArgumentParser(description="Reconcile one batch of requests against its usage receipts.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("batch", nargs="?", type=argparse.FileType("r", encoding="utf-8"), help="JSON file or - for stdin")
    mode.add_argument("--example", choices=("capable", "escalated", "interrupted"), help="Emit a synthetic input batch")
    args = parser.parse_args()
    try:
        if args.batch:
            result = reconcile(json.load(args.batch, object_pairs_hook=unique))
        elif args.example:
            result = example(args.example)
        else:
            result = {name: reconcile(example(name)) for name in ("capable", "escalated", "interrupted")}
    except (KeyError, TypeError, ValueError, OSError, OverflowError) as e:
        parser.error(str(e))
    print(json.dumps(result, indent=2))
    return int(args.batch is not None and not result["complete"])

if __name__ == "__main__":
    sys.exit(main())

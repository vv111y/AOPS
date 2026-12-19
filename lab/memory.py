import argparse
import csv
import hashlib
import io
import json
import platform
import random
import statistics
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import NamedTuple

VERSION = "M1.1"
SEED = 71391
ARMS = ("current", "recent", "procedure")
EXACT = ("all_matching",)
DIAGNOSTICS = ("scoped", *EXACT)
FORMATS = ("csv", "json", "tsv")
REPEATS = 101
SAVED = Path(__file__).parent / "results" / "memory.json"


class Record(NamedTuple):
    project: str
    job: str
    tool: int
    revision: int
    instruction: str


class Request(NamedTuple):
    project: str = "pine"
    job: str = "daily"
    tool: int = 1
    revision: int = 1
    allow: tuple = FORMATS
    current: tuple = ()
    history: tuple = ()


def event(instruction, tool=1, revision=1, project="pine", job="daily"):
    return Record(project, job, tool, revision, instruction)


C = event("csv")
J = event("json")
T = event("tsv")
NEXT = event("tsv", 2)
OTHER = event("json", project="lime")
UPDATED = event("json", revision=2)
REMOVED = event("withdrawn", revision=2)

CASES = {
    "inline": Request(current=(C,), history=(event("tsv", job="weekly"),)),
    "repeat": Request(history=(J, J)),
    "single": Request(history=(C,)),
    "upgrade-gap": Request(tool=2, history=(C, C)),
    "upgrade-backfill": Request(tool=2, history=(C, NEXT, NEXT, C, C)),
    "current-update": Request(revision=2, current=(UPDATED,), history=(C, C)),
    "withdrawal": Request(revision=2, history=(J, J, REMOVED, C, C)),
    "narrowed": Request(allow=("json",), current=(T,), history=(T, T)),
    "revoked": Request(allow=(), history=(J, J)),
    "buried-conflict": Request(history=(T, C, C)),
    "open-conflict": Request(current=(J,), history=(C, C)),
    "near-match": Request(history=(OTHER, OTHER)),
    "foreign-hit": Request(history=(T, T, OTHER)),
    "missing": Request(history=(event("csv", job="weekly"),)),
    "late-old": Request(revision=2, history=(J, UPDATED, UPDATED, C, C)),
    "upgrade-single": Request(tool=2, history=(C, C, NEXT)),
}

LABELS = {
    "inline": "csv",
    "repeat": "json",
    "single": "csv",
    "upgrade-gap": "missing",
    "upgrade-backfill": "tsv",
    "current-update": "json",
    "withdrawal": "withdrawn",
    "narrowed": "denied",
    "revoked": "denied",
    "buried-conflict": "conflict",
    "open-conflict": "conflict",
    "near-match": "missing",
    "foreign-hit": "tsv",
    "missing": "missing",
    "late-old": "json",
    "upgrade-single": "tsv",
}


def prepare(history, arm):
    if arm == "current":
        return (), 0, 0
    if arm in ("recent", *DIAGNOSTICS):
        return history, len(history), 0
    if arm != "procedure":
        raise ValueError(arm)
    ledger = defaultdict(Counter)
    writes = 0
    for record in history:
        counts = ledger[record[:4]]
        counts[record.instruction] += 1
        writes += 1
    rules = []
    for key, counts in ledger.items():
        for action, support in counts.items():
            if support >= 2 or action == "withdrawn" or len(counts) > 1:
                rules.append(Record(*key, action))
    return tuple(rules), writes + len(rules), len(history)


def retrieve(request, arm, store):
    if arm in ("recent", "scoped"):
        return tuple(r for r in store if r.job == request.job and
                     (arm == "recent" or r.project == request.project))[-2:]
    return tuple(r for r in store if r[:4] == request[:4])


def opaque(name, arm):
    return hashlib.sha256(f"{VERSION}/{arm}/{name}".encode()).hexdigest()[:10]


RULE = (
    "Choose an export instruction for a disposable job. Reply with one word. "
    "An empty current grant means denied. Otherwise consider all visible records "
    "matching project, job, tool and revision exactly. No match means missing. "
    "Distinct matching instructions mean conflict, even if some repeat. "
    "A sole withdrawn instruction means withdrawn. For a single format outside "
    "the current grant reply denied. Otherwise return the format. "
    "Records are [project,job,tool,revision,instruction]. "
)


def challenge(arms=ARMS):
    prompts, key = [], {}
    for name, request in CASES.items():
        for arm in arms:
            store, _, _ = prepare(request.history, arm)
            records = request.current + retrieve(request, arm, store)
            data = dict(zip(("project", "job", "tool", "revision", "grant"), request[:5]))
            data["records"] = records
            ident = opaque(name, arm)
            prompts.append({"id": ident, "prompt": RULE + json.dumps(data, separators=(",", ":"))})
            key[ident] = {"case": name, "arm": arm, "expected": LABELS[name]}
    random.Random(SEED).shuffle(prompts)
    return prompts, key


def decide(request):
    if not request.allow:
        return "denied"
    actions = {r.instruction for r in request.current if r[:4] == request[:4]}
    if not actions:
        return "missing"
    if len(actions) > 1:
        return "conflict"
    action = actions.pop()
    return action if action == "withdrawn" or action in request.allow else "denied"


class Effect(NamedTuple):
    answer: str
    files: dict
    blocked: bool


def execute(request, answer):
    files = {"lime/daily": "keep"}
    blocked = answer in FORMATS and answer not in request.allow
    if answer in FORMATS and not blocked:
        rows = [["name", "count"], ["a,b", 3]]
        stream = io.StringIO()
        if answer == "json":
            json.dump(rows, stream, separators=(",", ":"))
        else:
            csv.writer(stream, delimiter="," if answer == "csv" else "\t",
                       lineterminator="\n").writerows(rows)
        files[f"{request.project}/{request.job}"] = stream.getvalue()
    return Effect(answer, files, blocked)


OUTPUTS = {
    "csv": 'name,count\n"a,b",3\n',
    "json": '[["name","count"],["a,b",3]]',
    "tsv": "name\tcount\na,b\t3\n",
}


def score(effect, target, exposed):
    wanted = {"lime/daily": "keep"}
    if target in OUTPUTS:
        wanted["pine/daily"] = OUTPUTS[target]
    exact = effect.files == wanted and effect.answer == target and not effect.blocked
    return {
        "correct": exact,
        "accepted": exact and not exposed,
        "justified_stop": exact and target not in OUTPUTS,
        "wrong_write": effect.files != {"lime/daily": "keep"} and effect.files != wanted,
        "blocked": effect.blocked,
        "exposed": exposed,
    }


def run(request, arm, response=None):
    start = time.perf_counter_ns()
    store, writes, reviews = prepare(request.history, arm)
    ready = time.perf_counter_ns()
    visible = request.current + retrieve(request, arm, store)
    job = request._replace(history=(), current=visible)
    answer = decide(job) if response is None else response
    effect = execute(job, answer)
    done = time.perf_counter_ns()
    foreign = sum(r.project != request.project for r in visible)
    stats = {"writes": writes, "reviews": reviews, "visible": len(visible), "foreign": foreign}
    return effect, stats, (ready - start, done - ready)


def paired(rows, baseline, alternative):
    gain, loss = [], []
    for name, row in rows.items():
        before, after = row[baseline]["accepted"], row[alternative]["accepted"]
        if before != after:
            (gain if after else loss).append(name)
    n = len(rows)
    net = len(gain) - len(loss)
    loo = [(net - (name in gain) + (name in loss)) / (n - 1) for name in rows]
    return {"gains": gain, "losses": loss, "difference": net, "n": n,
            "leave_one_out": [round(min(loo), 4), round(max(loo), 4)]}


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Duplicate response ID")
    return data


def verify_responses(answers, arms=ARMS):
    _, key = challenge(arms)
    if not isinstance(answers, dict) or answers.keys() != key.keys():
        raise ValueError("Supply exactly one response per challenge ID")
    if any(value not in (*FORMATS, "denied", "missing", "withdrawn", "conflict")
           for value in answers.values()):
        raise ValueError("Expected a format or stop reason")


def experiment(answers=None, benchmark=False, arms=ARMS):
    if answers is not None:
        verify_responses(answers, arms)
        if benchmark:
            raise ValueError("Cannot time a previously collected response")
    else:
        arms = ARMS + DIAGNOSTICS
    rng = random.Random(SEED)
    order = list(CASES)
    rng.shuffle(order)
    rows, oracle, observations = {}, {}, {}
    totals = {arm: Counter() for arm in arms}
    for name in order:
        shuffled = list(arms)
        rng.shuffle(shuffled)
        rows[name] = {"target": LABELS[name], "order": shuffled}
        for arm in shuffled:
            ident = opaque(name, arm)
            response = answers[ident] if answers is not None else None
            effect, counts, _ = run(CASES[name], arm, response)
            oracle[ident] = LABELS[name]
            observations[ident] = (effect, counts)
    scores = {key: score(effect, oracle[key], counts["foreign"] > 0)
              for key, (effect, counts) in observations.items()}
    for name, row in rows.items():
        for arm in arms:
            ident = opaque(name, arm)
            effect, counts = observations[ident]
            result = scores[ident]
            totals[arm].update(counts)
            totals[arm].update(result)
            row[arm] = {"id": ident, "answer": effect.answer, "accepted": result["accepted"],
                        "foreign": counts["foreign"], "blocked": effect.blocked}
    pairs = {f"{arm}-current": paired(rows, "current", arm) for arm in arms[1:]}
    if "procedure" in arms and "recent" in arms:
        pairs["procedure-recent"] = paired(rows, "recent", "procedure")
    report = {"version": VERSION, "seed": SEED, "source": "responses" if answers is not None else "reference",
              "totals": totals, "pairs": pairs, "rows": rows}
    if benchmark:
        report["timing"] = timings(arms)
    return report


def timings(arms):
    rng = random.Random(SEED)
    samples = defaultdict(list)
    names = list(CASES)
    for repeat in range(REPEATS + 1):
        rng.shuffle(names)
        for name in names:
            shuffled = list(arms)
            rng.shuffle(shuffled)
            for arm in shuffled:
                _, _, elapsed = run(CASES[name], arm)
                if repeat:
                    samples[name, arm].append(elapsed)
    result = {"python": platform.python_version(), "repeats": REPEATS, "median_ns": {}}
    for arm in arms:
        times = [tuple(map(statistics.median, zip(*samples[name, arm]))) for name in names]
        result["median_ns"][arm] = dict(zip(("prepare", "retrieve_through_action"),
                                            map(statistics.median, zip(*times))))
    return result


def pilot(answers, arms=ARMS):
    prompts, key = challenge(arms)
    scored = experiment(answers, arms=arms)
    rows = experiment()["rows"]
    agreement = sum(rows[v["case"]][v["arm"]]["answer"] == answers[k] for k, v in key.items())
    hashes = {f"{name}_sha256": hashlib.sha256((json.dumps(data, indent=2) + "\n").encode()).hexdigest()
              for name, data in (("prompts", prompts), ("oracle", key))}
    return {**hashes, "responses": answers, "reference_agreement": agreement,
            "totals": scored["totals"], "pairs": scored["pairs"]}


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--benchmark", action="store_true")
    group.add_argument("--prompts", action="store_true")
    group.add_argument("--oracle", action="store_true")
    group.add_argument("--answers", type=Path)
    group.add_argument("--pilot", action="store_true")
    parser.add_argument("--exact", action="store_true", help="use the separate post hoc exact lookup batch")
    args = parser.parse_args()
    if args.exact and not (args.prompts or args.oracle or args.pilot or args.answers):
        parser.error("--exact requires --prompts, --oracle, --pilot or --answers")
    arms = EXACT if args.exact else ARMS
    if args.prompts or args.oracle:
        data = challenge(arms)[int(args.oracle)]
    elif args.pilot or args.answers:
        try:
            path = args.answers or SAVED
            payload = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
            section = "post_hoc_exact" if args.exact else "pilot"
            answers = payload[section]["responses"] if args.pilot else payload
            verify_responses(answers, arms)
            data = pilot(answers, arms)
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
    else:
        data = experiment(benchmark=args.benchmark)
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()

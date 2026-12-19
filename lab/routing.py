import argparse
from hashlib import sha256
import json
import random
import re
from pathlib import Path
from effort import reconcile, unique

FILE = Path(__file__).with_name("results") / "routing.json"
ROLES = ("solo","first","second","left","right","selector","integrator","escalation","thin_left","thin_right","thin_lead")
ARMS = {"single":["solo"], "independent":["first","second","selector"],
        "split":["left","right","integrator"], "routed":["parser","escalation"], "compressed":["thin_left","thin_right","thin_lead"]}

REVIEWED_CASES = {
    "X1": ("b", "bc", "1e088aeeea77e840739eadf815b7f1035e3c70df2b21d37ad7d20b91d7c6a482"),
    "X2": ("abc", "ac", "502584ae2f3666d5bde4392931893b8150c652d443e4fcd9d1a27ee23097be7b"),
    "X3": ("a", "ac", "afd5b9189e583b238b367160b38d8b7455b8787f61d50bfe6dfefbf07ec7994f"),
    "X4": ("ac", "ac", "a20f7d61fa5ba7064d4b5340a286e99e90f0167abeba5bfa42768154783ea21a"),
    "C1": ("ad", "ad", "4ce6a62c1fea37a6c894ec16af6dcb6f01fd613e7086b90d88d67353b4275bbb"),
    "C2": ("ac", "ac", "08fc77a28e2eb406a37b0b0133b90c1080b0159be555f65e6ba8089900e2a012"),
    "C3": ("abd", "bd", "542a1e89897723b6626ff0a0a190df9fb138354130ca874e2081164e150db4a3"),
    "C4": ("abcd", "bc", "23a7a80861a020896efe3b0feff647d71870c565e71bcd9fa71c544c4f4f4e97"),
    "R1": ("bcd", "bd", "785ab63f595bf8837b9125f1ae1bf0a3cca69bb88090c684cbbc299e916c279e"),
    "R2": ("abc", "ac", "496cba290f37078409f17e0b8b06aeca6cc94ca57451f4e91dbc1f45ef791836"),
    "R3": ("ac", "ac", "1d6613dccae9a051f95cf51d168bd5f4d09395c65888fb1266101a24349aa4c5"),
    "R4": ("abcd", "bd", "372f67a4c956914cbbeced5719df7d550a4814606cdd2e2910e2f290e462cb82"),
}
SPLIT_PARAPHRASES = {
    ("X1", "b"): "Final run 11 accepted 38 jobs.",
    ("X2", "a"): "Run 23 preview accepted 9 jobs.",
    ("X2", "b"): "Final count of 6 belongs to run 22.",
    ("X3", "a"): "Final run 36 accepted 5 jobs.",
    ("X4", "a"): "Original final run 45 accepted 12 jobs.",
    ("C1", "a"): "P recorded 40 passes in 2 hours on validation.",
    ("C2", "a"): "Current signed release 7 policy specifies 14 days.",
    ("C3", "a"): "Revision K has a green check.",
    ("C3", "b"): "The board nominates only revision L.",
    ("R2", "b"): "Producer exports UTC instants.",
    ("R4", "a"): "Both flags off passes.",
}

def encode(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()

def handoff_failures(k,case,arm,out):
    if k not in REVIEWED_CASES:
        return ["unreviewed case"]
    split, compressed, digest = REVIEWED_CASES[k]
    if sha256(encode(case)).hexdigest()!=digest:
        return ["changed case"]
    labels = split if arm=="split" else compressed
    failures = []
    for role,shard in zip(ARMS[arm][:2],("ab","cd")):
        report = out[role][k]
        for letter in shard:
            expected = None
            if letter in labels:
                expected = case["evidence"][letter]
                if arm=="split":
                    expected = SPLIT_PARAPHRASES.get((k,letter),expected)
            if report.get(letter)!=expected:
                failures.append(f"{role}/{letter}")
    return failures

def route(case):
    q = re.fullmatch(r"Report the final count of accepted jobs for run (\d+)\. Options (\d+), (\d+), (\d+)\.",case["question"])
    if not q:
        return {"status":"outside grammar"}
    matches = []
    for label,text in case["evidence"].items():
        m = re.fullmatch(r"FINAL (\d+) accepted=(\d+)",text)
        if m and m[1]==q[1]:
            matches.append([m[2],label])
        elif not re.fullmatch(r"(?:PREVIEW|FINAL) \d+ accepted=\d+",text):
            return {"status":"unrecognized evidence"}
    if len(matches)!=1 or matches[0][0] not in q.groups()[1:]:
        return {"status":"ambiguous or invalid"}
    return {"answer":matches[0]}

def packet(d,role):
    if role not in ROLES:
        raise ValueError("Invalid role")
    outputs = d.get("outputs",{})
    worker = role.removeprefix("thin_")
    instruction = d["worker"] if worker in ("left","right") else d["instruction"]
    if role in ("thin_left","thin_right"):
        instruction = instruction.replace("at most two source letters","at most one source letter")
    if role=="thin_lead":
        instruction += " If evidence is insufficient, use the option unknown with available supporting letters."
    if role=="selector":
        instruction += " "+d["selector"]
    if role in ("integrator","thin_lead"):
        instruction += " Use the two worker reports as your only evidence."
    ids = sorted(d["cases"])
    rng = random.Random(1219+ROLES.index(role))
    rng.shuffle(ids)
    items = {}
    for k in ids:
        c = d["cases"][k]
        row = dict(question=c["question"])
        if role in ("integrator","thin_lead"):
            row["reports"] = [outputs[r][k] for r in ARMS["split" if role=="integrator" else "compressed"][:2]]
        else:
            letters = {"left":"ab","right":"cd"}.get(worker,"abcd")
            row["evidence"] = {x:c["evidence"][x] for x in letters}
        if role=="escalation":
            row["triage"] = route(c)
            if "answer" in row["triage"]:
                continue
        if role=="selector":
            row["choices"] = [outputs[r][k] for r in ("first","second")]
            rng.shuffle(row["choices"])
        items[k] = row
    return dict(instruction=instruction,items=items)

def validated(d):
    kset = set(d["cases"])
    if set(d["key"])!=kset or set(d["outputs"])!=set(ROLES) or set(d["elapsed_ms"])!=set(ROLES):
        raise ValueError("Incomplete design")
    inputs = {}
    for role in ROLES:
        if type(d["elapsed_ms"][role]) is not int or d["elapsed_ms"][role]<=0:
            raise ValueError("Missing read-to-write interval")
        items = packet(d,role)["items"]
        inputs[role] = items
        if set(d["outputs"][role])!=set(items):
            raise ValueError("Incomplete role batch")
        for k,row in items.items():
            value = d["outputs"][role][k]
            if role.endswith(("left","right")):
                if not isinstance(value,dict) or not set(value)<=set(row["evidence"]):
                    raise ValueError("Source outside shard")
                if len(value)>(1 if role.startswith("thin") else 2) or any(
                    not isinstance(v,str) or not 1<=len(v.split())<=12 for v in value.values()):
                    raise ValueError("Report too long")
                continue
            if not isinstance(value,list) or len(value)!=2 or not all(isinstance(v,str) for v in value):
                raise ValueError("Invalid decision")
            if role=="selector" and value not in row["choices"]:
                raise ValueError("Selector changed an answer")
            if value[1]!="".join(sorted(set(value[1]))) or set(value[1])-set("abcd"):
                raise ValueError("Invalid support")
    return inputs

def study(d,arm,inputs):
    roles, out = ARMS[arm], d["outputs"]
    requests, events, defects = [], [], {}
    provenance_failures = {}
    answer_and_support_matches = 0
    by_class = {}
    fresh = duplicate = absent = reread = 0
    for k,case in d["cases"].items():
        expected = d["key"][k]
        evidence = set(expected[1])
        issues, attempts = [], []
        group = by_class.setdefault(case["kind"],dict(accepted=0,model_rows=0,model_bytes=0))
        if len(roles)==3:
            left,right = (set(out[r][k][1] if arm=="independent" else out[r][k]) for r in roles[:2])
            fresh += len((right-left)&evidence)
            duplicate += len(left&right&evidence)
            absent += len(evidence-left-right)
        for role in roles:
            if role=="parser":
                row = dict(question=case["question"],evidence=case["evidence"])
                prediction = route(case)
                decision = prediction.get("answer")
            else:
                if k not in inputs[role]:
                    continue
                row, prediction = inputs[role][k], out[role][k]
                decision = prediction
                for field in ("reports","choices","triage"):
                    if field in row:
                        reread += len(encode(row[field]))
            aid = k+"/"+role
            amount = len(encode(row))+len(encode(prediction))
            metric = "parser_bytes" if role=="parser" else "model_bytes"
            if role!="parser":
                group["model_rows"] += 1
                group["model_bytes"] += amount
            attempts.append(dict(id=aid,units=[metric] if role=="parser" else [metric,"allocated_cost"]))
            events.append(dict(id=aid+"/bytes",attempt=aid,unit=metric,amount=amount))
        if decision[0]!=expected[0]:
            issues.append("answer")
        if decision[1]!=expected[1]:
            issues.append("support")
        answer_and_support_matches += int(not issues)
        if arm in ("split","compressed"):
            if set(decision[1])-left-right:
                issues.append("unseen citation")
            failures = handoff_failures(k,case,arm,out)
            if failures:
                provenance_failures[k] = failures
                issues.append("provenance")
        if issues:
            defects[k] = issues
        group["accepted"] += int(not issues)
        requests.append(dict(id=k,accepted=not issues,attempts=attempts))
    ledger = reconcile(dict(requests=requests,events=events))
    m = ledger["metrics"]
    return dict(accepted=ledger["accepted"],defects=defects,by_class=by_class,
                answer_and_support_matches=answer_and_support_matches,provenance_failures=provenance_failures,
                model_rows=m["model_bytes"]["expected"],model_bytes=m["model_bytes"]["total"],
                parser_bytes=m.get("parser_bytes",{}).get("total",0),reread_bytes=reread,
                allocated_cost=m["allocated_cost"]["total"], missing_costs=len(m["allocated_cost"]["missing"]),
                handoff=dict(new_from_second=fresh,repeated=duplicate,missing=absent) if len(roles)==3 else None,
                elapsed_ms={r:d["elapsed_ms"][r] for r in roles if r!="parser"})

def score(d):
    inputs = validated(d)
    return {arm:study(d,arm,inputs) for arm in ARMS}

if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--packet",choices=ROLES)
    arg = p.parse_args()
    d = json.loads(FILE.read_text(encoding="utf-8"),object_pairs_hook=unique)
    print(json.dumps(packet(d,arg.packet) if arg.packet else score(d),indent=2))

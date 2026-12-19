import argparse
import json
import random
import re
from pathlib import Path
from effort import reconcile, unique

FILE = Path(__file__).with_name("results") / "routing.json"
ROLES = ("solo","first","second","left","right","selector","integrator","escalation","thin_left","thin_right","thin_lead")
ARMS = {"single":["solo"], "independent":["first","second","selector"],
        "split":["left","right","integrator"], "routed":["parser","escalation"], "compressed":["thin_left","thin_right","thin_lead"]}

def encode(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()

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
        if arm in ("split","compressed") and set(decision[1])-left-right:
            issues.append("unseen citation")
        if issues:
            defects[k] = issues
        group["accepted"] += int(not issues)
        requests.append(dict(id=k,accepted=not issues,attempts=attempts))
    ledger = reconcile(dict(requests=requests,events=events))
    m = ledger["metrics"]
    return dict(accepted=ledger["accepted"],defects=defects,by_class=by_class,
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

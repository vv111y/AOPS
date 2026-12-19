import argparse
from collections import deque
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import platform
from random import Random
import re
from statistics import median
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
from time import perf_counter_ns as clock

TREE = "674e65d91782daf637707164727985ce3287d225"
PIN = "0d6e5bd04a77ab01921d080c4d2c90e35a07333d3e3d24114cf590a906278fc7"
SEED = 1219
FULL = ("catalogue", "all")
COUNTS = {"updates": 10, "effort": 7, "all": 28}
ERRORS = {"catalogue": ("Index stale.", "Missing anchor in METHOD.md:", "Missing target in METHOD.md:",
                         "Check Limit in B20260916-01"),
          "effort": ("ValueError: Expected nonnegative integer quantity",)}
CASES = {"link": None, "heading": None, "merge": ERRORS["catalogue"][1], "equivalent": None,
         "zero": ERRORS["effort"][0], "index": ERRORS["catalogue"][0],
         "stale": ERRORS["catalogue"][2], "mixed": None}

HOLDOUT_REFERENCE = {"wording":None, "field":ERRORS["catalogue"][3], "strict":None, "unit":None}

def revision(files):
    return sha256(b"".join(k.encode()+b"\0"+sha256(files[k]).digest() for k in sorted(files))).hexdigest()

def read_files(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(folder).parts}

def snapshot(source):
    if source:
        files = read_files(source)
    else:
        archive = subprocess.run(["git", "archive", TREE], cwd=Path(__file__).resolve().parents[1],
                                 capture_output=True)
        if archive.returncode:
            raise SystemExit("Pinned tree unavailable. See lab/verification.md for --source.")
        with tarfile.open(fileobj=BytesIO(archive.stdout)) as tar:
            files = {f.name: tar.extractfile(f).read() for f in tar if f.isfile()}
    if revision(files) != PIN:
        raise ValueError("Unexpected source snapshot")
    return files

def candidates(base):
    link = {"METHOD.md": base["METHOD.md"] + b"\n[Trials](research/evaluation.md#reliability-under-repetition)\n"}
    heading = {"research/evaluation.md": base["research/evaluation.md"].replace(
        b"## Reliability under repetition", b"## Repeated trials")}
    effort = base["lab/effort.py"]
    equivalent = {"lab/effort.py": effort.replace(b"amount < 0", b"0 > amount")}
    return dict(link=link, heading=heading, merge=link | heading, equivalent=equivalent,
                zero={"lab/effort.py": effort.replace(b"amount < 0", b"amount <= 0")},
                index={"kb.py": base["kb.py"].replace(b"item in cards:", b"item in cards[:-1]:")},
                stale=link, mixed=link | equivalent)

def select(paths, repair=False):
    if paths and all(p.endswith(".md") for p in paths): return ("catalogue",)
    if set(paths) == {"kb.py"} and not repair: return ("updates",)
    if set(paths) == {"lab/effort.py"}: return ("effort",)
    return FULL

def check(folder, name):
    args = ["kb.py","--check"] if name == "catalogue" else ["-m","unittest","discover","-s","lab","-v"]
    if name in ("updates","effort"): args.extend(["-p", f"test_{name}.py"])
    start = clock()
    proc = subprocess.run([sys.executable,"-B","-X","utf8",*args], cwd=folder, capture_output=True,
                          timeout=60, encoding="utf-8")
    elapsed = clock() - start
    if name in COUNTS and not re.search(rf"^Ran {COUNTS[name]} tests in ",proc.stderr,re.M):
        raise RuntimeError(proc.stderr)
    error = None
    if proc.returncode:
        error = next((s for s in ERRORS.get("effort" if name == "all" else name, ()) if s in proc.stderr), None)
        if proc.returncode != 1 or not error:
            raise RuntimeError(proc.stderr)
    return dict(name=name, ns=elapsed, error=error)

def attempt(folder, files, arm, paths, edit=False):
    queue = deque()
    submitted = revision(files)
    start = clock()
    queue.append(submitted)
    target = queue.popleft()
    dispatched = clock()
    names = FULL if arm == "full" else select(paths, arm == "repair")
    results = [check(folder,name) for name in names]
    fallback = names != FULL and any(r["error"] for r in results)
    if fallback:
        results.extend(check(folder,name) for name in FULL)
    checked = clock()
    if edit:
        if any(r["error"] for r in results):
            raise RuntimeError("Expected a green check before the edit")
        path = folder / "METHOD.md"
        path.write_bytes(path.read_bytes().replace(b"(research/evaluation.md#reliability-under-repetition)",
                                                 b"(research/absent.md)"))
    reviewed = read_files(folder)
    current = revision(reviewed)
    errors = [r["error"] for r in results[-len(FULL):] if r["error"]]
    reviewed_at = clock()
    decision = "retry" if current != target else "reject" if errors else "accept"
    decided = clock()
    delivery = None
    if decision == "accept":
        receipt = folder / "receipt"
        receipt.write_text(target,encoding="ascii")
        if receipt.read_text(encoding="ascii") != current:
            raise RuntimeError("Receipt mismatch")
        delivery = clock() - decided
    phases = dict(queue=dispatched-start,check=checked-dispatched,review=reviewed_at-checked,
                  acceptance=decided-reviewed_at,delivery=delivery)
    return dict(target=target, current=current, checks=results, fallback=fallback,
                decision=decision, ns=phases), reviewed

def run(base, changes, arm, stale):
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        files = base | changes
        for name, data in files.items():
            path = folder / name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
        start = clock()
        first, current = attempt(folder,files,arm,changes,stale)
        attempts = [first]
        if first["decision"] == "retry":
            final, _ = attempt(folder,current,"full",changes)
            attempts.append(final)
        total = clock() - start
        if (len(attempts) == 2) != stale or attempts[-1]["decision"] == "retry":
            raise RuntimeError("Unexpected revision change")
        return dict(attempts=attempts, elapsed_ns=total)

def summarize(pairs, alternative="shadow", expected=CASES):
    if sorted(p["case"] for p in pairs) != sorted(expected):
        raise ValueError("Missing or repeated request")
    misses, losses, gains, shared = [], [], [], []
    for p in pairs:
        case = p["case"]
        full, shadow = p["full"]["attempts"], p[alternative]["attempts"]
        if [(r["target"],r["current"]) for r in full] != [(r["target"],r["current"]) for r in shadow]:
            raise ValueError("Unmatched revisions")
        if any(tuple(c["name"] for c in a["checks"]) != FULL for a in full):
            raise ValueError("Incomplete reference suite")
        for records in [full,shadow]:
            if [r["decision"] for r in records[:-1]] != (["retry"] if case == "stale" else []):
                raise ValueError("Unexpected retry")
            if case == "stale":
                first, last = records
                if (first["current"] == first["target"] or first["current"] != last["target"]
                        or tuple(c["name"] for c in last["checks"]) != FULL
                        or any(c["error"] for c in first["checks"])):
                    raise ValueError("Missing revision recheck")
            final = records[-1]
            if final["target"] != final["current"]:
                raise ValueError("Stale verdict")
            checks = final["checks"]
            if final["fallback"] and tuple(c["name"] for c in checks[1:]) != FULL:
                raise ValueError("Incomplete fallback")
            verdict = "reject" if any(c["error"] for c in checks[-len(FULL):]) else "accept"
            if not checks or final["decision"] != verdict:
                raise ValueError("Verdict disagrees with checks")
        errors = [r["error"] for r in full[-1]["checks"] if r["error"]]
        if errors != ([expected[case]] if expected[case] else []):
            raise ValueError(f"Unexpected reference outcome for {case}")
        accepted = full[-1]["decision"] == "accept"
        selected = shadow[-1]["decision"] == "accept"
        if accepted != (expected[case] is None):
            raise ValueError("Reference decision mismatch")
        gain = p["full"]["elapsed_ns"] - p[alternative]["elapsed_ns"]
        gains.append(gain)
        if selected and not accepted: misses.append(case)
        if accepted and not selected: losses.append(case)
        if accepted and selected: shared.append(gain)
    median_gain = median(shared) if shared else None
    keep = not misses and not losses and sum(gains) > 0 and median_gain is not None and median_gain > 0
    return dict(misses=misses, false_rejections=losses, batch_saved_ns=sum(gains),
                shared_successes=len(shared), median_delivery_saved_ns=median_gain,
                decision="further shadow testing" if keep else "reject selector")

def trial(base, alternative, seed, expected=CASES, revisions=None):
    rng = Random(seed)
    if revisions is None: revisions = candidates(base)
    cases = list(expected)
    rng.shuffle(cases)
    pairs = []
    for case in cases:
        order = ["full",alternative]
        rng.shuffle(order)
        pair = dict(case=case,order=order)
        for arm in order:
            pair[arm] = run(base,revisions[case],arm,case == "stale")
        pairs.append(pair)
    return dict(source_sha256=PIN, tree=TREE, seed=seed, python=platform.python_version(),
                summary=summarize(pairs,alternative,expected), pairs=pairs)

def replay_probe(code):
    units = ["USD_cents","human_minutes"]
    first = dict(id="r",attempt="a",unit=units[0],amount=1)
    second = first | dict(id="s",unit=units[1])
    batch = dict(requests=[dict(id="job",accepted=True,attempts=[dict(id="a",units=units)])],
                 events=[first,second,first | dict(unit=units[1])])
    with TemporaryDirectory() as tmp:
        (Path(tmp)/"effort.py").write_bytes(code)
        proc = subprocess.run([sys.executable,"-B","effort.py","-"], cwd=tmp, capture_output=True,
                              input=json.dumps(batch),encoding="utf-8",timeout=60)
    if proc.returncode == 2 and "Conflicting replay of r" in proc.stderr:
        return dict(exit=2,decision="reject")
    if proc.returncode != 0: raise RuntimeError(proc.stderr)
    result = json.loads(proc.stdout)
    return dict(exit=0,decision="accept",complete=result["complete"],replays=result["replays"])

def holdout(base):
    doc, code = "updates/daily/2026-09-16.md", "lab/effort.py"
    old = b"events[eid] != (aid, unit, amount)"
    short = b"events[eid][0] != aid or events[eid][2] != amount"
    changes = dict(wording={doc:base[doc].replace(b"reported gain concerns",b"reported gain applies to",1)},
                   field={doc:base[doc].replace(b"**Limit**",b"**Caveat**",1)},
                   strict={code:base[code].replace(old,short + b" or events[eid][1] != unit")},
                   unit={code:base[code].replace(old,short)})
    record = trial(base,"repair",SEED + 2,HOLDOUT_REFERENCE,changes)
    record["vs_reference"] = record.pop("summary")
    probes = {"original":replay_probe(base[code])}
    probes.update({case:replay_probe(edit[code]) for case,edit in changes.items() if code in edit})
    required = {case:"accept" if b"**Limit**" in edit[doc].split(b"## ")[1] else "reject"
                for case,edit in changes.items() if doc in edit}
    required.update({case:"accept" if probes[case]["decision"] == "reject" else "reject"
                     for case in ("strict","unit")})
    misses = {arm:[p["case"] for p in record["pairs"] if required[p["case"]] == "reject"
                   and p[arm]["attempts"][-1]["decision"] == "accept"] for arm in ("full","repair")}
    return record | dict(replay_probes=probes,required=required,independent_misses=misses)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source",type=Path)
    base = snapshot(parser.parse_args().source)
    result = trial(base,"shadow",SEED)
    result["post_hoc"] = trial(base,"repair",SEED + 1)
    result["holdout"] = holdout(base)
    print(json.dumps(result,indent=2))

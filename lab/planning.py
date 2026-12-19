import argparse
import json
import random
from pathlib import Path
from effort import unique

FILE = Path(__file__).with_name("results") / "planning.json"
ARMS = ("single", "pair")

def packet(data, reviewer):
    if reviewer not in (1, 2):
        raise ValueError("Invalid reviewer")
    order = [(k,a) for k in sorted(data["cases"]) for a in ARMS]
    random.Random(1900+reviewer).shuffle(order)
    index = {f"{i:02}": item for i,item in enumerate(order,1)}
    tasks = {n: dict(brief=data["cases"][k], outcome=data["outcomes"][k], plan=data["work"][a+"-final"][k])
             for n,(k,a) in index.items()}
    return dict(criteria=data["criteria"], tasks=tasks), index

def score(d):
    ids, w = set(d["cases"]), d["work"]
    if len(ids)!=8 or set(d["outcomes"])!=ids or len(d["criteria"])!=3:
        raise ValueError("Incomplete cases")
    words = {a:0 for a in ARMS}
    for name in ("solo","owner","chief","solo-challenge","owner-challenge","chief-challenge","single-final","pair-final"):
        arm = "single" if name.startswith(("solo","single")) else "pair"
        if set(w[name])!=ids:
            raise ValueError("Missing plan")
        limit = d["budget"][name.split("-")[-1] if "-" in name else "draft"]
        for value in w[name].values():
            plans = value if name.startswith("solo") else [value]
            if not isinstance(plans,list) or len(plans)!=(2 if name.startswith("solo") else 1):
                raise ValueError("Wrong number of drafts")
            for plan in plans:
                if not isinstance(plan,str) or not 0<len(plan.split())<=limit:
                    raise ValueError("Invalid plan or word budget exceeded")
                words[arm] += len(plan.split())
    ratings = {k:{a:[] for a in ARMS} for k in sorted(ids)}
    for r in (1,2):
        _, index = packet(d,r)
        ballots = d["reviews"][str(r)]
        if set(ballots)!=set(index):
            raise ValueError("Missing rating")
        for n,(k,a) in index.items():
            vote = ballots[n]
            if not isinstance(vote,str) or len(vote)!=3 or set(vote)-set("01"):
                raise ValueError("Invalid rating")
            ratings[k][a].append(vote)
    result = {a:[] for a in ARMS}
    for k,plans in ratings.items():
        for a,votes in plans.items():
            if votes==["111","111"]:
                result[a].append(k)
    x,y = (set(result[a]) for a in ARMS)
    return dict(words=words, ratings=ratings, accepted=result, single_only=sorted(x-y),
                pair_only=sorted(y-x), both=len(x&y), neither=len(ids-x-y),
                disagreeing_bits=sum(a!=b for row in ratings.values() for v in row.values() for a,b in zip(*v)))

if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--reviewer", type=int, choices=(1,2))
    args = p.parse_args()
    data = json.loads(FILE.read_text(encoding="utf-8"),object_pairs_hook=unique)
    print(json.dumps(packet(data,args.reviewer)[0] if args.reviewer else score(data),indent=2))

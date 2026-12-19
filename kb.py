import argparse
from collections import Counter
from datetime import date, datetime
from ipaddress import ip_address
from pathlib import Path
import re
from urllib.parse import parse_qsl, unquote, urlsplit

root = Path(__file__).resolve().parent
folder = root / "evidence"
index = folder / "README.md"
link = re.compile(r"\[[^]\n]*\]\(([^)\s]+)\)")
record = re.compile(
    r"^(P\d{3,})\n\n\*\*(.+?)\*\*\n\n"
    r"(\d{4}-\d\d-\d\d) · \[([^]]+)\]\((https://[^)]+)\) · (Source checked|Disputed detail|Reported) ·\n"
    r"([^\n]+)\n\n(.+?)\n\n\*\*Limit\*\* — (.+?)\n\n\*\*Test\*\* — (.+)$", re.S)

def collect():
    cards, labels, ids, seen = [], {}, set(), set()
    for path in sorted(folder.glob("*.md")):
        if path == index: continue
        intro, *items = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
        if not items: raise ValueError(f"Missing records in {path.name}")
        labels[path.stem] = intro.splitlines()[0].removeprefix("# ")
        for item in items:
            match = record.fullmatch(item.strip())
            if not match: raise ValueError(f"Check formatting in {path.name} near {item[:12]}")
            key, title, day, author, url, state, loc, claim, limit, test = match.groups()
            date.fromisoformat(day)
            if loc.split(" · ")[0] not in {"Interview","Talk","Follow-up"}: raise ValueError(f"Source kind for {key}")
            pair = (url, " ".join(claim.casefold().split()))
            if key in ids or pair in seen: raise ValueError(f"Duplicate record {key}")
            if any(not v.strip() or "\n" in v for v in match.groups()): raise ValueError(f"Invalid {key}")
            if "|" in title + author: raise ValueError(f"Table delimiter in {key}")
            ids.add(key)
            seen.add(pair)
            cards.append((day, key, path.stem, title, author, state, item))
    return sorted(cards, reverse=True), labels

def render(cards, labels):
    count = Counter(c[2] for c in cards)
    states = Counter(c[5] for c in cards)
    lines = ["# Founding catalogue · podcast findings and research follow-ups", "",
             "**[Ongoing updates and owner contributions](../updates/README.md)** join this collection in the search tool. The table below covers the initial review.", "",
             f"{len(cards)} distinct claims and test ideas. Several may come from one conversation. " +
             " · ".join(f"{name} {n}" for name,n in sorted(states.items())) + ".", "",
             "Start with a decision below or search this page by speaker. Every ID links to the source, its limits and a proposed test. See [scope and evidence rules](../METHOD.md) for gaps, dates and corrections.", "",
             "| Question area | Findings |", "| --- | ---: |"]
    for topic, label in labels.items():
        lines.append(f"| [{label}]({topic}.md) | {count[topic]} |")
    month = None
    for day, key, topic, title, author, state, item in cards:
        if day[:7] != month:
            month = day[:7]
            lines += ["", f"## {month}", "", "| Date | Finding | Speaker or source | Kind |", "| --- | --- | --- | --- |"]
        kind = item.splitlines()[5].split(" · ")[0]
        flag = "" if state == "Source checked" else f" · **{state}**"
        lines.append(f"| {day} | [{key} · {title}]({topic}.md#{key.lower()}){flag} | {author} | {kind} |")
    return "\n".join(lines) + "\n"

streams = {
    "daily": ("B", "Daily briefing", "%Y-%m-%d"),
    "podcasts": ("D", "Podcast findings", "%Y-%m-%d-%H%M"),
    "harness": ("H", "Harness briefing", "%Y-%m-%d"),
    "contributions": ("C", "Owner contributions", "%Y-%m-%d"),
}
statuses = {"Question", "Proposal", "Requirement", "Decision", "Correction", "Observation", "Hypothesis"}

def read_update(path, topics):
    prefix, title, fmt = streams[path.parent.name]
    stamp = datetime.strptime(path.stem, fmt)
    if stamp.strftime(fmt) != path.stem: raise ValueError(f"Invalid update date in {path}")
    if prefix == "H" and stamp.weekday() != 4: raise ValueError(f"Expected a Friday in {path}")
    if prefix == "D" and stamp.minute: raise ValueError(f"Expected a UTC hour in {path}")
    day = stamp.date().isoformat()
    header, *items = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
    if header.strip() != f"# {title} · {day}" or not items: raise ValueError(f"Invalid header or empty update in {path}")
    fields = ("Status","Contribution","Evaluation") if prefix == "C" else ("Source","Finding","Limit","Test")
    for i, item in enumerate(items, 1):
        key = f"{prefix}{path.stem.replace('-','')}-{i:02d}"
        heading, *body = re.split(r"\n\s*\n", item.strip())
        parts = heading.split(" · ", 2)
        if len(parts) != 3 or parts[0] != key or parts[1] not in topics or not parts[2].strip() or "\n" in heading:
            raise ValueError(f"Expected {key}, topic and title in {path}")
        if len(body) != len(fields): raise ValueError(f"Check fields in {key}")
        values = {}
        for field, paragraph in zip(fields, body):
            label = f"**{field}** — "
            if not paragraph.startswith(label) or not paragraph[len(label):].strip():
                raise ValueError(f"Check {field} in {key}")
            values[field] = paragraph[len(label):].strip()
        if prefix == "C":
            if values["Status"] not in statuses: raise ValueError(f"Unknown owner status in {key}")
        elif not any(url.startswith("https://") for url in link.findall(values["Source"])):
            raise ValueError(f"Public source needed in {key}")
        elif not re.search(r"\b(?:19|20)\d{2}\b", link.sub("", values["Source"])):
            raise ValueError(f"Include the source year outside links in {key}")
        yield (day, key, parts[1], parts[2], title, values.get("Status","Finding"), item), values.get("Contribution") or values["Finding"]

def normalized(text):
    return " ".join(text.casefold().split())

def updates(topics, cards=()):
    rows = []
    seen = {normalized(record.fullmatch(card[-1].strip()).group(8)):card[1] for card in cards}
    for path in (root / "updates").rglob("*.md"):
        if path.name != "README.md" and (path.parent.parent != root / "updates" or path.parent.name not in streams):
            raise ValueError(f"Unknown stream in {path}")
    for name in streams:
        for path in sorted((root / "updates" / name).glob("*.md")):
            if path.name == "README.md": continue
            for row, claim in read_update(path, topics):
                value = normalized(claim)
                if value in seen: raise ValueError(f"Repeated text in {row[1]} and {seen[value]}")
                seen[value] = row[1]
                rows.append(row)
    return sorted(rows, reverse=True)

def decisions(rows):
    sources = {row[1]:row for row in rows}
    sections = re.split(r"^## ",(root / "DECISIONS.md").read_text(encoding="utf-8"),flags=re.M)[1:]
    assigned, entries = set(), {}
    for section in sections:
        heading,*body = re.split(r"\n\s*\n",section.strip())
        ident,sep,title = heading.partition(" · ")
        if not re.fullmatch(r"A\d{2,}",ident) or ident in entries or not sep or not title:
            raise ValueError(f"Bad or repeated decision ID in {heading}")
        fields = [re.fullmatch(r"\*\*(.+?)\*\* — (.+)",p) for p in body]
        if len(fields)!=4 or not all(fields):
            raise ValueError(f"Expected four decision fields in {ident}")
        labels = [f[1] for f in fields]
        stage = labels[1]
        if labels!=["Inputs",stage,"Observed","Revisit"] or stage not in ("Local practice","Trial","Waiting","Retired"):
            raise ValueError(f"Check decision fields in {ident}")
        refs = re.findall(r"\[([^]]+)\]\(([^)]+)\)",fields[0][2])
        if not refs:
            raise ValueError(f"Missing inputs for {ident}")
        for key,target in refs:
            if key not in sources or "#" not in target or target.split("#")[-1].split("--")[0]!=key.lower():
                raise ValueError(f"Check source {key} in {ident}")
            assigned.add(key)
        entries[ident] = (title,stage,section.strip())
    if not entries:
        raise ValueError("Missing decision register")
    return entries,sorted(key for key in sources if key.startswith("C") and key not in assigned)

def public_link(parts):
    host = (parts.hostname or "").rstrip(".")
    if parts.scheme != "https" or not host or parts.username is not None: return False
    if host == "chatgpt.com" or host.endswith((".chatgpt.com",".internal",".local",".localhost")): return False
    if any(k.casefold() in {"access_token","api_key","token","signature","x-amz-signature","sig"}
           for k,v in parse_qsl(parts.query)): return False
    try:
        addr = ip_address(host)
    except ValueError:
        return "." in host and all(re.fullmatch(r"[A-Za-z0-9-]+",s) for s in host.split("."))
    return addr.is_global and not addr.is_multicast

def validate():
    pages = {p:p.read_text(encoding="utf-8") for p in root.rglob("*.md") if ".git" not in p.parts}
    external = set()
    for path, body in pages.items():
        if re.search(r"(?i)chatgpt\.com/(?:c|share|library)\b|/workspace/|libfile[_-]|\bautomation_[0-9a-f]{32}\b|\b(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_]{12,}", unquote(body)):
            raise ValueError(f"Possible private content in {path.name}")
        for target in link.findall(body):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                if not public_link(parts):
                    raise ValueError(f"Review external link in {path.name}")
                external.add(target)
                continue
            dest = (path.parent / parts.path).resolve() if parts.path else path
            if not dest.is_relative_to(root) or not dest.is_file():
                raise ValueError(f"Missing target in {path.name}: {target}")
            if parts.fragment:
                headings = re.findall(r"^#+ (.*)$",pages.get(dest,""),flags=re.M)
                anchors = {re.sub(r"[^\w -]","",h.lower()).replace(" ","-") for h in headings}
                if parts.fragment not in anchors: raise ValueError(f"Missing anchor in {path.name}: {target}")
    print(f"{len(pages)} pages, {len(external)} distinct external links (syntax only)")

def main():
    parser = argparse.ArgumentParser(description="Search AOPS findings or rebuild and check the catalogue.")
    parser.add_argument("terms",nargs="*")
    parser.add_argument("--topic")
    parser.add_argument("--stream", choices=sorted(streams))
    parser.add_argument("--decisions",action="store_true",help="Search operating decisions and show unassigned owner inputs")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.decisions and (args.stream or args.topic):
        parser.error("Use --decisions separately from --stream and --topic")
    cards, labels = collect()
    recent = updates(labels, cards)
    if args.topic and args.topic not in labels: parser.error("Use one of " + ", ".join(labels))
    if args.build: index.write_text(render(cards,labels),encoding="utf-8")
    if args.check or args.decisions:
        entries,pending = decisions(cards+recent)
        print(f"{len(entries)} decisions, unassigned owner inputs: {', '.join(pending) or 'none'}")
    if args.check:
        if index.read_text(encoding="utf-8") != render(cards,labels):
            raise SystemExit("Index stale. Run python3 kb.py --build")
        validate()
        print(f"{len(cards)} initial findings across {len(labels)} topics, {len(recent)} update entries")
        for name,(prefix,_,_) in streams.items():
            days = [r[0] for r in recent if r[1].startswith(prefix)]
            print(f"{name}: records={len(days)} dates={len(set(days))} latest={max(days,default='none')}")
        slots = {r[1][1:13] for r in recent if r[1].startswith("D")}
        print(f"Podcast UTC slots with entries: {len(slots)}, latest={max(slots,default='none')}")
    if args.decisions:
        for ident,(title,stage,section) in entries.items():
            if all(t.casefold() in section.casefold() for t in args.terms):
                print("## "+section+"\n" if args.full else f"{ident} | {stage} | {title}")
        return
    if args.terms or args.topic or args.stream or not (args.check or args.build):
        for day, key, topic, title, author, state, item in sorted(cards+recent, reverse=True):
            if args.stream and not key.startswith(streams[args.stream][0]): continue
            if args.topic and args.topic != topic: continue
            if all(t.casefold() in (topic+" "+item).casefold() for t in args.terms):
                print("## "+item.strip()+"\n" if args.full else f"{key} {day} {topic} | {title} | {author} | {state}")

if __name__ == "__main__": main()

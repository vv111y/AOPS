import argparse
from collections import Counter
from datetime import date
from pathlib import Path
import re
from urllib.parse import urlsplit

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
    lines = ["# Podcast findings and research follow-ups", "",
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

def validate():
    pages = {p:p.read_text(encoding="utf-8") for p in root.rglob("*.md") if ".git" not in p.parts}
    external = set()
    for path, body in pages.items():
        for target in link.findall(body):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                if parts.scheme != "https" or not parts.hostname or parts.username or parts.hostname == "chatgpt.com":
                    raise ValueError(f"Review external link in {path.name}: {target}")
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
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cards, labels = collect()
    if args.topic and args.topic not in labels: parser.error("Use one of " + ", ".join(labels))
    if args.build: index.write_text(render(cards,labels),encoding="utf-8")
    if args.check:
        if index.read_text(encoding="utf-8") != render(cards,labels):
            raise SystemExit("Index stale. Run python3 kb.py --build")
        validate()
        print(f"{len(cards)} findings across {len(labels)} topics")
    if args.terms or args.topic or not (args.check or args.build):
        for day, key, topic, title, author, state, item in cards:
            if args.topic and args.topic != topic: continue
            if all(t.casefold() in (topic+" "+item).casefold() for t in args.terms):
                print("## "+item.strip()+"\n" if args.full else f"{key} {day} {topic} | {title} | {author} | {state}")

if __name__ == "__main__": main()

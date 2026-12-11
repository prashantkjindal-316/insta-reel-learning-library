"""Save the AI/tech reel list shown in a Claude Code session transcript to data/reels_ai_tech.csv.

Chrome blocked a second file download, so the list was read off the page; this
copies those rows from the local transcript instead of retyping them.
Usage: python3 -I tools/save_reels.py <transcript.jsonl>
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROW = re.compile(r"^([A-Za-z0-9_-]{11})\|([rp])\|([A-Za-z+]+)\|(\d{4}-\d{2}-\d{2})\|([\w.]*)\|(.*)$")
WHO = {"S": "Self", "Sw": "Swapnil Dwivedi", "Ga": "Gautam Kaushal", "Ab": "Abhishek Mishra",
       "AbG": "Group with Abhishek Mishra", "SwO": "Swapnil Ojha"}


def texts(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from texts(v)
    elif isinstance(node, list):
        for v in node:
            yield from texts(v)


def main():
    rows = {}
    for line in open(sys.argv[1], encoding="utf-8"):
        if "Source element: <article>" not in line:
            continue
        for text in texts(json.loads(line)):
            if "Source element: <article>" not in text:
                continue
            for raw in text.splitlines():
                m = ROW.match(raw.strip())
                if m:
                    code, kind, who, date, author, caption = m.groups()
                    path = "p" if kind == "p" else "reel"
                    rows[code] = {
                        "date": date, "author": author,
                        "sent_to": "; ".join(WHO.get(w, w) for w in who.split("+")),
                        "url": f"https://www.instagram.com/{path}/{code}/", "caption_start": caption.strip()}
    out = ROOT / "data/reels_ai_tech.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date", "author", "sent_to", "url", "caption_start"])
        w.writeheader()
        w.writerows(sorted(rows.values(), key=lambda r: r["date"], reverse=True))
    print(len(rows), "rows ->", out)


if __name__ == "__main__":
    main()

"""Rebuild the files the plugin carries. Run after build_library.py:  python3 -I tools/build_plugin.py"""
import csv
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "plugin"
RAW = "https://github.com/prashantkjindal-316/insta-reel-learning-library/blob/main/"


def clean(text, size):
    return " ".join(str(text).split())[:size]


def description(path):
    head = path.read_text(encoding="utf-8", errors="replace").split("\n---", 1)[0]
    match = re.search(r"^description:\s*(.*?)(?=^\S[\w-]*:|\Z)", head, re.S | re.M)
    return re.sub(r"^[>|][+-]?\s*", "", match.group(1).strip()).strip("\"' ") if match else ""


def build():
    rows, seen = [], set()
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        seen.add(path.parent.name)
        rows.append((path.parent.name, "here", clean(description(path), 400), ""))
    for r in csv.DictReader((ROOT / "skill-library/INDEX.csv").open()):
        if r["skill"] not in seen:
            seen.add(r["skill"])
            rows.append((clean(r["skill"], 80), r["repository"], clean(r["what it does"], 260), ""))
    reels = [(re.search(r"/(?:p|reel)/([\w-]+)/", r["Reel link"]).group(1), r["Reel link"],
              clean(f"{r['Title']}. {r['What it covers']}", 420), clean(r["Evidence"], 60) or "not checked")
             for r in csv.DictReader((ROOT / "library/reels.csv").open())]
    (OUT / "data").mkdir(parents=True, exist_ok=True)
    for name, data in (("skills.tsv", rows), ("reels.tsv", reels)):
        (OUT / "data" / name).write_text("".join("\t".join(r) + "\n" for r in data), encoding="utf-8")
    shutil.rmtree(OUT / "guides", ignore_errors=True)
    (OUT / "guides").mkdir()
    for path in (ROOT / "guides").glob("*.md"):
        text = re.sub(r"\]\(\.\./([^)]+)\)", lambda m: f"]({RAW}{m.group(1)})", path.read_text())
        (OUT / "guides" / path.name).write_text(text)
    return len(rows), len(reels)


if __name__ == "__main__":
    print("skills %d, reels %d" % build())

"""Run: python3 tools/tests/test_guides.py    Checks every link, skill name and count in guides/."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
codes = {line.split()[0] for line in (ROOT / "data/self_reel_codes.txt").read_text().splitlines() if line.strip()}
reels = list(csv.DictReader((ROOT / "library/reels.csv").open()))
skills = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
count = {k: sum(k in r["Evidence"] for r in reels) for k in ("Shown working", "Creator's claim", "Link locked", "Promotion")}
BANNED = re.compile(r"\b(leverage|seamless\w*|embod\w+|foster\w*|pivotal|transformative|landscape|thrilled|delighted|cutting edge|"
                    r"game changer|touch base|circle back|synergy|robust|holistic|testament|navigate|elevate|unlock\w*|"
                    r"resonate\w*|spearhead\w*|passionate|dynamic|magnitude|envisage|exigent)\b", re.I)
problems = []


def bad(path, text):
    problems.append(f"{path.name}: {text}")


files = sorted((ROOT / "guides").glob("*.md"))
for path in files:
    text = path.read_text()
    for link in re.findall(r"\]\(([^)]+)\)", text):
        reel = re.search(r"instagram\.com/(?:p|reel)/([\w-]+)/", link)
        if reel and reel.group(1) not in codes:
            bad(path, f"reel {reel.group(1)} is not in the library")
        if not link.startswith("http") and not (path.parent / link).exists():
            bad(path, f"broken link {link}")
    for name in re.findall(r"`((?:skills|library|tools|business|data)/[\w./-]*)`", text):
        if not (ROOT / name).exists():
            bad(path, f"no such file {name}")
    for line in re.findall(r"^Skills here that fit: (.*)$", text, re.M):
        for name in re.findall(r"`([^`]+)`", line):
            if name not in skills:
                bad(path, f"no such skill {name}")
    if re.search(r"[\u2013\u2014]|\w - \w", text):
        bad(path, "a dash used as punctuation")
    if BANNED.search(text):
        bad(path, f"a word Prashant never uses: {BANNED.search(text).group(0)}")
    if re.search(r"\{[A-Z]+\}|[\w.]+@[\w.]+\.\w+", text):
        bad(path, "a leftover placeholder or an email address")
    if text.count("```") % 2:
        bad(path, "a code block that is not closed")

readme = (ROOT / "guides/README.md").read_text()
for number in (len(reels), *count.values()):
    if not re.search(rf"\b{number}\b", readme):
        bad(ROOT / "guides/README.md", f"counts are old, expected {number}")
for path in files:
    if path.name != "README.md" and f"({path.name})" not in readme:
        bad(path, "not listed in guides/README.md")
print("\n".join(problems) or f"all passed: {len(files)} guides, {len(reels)} reels")
sys.exit(bool(problems))

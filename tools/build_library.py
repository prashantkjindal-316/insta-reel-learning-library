#!/usr/bin/env python3
"""Build the shareable library workbook and CSVs from the reel notes and collected links.

Usage:  python3 tools/build_library.py [--check-links]
Input:  data/reel_notes.txt   code|topic|title|what it covers|Tool<url>; Tool|flags|command or prompt
        data/tool_info.txt    Tool|url|what it is            (optional, one per line)
        data/data_log.csv, data/guides_extra.csv, data/self_reel_codes.txt, .tmp/reels/*/watched.json
Output: library/AI-Tech-Library.xlsx and library/*.csv
No chat names, private notes or transcripts are written, so the files are safe to share.
Works from a plain clone too: creators, lengths, link checks and repository facts that only the
Mac can produce are kept from the CSVs already in library/ when the local files are missing.
"""
import csv
import json
import re
import site
import subprocess
import sys
import zipfile
from collections import OrderedDict
from pathlib import Path

sys.path.append(site.getusersitepackages())  # so `python3 -I` still finds openpyxl installed with --user

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "library"
TOPICS = {
    "cc": "Claude Code & skills", "ag": "AI agents", "llm": "LLM engineering, RAG & evals",
    "web": "Web design & 3D", "app": "App building & vibe coding", "media": "Video, image & voice",
    "auto": "Automation & workflows", "job": "Job search & career", "mkt": "Marketing & content",
    "learn": "Courses & learning", "dev": "Developer tools & GitHub", "fin": "Finance & trading",
    "hw": "Hardware & devices", "data": "Data & analytics", "tools": "AI tools & apps", "other": "Other tech",
}
FLAGS = {
    "ok": "Shown working on screen", "claim": "Creator's claim, not tested", "promo": "Promotion or advert",
    "gated": "Link locked behind a comment", "duplicate": "Repeat of another reel",
    "caption": "Judged from caption only (video not available)",
}


def lines(path):
    if not path.exists():
        return []
    return [x for x in path.read_text().splitlines() if x.strip() and not x.startswith("#")]


def is_command(text):
    return bool(re.match(r"\W*(npx|npm|npm i|uvx|uv|curl|brew|pip|skillspector|/plugin|hermes|Quick start|client\.|https?://)\b", text))


def split_tools(text):
    found = []
    for item in filter(None, (t.strip() for t in text.split(";"))):
        match = re.match(r"(.*?)\s*<(.+?)>$", item)
        name, url = (match.group(1), match.group(2)) if match else (item, "")
        if url and not url.startswith("http"):
            url = "https://" + url
        found.append((name.strip(), url.strip()))
    return found


KEY = re.compile(r"claude|skill|plug-?in|mcp|connector|animat|motion|hyperframes|remotion|three\.?js|3d", re.I)


def old_rows(name, key):
    """Rows of a CSV we built earlier, so a rebuild on another machine loses nothing."""
    path = OUT / name
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        return {row[key]: row for row in csv.DictReader(handle)}


def is_claude_or_animation(reel):
    return (reel["topic"] == TOPICS["cc"] or bool(KEY.search(reel["title"]))
            or (reel["topic"] in (TOPICS["web"], TOPICS["media"]) and bool(KEY.search(reel["covers"]))))


def load_reels():
    meta = {}
    for line in lines(DATA / "self_reel_codes.txt"):
        code, kind, date = line.split()[:3]
        meta[code] = (kind, date)
    before = old_rows("reels.csv", "Reel link")
    reels, skipped = [], {}
    for line in lines(DATA / "reel_notes.txt"):
        f = [x.strip() for x in line.split("|")]
        code = f[0]
        if code not in meta:
            continue
        if f[1] == "skip":
            skipped[code] = (meta[code], f[2] if len(f) > 2 else "")
            continue
        f += [""] * (7 - len(f))
        kind, date = meta[code]
        url = f"https://www.instagram.com/{'p' if kind == 'p' else 'reel'}/{code}/"
        author, seconds = before.get(url, {}).get("Creator", ""), before.get(url, {}).get("Length (s)", "")
        seconds = int(seconds) if str(seconds).isdigit() else seconds
        for name in ("watched.json", "post.json"):
            path = ROOT / ".tmp/reels" / code / name
            if path.exists():
                data = json.loads(path.read_text())
                author = data.get("author", "") or author
                seconds = round(sum(p.get("duration", 0) for p in data.get("parts", []))) or seconds
                break
        reels.append({
            "code": code, "date": date, "topic": TOPICS[f[1]], "title": f[2], "covers": f[3],
            "tools": split_tools(f[4]), "flags": ", ".join(FLAGS[x.strip()] for x in f[5].split(",") if x.strip()),
            "howto": f[6], "author": author, "seconds": seconds,
            "url": url,
        })
    reels.sort(key=lambda r: r["date"], reverse=True)
    return reels, skipped


def load_tools(reels):
    info = {}
    for line in lines(DATA / "tool_info.txt"):
        name, url, what = ([x.strip() for x in line.split("|")] + ["", ""])[:3]
        info[name.lower()] = (name, url, what)
    tools = OrderedDict()
    for reel in reels:
        for name, url in reel["tools"]:
            if name == "Guide" and url:  # many reels link "a guide"; keep each one apart
                name = f"Guide: {reel['title']}"
            key = name.lower()
            entry = tools.setdefault(key, {"name": name, "url": "", "topics": [], "reels": [], "what": ""})
            entry["url"] = entry["url"] or url
            if reel["topic"] not in entry["topics"]:
                entry["topics"].append(reel["topic"])
            if reel["url"] not in entry["reels"]:
                entry["reels"].append(reel["url"])
    for key, entry in tools.items():
        if key in info:
            entry["name"], url, entry["what"] = info[key]
            entry["url"] = url or entry["url"]
    return sorted(tools.values(), key=lambda t: (-len(t["reels"]), t["name"].lower()))


# Repositories that moved. The old link still appears in the reel notes.
MOVED = {
    "diegosouzapw/omniroute": "cheaper-inference/OmniRoute", "ethanplusai/harvey": "ethanplusai/sellbird",
    "ahujasid/blender-mcp": "ahujasid/mcp-for-blender", "jfarcand/iphone-mirroir-mcp": "jfarcand/mirroir-mcp",
    "explodinggradients/ragas": "vibrantlabsai/ragas", "webadderall/recordly": "webadderallorg/Recordly",
    "deepbeepmeep/wan2gp": "deepbeepmeep/WanGP",
}
REPO = re.compile(r"https?://github\.com/([\w.-]+/[\w.-]+?)/?$")


def details_from_library():
    """Link checks and repository facts from the last build, in the shape verify_links.py writes."""
    repos = {link.lower(): row for link, row in old_rows("github-repos.csv", "Link").items()}
    found = {}
    checked = {r["Link"]: (r["Link check"], r["Page title when checked"])
               for r in old_rows("tools-links.csv", "Tool").values() if r["Link"]}
    for url in [*checked, *(row["Link"] for row in repos.values()), "https://github.com/deepbeepmeep/Wan2GP"]:
        status, title = checked.get(url, ("", ""))
        entry = found[url] = {"url": url, "status": status, "title": title}
        match = REPO.match(url)
        if not match:
            continue
        real = MOVED.get(match.group(1).lower(), match.group(1))
        row = repos.get(f"https://github.com/{real}".lower())
        if row:
            stars = row["Stars (30 Nov 2026)"]
            entry.update(real=row["Repository"], licence=row["Licence"], pushed=row["Last update"],
                         stars=int(stars) if stars.isdigit() else stars, archived=row["State"] == "Archived")
    return found


def label(status):
    if status in ("Opens", "200", "302"):
        return "Opens"
    if status in ("401", "403", "429"):
        return "Site blocks automatic checks"
    if status in ("Site blocks automatic checks", "Did not open") or status.startswith("Error "):
        return status  # already a label, kept from the last build
    return {"": "", "000": "Did not open", "Not found": "Not found"}.get(status, f"Error {status}")


def zip_facts(path):
    names = [n.split("/", 1)[-1] for n in zipfile.ZipFile(path).namelist()]
    skills = sum(1 for n in names if n.endswith("SKILL.md"))
    parts = []
    if any(n.endswith(".claude-plugin/marketplace.json") for n in names):
        parts.append("Claude Code plugin marketplace")
    if skills:
        parts.append(f"{skills} SKILL.md file(s)")
    if any(re.search(r"(^|/)(install[^/]*\.(sh|ps1|js|py)|setup\.sh)$", n) for n in names):
        parts.append("has install scripts: read before running")
    if any("/hooks/" in "/" + n for n in names):
        parts.append("has hooks (code that runs automatically)")
    return "; ".join(parts), "marketplace" in " ".join(parts)


def load_repos(tools, details):
    before = old_rows("github-repos.csv", "Repository")
    notes = {}
    for line in lines(DATA / "repo_info.txt"):
        repo, what, local = ([x.strip() for x in line.split("|")] + ["", ""])[:3]
        notes[repo.lower()] = (repo, what, local)
    found = OrderedDict()
    for tool in tools:
        match = REPO.match(tool["url"])
        if match:
            d = details.get(tool["url"], {})
            key = (d.get("real") or match.group(1)).lower()
            entry = found.setdefault(key, (match.group(1), [], d))
            entry[1].extend(u for u in tool["reels"] if u not in entry[1])
    for key, (repo, _, _) in notes.items():
        found.setdefault(key, (repo, [], details.get(f"https://github.com/{repo}", {})))
    rows = []
    for key, (repo, reels, d) in found.items():
        real = d.get("real") or repo
        _, what, local = notes.get(key) or notes.get(repo.lower()) or ("", "", "")
        archive = ROOT / "files/github" / (repo.replace("/", "__") + ".zip")
        if not archive.exists():
            archive = ROOT / "files/github" / (real.replace("/", "__") + ".zip")
        old = before.get(real, {})
        if archive.exists():
            contents, plugin = zip_facts(archive)
        else:
            contents, plugin = old.get("What is inside", ""), bool(old.get("Add in Claude Code"))
        rows.append([real, f"https://github.com/{real}", what, d.get("licence") or ("None stated" if d.get("status") and not old else ""),
                     d.get("stars", ""), d.get("pushed", ""), "Archived" if d.get("archived") else "",
                     local or ("Zip saved, not installed" if archive.exists() else old.get("On this Mac") or "Not downloaded"),
                     contents,
                     f"/plugin marketplace add {real}" if plugin else "", "\n".join(reels[:6])])
    return sorted(rows, key=lambda r: r[0].lower())


def load_guides():
    rows, seen = [], set()
    for path in (DATA / "guides_extra.csv", DATA / "data_log.csv"):
        if not path.exists():
            continue
        for r in csv.DictReader(path.open()):
            if r.get("ai_or_tech", "yes") != "yes" or r["url"] in seen or "mcp_token" in r["url"]:
                continue
            if r.get("shared_by") == "Self chat reels":  # repo zips, already on the GitHub Repos sheet
                continue
            seen.add(r["url"])
            rows.append([r.get("title") or r["url"], r.get("topic", ""), r.get("takeaway", ""), r["url"],
                         r.get("status", ""), r.get("saved_file", "")])
    return rows


def sheet(book, title, header, rows, widths, links=()):
    ws = book.create_sheet(title)
    ws.append(header)
    for row in rows:
        ws.append([("'" + v) if isinstance(v, str) and v.startswith("=") else v for v in row])
    for i, width in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = width
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if cell.column - 1 in links and str(cell.value).startswith("http") and "\n" not in str(cell.value):
                cell.hyperlink = cell.value
                cell.font = Font(color="0563C1", underline="single")
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F3A5F")
        cell.alignment = Alignment(vertical="center")
    ws.freeze_panes = "B2"
    if rows:
        table = Table(displayName=re.sub(r"\W", "", title), ref=ws.dimensions)
        table.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=True)
        ws.add_table(table)
    OUT.mkdir(exist_ok=True)
    with (OUT / (re.sub(r"\W+", "-", title.lower()) + ".csv")).open("w", newline="") as handle:
        csv.writer(handle).writerows([header] + rows)


def main():
    reels, skipped = load_reels()
    tools = load_tools(reels)
    guides = load_guides()
    details_path = DATA / "link_check_details.json"
    if "--check-links" in sys.argv:
        subprocess.run([sys.executable, "-I", str(ROOT / "tools/verify_links.py"), str(ROOT), str(details_path)],
                       check=True)
    details = details_from_library()
    if details_path.exists():
        details.update({d["url"]: d for d in json.loads(details_path.read_text())})
    repos = load_repos(tools, details)

    book = Workbook()
    start = book.active
    start.title = "Start here"
    intro = [
        ["AI & Tech Library"],
        ["Techniques, tools and links collected from saved Instagram reels, guides and repositories."],
        [""],
        [f"Reels: {len(reels)} technical reels and posts, each with what it covers, tools, link and an evidence label."],
        [f"Claude & Animation: the reels about Claude, skills, plugins, connectors and animation."],
        ["Prompts: the prompts and commands from those reels on their own. guides/prompts.md has the best ones, cleaned up."],
        [f"GitHub Repos: {len(repos)} repositories with licence, stars, what is inside and whether a copy is saved."],
        [f"Tools & Links: {len(tools)} tools named in those reels, with links, link check and how often they came up."],
        [f"Guides & Links: {len(guides)} documents, repositories and pages."],
        [""],
        ["How to use: filter the Reels sheet by Topic, or search a tool name. Open the reel link to watch it."],
        ["Summaries are written from speech-to-text, on-screen text and sampled video frames. Speech-to-text can"],
        ["mishear names. Creator claims (income, speed, 'free') are not verified. Check a tool before installing it."],
        ["Reels and tools belong to their creators."],
    ]
    for row in intro:
        start.append(row)
    start.column_dimensions["A"].width = 110
    start["A1"].font = Font(bold=True, size=18)

    header = ["Title", "Topic", "What it covers", "Tools", "Command or prompt", "Evidence", "Reel link",
              "Creator", "Date saved", "Length (s)"]
    widths = [48, 24, 80, 28, 40, 24, 44, 20, 12, 10]

    def reel_row(r):
        return [r["title"], r["topic"], r["covers"], ", ".join(n for n, _ in r["tools"]), r["howto"], r["flags"],
                r["url"], r["author"], r["date"], r["seconds"]]

    sheet(book, "Reels", header, [reel_row(r) for r in reels], widths, links=(6,))
    picked = [r for r in reels if is_claude_or_animation(r)]
    sheet(book, "Claude & Animation", header, [reel_row(r) for r in picked], widths, links=(6,))
    # Prompts and commands on their own, without reposts of the same reel.
    prompts = [r for r in reels if r["howto"] and FLAGS["duplicate"] not in r["flags"]]
    sheet(book, "Prompts", ["Topic", "Kind", "Prompt or command", "From", "Evidence", "Reel link"],
          [[r["topic"], "Command: read it before you run it" if is_command(r["howto"]) else "Prompt or idea",
            r["howto"], r["title"], r["flags"], r["url"]] for r in prompts],
          [24, 22, 100, 50, 24, 44], links=(5,))
    sheet(book, "GitHub Repos", ["Repository", "Link", "What it is", "Licence", "Stars (30 Nov 2026)",
                                 "Last update", "State", "On this Mac", "What is inside", "Add in Claude Code",
                                 "Reel links"], repos, [34, 48, 70, 14, 16, 13, 10, 34, 40, 44, 46], links=(1, 10))
    sheet(book, "Tools & Links", ["Tool", "Link", "What it is", "Times seen", "Topics", "Link check",
                                  "Page title when checked", "Reel links"],
          [[t["name"], t["url"], t["what"], len(t["reels"]), ", ".join(t["topics"]),
            label(details.get(t["url"], {}).get("status", "")) if t["url"] else "No link shown",
            details.get(t["url"], {}).get("title", ""), "\n".join(t["reels"][:6])] for t in tools],
          [28, 46, 70, 11, 34, 22, 46, 46], links=(1, 7))
    sheet(book, "Guides & Links", ["Title", "Topic", "Takeaway", "Link", "Status", "Saved file (local)"],
          guides, [48, 30, 70, 60, 26, 40], links=(3,))
    OUT.mkdir(exist_ok=True)
    book.save(OUT / "AI-Tech-Library.xlsx")
    print(f"reels {len(reels)}, claude/animation {len(picked)}, skipped {len(skipped)}, repos {len(repos)}, tools {len(tools)}, guides {len(guides)}")


if __name__ == "__main__":
    main()

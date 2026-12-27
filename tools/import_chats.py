#!/usr/bin/env python3
"""Find the reels and links in your chats that this library does not have yet.

Usage:  python3 -I tools/import_chats.py FILE [--chat "Name"]... [--write]

FILE can be any one of these:
  1. The zip (or folder) from Instagram: Accounts Centre, Download your information, Messages, JSON.
  2. ig_export_insta_learning.json, made by tools/export_snippet.js.
  3. A plain .txt file with links pasted into it, one or many per line.

Your own chat (the one with only you in it) is always read. Any other chat is read only if you
name it with --chat, and only its links are used. The name stays on your machine.

Without --write it only shows what is new. With --write it adds the new reel codes to
data/self_reel_codes.txt. Everything private goes to .tmp/import/, which git ignores:
  to_review.json   new reels with their creator and public caption, ready for writing notes
  links.txt        new links that are not reels, ready for tools/fetch_new.py

No chat names, message text or file names are ever written into the library.
"""
import argparse
import csv
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, parse_qsl, unquote, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
CODES = ROOT / "data" / "self_reel_codes.txt"
PRIVATE = ROOT / ".tmp" / "import"
REEL = re.compile(r"instagram\.com/(?:[\w.]+/)?(p|reel|reels|tv)/([\w-]{5,})", re.I)
LINK = re.compile(r"https?://[^\s<>\"']+")
TRACKING = re.compile(r"^(utm_|fbclid|gclid|igsh|igshid|si$|mcp_token|token|key$|auth|sig)", re.I)


def fix(text):
    """Instagram's own export stores UTF-8 as if it were Latin-1. Put it right when it is."""
    try:
        return text.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return text


def clean(url):
    """Unwrap Instagram's redirect and drop tracking and anything that looks like a key."""
    url = url.rstrip(").,;]")
    parts = urlsplit(url)
    if parts.hostname and parts.hostname.endswith("l.instagram.com"):
        inner = parse_qs(parts.query).get("u")
        return clean(unquote(inner[0])) if inner else ""
    query = urlencode([(k, v) for k, v in parse_qsl(parts.query) if not TRACKING.match(k)])
    return urlunsplit((parts.scheme, parts.netloc, parts.path, query, ""))


def day(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d")


def official_threads(docs):
    """Threads from Instagram's own export. A long chat is split over several files."""
    threads = {}
    for folder, doc in docs:
        people = [fix(p.get("name", "")) for p in doc.get("participants", [])]
        thread = threads.setdefault(folder, {"title": fix(doc.get("title", "")), "people": people, "items": []})
        for m in doc.get("messages", []):
            share = m.get("share") or {}
            text = " ".join(filter(None, [share.get("link", ""), fix(m.get("content", "") or "")]))
            thread["items"].append({
                "date": day(m.get("timestamp_ms", 0)), "text": text,
                "creator": fix(share.get("original_content_owner", "") or ""),
                "caption": fix(share.get("share_text", "") or ""),
                "files": sum(len(m.get(k, [])) for k in ("photos", "videos", "files", "audio_files")),
            })
    for thread in threads.values():
        thread["self"] = len(set(thread["people"])) == 1
    return list(threads.values())


def snippet_threads(doc):
    def items(messages):
        return [{"date": m["ts"][:10], "text": " ".join([*m.get("links", []), m.get("text", "")]),
                 "creator": "", "caption": m.get("title", ""),
                 "files": int("File" in (m.get("type") or ""))} for m in messages]
    return [{"title": "", "people": [], "self": True, "items": items(doc["self"])}] + [
        {"title": t.get("title") or "", "people": t.get("users") or [], "self": False, "items": items(t["messages"])}
        for t in doc.get("others", [])]


def load(path):
    wanted = re.compile(r"(?:^|/)messages/[^/]+/([^/]+)/message_\d+\.json$")
    if path.is_dir():
        found = [(wanted.search(p.as_posix()), p) for p in sorted(path.rglob("message_*.json"))]
        docs = [(m.group(1), json.loads(p.read_text())) for m, p in found if m]
    elif zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:  # read in place, nothing is unpacked to disk
            names = z.namelist()
            docs = [(m.group(1), json.loads(z.read(n))) for n in names if (m := wanted.search(n))]
            if not docs and any(n.endswith("message_1.html") for n in names):
                sys.exit("This is the HTML version. Ask Instagram for the JSON version and try again.")
    elif path.suffix == ".json":
        doc = json.loads(path.read_text())
        if "self" in doc:
            return snippet_threads(doc)
        docs = [(path.stem, doc)] if "messages" in doc else []
    else:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        return [{"title": "", "people": [], "self": True, "items": [
            {"date": today, "text": line, "creator": "", "caption": "", "files": 0}
            for line in path.read_text().splitlines()]}]
    if not docs:
        sys.exit("No messages found in this file. Pick Messages and JSON when you ask Instagram for the download.")
    return official_threads(docs)


def key(url):
    parts = urlsplit(url)
    return f"{(parts.hostname or '').removeprefix('www.')}{parts.path.rstrip('/')}?{parts.query}".lower()


def main():
    ap = argparse.ArgumentParser(description="Find new reels and links in your chats.")
    ap.add_argument("file", type=Path)
    ap.add_argument("--chat", action="append", default=[], help="also read links from this chat")
    ap.add_argument("--write", action="store_true", help="add the new reel codes to data/")
    args = ap.parse_args()

    threads = load(args.file)
    picked = [t for t in threads if t["self"]]
    for name in args.chat:
        match = [t for t in threads if not t["self"]
                 and name.lower() in " ".join([t["title"], *map(str, t["people"])]).lower()]
        if len(match) != 1:
            sys.exit(f"{len(match)} chats match one of the --chat names. Nothing was written. Use the full name.")
        picked += match
    if not picked:
        sys.exit("I could not find a chat with only you in it. Name the chat with --chat.")

    have = {line.split()[0] for line in CODES.read_text().splitlines() if line.strip()}
    known = set()
    for name in ("data/data_log.csv", "library/guides-links.csv", "library/tools-links.csv"):
        with (ROOT / name).open(newline="") as handle:
            known |= {key(r.get("url") or r.get("Link") or "") for r in csv.DictReader(handle)}

    reels, links, repeats, files = {}, {}, set(), 0
    for thread in picked:
        for item in sorted(thread["items"], key=lambda i: i["date"]):
            files += item["files"]
            for raw in LINK.findall(item["text"]):
                url = clean(raw)
                hit = REEL.search(url)
                if hit:
                    code = hit.group(2)
                    if code in have:
                        repeats.add(code)
                    else:
                        reels.setdefault(code, {
                            "code": code, "kind": "p" if hit.group(1).lower() == "p" else "r", "date": item["date"],
                            "from": "me" if thread["self"] else "chat", "creator": item["creator"],
                            "caption": item["caption"], "url": url})
                elif url and key(url) not in known:
                    links.setdefault(key(url), url)

    print(f"Chats read: {len(picked)} of {len(threads)}. Already in the library: {len(repeats)} reels.")
    print(f"New reels: {len(reels)}. New links: {len(links)}. Files or photos to look at by hand: {files}.")
    for r in reels.values():
        print(f"  {r['date']}  {r['url'].split('?')[0]}")
    if not args.write:
        print("Nothing written. Add --write when this looks right.")
        return
    PRIVATE.mkdir(parents=True, exist_ok=True)
    (PRIVATE / "to_review.json").write_text(json.dumps(list(reels.values()), indent=1, ensure_ascii=False))
    (PRIVATE / "links.txt").write_text("".join(u + "\n" for u in links.values()))
    if reels:
        text = CODES.read_text().rstrip("\n") + "\n"
        CODES.write_text(text + "".join(f"{r['code']} {r['kind']} {r['date']} {r['from']}\n" for r in reels.values()))
    print("Codes added. Next: read .tmp/import/to_review.json, write notes with tools/add_notes.py, then")
    print("run tools/build_library.py. guides/adding-new-reels.md has every step.")


if __name__ == "__main__":
    main()

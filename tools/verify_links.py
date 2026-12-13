#!/usr/bin/env python3
"""Check every tool link in the reel notes; GitHub repos are looked up with gh.

Usage: python3 -I tools/verify_links.py <project root> data/link_check_details.json
"""
import re, json, subprocess, sys, html
from concurrent.futures import ThreadPoolExecutor
root, out = sys.argv[1], sys.argv[2]
tools = {}
for r in (l.split("|") for l in open(root+"/data/reel_notes.txt").read().split("\n")):
    if len(r) < 5 or r[1] == "skip": continue
    for t in r[4].split(";"):
        m = re.match(r"\s*(.*?)\s*<(.+?)>\s*$", t)
        if m:
            u = m.group(2) if m.group(2).startswith("http") else "https://"+m.group(2)
            tools.setdefault(u, m.group(1))
from pathlib import Path
info = Path(root, "data/repo_info.txt")
listed = {u.rstrip("/").lower() for u in tools}
for line in (info.read_text().splitlines() if info.exists() else []):
    if line.strip() and not line.startswith("#"):
        repo = line.split("|")[0].strip()
        if f"https://github.com/{repo}".lower() not in listed:
            tools[f"https://github.com/{repo}"] = repo
def repo_of(u):
    m = re.match(r"https?://github\.com/([\w.-]+)/([\w.-]+?)/?$", u)
    return f"{m.group(1)}/{m.group(2)}" if m else None
def one(item):
    u, name = item
    rec = {"name": name, "url": u}
    repo = repo_of(u)
    if repo:
        p = subprocess.run(["gh","api",f"repos/{repo}"],capture_output=True,text=True,timeout=40)
        if p.returncode == 0:
            d = json.loads(p.stdout)
            rec.update(status="Opens", real=d["full_name"], stars=d["stargazers_count"], licence=(d.get("license") or {}).get("spdx_id"), pushed=d["pushed_at"][:10], archived=d["archived"], desc=(d.get("description") or "")[:160])
        else:
            rec.update(status="Not found" if "404" in p.stderr+p.stdout else "api error", desc=(p.stderr or "")[:100])
        return rec
    p = subprocess.run(["curl","-s","-L","--compressed","--max-time","20","--proto","=http,https","--proto-redir","=http,https","--max-filesize","4000000","-A","Mozilla/5.0 (link check)","-w","\n__%{http_code} %{url_effective}",u],capture_output=True,timeout=30)
    body = p.stdout.decode("utf-8","replace")
    body, _, tail = body.rpartition("\n__")
    code, _, final = tail.partition(" ")
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S|re.I)
    d = re.search(r'<meta[^>]+(?:name|property)=["\'](?:og:)?description["\'][^>]+content=["\']([^"\']{0,200})', body, re.I)
    rec.update(status=code, final=final[:120], title=" ".join(html.unescape(t.group(1)).split())[:110] if t else "", desc=" ".join(html.unescape(d.group(1)).split())[:140] if d else "")
    return rec
with ThreadPoolExecutor(8) as pool:
    res = list(pool.map(one, sorted(tools.items())))
json.dump(res, open(out,"w"), indent=1)
bad = [r for r in res if r["status"] not in ("Opens","200")]
print("checked", len(res), "not clean", len(bad))
print("--- NOT CLEAN")
for r in bad: print(r["status"], "|", r["name"], "|", r["url"], "|", r.get("title","")[:50])
print("--- GITHUB")
for r in res:
    if r.get("real"): print(r["name"], "|", r["real"], "|", r["stars"], r["licence"], r["pushed"], "ARCHIVED" if r["archived"] else "", "|", r["desc"][:90])

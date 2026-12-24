#!/usr/bin/env python3
"""Flag reels that beat their own creator's median plays. Local only, no network.

Input CSV columns: creator,url,date (YYYY-MM-DD...),plays,pinned,caption
"""
import argparse, csv, sys
from collections import defaultdict
from datetime import date, timedelta
from statistics import median

ap = argparse.ArgumentParser()
ap.add_argument("csv")
ap.add_argument("--out", default="outliers.csv")
ap.add_argument("--days", type=int, default=14)
ap.add_argument("--min-plays", type=int, default=50000)
ap.add_argument("--multiple", type=float, default=3)
ap.add_argument("--always", type=int, default=500000, help="flag at this many plays whatever the multiple")
ap.add_argument("--min-reels", type=int, default=5, help="unpinned reels needed for a usable median")
ap.add_argument("--today", type=date.fromisoformat, default=date.today())
a = ap.parse_args()

by, bad, seen = defaultdict(list), 0, set()
with open(a.csv, newline="", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        try:
            r["plays"] = int(float(r["plays"].replace(",", "")))
            r["day"] = date.fromisoformat(r["date"][:10])
        except (KeyError, ValueError, AttributeError, TypeError):
            bad += 1
            continue
        if r["url"] in seen:
            continue
        seen.add(r["url"])
        r["pin"] = (r.get("pinned") or "").strip().lower() in ("1", "true", "yes")
        by[r["creator"]].append(r)

rows, thin = [], []
for creator, reels in by.items():
    base = [r["plays"] for r in reels if not r["pin"]]
    mid = median(base) if len(base) >= a.min_reels else None
    if mid is None:
        thin.append(creator)
    for r in reels:
        if not a.today - timedelta(days=a.days) <= r["day"] <= a.today:
            continue
        mult = r["plays"] / mid if mid else None
        if r["plays"] >= a.always or (mult and r["plays"] >= a.min_plays and mult >= a.multiple):
            rows.append([creator, r["url"], r["plays"], "" if mid is None else round(mid),
                         "" if mult is None else round(mult, 1), r["day"],
                         ((r.get("caption") or "").strip().splitlines() or [""])[0]])
rows.sort(key=lambda x: (x[4] or 0, x[2]), reverse=True)
with open(a.out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("creator url plays median multiple date caption".split())
    w.writerows(rows)
print(f"{len(rows)} outliers from {len(seen)} reels, {len(by)} creators -> {a.out}")
if thin: print("Too few reels for a median:", ", ".join(thin))
if bad: print(f"Skipped {bad} rows with a missing or invalid date or play count", file=sys.stderr)

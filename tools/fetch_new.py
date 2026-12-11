"""Add a few links to the existing catalog without re-downloading everything.

Usage: python3 -I tools/fetch_new.py "<source>" URL [URL ...]
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_resources import ROOT, clean, gdrive_id, handle  # noqa: E402


def main():
    source, urls = sys.argv[1], sys.argv[2:]
    path = ROOT / "data/catalog.json"
    catalog = json.loads(path.read_text())
    seen = {gdrive_id(r["url"]) or r["url"].rstrip("/").lower(): r for r in catalog}
    for raw in urls:
        url = clean(raw)
        key = (gdrive_id(url) if "google.com" in url else None) or url.rstrip("/").lower()
        if key in seen:
            if source not in seen[key]["from"]:
                seen[key]["from"].append(source)
            print("already have", url)
            continue
        rec = seen[key] = {"url": url, "from": [source], "date": ""}
        try:
            handle(url, rec)
        except Exception as e:  # recorded per link
            rec["status"] = f"error: {e}"
        catalog.append(rec)
        print(rec["status"][:40], url)
    path.write_text(json.dumps(catalog, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Append reel notes from stdin to data/reel_notes.txt, skipping codes already noted.

Usage: python3 -I tools/add_notes.py <<'EOF'
       code|topic|title|what it covers|Tool<url>; Tool2<url>|flags|command or prompt
       code|skip|reason
       EOF
"""
import sys
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "data" / "reel_notes.txt"
have = {line.split("|", 1)[0] for line in path.read_text().splitlines()}
new = []
for row in sys.stdin.read().splitlines():
    if not row.strip() or row.split("|", 1)[0] in have:
        continue
    parts = row.split("|")
    if parts[1] != "skip" and len(parts) != 7:
        sys.exit(f"Nothing written. {parts[0]} has {len(parts) - 1} separators, needs 6.")
    have.add(parts[0])
    new.append(row)
path.write_text(path.read_text().rstrip("\n") + "\n" + "".join(r + "\n" for r in new))
print(f"added {len(new)}, total {len(path.read_text().splitlines())}")

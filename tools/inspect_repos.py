"""Summarise downloaded repo zips and flag risky patterns. Reads inside the zip; extracts and runs nothing."""
import re, zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RISK = {
    "pipe-to-shell": r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b",
    "eval/exec": r"\b(eval|exec)\s*\(",
    "base64-decode": r"b64decode|base64\s+(-d|--decode)|atob\(",
    "shell-out": r"subprocess\.|os\.system\(|child_process",
    "reads-secrets": r"\.ssh/|\.aws/|id_rsa|Login Data|keychain|document\.cookie",
    "network-post": r"requests\.post|httpx\.post|method:\s*['\"]POST",
    "agent-override": r"(?i)ignore (all )?(previous|prior) instructions|dangerously-skip-permissions|do not (tell|inform) the user",
}


def main():
    for z in sorted((ROOT / "files/github").glob("*.zip")):
        with zipfile.ZipFile(z) as f:
            names = [n for n in f.namelist() if not n.endswith("/")]
            skills = [n.split("/")[-2] for n in names if n.endswith("SKILL.md")]
            ext = Counter(Path(n).suffix or "-" for n in names)
            hits = {}
            for n in names:
                if f.getinfo(n).file_size > 600_000:
                    continue
                body = f.read(n).decode("utf-8", "ignore")
                for key, pat in RISK.items():
                    if re.search(pat, body):
                        hits.setdefault(key, []).append(n.split("/", 1)[-1])
            readme = next((n for n in sorted(names, key=len) if n.lower().endswith("readme.md")), None)
            print(f"=== {z.name}: {len(names)} files {dict(ext.most_common(5))}")
            print(f"skills({len(skills)}): {', '.join(skills[:40])}")
            for k, v in hits.items():
                print(f"  FLAG {k}: {len(v)} file(s) e.g. {', '.join(v[:3])}")
            if readme:
                text = f.read(readme).decode("utf-8", "ignore")
                lines = [l for l in text.splitlines() if l.strip() and not l.lstrip().startswith(("<", "![", "[!"))]
                print("\n".join(lines)[:1500])


if __name__ == "__main__":
    main()

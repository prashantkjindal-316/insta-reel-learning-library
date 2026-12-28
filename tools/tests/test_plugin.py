"""Run: python3 tools/tests/test_plugin.py    Checks what the my-library plugin suggests, and that it is up to date."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import build_plugin

CASES = [  # request, words the note must hold
    ("I want to start a youtube channel about indian finance", ["build-a-channel.md", "yt-script"]),
    ("make me a landing page for a dental clinic", ["website.md", "hallmark"]),
    ("I have an idea for an app that reminds kirana owners about udhaar", ["test-an-idea.md", "founder-consumer"]),
    ("write a cold email to a restaurant owner", ["first-client.md", "saad-outreach"]),
    ("review my resume for this job description", ["job-search.md", "private job skills"]),
    ("edit my reels like the ones I sent", ["content-and-reels.md", "edit-my-reels"]),
    ("my tests keep failing with a weird bug", ["systematic-debugging"]),
    ("automate invoice reminders on whatsapp", ["build-an-agent.md"]),
    ("add my recent reels to the instagram learning library", ["adding-new-reels.md"]),
    ("build and launch a web app for coaching centres", ["website.md", "launch-checklist"]),
    ("is this trading bot legit or a scam", ["be-careful.md"]),
    ("how should I learn AI, give me a roadmap", ["learn-ai.md"]),
]
QUIET = ["wait", "yes", "thank you so much", "what is the capital of France", "/clear everything now please", "Merge into main",
         "keep on doing what you were doing. Sorry for interruption.", ""]
problems = []


def hook(folder, raw):
    done = subprocess.run([sys.executable, "-I", str(folder / "scripts/library.py"), "hook"], input=raw, capture_output=True, text=True)
    if done.returncode or done.stderr:
        problems.append(f"hook failed: {done.stderr[-200:]}")
    return done.stdout


with tempfile.TemporaryDirectory() as tmp:
    copy = Path(tmp) / "plugin"  # must work away from the repo, the way it is installed
    shutil.copytree(ROOT / "plugin", copy)
    for text, wanted in CASES:
        note = hook(copy, json.dumps({"prompt": text}))
        problems += [f"{text!r} did not suggest {w}" for w in wanted if w not in note]
        if len(note) > 3000:
            problems.append(f"{text!r} gives a note that is too long: {len(note)}")
    problems += [f"should stay quiet for {t!r}" for t in QUIET if hook(copy, json.dumps({"prompt": t}))]
    if hook(copy, "not json"):
        problems.append("bad input should give nothing")
    bad = subprocess.run([sys.executable, "-I", str(copy / "scripts/library.py"), "get", "../../etc"], capture_output=True, text=True)
    if not bad.returncode:
        problems.append("get accepted a bad name")
    build_plugin.OUT = Path(tmp) / "fresh"
    build_plugin.build()
    for path in sorted(p for d in ("data", "guides") for p in (build_plugin.OUT / d).iterdir()):
        now = ROOT / "plugin" / path.relative_to(build_plugin.OUT)
        if not now.exists() or now.read_bytes() != path.read_bytes():
            problems.append(f"{now.relative_to(ROOT)} is old, run tools/build_plugin.py")
print("\n".join(problems) or f"all passed: {len(CASES)} requests, {len(QUIET)} quiet ones")
sys.exit(bool(problems))

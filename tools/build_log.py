"""Build the data log: one row per collected link, AI/technical ones flagged, with a takeaway.

Usage: python3 -I tools/build_log.py   -> data/data_log.csv
Row numbers below are positions in data/catalog.json (append-only).
"""
import csv, json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TOPICS = {
    "Agents and AI engineering": [7, 8, 9, 98, 99, 131],
    "Claude Code setup, skills, connectors": [19, 29, 30, 31, 32, 34, 38, 39, 40, 41, 44, 90, 104, 106, 111, 112, 113, 114, 115, 117, 118, 119, 124, 126, 127, 129],
    "Web design, 3D, portfolios": [0, 10, 13, 20, 24, 25, 36, 50, 51, 54, 55, 56, 58, 59, 60, 97, 107, 116, 121, 122, 123, 125, 128],
    "Video, voice, content, marketing": [1, 22, 26, 33, 96, 100, 120, 130, 133],
    "Automation and assistants": [11, 12, 16, 27, 28, 42, 43, 57, 80, 95, 101, 102, 103, 109, 132],
    "Job search using AI": [3, 17, 18, 21, 52, 61, 62, 63, 64, 65, 66, 68, 76, 83, 84, 86, 87, 93, 94, 110],
}

NOTES = {
    0: "three.js + Next.js live 3D: one object, one physical verb, canvas fixed under the page, overflow-x clip",
    1: "One-person marketing team page (Spanish) built around AI agents",
    3: "CRM with 6 agents; lead score = fit 35, budget 25, engagement 25, urgency 15; human approval gates",
    7: "6 weeks in order: LLM basics, RAG/context, agents, evals, security/production, proof of work",
    8: "15 portfolio blueprints: eval pipeline, cost router, hybrid RAG, semantic cache, text-to-SQL, agent orchestration",
    9: "Nick Saraev (build with Claude Code), Karpathy (how models work) and two more",
    10: "5 React libraries for motion and polish; two are readable by AI agents",
    11: "One prompt to build a voice assistant on OpenJarvis (ElevenLabs voice, mail, calendar)",
    16: "n8n job-application workflow: scrape, tailor resume, PDF, email; review ToS before using",
    19: "OmniRoute, claude-mem, Headroom, Claude Code Setup, Task Observer; gateways send prompts to third parties",
    20: "Write the offer plainly, give a reference screenshot, use a landing-page-design SKILL.md",
    25: "Write 8 context docs before code (PRD, design, architecture, DB, security, style, tests, AGENTS.md)",
    29: "/arena: sub-agents compete on one task; token heavy",
    30: "11 YouTube skills + 6 Python tools, MIT",
    32: "LinkedIn writing skills that wait for approval before publishing",
    34: "Connectors: Perplexity (paid key), Firecrawl, Playwright, PostHog, Composio",
    39: "12 role SKILL.md files (CEO advisor, research analyst, CRO, UX audit and more); names match installed skills",
    41: "Turns AI-looking UI into designed UI",
    42: "Python + Gemini Jarvis from a third-party repo; review code before running",
    93: "ATS resume prompt, STAR behavioural guide, 19 big-tech questions, story bank",
    94: "19 skills for placements: mock interviews, system design, resume roast, JD match",
    96: "Open-source image/video studio; hosted models need a MuAPI key, local models in desktop app; third-party",
    97: "Paid 3D website kits with source",
    98: "Large agent toolkit (plan, test, implement, review, verify); has hooks and installers, so take parts only",
    99: "Pick one of 7 AI roles, 90-day sprint, finish one deliverable per skill (full text read in email)",
    100: "Five one-prompt builds; reusable loop: make it, run it, look, fix, report; ask before spending or publishing",
    101: 'Ayman guide: set up the open-source JARVIS browser voice assistant as a desktop app',
    102: 'JARVIS stage 1 guide: Claude Code as the brain, browser voice and 3D face; Node 20+, Chrome or Edge, optional ElevenLabs key',
    103: 'JARVIS stage 1 build steps: npm install, npm run setup, npm start, open localhost:5173, allow the microphone',
    104: 'Language tutor as Claude Project instructions or a React artifact (chat, alphabet, vocabulary, translate)',
    106: '11 MIT LinkedIn skills (audit, carousel, comment, DM, humanise, inbox, plan, post, profile, reply, repurpose)',
    107: 'Art director page listing Mac apps (Droppy, Setapp, MacSai, Vorssaint, Craft) and wallpapers; several affiliate links',
    109: 'Browser voice assistant that uses a Claude Code login; can run commands, so read the code before installing',
    110: 'MIT Claude Code job-search framework: drafter plus reviewer agent, ATS text-layer check, parallel posting scorers; read before installing',
    111: 'Skill that pushes a coding agent toward the smallest solution that works. Zip saved, not installed',
    112: 'Set of free Claude skills that test a business idea before launch. Zip saved, not installed',
    113: 'Makes coding agents answer tersely to save tokens; skill plus local proxy. Zip saved, not installed',
    114: 'Security scanner for agent skills; useful before installing any third-party skill. Zip saved, not installed',
    115: 'Engineering practice skills for coding agents. Zip saved, not installed',
    116: 'Community connector that lets a model control Blender (formerly blender-mcp). Zip saved, not installed',
    117: 'Single-file terse-answer skill. Zip saved, not installed',
    118: "Anthropic's public example skills. Zip saved, not installed",
    119: 'Multi-phase security audit skill with independent verification of findings. Zip saved, not installed',
    120: 'Marketing skills: conversion, copy, SEO, analytics and growth. Zip saved, not installed',
    121: 'Design skills for coding agents. Zip saved, not installed',
    122: 'Design engineering and animation skills. animate, animation-performance, review-animations, choreograph installed 30 Nov 2026',
    123: 'Official GSAP animation skills. All 8 skills installed 30 Nov 2026',
    124: "An engineer's everyday agent skills. Zip saved, not installed",
    125: 'Design guidance skill for interfaces across platforms. Zip saved, not installed',
    126: 'Skill that turns a rough idea into a ready prompt for a chosen AI tool. Zip saved, not installed',
    127: 'Planning, testing and review workflow skills for coding agents. Plugin already installed',
    128: 'Skill for interactive isometric illustrations. Zip saved, not installed',
    129: 'Seven resume judges plus fixer, project roast and skill-gap panels as prompts and web pages. Resume panel installed as resume-judge-panel on 30 Nov 2026',
    130: "Faceless cartoon channel with Wan2GP on an NVIDIA GPU and Claude prompts, plus motion graphics for clients. Income figures are the author's claims; ends in a paid toolkit",
    131: 'Six-question form that suggests which three agents a business should build first, with a starter kit after sign-up. Not filled in',
    132: 'Mac face unlock (MIT). Stores your Mac password and types it, and its README says a video of you can fool it. Not installed',
    133: 'Runs open video models on your own PC; the guide expects an NVIDIA GPU. Licence not recognised by GitHub. Not installed',
}


def main():
    catalog = json.loads((ROOT / "data/catalog.json").read_text())
    topic_of = {i: t for t, ids in TOPICS.items() for i in ids}
    out = ROOT / "data/data_log.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ai_or_tech", "topic", "title", "shared_by", "status", "saved_file", "url", "takeaway"])
        rows = []
        for i, r in enumerate(catalog):
            topic = topic_of.get(i)
            rows.append(["yes" if topic else "no (not studied further)", topic or "other",
                         r.get("title") or "", "; ".join(r["from"]), r["status"], r.get("file", ""),
                         r["url"], NOTES.get(i, "")])
        w.writerows(sorted(rows, key=lambda x: (x[0] != "yes", x[1])))
    print(len(rows), "links;", sum(r[0] == "yes" for r in rows), "AI/tech ->", out)

    reels = list(csv.DictReader(open(ROOT / "data/reels_ai_tech.csv", encoding="utf-8")))
    recent = [r for r in reels if r["date"] >= "2026-09-01"]
    print("reels", len(reels), "since 1 Sep", len(recent),
          Counter(n for r in recent for n in r["sent_to"].split("; ")))
    print(Counter(r["author"] for r in reels if r["author"]).most_common(10))


if __name__ == "__main__":
    main()

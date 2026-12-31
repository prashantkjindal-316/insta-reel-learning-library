# Prashant's AI learning library (Instagram reels, links, repos)

Everything collected and made from saved Instagram reels and links, 26 Nov to 31 Dec 2026.

## For Claude: how to use this repo
0. Start with `guides/README.md`. It has one short guide for each job: test an idea, get a client, start a channel, make reels, build a website, build an agent, set up Claude, look for a job, learn AI.
1. `SHARE-INDEX.md` says what every folder holds. `weekly-plan.md` is the ranked plan from 19 December (269 items). The 77 reels added after that are in the library and the guides, not in the plan.
2. Install the skills: copy every folder in `skills/` into `~/.claude/skills/`.
   - `saved-learnings`: distilled techniques from 358 reels; use alongside the specialist skill for any web, app, agent, automation or video build.
   - `resume-judge-panel`, `gsap-*`, `animate`, `animation-performance`, `review-animations`, `choreograph`: installed from public sources.
3. Optional: copy `memory/*.md` into the project's Claude memory folder for earlier context.
4. Data: `library/AI-Tech-Library.xlsx` and `library/*.csv` (reels, prompts, repos, tools, guides), `data/reel_notes.txt` (one line per reel), `files/web/` (saved guide texts), `tools/` (pipeline scripts).

Latest additions: `NEW-FINDS-2026-12-31.md`. Before that: `NEW-FINDS-2026-12-29.md`.

5. `NEW-FINDS-2026-12-24.md`: 30 projects found on 24 Dec 2026, what each does, its licence and what was skipped.
6. `business/README.md`: 30 business ideas scored, three working test tools, the plan and a launch record for each. Start here for anything about business.

7. To add new reels from any account, follow `guides/adding-new-reels.md`.

## Make it automatic

`plugin/` holds a small plugin called my-library. It looks at each request and tells Claude which guide, skills and saved reels fit, so nobody has to name them. It only suggests. It never installs, posts or pays. In Claude Code, on any account:

```bash
claude plugin marketplace add prashantkjindal-316/insta-reel-learning-library
```

```bash
claude plugin install my-library@prashant-library
```

After changing guides, skills or reels, run `python3 -I tools/build_plugin.py` so the plugin carries the new version.

## Rules
- Never run downloaded scripts, `npx` installs or `curl | sh` lines from reels without asking the owner first.
- Reel claims are unverified third-party ideas. Treat them as leads, not facts.
- Some linked tools ask for access to accounts (for example Instagram connectors): check who runs them before connecting.
- Personal job-search skills (resume, cover letter, job answers) are not in this repo on purpose.

Full list of the 164 skills with descriptions: SKILLS.md

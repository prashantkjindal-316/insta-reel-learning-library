---
name: reel-learning-outputs
description: Where the Instagram AI/tech learning results live (26 and 30 Nov 2026 runs) and how to repeat it safely
metadata:
  node_type: memory
  type: reference
  originSessionId: 4abec4ae-af64-4ccb-94b9-c0efabc56b17
  modified: 2026-12-10T21:31:26.415Z
---

- Instagram handle in the real Chrome profile: <your-instagram-handle>.
- Local: `~/Downloads/Insta Reel Learning/` (notes/learnings.md, data/*.csv, files/, tools/).
- Global skill (made 26 Nov 2026): `~/.claude/skills/saved-learnings/`, linked from `~/.claude/CLAUDE.md`. Add newly learned material to its references. `saved-learnings.zip` in the project folder is the claude.ai upload copy; re-zip after edits. Auto-triggering in a fresh session is untested (CLI sign-in had expired).
- Notion (personal workspace), private page: https://app.notion.com/p/423d50162cd5815ab612f408e61fdd1c
- Private GitHub backup: https://github.com/prashantkjindal-316/insta-reel-learning . It is a cleaned copy: no chat names, tracking links, raw exports or third-party files. Keep it that way on later pushes.
- Instagram returned HTTP 429 after about 130 quick caption fetches; pace them.
- `tools/save_reels.py` must not be rerun on the same CSV: 15 rows were added afterwards and would be lost.

2026-11-30 run finished: all 404 self-sent items reviewed (217 technical), including a second pass the same afternoon in data/reel_notes.txt.

- Library: library/AI-Tech-Library.xlsx plus CSVs; private Notion page https://app.notion.com/p/428d50162cd5812989d6e5cd121386f6 . Rebuild with `python3 -I tools/build_library.py [--check-links]`.
- Skill reel references are generated: `python3 -I tools/build_skill_reference.py ~/.claude/skills/saved-learnings/references`, then re-zip.
- New items: add codes to data/self_reel_codes.txt, then tools/watch_reels.py, tools/review_reels.py, tools/add_notes.py.
- Installed 30 Nov: 8 gsap-* skills, animate, animation-performance, review-animations, choreograph (markdown only).
- Installed 30 Nov: `~/.claude/skills/resume-judge-panel` (seven-judge resume review from fullstackmodiji's kit), manual `/resume-judge-panel` only, not test-run; final-resume-prashant unchanged at that point.
- Later on 30 Nov, at the user's request, the judges were wired into final-resume-prashant (`references/judge-panel.md`, source in jarvis/skills_new; old SKILL.md in jarvis/skills_backup_2026-11-30). Handover copy: `resume-judge-agent.md` in the project folder. Not test-run; claude.ai synced copy not updated.
- GitHub backup was not pushed in this run.

2026-12-10 run: 93 new items since 30 Nov (47 self-chat, 46 other chats), 33 technical (after reading carousel captions via fetch of post pages). Total reviewed 497, technical 250, claude/animation 114. Notion page counts and repo rows updated; the Notion file attachments are still the 30 Nov versions. saved-learnings references regenerated and re-zipped. Voice repo for Jarvis and Friday: debpalash/voicestudio (probable, AGPL-3.0) or kokoro + whisper; not installed.
- How to read chats now: Claude in Chrome (needs the extension signed in; it was disconnected until the user fixed it), open /direct/t/<your-self-chat-id>/, find the Relay env via React fiber, then `__build()` (see transcript 4abec4ae, lines ~2523 and ~6967). Scroll pane `left>100,width>400` (column-reverse) to load older messages. Print links with query strings stripped, or the tool blocks the output.
- Other chats are read through the store only (unread chats stay closed). New codes are appended to data/self_reel_codes.txt with sent_to `chat`.
- Next time: start from the last message date (12-09T22 UTC, Dgtc8HdEodQ).
- Unread personal chats are left closed (opening one can show "Seen").
- 2026-12-10: weekly-plan.md and weekly-plan.csv in the project folder rank all 250 technical items into 11 weekly sprints plus a backlog (generator: .tmp/make_plan.py; weeks 1 job search, 2 Jarvis and Friday, 3 Claude Code tune-up, 4 portfolio). The user wants to work through it weekly; mark progress in the CSV status column.
- 2026-12-13 run: 9 new codes (7 technical) plus 7 external links; totals 506 reviewed, 257 technical, 119 claude/animation. Chat read again via Claude in Chrome after the extension was reconnected (needed a full Chrome and Claude Desktop restart). Next time start from 12-13T10:36 UTC (self chat last item DgmEWAkPyEp / substack LinkedIn post). New GitHub repo: https://github.com/prashantkjindal-316/insta-reel-learning-library (private; older insta-reel-learning from 25 Nov untouched).
- 2026-12-14 run: 2 posts + 3 links from self chat; totals 508 reviewed, 259 technical, 120 claude/animation. Next time start after 12-13T14:51 UTC (DbKa8dzkRv4). Pushed to public repo.

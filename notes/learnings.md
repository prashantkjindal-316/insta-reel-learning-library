# What your saved AI and tech material teaches (26 Nov 2026)

This is the diary, oldest first, and its early counts are old. For what to actually do, open `guides/README.md`. Counts today: 581 reels and posts reviewed, 319 technical.

Full lists: `data/data_log.csv` (101 links, 68 AI/tech) and `data/reels_ai_tech.csv` (155 reels and posts).
Reels were judged by caption only; no video was watched. Creator claims below are not verified.

## Update 30 Nov 2026: every reel you sent yourself, watched

All 404 saved reels and posts (as of 30 Nov) were reviewed with speech-to-text, on-screen text, post slides and sampled video frames: 217 technical, 187 not. Three were judged by caption only. This replaces the caption-only limit stated below for your self-chat.

By topic: Job search & career 46, Claude Code & skills 38, Video, image & voice 25, Web design & 3D 22, AI agents 20, Marketing & content 19, Courses & learning 13, AI tools & apps 10, Automation & workflows 7, Developer tools & GitHub 4, App building & vibe coding 4, LLM engineering, RAG & evals 3, Finance & trading 3, Other tech 1, Hardware & devices 1, Data & analytics 1.

- Library to reuse or share: `library/AI-Tech-Library.xlsx`, the CSVs beside it, and the private Notion page https://app.notion.com/p/428d50162cd5812989d6e5cd121386f6
- 15 more repositories saved as zips in `files/github/`. Installed from them: 8 GSAP skills and 4 interface-animation skills. Nothing from the zips was run.
- Claude now reads the reel notes through the `saved-learnings` skill.
- Seven-agent resume review kit (fullstackmodiji, `files/drive/fullstackmodiji-claude-agents.zip`) installed as the `resume-judge-panel` skill. It runs only on `/resume-judge-panel` and has not been test-run.
- Not verified: creator claims, and the safety of linked tools (links were only checked for opening).

## Update 10 Dec 2026: new reels from your self-chat and other chats

93 new reels and posts since 30 Nov (47 from your self-chat, 46 sent in or by other chats) were watched with speech-to-text and on-screen text. 33 were technical, 60 were not (personal, fitness, quotes, entertainment). Total reviewed is now 497 (250 technical). Personal chats were read only for links and not opened.

- New and useful: Obscura (headless browser for agents, Apache-2.0), Hallmark plus four more Claude design plugins, find-skills (Vercel Labs), six animation slash skills, OpenArt connector, the "one agent with playbook, toolbox and proof" method, Claude for Startups programme, CampusX free agentic AI course, a free open-source YouTube studio pipeline, and a second JARVIS reel with live voice.
- Voice for Jarvis and Friday: `debpalash/voicestudio` (local ElevenLabs alternative, AGPL-3.0) is the probable repo of the studio reel; `hexgrad/kokoro` with `openai/whisper` is the lighter local option. Neither is installed.
- Job reels to treat with care: the interview answer overlay (banned by many employers) and tools that guess a hiring manager's email.
- Carousel captions were read from the post pages; only slide text could not be read (the Kunal Shah and ownerarnas carousels, and a community invite).

## The short version

1. **Write context before code.** PRD, design system, architecture, database, security, style, tests and an `AGENTS.md` that points to them (Vibe Coding Blueprint).
2. **Give the agent a way to check itself.** Make a small version, run it, look at the output, fix, then report what was tested. Ask before spending or publishing.
3. **Learn agents in order.** LLM basics, then retrieval, then agents, then evals, then security and production, then proof of work. Build something small each week.
4. **A project beats a certificate.** Two or three deep ones: an eval or regression pipeline, hybrid-search RAG, a text-to-SQL tool with guardrails, an agent with human approval.
5. **Add few tools, for a named problem.** Skill and plugin lists repeat heavily across these reels; install none you cannot say the use of.

## Agents and AI engineering

- Roadmap (Unnati Tripathi), six weeks: foundations, RAG and context engineering, agents, evals, security and production, proof of work.
- 15 project blueprints (same author): model regression detection, LLM cost router, failure forensics, self-healing docs, output arbitration, hybrid RAG, semantic cache, text-to-SQL, prompt versioning, LoRA fine-tuning, LLM gateway, AI feature flags, eval dataset generator, document extraction, agent orchestration.
- CRM with Claude (seb.ai): six agents (organiser, scorer, follow-up writer, deal tracker, meeting assistant, analyst) on Next.js, TypeScript, Tailwind, Prisma; a person approves outgoing actions; data separated per tenant.
- `affaan-m/ECC`: a large harness of agents, skills, rules and hooks built around plan, test, implement, review, verify, remember. Copy individual skills; the full install changes how your agent behaves.
- Seven AI career paths (Abhijay, AI Action Letter 101): data-centre technician, solutions architect, answer-engine optimisation, AI sales, AI product manager, forward-deployed PM, forward-deployed engineer. Pick one, 90 days, ship one deliverable early. Closest to a business and product background: AI PM, forward-deployed PM, AI sales.

## Claude Code, skills and connectors

- Five connectors (PathionAI): Perplexity (paid key), Firecrawl, Playwright, PostHog, Composio.
- Five tools (Abhijay, letter 85): claude-mem (memory), Headroom (compresses logs), Claude Code Setup (recommends automations), Task Observer (improves skills from corrections), OmniRoute (routes to other providers: your prompts leave Anthropic, so keep private work off it).
- Skill packs downloaded: arena (competing sub-agents, token heavy), 11 YouTube skills, 26-entry LinkedIn pack, 19 placement skills (`cracked`), unslop, 12 role skills from Varun Saini. Names matching arena, unslop, the yt-* set and the role skills already show up as installed on this Mac.

## Web design and 3D

- three.js with Next.js, rendered live: one object, one physical action driven by scroll, real-world proportions, a fixed canvas under normal HTML, `overflow-x: clip`.
- Against generic AI pages (letter 97): state the offer in plain words, show a reference screenshot and say what you like in it, use a design `SKILL.md`, approve the direction before building.
- Libraries and references: 5 React motion libraries (EZYE), threeui, GetLayers, Lumette kits (paid), portfolio sites from Simran Kaur Bal's list.

## Video, voice and content

- HyperFrames (HTML to video), OrionEdits, Higgsfield.
- Fable 5.2 builds (letter 100): Blender film from code, browser shooter, animated app-screen cards, history film, self-portrait. Suggested first try: the app-screen cards, themed as a job tracker.
- `Open-Generative-AI`: open-source image and video studio. Hosted models need a paid third-party key; it advertises no content filters.

## Automation and assistants

- Jarvis, two routes: OpenJarvis with one Claude Code prompt (kitio), or a Python and Gemini repo (dhaibuilds). Both read personal data or run third-party code, so review first.
- n8n job pipeline (letter 22): scrape, tailor, make PDF, email. Check site terms and read every application before it goes out.

## Job search with AI

- Setups that recur: a tracker project with resume-gap check, a morning job briefing, a weekly inbox review judged on reply rate, an interview agent with mock rounds.
- Prompts: ATS resume, top-15 keywords, short follow-up (under 80 words after 10 days), STAR stories, contacting a founder with one useful idea.

## What you send most

Top creators in the AI/tech list: abhijayarora_ (12), opusjake (7), seb.ai (4). Since 1 Sep the list has 102 items: 69 in your self-chat, shared with friends (one reel can go to several people).

Themes seen again and again in reels: Claude skills and plugins, agents as "AI employees", premium and 3D websites, Claude for job hunting, free AI courses and certificates. Many hide the link behind "comment a word"; nothing was commented, so those links are not collected. Trading-bot reels appear too; they are marketing claims, not tested strategies.

## Try next (suggested order)

1. Week 1 of the agents roadmap plus one small build.
2. One portfolio project from the 15: text-to-SQL with guardrails fits a business and data profile and shows evaluation.
3. The context-documents method on that project.


## Not retrieved

- 2 private Google Docs (Varun Saini), a McKinsey page, a few script-only pages and expired or comment-gated trackers.
- Captions for 84 recent reels (Instagram rate limit); 15 of them are listed because of the creator, the other 69 were left out unclassified.
- Abhijay's newsletter web pages are previews; letters 100 and 101 were read in email.

## Update 13 Dec 2026

Read your self-chat from 9 Dec 22:00 UTC and the link messages in other chats (read through the page store only; unread chats were not opened). 9 new reels and posts, 7 links, 7 technical items added. Totals: 506 reviewed, 257 technical, 119 Claude and animation titles.

Useful
- Anthropic free Forward Deployed Engineer path (about 9.5 hours): Claude Platform 101, Claude Code, MCP, delivery methodology. Good proof for AI roles. (Dgzsjl9ybxQ)
- Uber Vibe: one MCP gateway decides who may use which tool; Airflow front-loads queries. Copy the access idea for Friday and Jarvis. (DgzguqBht8a)
- Claude Explore: a gallery of tools people build; use as an idea source. (DgwLyJSTJQh)
- Claude Corps 2027 guide: US work authorisation needed, so probably not open to you, but its two free courses (AI Fluency, Claude 101) are open to anyone.
- AI Action Letter 108: the author says LinkedIn restricts parts of the data export after 20 Dec 2026. Download your LinkedIn data first, then check LinkedIn's own page.
- Harness 2 loop (AriaCodez): run one task four ways, judge blind, keep the best. Google's tool gives agents full internet access: spare machine only.

Careful with
- Claude x Instagram mega prompt: needs the third-party Otto connector with access to your Instagram. Do not connect it without checking who runs it.
- Seven Claude skills reel: the install lines use npx and curl. Read the repos first.
- ULTRON agent map and 500-skills pack: sales pitches, no evidence.

## Update 14 Dec 2026

2 new posts and 3 links from your self-chat since 13 Dec. Totals: 508 reviewed, 259 technical, 120 Claude and animation titles.
- One-person business with Claude (90-day outline, caption only): a checklist, not proof.
- Local AI video on your own PC: needs a strong graphics card; check model licences.
- 80/20 AI newsletter: free daily AI news.
- Careful: Heretic removes safety refusals from local models; Maker School is a paid community with seller claims.

## Update 14 Dec 2026 (second read)

6 more items in your self-chat: two AI Action Letter job-search posts, two free tools by link (Reanimate skill, Phone Harness; not reviewed or installed), a Watering prompt-pack PDF (Three.js film written by Claude), and a paid GTA 6 clipping PDF advert. None was the design, front-end and back-end post; still waiting for it.

## Update 19 Dec 2026

10 new reels and posts and 2 links from your self-chat (13 to 17 Dec). Totals: 521 reviewed, 269 technical, 127 Claude and animation titles.

Useful
- Sumit Pathak 7-day startup validation guide and the Starter Story sheet of 52 AI apps with revenue and tech stacks (saved in files/web).
- ReactDrops: free logo animation with code export (setupsai tip).
- A plain markdown memory folder is the real core of the Claude Code Jarvis memory demos.

Careful with
- Raised Hand MCP reads other people's LinkedIn activity: check terms and permissions first.
- BabyLoveGrowth posts brand mentions on Reddit: risk of bans.
- Lumette, HorizonX and Skool community are paid adverts.

## Update 24 Dec 2026

Read your self-chat in Chrome from 19 to 24 Dec: 16 new reels and posts (12 technical, 4 skipped as entertainment) and 8 new links. Totals: 546 reviewed, 290 technical, 125 Claude and animation titles.

Useful
- Jack Roberts' "8 Claude Code terms" page: which piece to use when (CLAUDE.md, skill, hook, MCP, subagent, plugin). Added to the saved-learnings Claude tooling notes.
- Six-step pitch story (problem, cost, failed fixes, solution, proof, next step), with a kirana udhaar example that fits Stop the scroll pitches.
- Name the website stack up front when building with AI; Razorpay or Cashfree for Indian payments.
- prompt-motion.com: animation examples with their prompts.
- Jarvis building blocks: Silero VAD, Whisper, YOLO, PaddleOCR, Playwright MCP, Home Assistant, Piper, CosyVoice.

Careful with
- "Claude applies to 100 jobs" reel: mass auto-applying breaks site terms and lowers quality; your final-* job skills already do the useful part.
- phone-harness gives an agent full control of a phone; reanimate needs Bun and downloads about 250 MB. Neither installed without your yes.
- Heretic removes AI safety refusals and is archived: skipped.
- Pinokio and Wan2GP need an NVIDIA GPU with 6GB+ VRAM; likely not usable on your Mac.
- Aman Arya's ₹49 clipping PDF and Hedwig's paid plans are adverts.

## Second pass, 24 Dec 2026

- The 40-tool carousel was read slide by slide; its skill packs are in the skill library (446 skills, 42 active).
- Installed and tested locally: Silero VAD, Piper (English and Hindi), PaddleOCR, YOLO, Playwright MCP. One command runs the first four.
- Saved only: CosyVoice, Home Assistant, muse-inference.
- Before selling a product built on them: YOLO is AGPL-3.0 and Piper is GPL-3.0.

## Added 24 Dec 2026: Reel Parasite

- One new share: a reel by Ahmed Alassafi and its guide. 566 reels and posts now noted.
- Saved as the `reel-parasite` skill, in our own words with credit. Idea: a reel matters when it beats its own creator's usual views by 3x or more; take the hook formula, never the words.
- It uses the vidIQ connector, with a local script for the maths. The guide's paid tool, treg, is not installed.
- His cost figure (200 creators for about $1.09) is his own claim and was not tested.

## 25 Dec 2026

- Eight-agent paper-trading guide (seb.ai): the profit claim is unverified by the guide itself. Kept the design ideas only (one job per agent, a veto step, a full log, a baseline comparison) in `saved-learnings`, `ai-agents.md`.
- The six-agent CRM guide was shared again; it matches the copy saved earlier.

## 27 Dec 2026

- No new reels were read. Instagram was not open to this session, so everything up to 25 December is in and nothing after it.
- Ten reels from 25 December had notes but were missing from the library sheet. They are in now.
- 33 lines in `data/self_reel_codes.txt` had lost their date, which made the build crash on a fresh copy. 28 dates were put back from the older sheet. Five skipped reels say `unknown`.
- Made 12 guide files in `guides/`, a prompts sheet, and `tools/import_chats.py`, which finds new reels in an Instagram export.
- A private email section was taken out of this file.

## 28 Dec 2026

- Went back through the saved reels for channels, video, repos and skills. No new reels were read yet.
- Added 11 YouTube channel skills (MIT, scripts read first, they never go online) and 3 working habits skills from superpowers (MIT).
- New guide: `guides/build-a-channel.md`.
- Filled in licence, last update and contents for 44 repos that were blank or thin. Read from each repo, nothing was installed.
- New `plugin/`: picks the guide, skills and reels for each request.

## 29 Dec 2026

- Added 32 reels/posts and 14 link and repository records (26-29 Dec). Summary: `NEW-FINDS-2026-12-29.md`.
- 14 repositories and 79 documents saved on the Mac only. Later the same day 98 skills from ten of those repositories were added to the Mac skill library.
- Recheck: read every slide of older posts, fetched the rest of the link page (232 documents in all) and the repositories named in earlier batches.

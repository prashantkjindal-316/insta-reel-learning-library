# Claude Code tooling

This skill installs nothing by itself. Ask before any new install; check the current
repository first (notes dated Sep to Nov 2026). Full per-reel detail, including plugin,
skill and connector lists: `reels-claude-skills-animation.md`.

## Before adding a tool

Check `/memory` and CLAUDE.md; a written instruction often solves it. Add one tool for a
named, repeated problem, test it on a small task, then keep, adjust or remove it. Note
task, baseline, result, tokens, corrections still needed. Many skills compete for the
same triggers, so fewer is better.

## Connectors (MCP)

| Connector | Gives | Note |
|---|---|---|
| Playwright | A browser to click through | |
| Firecrawl | Any page as clean text | |
| Perplexity | Live web search | Paid API key, billed per use |
| PostHog | Real visitor numbers | |
| Composio | Gmail, Slack and other apps | Grants broad account access |

## Tools by problem

| Problem | Tool | Caution |
|---|---|---|
| Unsure what automation fits a repo | claude-code-setup (official plugin, read-only advice) | Best first step |
| Forgetting past decisions | claude-mem | Stores session activity |
| Huge logs and JSON | Headroom | A proxy; savings vary by workload |
| Same corrections again | Task Observer skill | Stage changes for review |
| Hitting model limits | OmniRoute | Sends code to other providers; keep private work off |

Headroom and OmniRoute both set `ANTHROPIC_BASE_URL`; chaining them needs deliberate setup.

## Skill packs he saved

- Installed: arena (competing sub-agents, token heavy), yt-* and youtube-producer, unslop,
  the business skills, LinkedIn skills.
- Saved, NOT installed: `cracked` (19 placement skills, mostly engineering campus hiring;
  its resume skills conflict with the final-* rule), `affaan-m/ECC` (very large harness
  with hooks and installers; copy single skills only after reading them).

## Added 30 Nov 2026

- Installed (markdown only, checked: no scripts or hooks): 8 GSAP skills and Emil
  Kowalski's `animate`, `animation-performance`, `review-animations`, `choreograph`.
- Zips saved, NOT installed (`files/github/`): mattpocock/skills, addyosmani/agent-skills,
  anthropics/skills (no licence file found by GitHub), ponytail, ui-ux-pro-max-skill,
  marketingskills, founder-skill, ai-design-skills, anatomy, mcp-for-blender,
  cloudflare/security-audit-skill, NVIDIA/SkillSpector (scans skills for risks).
- Not downloaded (large): impeccable, claude-mem, hallmark, liquidGL.
- Care: BuildPartner reads session history; OpenArt and Buzzy connectors ask for broad
  account access including credits; mirroir-mcp controls a real iPhone; Claude-BugHunter
  and rea are for targets he is allowed to test.

## Writing skills

The description decides when a skill loads: say what it does, when to use it, near misses
to skip. Keep SKILL.md short, move detail to references, explain reasons.

## Added 24 Dec 2026

Which Claude Code piece to reach for (Jack Roberts guide, saved in `files/web`):
same instruction every session goes in CLAUDE.md; a job you repeat becomes a skill;
something that must always happen is a hook; outside data is an MCP server; a big task
that would clutter the chat goes to a subagent; sharing all of it with a team is a plugin.

- `reanimate` (NiazMorshed2007, MIT): a Claude Code skill that records an animation from a
  live site, video, gif or Lottie, rebuilds it in your stack, records the copy and compares
  until they match (2 to 5 rounds). INSTALLED 24 Dec 2026 at `~/.claude/skills/reanimate`
  (files read first; scripts only run the bundled ffmpeg). Bun 1.5 via npm, Chromium headless
  shell and ffmpeg fetched by `scripts/setup.sh`. Durations are in milliseconds
  (`--duration 3000`); captures start blank for about a second while the page loads.
- `phone-harness` (MIT): lets an agent drive a real phone (Android over adb, iPhone through
  iPhone Mirroring with Accessibility and Screen Recording permission) or paid cloud phones.
  Full control of a personal phone: NOT installed, ask first and prefer a spare device.
- Heretic (p-e-w, archived): strips refusals from open models. Not recommended; skip.

## Added 24 Dec 2026 (second pass)

- 42 more skills made active and 404 kept in `~/.claude/skill-library/` with a searchable
  index, because loading every description makes Claude choose worse.
- `~/.claude/hooks/skill-router.py` (UserPromptSubmit hook) matches each request against that
  index and names the best fits. Local, no network. Remove its entry from settings.json to stop it.
- Saved but NOT installed: gstack (own installer and binary), claude-mem and caveman (hooks that
  store or rewrite every session), Agent-Reach and last30days (use logins or cookies for social
  sites), Graphify command (skill saved, its package is not), OmniRoute-style routers.

## Added 24 Dec 2026: turn a repeated task into a skill (from a newsletter he saved)

1. Do the task once with Claude, by hand, correcting as you go.
2. Ask Claude to interview you about the steps, choices and mistakes to avoid.
3. Have it write the playbook as a SKILL.md with one good and one bad example.
4. Run it on a fresh case, note what you had to fix, and put each fix back into the file.
Worth it only for a job done at least monthly. Pair with `write-a-skill`.

Self-improving loop (idea from a guide to an agent harness, not installed): keep a log of runs,
turn each repeated failure into one rule, re-run the old test cases after every rule change, and
undo the rule if any old case gets worse. The tool itself runs agents without a sandbox: skipped.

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

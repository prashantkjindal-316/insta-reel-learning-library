---
name: resume-judge-panel
description: >-
  Seven separate agents try to reject a resume for one job (ATS filter, hiring manager
  skim, hiring manager deep read, rival applicant, CEO, tech lead, HR), then the results
  are combined into one fix list. Run only when the user types /resume-judge-panel.
  It reviews; final-resume-prashant does any rewriting.
disable-model-invocation: true
---

# Resume judge panel

One reviewer blends every concern into one polite opinion. Seven reviewers with separate
context give seven honest angles. Prompts are by @fullstackmodiji (Claude Agent Panels,
saved 30 Nov 2026; no licence file, personal use). Originals are in `references/`.

## Needs

The resume (PDF or text), the target role and the full job description. If one is missing,
ask for it once. Do not run on a guessed job description.

## Run

1. Read the resume yourself and turn it into plain text in reading order.
2. Open `~/.claude/skills/final-resume-prashant/references/judge-panel.md` (the version
   adapted to his region, role and level). Use its shared block and seven briefs.
3. Fill every brace. The untouched India fresher originals stay in `references/`.
4. Start seven fresh subagents in parallel, one prompt each. No subagent sees this
   conversation or another's answer. Each only replies with text: no files, no web.
5. If a subagent fails, rerun that one only. Never write a missing review yourself.

## Report

A table: agent, verdict, score (agent 1 is out of 100, the others out of 10). Then:

- Fixes named by two or more agents, most important first, each quoting the resume line.
- Fixes named once that are clearly right.
- Advice to ignore, with the reason (wrong for the region or role, or would need
  invented facts).

## Rewriting

Do not use the kit's agent 8 (Fixer): its section order and placeholders are built for
engineering freshers. If the user wants the changes made, invoke `final-resume-prashant`
and pass it the fix list. Its facts and rules win over every judge: no invented numbers,
skills or dates, and no placeholder left in a finished resume. Offer to run the seven
judges once more on the new version and show before and after.

## Other panels in the same kit

On request only: `references/2-ROAST-project-roast.md` (project review and interview
questions) and `references/3-GAP-skill-gap.md` (gap to a dream role, weekly roadmap).

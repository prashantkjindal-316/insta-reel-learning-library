---
name: edit-my-reels
description: Edit raw clips into finished vertical reels in the styles saved on Instagram (dark boxing and gym mood edits, numbered technique breakdowns, black-and-white graphic edits, talking-head edits). Use whenever he sends or points to video files and asks to edit, cut, grade, caption, make a reel, or "edit it like the ones I sent".
---

# Edit my reels

Cuts, grades, titles and mixes his own footage on this Mac with `scripts/reel.py`. Free, offline, never changes the originals.

Read `references/styles.md` (what each saved style does, with measurements) and
`references/plan-format.md` (every setting) before the first edit of a session.

## Steps

1. **Sort the footage.** He drops files in `Reel Edits/raw` or in chat (copy those in; never move his files). Exports go in `Reel Edits/exports`. Then
   `~/ai-tools/.venv/bin/python ~/.claude/skills/edit-my-reels/scripts/reel.py look "<Reel Edits>/look" <files>`.
   Open every contact sheet. Note the best moments, blur, faces cut off, and whether slow motion is possible.
2. **Pick the style** from what was filmed (table in styles.md). Speech in the clip: transcribe with `whisper-cli` first.
3. **Music first.** Run `reel.py beats <song>`, then place cuts on beats and the hardest punch on the biggest hit.
   No song: use the real gym sound and say where to add a trending song in Instagram. Never rip a song from a reel.
   Songs added in Instagram start at a chosen point: give him that second so the cuts still land.
4. **Storyboard before rendering.** One table: time, clip, what happens, text, sound. Show it and carry on with a first
   version unless he asked to approve it first.
5. **Render** with `reel.py make plan.json`. Open the `.check.jpg` and individual frames at each cut.
6. **Fix the weakest thing**, render again. Check: strong first second, text readable and inside the safe zone, faces not
   covered, no two similar shots in a row, last frame flows into the first.
7. **Send** the file with SendUserFile. Say what was cut, what is weak in the footage, and what to refilm.
8. When he likes a result, save its plan as `references/approved/<style>.json` and reuse it.

## Rules

- Do not add someone else's footage, voice or song. The references are for style only.
- Do not change anyone's body, face or performance: no fake speed on a punch presented as real skill advice.
- Safe zone on 1080x1920: keep text between y 0.12 and 0.75 and away from the right 230 px.
- Never post or upload. He posts.
- For graphics beyond titles (animated cards, icons, word-by-word captions) use `hyperframes` or `remotion-best-practices`.

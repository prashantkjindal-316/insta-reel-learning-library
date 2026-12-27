---
name: edit-my-reels
description: Edit raw clips into finished vertical reels in the styles he saved on Instagram (dark boxing and gym mood edits, numbered technique breakdowns, black-and-white graphic edits, talking-head edits), or in the style of any new reel links or videos he gives, by measuring them and matching his clips automatically. Use whenever he sends or points to video files and asks to edit, cut, grade, caption, make a reel, "edit it like the ones I sent", "make mine like this reel", or shares reels as a style to copy for his own footage. Not for making a video without his footage (use hyperframes).
---

# Edit my reels

Cuts, grades, titles and mixes his own footage on this Mac with `scripts/reel.py`. Free, offline, never changes the originals.

For ideas on cuts, sound, colour, openings and what to film, search `references/editing-lessons.md` (lessons from the editing reels).

Read `references/styles.md` (what each saved style does, with measurements) and
`references/plan-format.md` (every setting) before the first edit of a session.

## The standard: every reel needs an idea

A plain cut-together with one line of text is not finished work. For every reel, without being asked:

1. **One idea first**, in a sentence (example: "me vs me": the person in colour, their other self in black and white). Every effect serves it.
   Offer a new idea each time; do not reuse the last one's look by default.
2. **Three or more designed moments**, chosen for the idea: words behind the person, a face-off split screen, a freeze that snaps back to speed,
   colour against black and white, a slow-motion hit with shake and thud, music that drops to muffled before the last hit, an ending that loops.
3. **Music and extra footage** when they help: free commercial licence only, checked on each item's own page, or made from scratch.
   Mixkit pages marked "Restricted" are personal use only. Never present stock people as the user.
4. **Build in Instagram's Edits app when its tools are available** (server `edits`; the app must be open; files must be in `~/Movies`). Otherwise use the scripts here.
   Known limits: cutouts do not follow movement, so put words behind the person on freeze frames; plain slides look cleaner than blurry pans.
5. **Cool, not cluttered:** big bold type inside the safe zone and off the face, natural colour, no blurry enlarged close-ups, no ragged cutouts.
6. If it looks like a template, rework the weakest section before sending.

## Start here: automatic matching

`scripts/match.py` does the first full version; read `references/auto-match.md` first.

1. Which look? New links or videos from him: `study` them. Otherwise pick a saved recipe by what he filmed. If he only says "edit this", choose
   the closest recipe and say which.
2. `look` at his clips (step 1 below), then `match.py auto` (or `talk` when he speaks to camera), with a short line of your own writing in his voice.
3. Open the check picture and one full frame per shot. Fix what is wrong with `--avoid`, `--use`, `--lead` or by editing the plan, and render again
   until nothing is wrong. A good score is not enough.
4. Send it with one line on which reels it follows, what is weak in the footage, and what to film next time.

The steps below are for hand-made edits and for improving an automatic one.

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

- Never use another creator's footage, voice or song; references are for style only. Free-licence stock and music are fine.
- Do not change anyone's body, face or performance: no fake speed on a punch presented as real skill advice.
- Safe zone on 1080x1920: keep text between y 0.12 and 0.75 and away from the right 230 px.
- Sound effects: few, each tied to something you can see. About three thuds in a reel feels designed; one on every cut feels cheap.
- Never post or upload. He posts.
- For graphics beyond titles (animated cards, icons, word-by-word captions) use `hyperframes` or `remotion-best-practices`.

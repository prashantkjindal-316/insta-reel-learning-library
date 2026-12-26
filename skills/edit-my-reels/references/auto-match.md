# Automatic matching (scripts/match.py)

Give it reels he likes and his raw clips; it copies the rhythm, light, colour, framing and word position, never the footage, song or wording.
Run everything with `~/ai-tools/.venv/bin/python ~/.claude/skills/edit-my-reels/scripts/match.py`.

## Saved recipes (`references/recipes/NAME.json`)

| Recipe | For | Length | One shot every | Learned from |
|---|---|---|---|---|
| `dark-discipline` | dark gym, hoodie, short line, 1 to 2.5 s shots | 13 s | 1.4 s | DhGTcXJIDBT, DRtUPLXEXYu, DZVOxfps-J5, DdgB70zI5Ka, DPiqUamk5US, DfC_U-qiJwx, DTfzrjFj-E2 |
| `black-white-poster` | strong poses, big brush title | 15 s | 1.5 s | DffJvxLK4Zk, DgiDbu6SiPc, DW8bTeGEvLQ, DfQeHVATRFP, Da3MJwWoqe-, DhYEXDHxeh1 |
| `combos-long-shots` | one combination per shot, natural light | 16 s | 3.1 s | DXontuoghVv, DXrWAW5CEcs, DUtY1Q4Dp1Y, DXZsII6jM5u, DeUUFJQu8cw |
| `numbered-moves` | a list of moves, bright, cuts on the beat | 14 s | 1.9 s | DXKozdYE7Lp, DhS9pPoSBBa, DYBJSnMPOtX, Df9yyW2sG2S, DhP-_CjuWBr |
| `square-pulse` | square picture on black, very fast, fades | 12 s | 0.6 s | DgM8iEjIEHF, Df4RsPOMIyJ, Df2OddxMRvv |
| `fast-colour` | gym story, many quick shots, strong colour | 37 s | 0.7 s | DMxVR8qymgC, DaameRns0iD |
| `one-dark-take` | one long dark shot, no cuts | 15 s | 14.9 s | DOOT0rXkRk7, DgcczrphKRo |
| `talking` | him talking to camera (use `talk`) | 50 s | 5.2 s | DeSCLmcBJVT |

`--lead ID` copies the rhythm of one reel in that group; without it, the most typical one is used.

## New references

1. Get the reels: `yt-dlp -f "b[ext=mp4]/b" -o "%(id)s.%(ext)s" LINK` into `Reel Edits/references` (3 to 6 s apart; worked without signing in on
   26 Dec 2026). To find more like one he likes, search Instagram in Chrome: `instagram.com/explore/search/keyword/?q=...`, wait about
   10 s, read the links. Use short plain searches ("boxing cinematic edit"); long ones came back empty. Only look: no likes, follows or comments.
2. `match.py study OUT_DIR reels...` measures each, groups similar ones and writes `recipe-N.json` and one picture per reel. About a
   minute for 45 reels; repeats are instant.
3. Open the pictures. Check the cuts look right and the group really is one style. Three to six similar reels make the best recipe.
4. Worth keeping: copy it to `references/recipes/` with a plain name and add a row above.

## Making the edit

```
match.py auto RECIPE OUT.mp4 clips... --text "His own line" [--music song.mp3] [--seconds 12] [--use "a.mp4:5-30"] [--avoid "a.mp4:0-3"]
match.py talk RECIPE OUT.mp4 clip.mp4 --lang en        # or hi
```

Extras, added 26 Dec 2026:

| Option | What it does | When |
|---|---|---|
| `--grade natural` (default) | the real picture: one soft brightness curve, gentle fall-off of light | always, unless asked otherwise. `match` pushes light and colour all the way to the references and can look over-edited on WhatsApp video |
| `--joins auto` (default) | blur or flash between shots only where the reference has one; `none`, `blur`, `flash`, `both` force it | `none` for calm edits |
| `--slowmo` | long shots drop to half speed just after the hit | clips at 50 fps or more; makes more pieces than the reference, so "MISS shots" is expected |
| `--open fast` | five cuts of 8, 3, 3, 4 and 5 frames before the first shot | a high-energy reel; not for calm or teaching ones |
| `--open tease` | half a second of the best punch, cut just before it lands; it lands later | makes people wait for the hit; good default for training reels |
| `--layers` | riser, whoosh and hit on the one biggest cut | once per reel; pairs well with `--open fast` |
| `--ramp` | long shots rush in, drop to half speed on the hit, then run normally | 50 fps or more; mood edits only, never a reel that teaches technique |
| `--thump` | a low thud, made from scratch, under the three strongest moments | only without music, or if the song is thin |
| `talk --cut "12.4-15"` | drops those seconds | a bad take; repeated openings are printed with the exact times |

With `--music`, each shot is shifted so its strongest movement lands on a beat where the clip allows it.
Flashes are kept at least half a second apart: more is tiring and unsafe for some viewers. Never loosen that.

Always on: the next shot tends to start where he already was in the picture, so cuts feel smooth. `talk` adds a slow 4% push in on longer pieces.

It finds moments where he is really training (hands up, whole body in frame, sharp, steady), matches each shot's energy and distance,
never repeats a moment, skips him standing and facing the camera, keeps words off his face, calms green, yellow and purple clutter, renders
and measures. With `--grade natural`, misses on brightness and colour are expected. RECIPE is a saved name or a path.
Beside the video it leaves `.plan.json`; edit that and run `reel.py make` for small changes.

## What it cannot judge: always look

- "9 of 9 match" measures rhythm and look only. On 26 Dec 2026 a version scored 8 of 9 with red patches on the floor. Open `.check.jpg` and one full
  frame per shot every time. Watch for orange skin, half a body at the edge, him reaching for the phone, words over a face.
- Swap a bad moment with `--avoid`, or give the good ranges with `--use`, and run again.
- "MISS shot distances: wanted detail" means he has no close-ups of gloves, feet or wraps. Say so and ask him to film them.
- "low quality source": WhatsApp shrinks video to 464x832. Ask for the original by AirDrop or a file, not WhatsApp.
- The sound is measured (loudness, peak), not heard. Say so, and ask him to listen once with headphones. The thud marks the strongest
  movement in the picture, which is not always the exact punch: check it lands, or move its `at` in the plan.
- `talk` removes "um" and "uh" only when the speech reader writes them down; it often leaves them out, so listen for them.
- `talk` can mishear words: read the printed captions, fix them in the plan, render again. Background music in the clip is cut at each join.
- Training is recognised from raised hands. For lifting, running or anything else, choose the moments yourself with `--use`.

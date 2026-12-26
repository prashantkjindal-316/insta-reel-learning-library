# plan.json

Paths are relative to the plan file. Times are seconds.

```json
{
  "output": "exports/lock-in-v1.mp4",
  "look": "cold_dark",
  "grain": 4,
  "clips": [
    {"src": "raw/bag.mov", "in": 3.2, "until": 1.15},
    {"src": "raw/bag.mov", "in": 9.0, "until": 2.31, "speed": 0.5, "punch": 0.06}
  ],
  "text": [{"text": "Go dark. Lock in.", "size": 44, "y": 0.36}],
  "audio": [{"src": "music.mp3", "in": 12.0}, {"src": "raw/bag.mov", "in": 3.2, "dur": 1.15, "gain": -6}]
}
```

**Clips.** `in` plus either `out` (source time) or `until` (time in the finished reel; use beat times here).
`speed` 0.5 is half speed: only smooth from 50/60 fps or higher. A speed ramp is two clips in a row: fast into the punch,
slow through it. `zoom`, `x`, `y` (0 to 1) reframe. `punch` 0.04 to 0.1 is a quick zoom that settles, for hits.
`fade` fades from and to black. `flip` mirrors (never when there is writing in shot). `frame`: full, square, 3:4, wide.
`look`, `strength` (0 to 1) set the grade per clip.

`join` on a clip and the same `leave` on the clip before it: `blur`, `flash` or `both`. Use them on a real change of place or angle, not on every cut.

`drift` 0.03 to 0.05 is a slow, smooth push in over the whole clip.

**Looks:** clean, cold_dark, warm_black, graphic_bw. The grade reads each clip's brightness, so mixed clips match.

**Text:** `font` clean, heavy, serif, poster, brush, hindi. `size`, `y`, `color`, `stroke`, `box` (label colour), `from`, `to`,
`fade`. `behind: true` puts big words behind the person (slower: one mask per frame; keep it under about 5 s).

**Audio:** each has `src`, `in`, `at`, `dur`, `gain` in dB. The mix is set near Instagram's usual -14 LUFS.
With `dur`, each sound gets a tiny fade at both ends so cuts do not click; `tail` lengthens the fade out. Let a shot's sound run
about 0.14 s under the next one (add it to `dur`, and set `tail` the same).

**Written by match.py, also usable by hand:** `gap` (seconds of black before a clip), `focus` [x, y] (where the light falls),
plan-level `looks` {name: settings} for a custom grade (`luma`, `sat_target`, `quiet` 0 to 1 for clutter colours, `light` 0 to 1),
and `captions` {`y`, `size`, `font`, `items`: [{`text`, `a`, `b`}]} for spoken words.

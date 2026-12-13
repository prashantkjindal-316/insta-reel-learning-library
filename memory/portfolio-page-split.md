---
name: portfolio-page-split
description: "How the portfolio was split into home plus Work, IE projects and Certifications pages on 12 Dec 2026, and how to edit it afterwards"
metadata:
  node_type: memory
  type: project
  originSessionId: c3ffbe6e-a2fc-4f3b-a8af-f405bf5c19e7
  modified: 2026-12-12T15:58:41.642Z
---

On 12 Dec 2026 the portfolio in `~/TestClaude/portfolio` was split from one long page into `index.html` (home, about 10k px) plus `work.html`, `ie-projects.html`, `certifications.html`. They share `assets/site.css` and `assets/site.js`. The generator is `~/Downloads/Insta Reel Learning/portfolio-update/split_pages.py`; its input is `full-source.html` in the same folder (the whole one-page site). Edit full-source.html or the generator, then run `python3 -I split_pages.py <repo>`.

The user chose separate pages (not popups) for Work, IE projects and Certifications, "Publication" as the menu label for the book, and the book heading "The Practical MBA Playbook". Clean URLs (`/work`) need `cleanUrls` in vercel.json (added); a plain local server needs a fallback to `.html`.

**Why:** a recruiter said the site was too long and people did not scroll. **How to apply:** do not add new sections to index.html directly; they would be lost on the next generation. Publishing still needs the user's go-ahead (PUBLISHED 12 Dec 2026 as 9d53395; undo with `git revert 9d53395`). The globe was also changed: lighting, ocean haze, flag colours for India, Spain, UAE/Oman, USA, India wheel, Spain crest.

See also [[portfolio-redesign-published]].

**Simulator (built 12 Dec 2026, NOT yet published):** `/simulator` page, "Company problem simulator". Source in `portfolio-update/sim/` (sim-data.js = scenarios and engine, sim-ui.js, sim.css, sim_body.html); `split_pages.py` bundles them into `assets/sim.js` and `assets/sim.css`, adds the nav link and the first home row (img/simulator-preview.jpg). Content uses only verified facts and chapters of the book (EPUB in ~/Downloads). Prepared links: `/simulator?for=Company&problem=leaky|churn|ramp|forecast|partner`. Result links use `#play&...`. Asset version V is `20261212b`; bump it when site.css/sim.js change.

**Speed work (12 Dec 2026, local, NOT yet published):** home scrolls at 120 fps old and new on a real GPU (test in the visible built-in browser pane; a hidden pane is throttled to ~30 fps and gives false numbers; headless Chrome cannot measure GPU). Navigation was the slow part: transition shortened, globe intro 0.6 s when arriving from the same site (`window.__intro`), Google Fonts non-blocking, /assets cached a year (immutable, so BUMP `V` in split_pages.py on every change), prefetch on hover. Page renamed "Fix my sales problem" at /fix-my-sales (/simulator redirects in vercel.json). Never reuse class names `sm`, `btn sm` belongs to the nav buttons.

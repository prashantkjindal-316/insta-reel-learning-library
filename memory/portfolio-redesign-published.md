---
name: portfolio-redesign-published
description: Personal website redesign went live 1 Dec 2026; how to edit or undo it, and the user's fact decisions
metadata:
  node_type: memory
  type: project
  originSessionId: c3ffbe6e-a2fc-4f3b-a8af-f405bf5c19e7
  modified: 2026-12-12T15:40:25.946Z
---

On 1 Dec 2026 the user said "publish it on my website" and the redesign was pushed to `~/TestClaude/portfolio` main as commit c24bf74 (previous: da591a2). Vercel project `jindalportfolio` serves www.prashantkjindal.com.

Later on 1 Dec 2026 the user decided:
- Site says "Available now" instead of December start dates.
- Awards wording and BingeMind wording on the site stay as they are (do not re-ask).
- Teammate names and group labels come off deck covers; the Patagonia time figure is labelled projected.
- Title is "Head of Strategy and Operations" everywhere, including in Akash Yadav's recommendation (done with square brackets to mark the edit).

These later changes went live the same day as commit 88cc875 after the user chose "Publish now"; undo them with `git revert 88cc875` and push.

On 12 Dec 2026 a "My book" nav link and `#book` section (The Practical MBA Playbook: Razorpay link for India, Payhip for worldwide, free sample PDF) were added to the local repo `~/TestClaude/portfolio` and tested; they were waiting for a publish go-ahead when written. The full book files are never put in the repo; buyers get them from Payhip (automatic) or by email (Razorpay page says delivery by email).

**Why:** the build script `portfolio-update/apply.py` takes the OLD live files as input, so it no longer runs against the published repo.

**How to apply:** for further changes, edit the live files, or point apply.py at a checkout of da591a2. Each publish needs its own go-ahead. Undo the redesign with `git revert c24bf74` and push. Notes and scores: `portfolio-update/recruiter-score.md`. See [[reel-learning-outputs]].

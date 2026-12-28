# Business ideas and tools

Start here. This is for Prashant, and for any Claude he opens this repo with.

## How to open these, and carry on from another account

Everything is in this repo on GitHub, not in one Claude account. If that account runs out, nothing here is lost.

Until pull request 4 is merged, the newest work is on the branch `claude/business-gate-work`. After the merge it is on `main`.

**To use the tools.** Open the branch on GitHub, press Code, then Download ZIP. Unzip it and open `business/tools/index.html`. Keep the folder together.

**To carry on with a new Claude account.** Connect the same GitHub account to it, start a Claude Code session on this repo, and paste this.

```text
Use the branch claude/business-gate-work. Read CLAUDE.md, then business/README.md, then the files in business/launch-records. Tell me in ten lines where each tool stands and what is left. Then carry on with the "What is left" part of business/README.md. English first on every page, Hindi only as a switch.
```

**What does not come along.** The chat itself, and anything not pushed yet. Stories, bills and drafts you save inside a tool stay in the browser where you made them.

## What is left

Six tools and the front page were rebuilt on 28 December with live 3D. First Chai is parked and still has its old look. `plan/UPGRADES.csv` has every change we planned, what rivals do, and what is done.

Three things are left there. The biodata needs more languages, and each one has to be read by someone who speaks it. In And Then What, family members should be able to send questions that land in the same trunk. The job list should refresh by itself each morning, and that needs hosting.

Then try every page on a real cheap Android and a real iPhone, which nobody has done yet. The next build comes from `ideas/us-startups.md`. The talks in `talks/README.md` matter more than any of this.

## What happened

On 27 December 2026 we scored 30 ideas on 18 questions. Little money, already popular, big volume and a simple process carried more than half the weight, because those are what Prashant asked for. Then we built test versions of the top four. After that we took three US startups from the list and built small Indian versions. All seven sit in one lane, `tools/index.html`, called The Tool Lane. It asks what you need tonight and walks you down a wet bazaar lane to the right stall. Nobody outside has used any of it yet.

| Rank | Idea | Score | Where it stands |
|---|---|---|---|
| 1 | Biodata, a marriage biodata maker | 82.4 | Test version works: `tools/biodata.html` |
| 2 | Right Size, signature and photo for exam forms | 81.2 | Test version works: `tools/formphoto.html` |
| 3 | Say It First, interview practice in English and Hindi | 78.2 | Works inside Claude. The copy you download gives you a prompt to paste into a Claude chat: `tools/practice.html` |
| 4 | Job Junction, jobs straight from company sites | 77.6 | Test version works: `tools/jobs.html`, 747 real jobs from 35 companies |
| 5 | Short videos in Hindi | 76.8 | Three scripts written |
| 16 | Pick Up, sales practice for small teams, like Hyperbound | 66.2 | Test version works: `tools/phone.html` |
| US list | And Then What, a parent's stories made into a book, like Storyworth | 64.4 | Goes in front of people first. Test version works: `tools/kahani.html` |
| US list | First Chai, a one page morning letter for one city, like 6AM City | 67.6 | Works, and parked on 28 December. `PLAN.md` says why: `tools/chai.html` |

## What is where

`ideas/us-startups.md` is the list of US startups to copy in India, in order. Read this one first.

`ideas/README.md` has the ranking, the reasons and the links. `ideas/ideas-scored.xlsx` has the live scores. Change a yellow weight and the ranks move. It also holds 56 US ideas, all scored now, and 44 useful websites. `ideas/evidence.md` has the rivals and the exam rules, with links.

`PLAN.md` has the plan, the process for each idea, the two weeks, the messages and the scripts.

`talks/README.md` is the next thing to do. It has the questions for the five talks and a place to write what people said.

`SCORECARD.md` marks all of it as an engineer, a UX designer and a product manager, and against rivals.

`costs.xlsx` works out if the ₹49 pack makes money.

`launch-records/` has one record per product, made from the launch checklist. Read the record before you touch a product.

`practice-prompt.md` works in any Claude chat, on any account.

`tests/` checks the pages. Install Playwright, then run these from the repo folder.

```bash
node business/tests/biodata.test.js
```

```bash
node business/tests/formphoto.test.js
```

```bash
node business/tests/practice.test.js
```

```bash
node business/tests/kahani.test.js
```

```bash
node business/tests/kahani-family.test.js
```

```bash
node business/tests/phone.test.js
```

```bash
node business/tests/chai.test.js
```

```bash
node business/tests/chai-rules.test.js
```

```bash
node business/tests/kahani-send.test.js
```

```bash
node business/tests/street.test.js
```

```bash
node business/tests/jobs.test.js
```

```bash
node business/tests/privacy.test.js
```

```bash
node business/tests/booth.test.js
```

```bash
node business/tests/biodata3d.test.js
```

```bash
node business/tests/formphoto3d.test.js
```

```bash
node business/tests/kahani3d.test.js
```

```bash
node business/tests/station3d.test.js
```

```bash
node business/tests/phone3d.test.js
```

```bash
node business/tests/lane3d.test.js
```

```bash
node business/tests/customer.test.js
```

```bash
node business/tests/speed.test.js
```

Run the speed one alone. The ones with 3d in the name are slow without a graphics card, so run two at a time.

`tests/practice.live.js` runs 20 practice cases on the real Claude. It uses up some of your plan each time.

Private copies also sit in the Claude account that made them. Those are the older version now. The files here are the ones to keep. Copy the whole `tools` folder together, because the pages share letters, pictures and the job list.

The live 3D is in `tools/src/3d`, one file per tool, made with three.js. After you change one, run `sh src/3d/build.sh <any empty folder>` from the `tools` folder. It writes the `3d.js` file the page loads. If the 3D can't start, the page still works without it.

The still pictures in `tools/film` are rendered in Blender. `tools/src/film/README.md` says how to make them again. To get fresh jobs, run this.

```bash
node business/jobs/collect.js
```

## For Claude

Follow `skills/launch-checklist/SKILL.md`. Gate 1 and Gate 2 are open on all seven products. Only real people can close them, so never tick them from a guess. The rule is no new features before five people have used what is here. Prashant set it aside on 27 December, when he asked for more tools and better design. It comes back the day he says stop building. This repo is public, so keep out private details, career facts and customer names. When Prashant comes back with notes from people, write what they said into the launch record without names, then fix the thing most of them got stuck on.

## Putting it online for free

They are plain files with no server. After this is merged to main, open the repo on GitHub, go to Settings, then Pages, pick the main branch and save. The pages will then open at the Pages address followed by `business/tools/index.html`. On a normal website the practice page can't talk to Claude by itself, so it offers the prompt to copy. Making it work for everyone needs a paid AI key behind a small server. That comes after Gate 2.

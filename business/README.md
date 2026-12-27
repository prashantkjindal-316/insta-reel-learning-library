# Business ideas and tools

Start here. This is for Prashant, and for any Claude he opens this repo with.

## What happened

On 27 December 2026 we scored 30 ideas on 18 questions. Little money, already popular, big volume and a simple process carried more than half the weight, because those are what Prashant asked for. Then we built test versions of the top three. Nobody outside has used them yet.

| Rank | Idea | Score | Where it stands |
|---|---|---|---|
| 1 | Marriage biodata maker | 82.4 | Test version works: `tools/biodata.html` |
| 2 | Signature and photo for exam forms | 81.2 | Test version works: `tools/formphoto.html` |
| 3 | Interview practice in Hindi and English | 78.2 | Test version works: `tools/practice.html` |
| 4 | Jobs straight from company sites | 77.6 | Written plan only |
| 5 | Short videos in Hindi | 76.8 | Three scripts written |
| 16 | Sales practice for small teams | 66.2 | Second tab inside the practice page |

## What is where

`ideas/README.md` has the ranking, the reasons and the links. `ideas/ideas-scored.xlsx` has the live scores. Change a yellow weight and the ranks move. It also holds 56 US ideas, all scored now, and 44 useful websites. `ideas/evidence.md` has the rivals and the exam rules, with links.

`PLAN.md` has the plan, the process for each idea, the two weeks, the messages and the scripts.

`talks/README.md` is the next thing to do. It has the questions for the five talks and a place to write what people said.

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
node business/tests/privacy.test.js
```

```bash
node business/tests/speed.test.js
```

`tests/practice.live.js` runs 20 practice cases on the real Claude. It uses up some of your plan each time.

Private copies also sit in the Claude account that made them. Those are the older version now. The files here are the ones to keep. The pages need the `tools/fonts` folder beside them, so copy both together.

## For Claude

Follow `skills/launch-checklist/SKILL.md`. Gate 1 and Gate 2 are open on all three products. Only real people can close them, so never tick them from a guess. Don't add features before five people have used what is here. This repo is public, so keep out private details, career facts and customer names. When Prashant comes back with notes from people, write what they said into the launch record without names, then fix the thing most of them got stuck on.

## Putting it online for free

All three are plain single files with no server. After this is merged to main, open the repo on GitHub, go to Settings, then Pages, pick the main branch and save. The pages will then open at the Pages address followed by `business/tools/biodata.html`. On a normal website the practice page can't talk to Claude by itself, so it offers the prompt to copy. Making it work for everyone needs a paid AI key behind a small server. That comes after Gate 2.

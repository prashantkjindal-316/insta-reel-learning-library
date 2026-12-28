# How good are the seven tools, honestly

## 28 December 2026, later, after 1 out of 10

Prashant went through every page and gave the visuals, the movement and the speed 1 out of 10. So the front page and six tools were built again. First Chai was not, because it is parked.

Every object on them is now live. You pull the trunk open, lift the phone, and the stamp only falls when your file fits. The slow part was simple. The pages waited for heavy pictures before showing any words. Now the words come first and the 3D comes in after.

| Page | First main words on a slowed down phone setting |
|---|---|
| The Tool Lane | 0.45 seconds |
| Pick Up | 0.56 seconds, it was 3.4 |
| Job Junction | 0.51 seconds |
| Biodata, Right Size, Say It First, And Then What | about 0.5 seconds |

These are from our own machine. We could not measure how smooth the 3D runs, because this machine has no graphics card. A cheap Android will tell us, and nobody has tried one yet.

He has not marked the new pages. The marks below are for the older versions.

Then two new checkers went through all seven. One read every word, one used every tool like a customer. They found 26 problems in the words and 14 in the tools. The worst ones were bad. Biodata took a birth date from 2015. Pick Up gave 100 out of 100 to five insults. Right Size said "Fits" on a photo with white bars all round. Job Junction showed 7 jobs for Bangalore and 405 for Bengaluru. These are fixed, and `tests/customer.test.js` checks the ones about the tools. They did not give marks out of 10, so there are none here.

## 28 December 2026, after the pictures were thrown out

Prashant looked at the old pictures and gave them minus 10 out of 10. He was right. They were drawings made of code. Every one has been replaced by a scene modelled and lit in Blender, and every page is now English first, with Hindi behind a switch. He has not marked the new ones yet, so there is no mark for looks here. We won't write one for him.

Two fresh checkers who had not built any of it went through the pages. These are their marks, before the fixes.

| Who checked | What | Mark out of 10 |
|---|---|---|
| Engineer | Keeps your data safe | 3 |
| Engineer | Does what it says | 5 |
| Engineer | Security | 8 |
| Engineer | Works for everyone | 5 |
| Engineer | Easy to fix later | 3 |
| Editor | English on Right Size, the stories and First Chai | 8 |
| Editor | English on Biodata, Job Junction and Pick Up | 7 |
| Editor | English on the front page and Say It First | 6 |
| Editor | Hindi | 6 |

**What was behind the low marks.** On the stories page you could save Maa's book, open Papa's, press Send, and Maa's book would go out with Papa's name on it. That is about as bad as a bug gets on a page like that. In First Chai, two open tabs could wipe a letter, three dots passed as a source, and a photo could go out with nobody behind it. Pick Up printed guessed times as if it had measured them. The front page said no sign up, while the interview page needs a Claude account.

All of these are fixed, and the First Chai and stories ones have their own tests now, `tests/chai-rules.test.js` and `tests/kahani-send.test.js`. The same people have not marked it again. The code is still hard to read, that 3 is fair and it has not been fixed.

**Then a product check, the same day.** A third checker used all seven on a phone sized screen, the way a stranger would. These marks are from before the fixes below.

| Tool | Real problem | Clear in ten seconds | Gets you there | Better than the rival | Ready for strangers |
|---|---|---|---|---|---|
| Biodata | 8 | 9 | 8 | 4 | 6 |
| Right Size | 8 | 7 | 4 | 6 | 3 |
| Say It First, outside Claude | 7 | 7 | 1 | 3 | 1 |
| Job Junction | 6 | 6 | 6 | 4 | 4 |
| And Then What | 6 | 8 | 7 | 6 | 6 |
| Pick Up | 5 | 8 | 6 | 4 | 3 |
| First Chai | 3 | 6 | 7 | 3 | 3 |

The marks against rivals are mostly a guess from our own notes. Nobody opened the rivals side by side.

**What it found, and what changed.** Right Size stamped "JUST RIGHT" on a signature so small it was a speck. Now it finds the ink, cuts to it, and holds the stamp back if the signature is too small or missing. In Pick Up the longest answer was the right one in 37 of 40 turns, so anyone could score 100 without reading. The answers are rewritten and a test now stops that coming back. Biodata forgot everything when you closed it, so there is a tick to keep it, off until you want it. Say It First had a Start button that did nothing outside Claude, and now that button copies the prompt. Job Junction says up front that it is mostly Bengaluru and Delhi NCR and wants experience.

**What it said to do.** Put And Then What in front of ten people first. Stop First Chai, because WhatsApp already sends messages and finding the news is the hard part. Prashant left it to Claude, and Claude did both.

**Still not done.** No real phone has opened any of this. Proof that people want it is still 0 for all seven.

---

# The marks from 27 December, before the new pictures

These are for the first four tools and the old front page, so the parts about looks are out of date. Claude marked them on 27 December 2026, out of 10, three times: once as an engineer, once as a UX designer and once as a product manager. The first number is how it was that morning. The second is now. Claude built them too, so take a point off if you like. Five real people will tell you more than this page.

## As an engineer

| What | Street | Biodata | Right Size | Say It First | Job Junction |
|---|---|---|---|---|---|
| Opens fast on weak data | new, 7 | 9 → 9 | 9 → 9 | 9 → 9 | new, 9 |
| Runs smooth on a cheap phone | new, 5 | 8 → 7 | 9 → 8 | 8 → 7 | new, 7 |
| Holds up when things go wrong | new, 8 | 9 → 9 | 9 → 9 | 8 → 8 | new, 8 |
| Keeps your details safe | new, 9 | 9 → 9 | 9 → 9 | 6 → 6 | new, 9 |
| Easy to fix later | new, 5 | 7 → 6 | 7 → 7 | 7 → 6 | new, 7 |

On a laptop slowed down to act like a cheap phone on weak data, the first words show in about half a second on all five pages, and nothing jumps more than Google's limit. The street pulls 439 KB, mostly the 3D engine. The 5 for cheap phones is a guess, because no real phone has opened the street yet. It drops its own sharpness and then its shadows when it feels slow, and shows a plain page when there is no 3D at all.

## As a UX designer

| What | Street | Biodata | Right Size | Say It First | Job Junction |
|---|---|---|---|---|---|
| Looks | new, 9 | 6 → 9 | 5 → 8 | 7 → 9 | new, 9 |
| Movement that means something | new, 9 | 2 → 8 | 2 → 9 | 2 → 8 | new, 9 |
| Easy with one thumb | new, 7 | 6 → 8 | 8 → 8 | 7 → 7 | new, 8 |
| Clear in the first ten seconds | new, 7 | 8 → 8 | 7 → 8 | 7 → 7 | new, 8 |
| Works for everyone | new, 7 | 9 → 9 | 9 → 9 | 9 → 9 | new, 9 |

The movement I like most is the needle on Right Size. It isn't decoration. It shows the real size of each try while the page hunts for the right one. The street is fun, but someone in a hurry does not want to drive an auto, so the first button says "Just show me the tools". On a phone the form in Biodata is long, so there is now a button that jumps to your page.

## As a product manager

| What | Street | Biodata | Right Size | Say It First | Job Junction |
|---|---|---|---|---|---|
| Solves a real problem | 3 | 8 | 8 | 7 | 7 |
| A reason to pick us | 6 | 5 → 6 | 5 → 6 | 6 → 6 | 6 |
| Proof that people want ours | 0 | 0 | 0 | 0 | 0 |
| Can earn | 0 | 4 | 3 | 4 | 3 |
| Ready to go public | 5 | 6 → 6 | 6 → 6 | 3 → 3 | 5 |

The row of zeros is the one that matters. No design fixes it. Talking to people does.

## Against the others

We opened the first three on a phone sized screen on 27 December and read what they say about themselves. We did not make anything with them. Job Junction we only compared with what people do today.

| Ours | Theirs | Where they beat us | Where we beat them |
|---|---|---|---|
| Biodata | [marriagebiodatamaker.app](https://marriagebiodatamaker.app) | 50 plus designs against our 6. 10 languages against our 4. Says 14,000 made. Ours is not even public | Every design is free, they charge for the better ones and again for a new download. Ours changes in front of you as you type, on a card you can tilt |
| Right Size | [Pi7](https://image.pi7.org/resize-signature) | Known, 10 pictures at once, crops, takes more file types | Theirs goes up to their server and is deleted after 25 minutes. Ours never leaves the phone. Ours cleans grey paper and shows the size on a scale |
| Say It First | [Cloudvyn](https://www.cloudvyn.com) | Real voice and video, group discussion, says 1,000 plus people. This is a clear loss for us | No login to look around. Twelve people who each hide a worry, and one of them is angry |
| Job Junction | Searching Google for company job pages, a trick that is [all over Instagram](https://www.instagram.com/reel/Dgm06TqJY0K/) | Reaches thousands of companies. We have 35 | One list, repeats joined, and it tells you when a job is old. 317 of our 747 are more than 90 days old, and 42 are more than a year old |

On looks and movement we are ahead of all three we opened. They look like normal websites. On everything a customer has already proved, they are ahead of us.

## What we fixed after looking at them

Biodata went from 3 designs to 6, and can now copy the whole biodata as a WhatsApp message. We saw both on their site. Job Junction went from 9 companies to 35. The faces in Say It First can speak out loud if the phone has its own Indian voice.

## What the looks checker said on 28 December

A separate checker opened all seven pages at a laptop size and a phone size, and marked them out of 10. It is an AI too, so it is a second look, not a customer.

| | Looks | Movement |
|---|---|---|
| The Tool Lane | 8 | 8 |
| Biodata | 7 | 8 |
| Right Size | 6 | 8 |
| Say It First | 7 | 7 |
| And Then What? | 8 | 8 |
| Job Junction | 7 | 5 |
| Pick Up | 7 | 7 |

That is about 7, not 10. It gave us 20 things to fix. The worst was the station board, which could say NEWNNNN. On a phone, the customer's words sat on top of the red telephone. A UPSC signature went missing on the form. We have changed all 20 since, and looked at the main ones again in fresh pictures. Nobody has marked the pages again, so the numbers above stay as they are.

## The lowest marks, and who can fix them

Proof is 0 everywhere. Only Prashant can fix that, with the five talks. Say It First can't go public until there is a paid AI key behind a small server. Job Junction has 12 beginner jobs out of 747, so it is not much use to a fresher yet. The street needs one try on a real cheap Android before anyone calls it smooth.

## The year in And Then What, 28 December

Prashant asked for Storyworth, so And Then What got a year of questions, a tear off calendar, questions from the family, a card to give, a contents page and a way to write back. Claude built it and looked at it on a laptop and a phone. Nobody else has marked it yet, so there is no new number here. Against Storyworth it still loses on three things. Theirs sends the questions by itself, takes stories over a phone call, and posts a printed book. Ours is free and keeps the voice on your own phone.

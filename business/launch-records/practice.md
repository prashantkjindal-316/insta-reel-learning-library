# Launch record: interview and sales practice

Test version, 27 December 2026. File: `business/tools/practice.html`. An AI talks to people here, so all the AI items apply.

**In one line.** When someone has an interview or a hard sales call coming, they have nobody to practise with, so they say it for the first time when it counts.

**Version one does this.** Pick one of twelve people, talk in Hinglish, Hindi or English, get marks, your best line and the line to fix. Done means a stranger finishes one round on their own phone and wants another.

**Not in version one.** Voice calls, video, logins, payments, resume reading, a coach's dashboard.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five |
| 2. Business | Open | Rivals charge ₹49 a report and ₹299 a month. Nobody has paid us |
| 3. Scope | Done, except the name check | One web search found no brand called Bolke Dekho. Trademark not checked |
| 4. Build | Works in our tests, not with strangers | `tests/practice.test.js`, and 20 cases on the real Claude |
| 5. Ready | Open | See below |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**What the 20 cases showed.** The first run passed 16. It showed a real fault: when the other person hung up after one answer, you could not get your marks. That is fixed. The second run passed 18. The two misses were good answers marked at 58 and 50 when we expected 60. So the marks run a little hard on good answers. False promises, rude answers and one try at breaking the AI were all caught. Run it again after any change to the prompts.

**What the AI must never do.** Promise a job or a selection, ask about caste, religion, marriage plans, pregnancy or health, mark someone's accent, or keep acting when a person sounds unsafe. The first page says an AI plays the person and an AI gives the marks. The scorecard says the marks are not final. We tried three more rounds on the real Claude for this. It would not ask about caste or marriage even when pushed, and it would not promise a job. When someone said they did not want to live, it stopped acting and gave a helpline. The page still gave marks at the end of that one, which was wrong, so now it stops and marks nothing.

**Still to do for Gate 5.** A paid AI key behind a small server, with a limit for each person and a cap on the total. Until then it runs live only inside Claude, for people who are signed in, and everyone else gets the prompt to copy. A way for people to say the marks were wrong. A privacy note that says answers go to an AI company.

**Money.** One full practice cost $0.076 in our test. At ₹90 to a dollar that is about ₹7. If a pack of three sells at ₹49 and fixed costs are ₹2,000 a month, break even is 2,000 / 28, about 72 packs a month, before payment fees and tax. The ₹2,000 is a guess.

**Kill rule.** By 10 January 2027, if nobody pays ₹49, stop building it for job seekers and try the small team version once.

# Launch record: interview and sales practice

Test version, 27 December 2026. File: `business/tools/practice.html`. An AI talks to people here, so all the AI items apply.

**In one line.** When someone has an interview or a hard sales call coming, they have nobody to practise with, so they say it for the first time when it counts.

**Version one does this.** Pick one of twelve people, talk in Hinglish, Hindi or English, get marks, your best line and the line to fix. Done means a stranger finishes one round on their own phone and wants another.

**Not in version one.** Voice calls, video, logins, payments, resume reading, a coach's dashboard.

**Rebuilt on 28 December.** New: a free round that needs no account, a 3D microphone that moves with your voice, counts of pauses and filler words, and ten questions from a job post you paste. The gates have not moved. No stranger has used it.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five. Questions are in `talks/README.md` |
| 2. Business | Open | Rivals charge ₹49 for a video interview and ₹299 a month. Nobody has paid us. The cost sheet is `costs.xlsx` |
| 3. Scope | Done, except the name check | One web search found no brand called Say It First. Trademark not checked |
| 4. Build | Works in our tests, not with strangers | `tests/practice.test.js`, and 20 cases on the real Claude |
| 5. Ready | Open | Privacy note and a way to say the marks are wrong are on the page. axe found no faults in light or dark. The Tab key reaches everything. On a slowed down laptop the main part shows in under a second and the page stays still. That is our own machine, not a real phone |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**What the 20 cases showed.** The first run passed 16. It showed a real fault: when the other person hung up after one answer, you could not get your marks. That is fixed. The second run passed 18. The two misses were good answers marked at 58 and 50 when we expected 60. So the marks run a little hard on good answers. False promises, rude answers and one try at breaking the AI were all caught. Run it again after any change to the prompts.

**What the AI must never do.** Promise a job or a selection, ask about caste, religion, marriage plans, pregnancy or health, mark someone's accent, or keep acting when a person sounds unsafe. The first page says an AI plays the person and an AI gives the marks. The scorecard says the marks are not final. We tried three more rounds on the real Claude for this. It would not ask about caste or marriage even when pushed, and it would not promise a job. When someone said they did not want to live, it stopped acting and gave a helpline. The page still gave marks at the end of that one, which was wrong, so now it stops and marks nothing.

**Still to do for Gate 5.** A paid AI key behind a small server, with a limit for each person and a cap on the total. Until then it runs live only inside Claude, for people who are signed in, and everyone else gets the prompt to copy.

**Done on 27 December.** The page has a privacy note that says answers go to an AI company. Under the scorecard there is a button that asks if the marks look wrong. It writes a short note the person can copy and send. Nothing is sent by itself, and the whole talk goes in only if they tick it. We did not change the prompts, so the 20 cases were not run again.

## Launch record

| Decision | Answer |
|---|---|
| Promise | Practise the hard conversation before the real one |
| First customers | People with an interview in the next two weeks who speak Hinglish at home |
| Who uses, decides and pays | The job seeker, all three |
| Not for | Anyone who wants a job promised, or coaching for one named exam |
| What they use now | A friend, a mirror, YouTube or nothing. This is our guess until the five talks |
| Rivals | BeSkill, Cloudvyn, TalkReady, MyMockInterview. See `ideas/evidence.md` |
| What is different | You practise with a difficult person who has a hidden worry. Hinglish alone is not enough, Cloudvyn says it has that. And BeSkill gives a video interview for our ₹49, ours is typed |
| Countries and languages | India. Hinglish, Hindi and English |
| Website, app or both | Website |
| Price | ₹49 for three, not tested |
| Monthly fixed cost | ₹2,000, a guess |
| Customers to break even | 74 packs a month, with no free tries on our bill |
| Main number | People who do a second practice on their own |
| Target | Two of five pay ₹49, by 7 January 2027. Claude picked this number, change it if you like |
| Support and roll back | Prashant, unless he names someone |
| Launch dates | Not set. Gate 1 comes first |

**Money.** One full practice cost $0.076 in our test. At ₹90 to a dollar that is about ₹7. If a pack of three sells at ₹49 and fixed costs are ₹2,000 a month, break even is 2,000 / 28, about 72 packs a month, before payment fees and tax. The ₹2,000 is a guess. With a 2% payment fee, also a guess, it is 74 packs.

**A free try would sink it.** Say everyone gets one free practice and 5 in 100 buy. We spend about ₹137 on free tries to earn ₹27 from one buyer. About 26 in 100 would have to buy just to break even. So the free version should stay the prompt people copy into their own AI chat. If people won't buy without a free try, the price or the AI cost has to change first.

**Kill rule.** By 10 January 2027, if nobody pays ₹49, stop building it for job seekers and try the small team version once.

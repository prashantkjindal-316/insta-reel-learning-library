# Launch record: Job Junction, jobs straight from company sites

Test version, 27 December 2026. File: `business/tools/jobs.html`. Prashant asked for more tools before the five talks, so this one was built with Gate 1 still open.

**In one line.** People apply to old jobs on big portals and never hear back. This shows what companies have on their own sites, and how old it is.

**Version one does this.** A station board of jobs from 35 companies. Search, city, kind of work, new this week, for beginners. Old jobs say "Late". Press "I applied" and it becomes a ticket. Done means a stranger finds one job worth applying to and opens it on the company's own page.

**Not in version one.** Alerts, resumes, applying for you, logins, every company in India.

**Rebuilt on 28 December.** New: a live station with a flipping board and a train of matching companies, more filters, one switch that hides old posts, and tickets that remember if you heard back. The gates have not moved. No stranger has used it.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five |
| 2. Business | Open | No price worked out. Nobody has paid |
| 3. Scope | Done, except the name check | This page. Trademark, web address and stores not checked |
| 4. Build | Works in our tests, not with strangers | `tests/jobs.test.js`: every filter agrees with the list, tickets stay after a reload, no signal keeps the old list, a nasty job title can't run anything |
| 5. Ready | Part done | axe found no faults. Shows in under a second on a slowed laptop. On 27 December the live button read the first nine companies in one second, in a real browser. We then went from nine to 35 |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**What the list showed.** 817 lines became 747 after joining repeats. 33 were posted in the last week. 317 are more than 90 days old and 42 are more than a year old. The oldest is from June 2023. Only 12 are for beginners, 8 of them at Paytm.

**An old date is not proof a job is dead.** Some companies keep one post open for years because they always hire for it. So the board says "Late" and tells you to check. It never says the job is fake.

**What it keeps.** Your tickets, in your own browser. It sends nothing until you press "Check the sites now". Then your browser asks the three systems those companies use, Greenhouse, Lever and Ashby, and they see a visit like on any careers page.

**Main risk.** Wrong or stale jobs waste someone's evening. So the date the list was taken is always on the board. The company names are only there to say whose job it is. None of them know about this page, so never write it as if they do. Read each system's terms before this goes public.

**How we found the companies.** We tried about 240 names on the three systems. 35 have an open list with jobs in India. Swiggy, Zomato, Flipkart and most big names use other systems, so they are not here.

**To refresh the list.** Run `node business/jobs/collect.js`. If a company does not answer, its old lines stay. To add a company, put one line in `tools/jobs-feeds.js`.

## Launch record

| Decision | Answer |
|---|---|
| Promise | See what companies really have open, and how old it is |
| First customers | People with two to six years of work, looking in Bengaluru or Delhi NCR. That is where most of these jobs are |
| Who uses, decides and pays | The job seeker uses. Who pays is not known |
| Not for | Freshers, until we find companies that hire them |
| What they use now | Naukri, LinkedIn, Google tricks from reels. Our guess until the talks |
| What is different | It tells you when a job is old |
| Countries and languages | India, English |
| Website, app or both | Website |
| Price | Not set |
| Monthly fixed cost | ₹0 now. A daily run can be free too |
| Main number | People who come back a second week |
| Target | Two of five come back in the second week. Claude picked this, change it if you like |
| Support and roll back | Prashant, unless he names someone |
| Launch dates | Not set. Gate 1 comes first |

**Kill rule.** By 10 January 2027, if none of five job seekers opens it a second time, stop. Keep the idea of showing how old a job is.

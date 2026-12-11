# Week 1: Job search engine

Started 11 Dec 2026. Goal for the week: one job goes through the full chain (match, resume, judges, cover letter, contacts) and I know what to keep.

Friday here means the job engine as written in my `prashant-job-engine` and `job-scout` skills. I compared the reels against those, not against the live Friday code on the Mac.

## Done from the cloud session

### 7 to 10. Board check (Friday's source list against the reels)

Friday already covers most of what the reels list: Undutchables, Nationale Vacaturebank, StepStone, Xing, Tecnoempleo, Jobindex, Find a Job, Welcome to the Jungle and the UK sponsor register.

Three to add:

1. **Hiring Cafe** (hiring.cafe). Pulls jobs straight from company career pages and filters by how fresh they are. Still running and raised a pre seed round, so it is not a dead site. Fits the "find it on the company's own page" rule Friday already has.
2. **IamExpat Jobs** (iamexpat.nl/career). English speaking jobs in the Netherlands. Friday has Dutch boards but none built for English speakers, and language is my first gate.
3. **Michael Page and Hays talent pools**. Free for the candidate, paid by the employer, and they place manager level commercial roles in Spain, Germany, the UK and the Gulf. Register once, not a daily search.

Skipped on purpose: Australia boards (not a target region), Workopolis (Canada only with sponsorship), developer only boards like GermanTechJobs, Honeypot and WeAreDevelopers (wrong role family), Randstad, Adecco and Gi Group (mostly entry level and warehouse roles). UK Visa Jobs is worth a look only if UK roles start scoring high.

### 4. 30 day plan against Friday's routine

Two gaps.

- **Freshness.** Friday keeps postings up to 30 days old (60 for senior). The reel says go after anything under 48 hours first. Easy change: keep the 30 day window, but sort and report the under 48 hour jobs at the top.
- **Hiring manager posts.** Friday looks for a hiring manager only after it finds a job. It never searches for managers who post "we're hiring" on LinkedIn, which often comes before the job board. A search that does it, with role, place and date filled in:

  `site:linkedin.com/posts "hiring" "partnerships manager" Madrid -intitle:jobs -site:linkedin.com/jobs after:2026-11-11`

### 3. Open source job search system with a second reviewer (ai-job-search)

Not installed, as the plan says. Friday already has the two things I would have taken: the pdftotext check that reads the PDF the way an ATS does, and a second agent that reviews answers for Tier A jobs.

The one idea worth taking: in that repo the second agent starts with **fresh context, researches the company on its own, and critiques the resume and the cover letter too**, not only the answers. Friday's reviewer only sees the answers. Widen it to the letter for Tier A.

### 11. LinkedIn habits

The one I can use today: in a LinkedIn Jobs search URL, set `f_TPR=r3600` to see only jobs from the last hour (`r86400` is the last day). The other three are settings for me to check: public profile visible, Open to Work set to recruiters only, and look at who viewed my profile from target firms.

### 12. Hiring numbers

Context only. The post says over 300 applications per hire, 48 days to hire and 20 interviews per hire. Those are the post's numbers, not checked. The point stands anyway: tailoring and contacts matter more than volume.

## Needs me (or the Mac)

1. **XYZ bullets.** Rewrite three bullets of the live resume. Needs the live resume and goes through my resume skill, not this library. Use only true numbers.
2. **Seven judge panel.** Run once on one Tier A job and note what changed and whether it was worth the usage. Needs a real Tier A posting.
5. **Bold tactics.** Pick my top target and make one why hire me page or a two minute video.
6. **Apify route.** Apify is paid usage, so I decide first. Friday's contact search already uses LinkedIn first, then Lusha, Apify, ZoomInfo and Apollo, so this is a test of cost, not a new idea.

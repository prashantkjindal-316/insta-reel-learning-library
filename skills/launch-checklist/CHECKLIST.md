# The product launch checklist

Prashant's own checklist, 27 December 2026. Use it for every product, in every project. Copy it for each new product and tick what is done.

Every product passes seven gates in order. Copy this doc for each new product, tick what is done, and do not open the next gate until the current one is answered with evidence. No list can promise a success. This one makes sure you never fail on something you could have checked.

## The seven gates

| Gate | The question | Evidence that lets you pass |
|---|---|---|
| 1. Problem | Do real people have this problem often, and does it hurt? | Notes from at least 5 conversations with target customers |
| 2. Business | Will someone pay, and does the money work? | A payment, a preorder or a signed yes, plus a one page cost sheet |
| 3. Scope | What is the smallest version worth using? | A one page brief and a dated plan with a buffer |
| 4. Build | Is it built safely, in small tested steps? | A working test version that strangers can use |
| 5. Ready | Is it safe, legal, fast and paid for correctly? | Every item in Gate 5 ticked |
| 6. Launch | Can the right people find it, and can you react? | Launch day plan with a name against each job |
| 7. Learn | Do people come back without being pushed? | Repeat use by weekly group, reviewed at day 7, 30 and 90 |

## Which parts apply to which product

| Product | What you need |
|---|---|
| Simple website, no accounts or payments | Gates 1 and 3 in one sitting, then Gate 5 without the accounts and payments items, then Gate 6 |
| Website or web app with accounts or payments | All seven gates |
| Mobile app | All seven gates plus the app store section |
| Anything where AI talks to people or writes for them | All of the above plus the AI items in Gates 4 and 5 |

## Ten rules that stop a launch

One “no” here means you do not launch that day, however good the rest looks. Skip a rule only when it cannot apply, such as payments on a free website.

- [ ] At least 5 target customers described the problem in their own words, before I described my idea
- [ ] At least one person outside friends and family has paid, preordered or used it more than once
- [ ] I logged in as user A and could not see anything that belongs to user B
- [ ] No password, API key or secret sits in the code, the browser or the public repository
- [ ] I have restored a backup and rolled back a release once, for practice
- [ ] I have tested a real payment, a failed payment and a refund
- [ ] The privacy policy is live, and a user can delete their account and data
- [ ] Anyone talking to an AI in my product is told so
- [ ] My analytics records the one action that shows the product did its job
- [ ] One named person answers support and one named person can take the product down on launch day

## Gate 1. Is the problem real?

Most products fail here, long before the code matters. Go to the customer for the problem, not for the solution.

- [ ] Write the problem in one line: When [situation], [customer] has [experience] and needs a way to [need] because [insight]
- [ ] Check it is frequent, painful and growing. Drop it if it fails two of the three
- [ ] Speak to at least 5 target customers. Ask “tell me about the last time this happened” and “what would this be worth to you”
- [ ] Listen more than you talk. Do not pitch, and do not ask leading questions
- [ ] Watch at least one person deal with the problem today, because what people do often differs from what they say
- [ ] Name the customer who pays, the user who uses it and the buyer who decides. They may be three people
- [ ] Write down who this is not for
- [ ] List what people use now: direct rivals, a spreadsheet, a phone call, or doing nothing
- [ ] Say why now. What changed in technology, law or habits?
- [ ] Read local reviews and complaints about the alternatives in each country you will sell in

**Pass if** the same problem came up without prompting in most conversations. **Stop if** people were polite but could not remember the last time it hurt.

## Gate 2. Does the business work?

Test whether people will pay before you build. In 1999 the founder of Zappos photographed shoes in local shops, posted them online and bought each pair only after someone ordered it.

- [ ] Pass the four tests: feasible (we can build it), usable (they can work it out), viable (it works as a business), valuable (they choose it over the alternatives at our price)
- [ ] Write the press release and the FAQ first, as if it launched today. If it reads dull, fix the idea, not the wording
- [ ] Put up a landing page with one promise and one button. Show it to people for 5 seconds and ask what it offers
- [ ] Ask for something that costs them: money, a deposit, a signed pilot or an hour of their time
- [ ] Size the market from the bottom up: number of customers you can reach × price. Check it against a top down figure
- [ ] Pick a small first group you can win, then expand
- [ ] Set the price from the value to the customer, then check the cost. Do not start from cost
- [ ] List every running cost: hosting, database, AI usage, email and SMS, payment fees, store fees, tax, support time
- [ ] Work out AI cost per active user at normal use and at ten times normal use
- [ ] Check that lifetime value is higher than the cost to win a customer
- [ ] Work out how many paying customers cover the monthly cost
- [ ] Write the kill rule now: the date and the number that would make you stop

Two formulas carry this gate:

Break even customers = fixed monthly cost / (monthly price - variable cost per customer)

Lifetime value = monthly price x gross margin / monthly churn

Example with made up numbers: fixed cost ₹20,000 a month, price ₹999, variable cost ₹199. Break even is 20,000 / 800 = 25 paying customers.

**Pass if** someone has committed something real and the break even number looks reachable from your own contacts and channels.

## Gate 3. What is the smallest version worth using?

The first version does one job completely. A wow feature does not save a product that is missing a must have.

**The one page brief**

- [ ] Vision: For [customer] who [need], [product] is a [category] that [benefit], unlike [alternative]
- [ ] One objective, with 2 to 5 results that measure what changed for users, not what you shipped
- [ ] One main number that shows the product did its job, such as bookings made or calls answered
- [ ] User stories: As a [person] I want to [do something] so that I can [benefit]
- [ ] Sort every feature into must have, better if more, and nice surprise. Version one takes all the must haves and at most one surprise
- [ ] Write a “not in version one” list and keep it visible
- [ ] Say what “done” means for each story, in words a tester can check

**The plan**

- [ ] Break the work into pieces small enough to finish in one sprint of 1 or 2 weeks
- [ ] Mark what depends on what, and find the chain with no slack. A delay there delays the launch
- [ ] Add the waits you do not control: store review, payment account approval, domain, legal text, testers
- [ ] Keep time fixed and let scope move. Add a buffer before the public date
- [ ] Give every decision one owner
- [ ] Write the top 5 risks, each with an early sign, an action and an owner
- [ ] Keep the roadmap as Now, Next, Later, and never sell it as a promise

**Name and ownership**

- [ ] Check the name on trademark registers, domains, both app stores and social handles in each country
- [ ] Own the domain, code, hosting, store and payment accounts yourself, not through a freelancer
- [ ] Get written ownership of anything others make, and check the licence of every font, image and library

**Pass if** you can explain version one in 30 seconds and someone else can say it back.

## Gate 4. Building with Claude

Claude makes building fast, so the risk moves to what you did not ask for. In Veracode’s 2025 test of more than 100 AI models, 45% of the coding tasks came back with a security weakness. Treat every feature as unfinished until it is tested.

**Set up**

- [ ] Give Claude the one page brief, the “not in version one” list and the definition of done before any code
- [ ] Ask for a plan first. Read it, question it, then approve it
- [ ] Choose common, well documented tools, so another developer can take over later
- [ ] Keep the code in a private repository, with a saved version after every working step
- [ ] Keep three separate copies: your machine, a test site and the live site. Never test on real customer data
- [ ] Keep a project file with the rules, decisions and structure, so each new session starts informed

**While building**

- [ ] Build one story at a time, end to end, and try it yourself before the next one
- [ ] Ask Claude to write tests for the main journey, logins, permissions and payments
- [ ] Ask it to explain in plain words any part that touches money, login or personal data
- [ ] Handle the unhappy paths: empty screen, slow network, wrong input, double click, expired session, failed payment
- [ ] Before a big change, save a version you can return to
- [ ] Have a fresh Claude session review the code as an attacker would. For anything holding payments or sensitive data, pay a human to review it too

**If the product itself uses AI**

- [ ] Write 20 to 50 real test questions with good answers, and rerun them after every change of prompt or model
- [ ] Decide what the AI must never do or say, and test that people cannot talk it into it
- [ ] Give the user a way to correct it and to reach a human
- [ ] Set a spending cap, a limit per user and an alert
- [ ] Plan for the AI service being down or its price changing

**Test with people**

- [ ] Put it in front of 6 users, fix the lowest scores, then test with 6 new ones. Repeat until the scores hold
- [ ] Stay silent while they use it, and write down where they stop
- [ ] Score value and ease from 1 to 10 for each user

**Pass if** a stranger finishes the main job on their own phone without help.

## Gate 5. Ready to launch?

This gate protects the customer and you. Nothing here is optional if you hold accounts, payments or personal data.

**Security**

The first item matters most. Broken access control is number one in the OWASP Top 10 for 2025, the standard list of web application risks.

- [ ] Log in as two users and try to open each other’s pages, files and records, including by changing the number in the web address
- [ ] Turn on access rules for every database table and storage folder, and test them while logged out
- [ ] Check permissions on the server, never only on the screen
- [ ] Keep secrets in the hosting settings, and replace any that were ever pasted into code or chat
- [ ] Use a known login service. Turn on two step login for your own admin, hosting, domain and store accounts
- [ ] Limit repeated attempts on login, forms and anything that costs you money per use
- [ ] Clean every input and every upload
- [ ] Update the libraries, remove unused ones, and scan for known weaknesses
- [ ] Show users a plain error message and keep the technical detail in your logs

**Quality and speed**

- [ ] Run the main journey on a cheap Android phone, an iPhone, a laptop, Chrome and Safari, and on slow mobile data
- [ ] Meet Google’s page speed marks for 75% of visits: main content within 2.5 seconds, response to a tap within 200 milliseconds, layout shift of 0.1 or less
- [ ] Use it with a keyboard only, check colour contrast, and label every image and form field
- [ ] Click every link, submit every form, and read every email and message it sends
- [ ] Read all the text aloud once. Remove placeholder words
- [ ] Check languages, currency, dates and time zones for each country
- [ ] Test with ten times the users you expect on day one

**Money**

- [ ] Take a real payment from a real card, then refund it
- [ ] Test a failed card, a cancelled plan, a renewal and a customer who pays twice
- [ ] Confirm the product unlocks from the payment provider’s own confirmation, not from the thank you page
- [ ] Show the full price with tax before the customer pays, and send a correct invoice
- [ ] Ask an accountant about GST in India and VAT in Europe before the first sale

**Legal and privacy**

This is a checklist, not legal advice. Have a lawyer read the final text if you hold health, money or children’s data.

- [ ] List what personal data you collect, why, where it sits, who else receives it and when you delete it. Collect less
- [ ] Publish a privacy policy, terms, refund policy and contact details that match what the product really does
- [ ] Ask consent before any tracking that is not essential, and make “no” as easy as “yes”
- [ ] Let users see, correct and delete their data, and test the delete
- [ ] For users in Europe, follow GDPR and sign a data agreement with each supplier that handles personal data
- [ ] For users in India, prepare for the DPDP rules. The core duties become enforceable on 14 May 2027, including notice, consent, security, breach reporting and erasure
- [ ] For AI that talks to people in the EU, say that it is AI unless that is obvious. This has been enforceable since 2 August 2026, and AI generated audio, images, video and text must be marked in a machine readable way
- [ ] Before recording or transcribing calls, check the consent rule in each country
- [ ] For consumer sales in Europe, check whether the Accessibility Act covers you. Very small service businesses are exempt, but confirm your status
- [ ] Get written permission for every customer name, logo, photo and quote you show

**Running it**

- [ ] Automatic daily backup, and one restore done for practice
- [ ] Alerts for downtime, errors, failed payments and spending
- [ ] A one page “what to do when it breaks” note with logins, contacts and the rollback steps
- [ ] A support address that works, with ready answers to the ten likely questions
- [ ] Hosting, email and AI limits high enough for launch day

**Measurement**

- [ ] Record the full path: visit, sign up, first success, return, payment, cancellation
- [ ] Check each number against your own test actions, and filter out your own visits
- [ ] Put the main number and five supporting ones on a single page

**Pass if** all ten stop rules at the top are ticked and someone other than you has tried to break it.

## Website, app, or both?

Launch the website first, unless the job truly needs the phone. A website goes live the same day, needs no approval and is easy to fix. Build the app when people come back often, or need the camera, alerts, location or offline use.

Wrapping the website in an app shell is the common shortcut, and Apple can reject it. Its rules ask for more than a repackaged website.

| Store rule | Apple | Google Play |
|---|---|---|
| Testing before release | Final, working build with a demo login for the reviewer | Personal accounts made after 13 Nov 2023 need 12 testers opted in for 14 days in a row, then a review that usually takes 7 days or less |
| Account deletion | Inside the app, if users can create an account | Inside the app and through a web link |
| Digital goods and subscriptions | Apple's own in app purchase | Check the current billing policy for each country |
| Physical goods and real world services | Other payment methods, not in app purchase | Check the current billing policy for each country |
| Personal data sent to an outside AI | Say so clearly and get permission first | Declare it in the Data safety form |
| Login with Google or Facebook | Also offer an equal login that protects privacy | Not checked |
| Users can post content | Filter, report, block and published contact details | Not checked |

- [ ] Read both stores’ rules again in the week you submit. They change
- [ ] Open the store accounts early, in the name of the person or company that will own the app
- [ ] Recruit 15 to 20 Google testers so that dropouts do not take you below 12
- [ ] Prepare the name, icon, screenshots, description, age rating, privacy answers and support link
- [ ] Submit at least 3 weeks before the public date, and announce only after approval
- [ ] Release to a small share of users first, then widen
- [ ] Keep prices, accounts and content the same on website and app

## Gate 6. Launch

Start with a soft launch to a small group. Go loud only when the product holds up with strangers.

**Decide first**

- [ ] Choose the goal: prove people want it, get ahead of a rival, or stay relevant
- [ ] Choose the size: soft (the default), targeted at one group, or big
- [ ] Write the success number and the date you will check it

**Get found**

- [ ] Say what it is, who it is for and why it is better, in words a customer would use
- [ ] Pick one or two channels where the first customers already are
- [ ] Write a personal message to the first 50 people. Do not wait for them to find you
- [ ] Give each page a clear title, description and share image, then submit the site map to Google Search Console
- [ ] Show proof: a short demo, a real result, a real quote
- [ ] Tag every link so you know which channel brought the customer
- [ ] Make the first success happen within minutes of signing up

**Launch day**

- [ ] Freeze changes the day before. Only fixes go in
- [ ] Launch early in the week and early in the day, when you can respond
- [ ] Run the main journey and one real payment on the live site before announcing
- [ ] Watch errors, sign ups, payments and support through the day
- [ ] Answer every message the same day
- [ ] Roll back if payments fail, data leaks or the main job breaks. Agree this before the day, not during it

**Pass if** the main job works for strangers and no stop rule has broken.

## Gate 7. The first 90 days

A launch succeeds when people come back, not when they sign up. Sign ups, followers and downloads do not prove that people want it.

| When | What to look at | What to decide |
|---|---|---|
| Days 1 to 7 | Errors, failed payments, where new users stop | Fix the biggest blocker first |
| Day 30 | Share of each weekly group still using it, reasons for leaving | Improve the first success, or change the target customer |
| Day 60 | Which customer type stays and pays, cost to win one | Put effort into the group that stays |
| Day 90 | Repeat use, lifetime value against cost to win, the kill rule | Continue, change direction or stop |

- [ ] Speak to 5 users every week, including people who left
- [ ] Ask active users how they would feel if the product disappeared. If more than 40% say “very disappointed”, that is a good sign
- [ ] Split every number by customer type and by the week they joined, because averages hide the truth
- [ ] Release small improvements every week or two, and tell users about them
- [ ] Change one thing at a time, so you know what worked
- [ ] Check cost per user and margin every month
- [ ] Update libraries, review access and test a restore every month
- [ ] Hold a one hour review: what worked, what failed, what changes in this checklist
- [ ] If you stop, tell users early, let them export their data, refund what is fair and delete the rest

**Pass if** the share of returning users levels off instead of sliding to zero.

## Launch record

Fill this in once per product, before Gate 4.

| Decision | Answer |
|---|---|
| Product and one line promise | |
| First customer group | |
| Problem in one sentence | |
| Countries and languages | |
| Website, app or both | |
| Price | |
| Monthly fixed cost | |
| Customers needed to break even | |
| Main number that shows it works | |
| Target for that number, and by when | |
| Kill rule | |
| Who owns support | |
| Who can roll back | |
| Soft launch date | |
| Public launch date | |

## Where this comes from

My IE course material on product management, lean validation and project management, plus rules checked online on 27 December 2026: Apple App Review Guidelines, Google Play testing and account deletion rules, OWASP Top 10 for 2025, Veracode's 2025 findings, page speed marks from web.dev, India's DPDP dates and the EU AI Act duties. The working numbers, such as 5 conversations and 50 messages, are general practice. The tax, GDPR, call recording and Accessibility Act items need checking for each country before launch.

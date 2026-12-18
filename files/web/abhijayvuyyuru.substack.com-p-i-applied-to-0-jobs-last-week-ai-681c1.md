# I Applied to 0 Jobs Last Week. AI Applied to 50.

Source: https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai

# AI Action Letter

SubscribeSign in

# I Applied to 0 Jobs Last Week. AI Applied to 50.
### AI Action Letter #22: The exact N8N workflow, 10 prompts, and 3 tools that automate your entire job hun, including the free JSON template.

 <https://substack.com/@abhijayaroravuyyuru> 

Abhijay Arora Vuyyuru <https://substack.com/@abhijayaroravuyyuru> 

Apr 25, 2026

202
73
29

Share

The month after I graduated from Harvard, I was submitting 100+ job applications a day.
Manually.
Copy-paste resume. Tweak cover letter. Click LinkedIn Easy Apply. Refresh inbox. Repeat.
You know what I got back? Automated rejections. No replies. Not a single interview request.
I remember lying awake thinking: I just took a massive loan to come to the US. I have a Harvard MBA. And I can’t even get someone to read my resume.
That was before the AI boom.
Today, I’m a Product Manager at Google — and I haven’t manually submitted a job application in years. Because I built a system that does it for me.
Every morning at 7am, while I’m asleep, an AI agent wakes up, scrapes the freshest job postings on LinkedIn, rewrites my resume for each one, generates a polished PDF, and emails me a complete set of tailored applications. By the time I have my coffee, the work is done.
This article is the full breakdown. Every tip, every prompt, and the exact N8N workflow I use, including the free JSON template you can copy and run today.
Here’s everything you need to get started:
- 
Free N8N workflow JSON template here <https://drive.google.com/file/d/1PTZY0r-M0EaR_YZlBJpk4Gl05KyUY2wk/view> 
- 
Self-host N8N for $7/month here <https://hostinger.com/abhijay>  (don’t pay $24/month on n8n’s website!)
- 
Set up Supabase here <http://supabase.link/N3ar6hP>  

Each article takes a lot of research, workflow engineering, and drafting. I request you to pledge an amount to support my work so I can continue the series. 

Thanks for reading AI Action Letter! Subscribe for free to receive new posts and support my work.

Subscribe

## Why everything you’re doing right now isn’t working

If you’re using LinkedIn Easy Apply, I need you to stop.
I know it feels productive. It’s not.
Here’s what’s actually happening: by the time you see a job posted on LinkedIn and hit Easy Apply, there are already 100+ applicants ahead of you. The ATS system filters out 70%+ of them before a human ever reads a single resume. The ones that survive are the ones with exact keyword matches to the job description. Your generic resume — the one you sent to 50 other companies this week — doesn’t have those keywords.
This is the whole game. Not applying more. Applying smarter, faster, and to jobs that actually have room for you.
Here’s the system that does that.

## The 10 AI strategies that actually work

I’m splitting these into three phases: finding the right jobs, applying, and the post-offer stage.

### Phase 1: Finding Jobs

Tip 1: Only apply to jobs posted in the last 24 hours
This is the single highest-leverage change you can make right now.
Most people are competing for jobs that are 5-7 days old. Those have hundreds of applicants. Jobs posted in the last 24 hours have almost none.
Here’s how to find them consistently. Open Claude, enable the Apify connector, and use this exact prompt:
“Find me the most recent [your target role] jobs in [city] posted in the last 24 hours. Use Apify to scrape LinkedIn jobs and return them as a spreadsheet with company, role, link, date posted, and an ATS match score against my resume: [paste resume].”
Claude will generate a live spreadsheet filtered to your profile, with an ATS match score so you know your chances before you even apply.
Later in this article, I’ll show you how to automate this so it runs every morning without you touching it.
Tip 2: Find jobs directly from hiring managers
Most people apply through job boards. The people actually getting hired are going directly to the source.
Hiring managers regularly post on LinkedIn saying “we’re hiring.” Almost nobody finds these posts because they’re not listed on any job board.
Use this prompt in ChatGPT, Claude, or Gemini:
“Search LinkedIn for posts from hiring managers in [your target role] at [target companies] posted in the last 7 days. Return: name, company, LinkedIn URL, and a summary of what they’re hiring for.”
DM them directly. You will almost always get a reply. This was the move that changed my entire job search.

### Phase 2: Applying

Tip 3: Stop sending the same resume to every job
Every job description contains the exact keywords the ATS is scanning for. Your resume needs to match them.
This doesn’t mean lying or inflating your experience. It means surfacing the right words.
Every time you find a role you want to apply to, do this:
“Here is my resume: [paste]. Here is the job description: [paste]. What keywords are missing from my resume that appear in the job description? What should I change to pass an ATS filter?”
Takes 3 minutes. Does more for your hit rate than anything else.

Tip 4: The N8N automation that does all of this while you sleep
This is the main event.
I built an N8N workflow that fully automates the job search and application process. Here’s exactly what it does, every morning at 7am:

 <https://substackcdn.com/image/fetch/$s_!zlmH!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F35b6569a-97ce-4230-96c9-176f60e3da46_2344x1144.png> 

- 
Pulls your resume from Google Drive
- 
Scrapes the 10 most recent matching jobs from LinkedIn (filtered to last 24-48 hours)
- 
Checks Supabase to filter out jobs already processed — no duplicates, no wasted credits
- 
For each new job: rewrites your resume using an AI agent (Google Gemini) to match the exact keywords and requirements of that specific role
- 
Compiles the optimized resume into a clean LaTeX PDF
- 
Uploads each PDF to Google Drive and makes it shareable
- 
Emails you a summary with links to every tailored resume, organized by company and role
You wake up to something like this in your inbox:

 <https://substackcdn.com/image/fetch/$s_!kv90!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F26a38053-a62e-422b-a0bf-d7c3d5fb7835_2272x1030.png> 

Click through. Each link goes to a polished PDF, already tailored to its role. Apply. That’s the whole morning routine.
Get the free N8N workflow JSON template here <https://drive.google.com/file/d/1PTZY0r-M0EaR_YZlBJpk4Gl05KyUY2wk/view> .

How to set this up (even if you’ve never used N8N)
N8N is the automation tool that runs the whole system. You self-host it so you control everything and pay a fraction of the cloud price.
Step 1: Set up N8N on Hostinger ($7/month)
Go to hostinger.com/abhijay <https://hostinger.com/abhijay>  and pick the KVM 1 VPS plan (the cheapest option — it’s enough for this workflow).
Once your VPS is live, go to the AI Assistant in your Hostinger dashboard and type: “Install N8N with Docker.” It walks you through the whole thing. No command line expertise required.
When it’s done, your N8N instance will be running at your VPS IP address. Open it in a browser and you’re in.
I’m using Hostinger specifically because of the AI VPS Assistant — it’s genuinely useful when you’re configuring things for the first time and get stuck. Ask it anything.
Step 2: Import the workflow
In N8N: File → Import from JSON → paste the template from the Google Doc above.
Step 3: Fill in the Workflow Configuration node
There’s one node called “Workflow Configuration” — it’s the only node you need to edit. Fill in these 5 fields:
- 
resumeFileId — the ID from your Google Doc resume URL (the long string between /d/ and /edit)
- 
jobSearchQuery — e.g. “AI Product Manager San Francisco”
- 
userEmail — where you want to receive the morning summary
- 
apifyToken — get a free token at apify.com
- 
supabaseUrl + supabaseKey — from your Supabase project dashboard (see Step 4)
Step 4: Set up Supabase for deduplication (free)
Without this, the workflow will keep re-processing the same jobs every morning and burning your API credits.
Sign up at supabase.link/N3ar6hP <https://supabase.link/N3ar6hP>  — the free tier is more than enough.
Create a new project. Go to Table Editor → New Table. Name it jobs. Add these columns:
- 
job_url (text, primary key)
- 
job_title (text)
- 
company (text)
- 
processed_at (timestamptz)
Go to Project Settings → API and copy your Project URL and anon key. Paste them into the Workflow Configuration node.
That’s it. The workflow will now track every job it processes and skip anything it’s already seen.
Step 5: Connect your credentials
In N8N, you’ll need to connect:
- 
Google Drive (OAuth — connect your Google account)
- 
Gmail (OAuth — same Google account, or a different one)
- 
Google Gemini API (free — get a key at aistudio.google.com)
Each node that shows a credential error will prompt you to connect — it’s a guided flow.
Step 6: Activate
Hit the toggle in the top right of N8N to activate the workflow. It’ll run automatically every day at 7am.
First run, I’d recommend clicking “Execute Workflow” manually to verify everything’s working before you set it loose overnight.

Thanks for reading AI Action Letter! Subscribe for free to receive new posts and support my work.

Subscribe

Tip 5: Use AI to write your warm referral email
The highest conversion rate in job searching isn’t applying online. It’s a warm referral.
If you know anyone at a company — a college connection, a former colleague, someone you met at a conference — they can send one message to the hiring manager and jump you to the top of the pile.
Most people don’t ask because they don’t know how without it being awkward. Here’s the prompt:
“I’m applying for [role] at [company]. I know [person’s name] who works there. Write me a 3-sentence message asking for a warm referral — keep it friendly, specific to my background, not transactional.”
Send it. The worst that happens is they say no. The best is you skip the ATS entirely.
Tip 6: Find hiring manager email addresses automatically
There’s another N8N automation I run for outbound outreach. You give it a search query like “Product Managers working at Stripe on payments infrastructure” and it:
- 
Runs a Boolean search to find their LinkedIn profiles
- 
Uses Hunter.io or Apollo.io to verify their email addresses
- 
Writes a personalized cold email based on your background and their work history
- 
Drops the draft directly into your Gmail drafts folder, ready to review and send
You don’t send anything automatically. You review each draft and hit send when you’re happy with it. But the research and writing is done
Access it here <https://abhijayvuyyuru.substack.com/p/introducing-linkgpt-use-ai-to-email> .
Tip 7: Apply to adjacent roles
The market is hard right now. Big tech is laying off. Startups are laying off. AI is the stated reason for most of it.
If you’re only applying to your exact target title, you’re narrowing your window unnecessarily. Once you’re inside a company, internal transfers are straightforward — especially in big tech.
- 
Applying for Product Manager? Also apply for Product Marketing Manager, Program Manager, Strategy & Operations.
- 
Applying for Data Analyst? Also apply for Data Activation Analyst, Growth Analyst, Business Intelligence Analyst.
- 
Applying for Software Engineer? Also apply for Solutions Engineer, Technical Program Manager, Developer Advocate.
The N8N workflow makes this easy — just run multiple job search queries in parallel.

Subscribe

### Phase 3: Post-Offer

Tip 8: Use AI to prep for every interview
Before any interview, I generate a custom prep guide. Here’s the exact prompt:
“Generate an HTML interview prep page for [role] at [company]. Include 10-15 questions — behavioral and technical — based on this job description: [paste]. Also research the hiring manager’s background using this LinkedIn profile URL: [paste]. Tailor questions to their work history and priorities.”
Claude will give you a full page with questions, suggested answer frameworks, and context on your specific interviewer. I’ve gotten interviewers to ask me questions almost word-for-word from the prep guides I generate this way.
Tip 9: Negotiate your salary with data, not guesses
The worst thing you can do in a salary negotiation is name a number without market data backing it up.
Companies in Silicon Valley offer large signing bonuses specifically because it’s a one-time cost — they’d rather give you $50K upfront than raise your base by $10K/year compounding. If you don’t know this, you’ll optimize for the wrong thing.
Use this prompt before any negotiation:
“I’m negotiating a [role] offer at [company] in [city]. What’s the current market rate for base salary, signing bonus, and equity? Give me P25, P50, and P75 benchmarks. What’s a realistic counter-offer script?”
Walk in with data. Don’t leave money on the table.

Watch the entire video on YouTube: 

## The shift that changed everything

When I was manually applying to 100+ jobs a day, I felt productive. I was busy.
But busy isn’t effective.
The shift happened when I stopped thinking about job searching as something I do and started treating it as a system I build once and let run. That’s the real unlock that AI gives you — not just doing the same thing faster, but building infrastructure that works whether you’re awake or not.
If you’re in a job search right now, start with one thing: set up the N8N workflow. Even if you only use it to surface fresh job postings every morning, it changes how you approach the entire process.
Here’s everything you need to get started:
- 
Free N8N workflow JSON template here <https://drive.google.com/file/d/1PTZY0r-M0EaR_YZlBJpk4Gl05KyUY2wk/view> 
- 
Self-host N8N for $7/month here <https://hostinger.com/abhijay>  
- 
Set up Supabase for free <http://supabase.link/N3ar6hP>  
And if you want 5 more AI job search tips that didn’t make it into this article, comment “guide” and I’ll send them over personally.
Share this with a friend who is still manually applying to jobs on LinkedIn.

Thanks for reading AI Action Letter! This post is public so feel free to share it.
Share <https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai?action=share> 

Aspyre higher!
— Abhijay

Abhijay is a Harvard MBA, Product Manager at Google, and creator of the AI Action Letter — read by 180,000+ people. Follow on LinkedIn <https://linkedin.com/in/abhijayvuyyuru>  and Instagram <https://instagram.com/abhijayarora_> .

202
73
29

Share

Discussion about this post

CommentsRestacks

 <https://substack.com/profile/254803690-nikhil> 

Nikhil <https://substack.com/profile/254803690-nikhil> Jul 19 <https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai/comment/297705561> 

Liked by Abhijay Arora Vuyyuru

Is this ideally only for tech roles and in the US? I'm from advertising (creative) and want to utilise it for my job search journey in India and Europe.

Like (1)

Reply

Share

1 reply by Abhijay Arora Vuyyuru <https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai/comment/297705561> 

 <https://substack.com/profile/90901009-srishti-goyal> 

Srishti Goyal <https://substack.com/profile/90901009-srishti-goyal> May 3 <https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai/comment/253058953> 

Hey! I'm trying to implement this. Which API token are you talking about in Apify?

Like (2)

Reply

Share

2 replies <https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai/comment/253058953> 71 more comments... <https://abhijayvuyyuru.substack.com/p/i-applied-to-0-jobs-last-week-ai/comments> 

TopLatestDiscussions

### Ready for more?

Subscribe

© 2026 Abhijay Arora Vuyyuru · Privacy <https://substack.com/privacy>  ∙ Terms <https://substack.com/tos>  ∙ Collection notice <https://substack.com/ccpa> 
 Start your Substack <https://substack.com/signup> Get the app <https://substack.com/app/app-store-redirect> 
Substack <https://substack.com>  is the home for writing, <https://substack.com/get-started>  podcasting, <https://substack.com/podcasts>  and media founders. <https://substack.com/startups> 

 <https://enable-javascript.com/>

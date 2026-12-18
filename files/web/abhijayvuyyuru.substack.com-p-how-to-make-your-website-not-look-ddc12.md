# How to Make Your Website NOT Look Like AI Slop

Source: https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look

# AI Action Letter

SubscribeSign in

# How to Make Your Website NOT Look Like AI Slop [Skill + Prompts Included]
### AI Action Letter #97: Use a Free Design Skill and Three Prompts to Build a More Intentional Landing Page

 <https://substack.com/@abhijayaroravuyyuru> 

Abhijay Arora Vuyyuru <https://substack.com/@abhijayaroravuyyuru> 

Nov 05, 2026

15
8
2

Share

Hey folks,
When I say a website looks like AI slop, I mean you could swap the company name and barely notice.
A giant headline about transforming something. A glowing button. Rows of identical cards that tell you very little about the actual product.
For this starter kit, I’m keeping the workflow to one design file and three prompts. Something you can use for your own business, a portfolio project, or the side idea you’ve been putting off.
Because asking AI to “make it look more professional” leaves a lot open to interpretation. You still need to tell it what you’re selling, who it’s for, and what a visitor should do next.

 <https://substackcdn.com/image/fetch/$s_!HUuc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff8d6798f-81c6-421e-9c07-1e3c5da55389_1536x1024.png> 

That’s the problem we’re going to fix. A page with a clear purpose. Specific copy. Design choices you can explain.
Before we start, a humble request. Do you know someone who wants to break into AI? Could you please share this with them? It helps me keep my writing ad-free.
Share <https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look?action=share> 
And if you are not a subscriber yet, consider subscribing. It just tells me someone out there values my writing.

Subscribe

1. Get the Design Skill
The resource is AI Design Skills by elayadesign <https://github.com/elayadesign/ai-design-skills> , a free, MIT-licensed repository of instructions for AI tools.
The “plugin” included here comes as a skill file: a document called SKILL.md that gives your AI a repeatable process to follow.
Choose landing-page-design. Its instructions cover page planning and copy, followed by visual rules for things like typography and spacing. You can read the actual skill here <https://github.com/elayadesign/ai-design-skills/blob/main/skills/landing-page-design/SKILL.md> .
What the Skill Looks Like
This is the actual landing-page-design file on GitHub. You can see the planning instructions and the visual rules in the same document.

 <https://substackcdn.com/image/fetch/$s_!TnGS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0fc78d23-c874-408b-9549-ec0c6e46466c_2940x1596.png> 
Screenshot of elayadesign’s landing-page-design skill on GitHub <https://github.com/elayadesign/ai-design-skills/blob/main/skills/landing-page-design/SKILL.md> .
Design Examples From the Creator
Elaya shared the examples below in an October 24 showcase <https://x.com/elayadesigns/status/2114049200749175174> , crediting the custom skill alongside Claude, Cursor, and Higgsfield. These are creator showcase designs, rather than pages I’ve built or independently tested. Any metrics or logos shown belong to the examples and aren’t verified business results.
Notice the large headline and the puppet illustration in the first example. The illustration gives the idea of agent control a visual meaning.

 <https://substackcdn.com/image/fetch/$s_!JXly!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F669429e7-08b6-4cbf-97ad-d88cae65d714_1130x695.png> 

- 
Open the direct skill file <https://raw.githubusercontent.com/elayadesign/ai-design-skills/main/skills/landing-page-design/SKILL.md>  and save it as SKILL.md.
- 
Attach it to a new Claude chat, or upload it to a Claude Project.
- 
Tell Claude to follow the file, then paste the starter prompt below.
This attachment workflow is documented in the repository’s setup instructions <https://github.com/elayadesign/ai-design-skills> . No terminal required.
If you already use Claude Code, Cursor, or Codex, the repository also documents this optional installation command. It requires Node.js:
npx skills add elayadesign/ai-design-skills --skill landing-page-design

2. Give AI a Brief Before You Ask for a Website
I’d start by writing down the offer in plain English.
For a hypothetical resume coach, “Personalized career solutions for ambitious professionals” tells me almost nothing.
“Get feedback on your resume before you apply for your next product manager role” gives me something I can understand. The button could say “Book a Resume Review.”
Same business. Much clearer starting point.
Bring a reference screenshot too, if you have one. Explain the part you like: the large product photo, the readable headline, or the way the page makes the next step obvious.
“Make it premium” is hard to evaluate. “Keep the opening section this simple, with our product screenshot beside the headline” is a direction you can review.
Then fill in the brackets and paste this:
I'm attaching the landing-page-design SKILL.md from elayadesign/ai-design-skills.

Use this file as the design and process guide for a landing page for my business. Follow Part A (strategy and structure) before Part B (visual system). Ask all essential intake questions in ONE batch. Do not start building until I approve your proposed direction.

Here's what I know so far:
Business/brand: [NAME]
What I offer: [PRODUCT OR SERVICE]
Ideal customer: [AUDIENCE]
ONE primary action: [BOOK A CALL / BUY / JOIN WAITLIST / DOWNLOAD]
Where visitors come from: [INSTAGRAM / ADS / SEARCH / OTHER]
Brand personality: [3 ADJECTIVES]
Assets and proof I can provide: [LOGO / SCREENSHOTS / REAL TESTIMONIALS / NONE]
Reference websites: [LINKS OR NONE]
What I like about those references: [SPECIFIC DETAILS]

If something important is missing, ask me; if I can't answer, suggest a clear assumption and label it. Never fabricate testimonials, clients, statistics, prices, or guarantees. Omit any proof or guarantee section I can't support.

Before generating code, give me in this order:
1. One-sentence audience, offer, and conversion goal.
2. Page outline and section order.
3. Hero headline, subheadline, primary CTA, and honest proof line (only if available).
4. Three to five outcome-focused benefits.
5. A three-step 'how it works' section.
6. Six to twelve useful FAQs, using only facts I've supplied or confirmed.
7. SEO recommendation: index or noindex, with a reason.
8. Recommended layout type and why it suits this offer.

Wait for my approval. Then build section by section, following the attached skill's visual rules. Make it responsive, accessible, and usable, with working links and form behavior wherever supported. Test the 390px mobile layout and important interactive states. Don't claim a check passed unless you actually performed it.

If this chat cannot publish the website, show me what files I have and the steps required to deploy it.

Read the proposed copy before you approve it. Especially the headline.
If it could describe five unrelated businesses, send it back with the specific outcome your customer wants.
3. Fix the Sections That Feel Generic
Once you have a first version, resist the urge to type “make it better.”
I’d ask for a short audit, then review one section at a time. That makes it easier to see if the change actually helped.
Use this second prompt:
Audit this landing page against the attached landing-page-design SKILL.md. Identify five concrete issues that make it feel generic, unclear, inconsistent, or unfinished. Pay special attention to hierarchy, typography, spacing, section repetition, the primary CTA, mobile layout, and real-world content.

Improve ONE section at a time, with a short explanation of what you changed and why. Keep the approved messaging and brand direction. Do not add decorative gradients, generic cards, fake testimonials, or invented statistics just to fill space. Follow the skill's design tokens instead of making up new values.

Keep a short record of approved fonts, colors, spacing, button styles, and rejected design choices. Refer to it before making later changes.

“Design tokens” just means the reusable values behind the design, such as your colors and spacing sizes.
And keep the record of approved decisions. Otherwise, a later revision can quietly change the button style you liked or bring back a section you already removed.
One caveat: a gradient or a card can be useful. I’d remove it when it distracts from the offer or exists only to fill an empty patch of screen.
4. Test the Page Before You Share the Link
A screenshot can hide a broken form.
Before publishing, open the page on your phone. Tap the main button. Submit the form and check that the message actually arrives where it should.
Then use this final prompt:
Act as a launch QA reviewer. Inspect the site against the attached skill.

For each check, return PASS, NEEDS FIX, or NOT TESTED, followed by the evidence and any precise fix. Use a checklist, not a table.

Check:
- 390px mobile overflow and cut-off content
- Hero readability and primary CTA
- Navigation and all links
- Actual form submissions and validation
- Hover, keyboard focus, loading, empty, and error states where applicable
- Reduced-motion preference
- Image alt text
- Page title and meta description
- Favicon and social sharing image
- Footer legal links where relevant
- Placeholder or fabricated content

Don't claim an interaction works unless you actually tested it. Label checks that need manual browser testing. State which tools or browser access you're missing.

The 390px check is a useful starting point. Also check your actual phone and a desktop screen. One width won’t catch every layout problem.
And if Claude produces code or a preview, check what still needs to happen before the site is live. Hosting and form connections may need separate setup.
Your First Project
Pick one page you’ve been meaning to build. A service offer, a portfolio landing page, or a waitlist for something you’re making.
Give it one main action. Bring your own screenshots and whatever real proof you have, even if that’s just a clear demonstration of the product.
For a portfolio, save the first version and the revised one. Explain the decisions you made. That’s a useful way to show a potential client or employer how you work with AI.
The skill gives you a process. You still get to decide if the result makes sense for your business.
Credit to elayadesign <https://github.com/elayadesign/ai-design-skills>  for the underlying open-source skill. This guide is independent and isn’t affiliated with the author.
If you know someone who is building a website with AI, please share this with them.
That’s it from me today.
Till next time. Stay tuned as I will share best resources from both my Harvard and Google networks to bring the best to you. Let’s up skill together. Aspyre higher!
Share <https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look?action=share> 

15
8
2

Share

Discussion about this post

CommentsRestacks

 <https://substack.com/profile/7221094-jen-nordhem> 

Jen Nordhem <https://substack.com/profile/7221094-jen-nordhem> 

Nov 10 <https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look/comment/383713120> 

In general, I think these are good step-by-step recommendations however, if you have a landing page, you likely also need a system for designs of your several other types of assets like a newsletter and social media. If that’s the case, I prefer starting from a design system rather than instructing the AI on building out of bespoke design just for the website. 

Like

Reply

Share

 <https://substack.com/profile/4429439-aakash-gupta> 

Aakash Gupta <https://substack.com/profile/4429439-aakash-gupta> 

Nov 9 <https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look/comment/383087445> 

did you try the skill on your own site yet?

Like

Reply

Share

2 replies by Abhijay Arora Vuyyuru and others <https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look/comment/383087445> 6 more comments... <https://abhijayvuyyuru.substack.com/p/how-to-make-your-website-not-look/comments> 

TopLatestDiscussions

### Ready for more?

Subscribe

© 2026 Abhijay Arora Vuyyuru · Privacy <https://substack.com/privacy>  ∙ Terms <https://substack.com/tos>  ∙ Collection notice <https://substack.com/ccpa> 
 Start your Substack <https://substack.com/signup> Get the app <https://substack.com/app/app-store-redirect> 
Substack <https://substack.com>  is the home for writing, <https://substack.com/get-started>  podcasting, <https://substack.com/podcasts>  and media founders. <https://substack.com/startups> 

 <https://enable-javascript.com/>

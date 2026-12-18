# Fable 5.2: Five Insane Things You Can Build in One Prompt (Prompts Included)

Source: https://abhijayvuyyuru.substack.com/p/fable-52-five-insane-things-you-can

# AI Action Letter

SubscribeSign in

# Fable 5.2: Five Insane Things You Can Build in One Prompt (Prompts Included)
### AI Action Letter #100: Copy the Prompts to Build a 3D Film, a Browser Game, Animated App Screens, and More

 <https://substack.com/@abhijayaroravuyyuru> 

Abhijay Arora Vuyyuru <https://substack.com/@abhijayaroravuyyuru> 

Nov 11, 2026

10
1
1

Share

Hey folks,
100 issues!! That’s a pretty special number for me. Thank you for being a part of this WILD journey. 
And for this one, I wanted to give you something you can actually build. Something you can open, play, or put in a portfolio.
Fable 5.2 just launched on November 9 <https://www.anthropic.com/claude-fable-and-mythos-5-2> . But a model announcement doesn’t tell you what to type when you open Claude.
A blank prompt box. Still the same problem.
So I’ve pulled together five builds from the reference guide, with the prompts you can use to make your own versions. A cinematic room in Blender. A playable shooter. App screens that move. And two much stranger experiments.
One prompt means one starting brief. Claude may still write code, run tools, inspect its output, and spend hours fixing things. These aren’t promises of identical results on your first try.

 <https://substackcdn.com/image/fetch/$s_!PKZh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fad902912-607c-4f95-94e4-ea87fee7559c_1536x1024.png> 
Before we start, do you know someone who wants to break into AI? Could you please share this with them? It helps me keep my writing ad-free.

Share <https://abhijayvuyyuru.substack.com/p/fable-52-five-insane-things-you-can?action=share> 
And if you are not a subscriber yet, consider subscribing. It just tells me someone out there values my writing.

Subscribe

## Before You Paste Anything

Open Claude Code or a Claude desktop workflow that can run code and inspect files. Select Fable 5.2 where it’s available to your account. A text-only chat won’t have everything these projects need.
Use a separate folder for the project. Replace the bits in [brackets] with your own idea. And start with a small version before asking for the full production.
I’ve labeled the prompts carefully:
- 
Build-your-own prompt: My reconstruction from the guide. The creator hasn’t shared their exact prompt.
- 
Original prompt or ask: The wording reproduced in the guide. Any suggested follow-up is labeled separately.
The examples and run figures below come from the supplied reference guide, with links to each creator. They’re their builds, not projects I’m claiming to have personally reproduced. The last two are creative references from the guide, rather than independently verified Fable 5.2 launch demos.
## 1. A Whole 3D Room, Built and Filmed in Blender

 <https://substackcdn.com/image/fetch/$s_!Zk4J!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F83c4f837-f398-46cc-a1bd-a835ad7d1b34_1200x675.jpeg> 
Preview from Riley Brown’s actual demo. Watch the original on X. <https://x.com/rileybrown/status/2119902109709537708>  Your output will vary with the prompt and setup.
Creator: Riley Brown <https://x.com/rileybrown/status/2119902109709537708> 
The guide describes a room built entirely with code, followed by animated camera shots, cloud rendering, colour grading, titles, and sound.
It lists 13 camera shots, 10 RunPod GPUs, and a 4K render in 52 minutes for $5.75. That’s the reported run, not a budget estimate for your project. Model usage may be separate.
I’d try a 10-second desk scene first. One room. One small action. Enough to see if the lighting and camera work hold up.
Build-your-own prompt:
Make a 45-second 3D short film in Blender, entirely from code.

Scene: [a cozy desk by a window: laptop, lamp, plant, one small character].
Story: [someone types one sentence, then the work happens overnight].
Look: warm, cinematic, shallow depth of field. Light moves from golden hour to night to sunrise.

Do it in this order and show me a still after each step:
1. Write Python that builds every object and material. No downloaded assets.
2. Plan 10+ camera shots as a shot list, then animate them.
3. Render 3 test frames at low quality and fix what looks wrong.
4. Render the final at [1080p / 4K]. If it would take over an hour on this machine, tell me the cheapest cloud GPU option and its cost before you spend anything.
5. Colour grade, add an opening and closing title, and export one MP4.

Don't ask me questions. Make the choices a film director would.
Make it useful: Change the scene to a product you want to explain. A desk setup, a packaging concept, or a tiny architectural walkthrough. Give the film one clear purpose.
## 2. A Playable First-Person Shooter in Your Browser

 <https://substackcdn.com/image/fetch/$s_!KE9l!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9ecaafd1-107b-4ae4-92da-b93153e11fa4_1200x665.jpeg> 
Felix Rieseberg’s actual browser game. Watch the gameplay on X. <https://x.com/felixrieseberg/status/2119925633564463609> 
Creator: Felix Rieseberg <https://x.com/felixrieseberg/status/2119925633564463609>  | Open the game <https://claude.ai/artifact/BGY1SztrAYcJQHSsnHHGmp> 
This is the expensive example.
The guide describes an 8-hour run with no human feedback, with models, textures, and sound made from scratch. Its quoted equivalent API cost is about $550.
That’s a reason to scope your first attempt tightly. One level and a working objective beat a sprawling world you can’t finish.
Build-your-own prompt:
Build a complete first-person shooter that runs in the browser.

Setting: [a container port at dusk].
Goal for the player: [shut down three relays, then escape].

Rules:
- Make everything yourself: 3D models, textures, sound effects, music, UI. No external assets or libraries beyond a 3D engine.
- One finished level with enemies, an objective, a HUD, a win screen and a lose screen.
- Play-test it yourself. After every major feature, run the game, take screenshots, and fix what you see before moving on.
- Keep a short log of what you built and what you fixed.

Work on your own until it is fun and has no known bugs. Don't stop to ask me anything. When you finish, give me the link to play it.
For your first attempt, I’d add this constraint to the same brief:
Start with a small playable prototype. Use local tools only. Don't deploy publicly, rent compute, or purchase services. If any paid service is needed, stop and give me the estimated cost first. Report what you tested and any known limitations.
Make it useful: Build a game around something you’re learning. An escape room for SQL concepts, for example. Then record a short walkthrough and explain how you checked that it works.
## 3. Animated App Screens That Look Like a Product Demo

 <https://substackcdn.com/image/fetch/$s_!D6po!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa0f7b976-2ef0-4d13-b379-a85cf68afe95_1200x900.jpeg> 
Dominik’s animated interface demo. See the cards in motion on X. <https://x.com/dominikmartn/status/2120154832694858224> 
Creator: Dominik (@dominikmartn) <https://x.com/dominikmartn/status/2120154832694858224> 
This would be my first pick for most readers.
The reference is a set of animated interface cards for splitting a bill with friends: payments, chat, a calendar, and little interactions that make the design feel alive.
You can give this a very clear finish line: one HTML file, working in a browser, with the interactions visible.
Build-your-own prompt:
Design the interface for [an app that splits a dinner bill between friends].

Show it as one page of 15 to 20 small interface cards on a light grey canvas: [a calendar, a "send money" sheet, a people list with checkmarks, an amount stepper, a voice message, a chat thread, a tip slider, a split-by menu, a progress ring, a keypad, a receipt upload, a rating].

Style: soft white cards, large rounded corners, one accent colour ([fresh green]) plus black. Generous spacing. Real names, dates and amounts, never placeholder text.

Motion: every card plays a short loop of someone using it: typing, tapping, sending, toggling. Smooth and quick, like a product launch video.

Build it as a single HTML file. Open it, look at it, and keep refining the spacing and type until a senior product designer would sign it off.
Use fictional example people and amounts. An animated payment screen is a design demo, not a working payment system.
Make it useful: Replace the dinner app with a job application tracker. Show an interview calendar, an application status card, and an offer comparison. Now you’ve got a portfolio concept you can explain in a minute.
## 4. A Film About Human Progress, With Its Own Score

 <https://substackcdn.com/image/fetch/$s_!kdB9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdb5cfc93-d393-4217-878a-5a5a9492ee07_567x319.png> 
Earlier creative reference from @imjustnewatai. The original post labels the model Fable 5.5, so this is not a verified Fable 5.2 output. Watch the original film on X. <https://x.com/imjustnewatai/status/2106081142143168580> 
Creator: @imjustnewatai <https://x.com/imjustnewatai/status/2106081142143168580> 
The guide describes a three-minute animated film that moves from fire and farming to the web, then imagines the decades ahead. No stock footage or stock music.
The original prompt is almost annoyingly short.
Original prompt, as reproduced in the guide:
a video of all human progress, then 30 years into the future
Optional follow-up from the guide:
Make it about 3 minutes. Draw every frame in code and compose your own score. No stock footage or stock music. Put each milestone on a single timeline so I can feel how fast things speed up.
If you want one starting prompt, combine those two passages before sending. The combined version is an adaptation, not the creator’s original wording.
I’d also ask it to label the future section as speculation and list sources for historical dates. Beautiful animation won’t rescue an incorrect timeline.
Make it useful: Tell the story of the field you want to work in. How software development changed. How a supply chain works. Pick a subject you understand well enough to check.
## 5. An AI Self-Portrait Built With Code and Sound

 <https://substackcdn.com/image/fetch/$s_!ckV8!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3f5e1542-3c26-4a82-9b15-15465c522928_567x319.png> 
Earlier Claude Fable self-portrait shared by VOID on July 3, 2026. This predates the Fable 5.2 launch and is included as creative inspiration. Watch the original on X. <https://x.com/VoidStateKate/status/2073146169635598768> 
Creator: VOID (@VoidStateKate) <https://x.com/VoidStateKate/status/2073146169635598768> 
This one’s weird. In a good way.
According to the guide, Claude chose to build its own rendering and ASCII art tools rather than use the offered video generators. The result was a self-portrait with sound.
Treat that as a creative output. It doesn’t tell us that the model has an inner life.
Original ask, as reproduced in the guide. The full prompt wasn’t shared:
Show me your maximally expressive form.
Suggested follow-up from the guide:
Don't use an image or video generator. Build whatever tools you need yourself, right here, and use them to make a 60-second self-portrait with sound. Choose the medium that feels most like you, and tell me why you chose it.
For one starting brief, combine the ask and follow-up. Again, that’s your adapted prompt.
Make it useful: Ask for a visual identity for a fictional project: a coding club, an educational series, or a music event. Give it a duration and an export format so you get something you can actually use.
## The Part I’d Copy From All Five

The interesting bit is the loop inside the task: make it, look at it, fix it.
A good brief describes the finished thing and gives Claude a way to check its work. For a film, that’s test frames. For a game, it’s playing through the level. For an interface, it’s checking the layout in a browser.
Here’s the reusable ending I’d add to my own prompts:
Build a small complete version first. Run it and inspect the actual output. Fix the most obvious problems, then check it again. Give me the finished files, instructions to open them, and a short list of what you tested and what still needs work. Ask before spending money or publishing anything publicly.
My suggestion for today: start with the animated app interface. Change the idea to something relevant to your work. Finish it. Then write three sentences explaining what you asked for, what came back wrong, and what you changed.
A small finished project. Something you can show.
That’s how I’d use issue #100.
If you know someone who wants to build their first AI project, please share this with them.
Share <https://abhijayvuyyuru.substack.com/p/fable-52-five-insane-things-you-can?action=share> 

That’s it from me today.
Till next time. Stay tuned as I will share best resources from both my Harvard and Google networks to bring the best to you. Let’s up skill together. Aspyre higher!

10
1
1

Share

Discussion about this post

CommentsRestacks

 <https://substack.com/profile/162196024-andrii-tretiak> 

Andrii Tretiak <https://substack.com/profile/162196024-andrii-tretiak> Nov 11 <https://abhijayvuyyuru.substack.com/p/fable-52-five-insane-things-you-can/comment/385035890> 

Congrats on 100 issues! The "make it, look at it, fix it" loop at the end is the most useful part for me. One thing I'd add from experience: it works even better when the one who looks is not the one who made it. When the same agent checks its own output, it tends to be kind to itself, and a separate reviewer finds a lot more.

Like

Reply

Share

TopLatestDiscussions

### Ready for more?

Subscribe

© 2026 Abhijay Arora Vuyyuru · Privacy <https://substack.com/privacy>  ∙ Terms <https://substack.com/tos>  ∙ Collection notice <https://substack.com/ccpa> 
 Start your Substack <https://substack.com/signup> Get the app <https://substack.com/app/app-store-redirect> 
Substack <https://substack.com>  is the home for writing, <https://substack.com/get-started>  podcasting, <https://substack.com/podcasts>  and media founders. <https://substack.com/startups> 

 <https://enable-javascript.com/>

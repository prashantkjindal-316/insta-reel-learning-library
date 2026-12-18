# Don’t Use Claude Code Without These 5 Plugins

Source: https://abhijayvuyyuru.substack.com/p/dont-use-claude-code-without-these

# AI Action Letter

SubscribeSign in

# Don’t Use Claude Code Without These 5 Plugins
### AI Action Letter #85: Install Plugins That Cut Token Waste, Remember Your Project, and Stop Repeating Work

 <https://substack.com/@abhijayaroravuyyuru> 

Abhijay Arora Vuyyuru <https://substack.com/@abhijayaroravuyyuru> 

Sep 28, 2026

11
1
4

Share

Hey folks,
For AI Action Letter #85, I wanted to turn my five-tool script into something you can actually keep beside your next Claude Code session.
The install commands. The prompts. The checks that tell you whether the tool helped.
Because collecting tools is easy. Finishing your project without repeating the same instructions is the part that matters.
So here’s the full setup guide for OmniRoute, claude-mem, Headroom, Claude Code Setup, and Task Observer, in the same order as my script.
One distinction before we start: only claude-mem and Claude Code Setup are plugins. OmniRoute is a model gateway, Headroom can run as a proxy, and Task Observer is a skill. A proxy passes requests through another service. A skill packages instructions for a repeatable workflow.

 <https://substackcdn.com/image/fetch/$s_!KtLf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F41af49b7-0e36-4f6e-a6af-cab5146dffbe_1735x907.png> 
You don’t need all five. Pick the problem you keep running into.
Before we start, a humble request. Do you know someone who wants to break into AI? Could you please share this with them? It helps me keep my writing ad-free.
Share <https://abhijayvuyyuru.substack.com/p/dont-use-claude-code-without-these?action=share> 
And if you are not a subscriber yet, consider subscribing. It just tells me someone out there values my writing.

Subscribe

## Your Five-Tool Map

- 
Hitting model limits: OmniRoute helps route requests to another available provider.
- 
Repeating past decisions: claude-mem adds searchable session history.
- 
Feeding the model huge logs: Headroom compresses context before it goes onward.
- 
Unsure which automations fit: Claude Code Setup recommends options for your repository.
- 
Making the same corrections: Task Observer captures improvement opportunities for later review.

 <https://substackcdn.com/image/fetch/$s_!cLWg!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6de1a6a2-eb31-4368-966f-2015e9024611_1520x855.jpeg> 
## Before Installing: Check What Claude Already Remembers

Claude Code already has project instructions in CLAUDE.md and built-in auto memory. A fresh conversation doesn’t necessarily start with zero project knowledge. Anthropic’s memory guide <https://code.claude.com/docs/en/memory>  explains what persists and how to inspect it.
Run this inside Claude Code:
/memory
Then use this baseline prompt:
Review this repository and its existing CLAUDE.md. Don't edit files.

Identify the package manager, test commands, and project conventions.
Show file evidence for each finding. Label anything you can't verify.

Propose a short update for one instruction I keep repeating.
Don't invent commands or include credentials.
If that solves your problem, stop there. One less thing to maintain.
## 1. OmniRoute: Give Your Session a Backup Route

Type: Local model gateway. Use it when: model availability keeps interrupting your work.
OmniRoute gives compatible tools one endpoint for multiple providers. Its current repository advertises more than 350 providers, so the script’s “200+” is a conservative shorthand. That catalog isn’t the same as having an account or usable quota with every provider.
The project also advertises roughly 1.62 billion free-tier tokens per month across its catalog. That’s a changing aggregate across providers, eligibility requirements, and shared quota pools. It isn’t a personal allowance or a promise of free Claude usage. OmniRoute repository and free-tier methodology <https://github.com/diegosouzapw/OmniRoute> 
What happens when a route fails?
A configured fallback can try another eligible model. The auto route considers available connections and favors the last successful provider. Set your allowed providers deliberately; don’t assume every installation follows one universal fallback order.
Install in your terminal:
npm install -g omniroute
omniroute
Open the local dashboard at http://localhost:20128 and configure the providers you intend to use.
In a second terminal, preview the profile setup:
omniroute setup-claude --dry-run
After reviewing the preview:
omniroute setup-claude
omniroute launch --profile YOUR_GENERATED_PROFILE_NAME
Replace the capitalized placeholder with a profile the command created. Select an appropriate fallback route if automatic switching is your goal; a fixed model profile alone doesn’t establish your desired fallback policy.
If you’re configuring the endpoint manually: merge this fragment into your existing settings rather than replacing the whole file.
{
  "env": {
    "ANTHROPIC_BASE_URL": "http://localhost:20128"
  }
}
Don’t add /v1. Claude Code appends its message path. Authentication is separate: the launch command supplies the configured token through ANTHROPIC_AUTH_TOKEN; the generated profile doesn’t store that token. Restart Claude Code after environment changes. Claude Code configuration and troubleshooting <https://github.com/diegosouzapw/OmniRoute/wiki/Claude-Code-Configuration> 
Try this on a sample repository:
Read this small project and explain how its main function works.
Don't change files. Identify one edge case and propose a test for it.
Separate what the code shows from what you're assuming.
Check the gateway’s request records for the provider and model used. Run the proposed test yourself. The assistant saying “I’m Claude” isn’t evidence of which model answered.
The tradeoff: a fallback to another provider can change quality, tool behavior, and where your code is processed. Keep client work on approved providers. If you rarely hit limits, skip this tool for now.
## 2. claude-mem: Remember the Decisions Behind Your Files

Type: Third-party plugin. Use it when: you need to recover what happened in earlier sessions.
CLAUDE.md can tell Claude which package manager you use. Session history can help explain why you rejected an approach last Tuesday.
claude-mem captures activity, compresses it, and retrieves relevant context later. Its documented architecture uses lifecycle hooks, SQLite storage, and Chroma for semantic search. Project and installation <https://github.com/thedotmack/claude-mem> 
Install inside Claude Code:
/plugin marketplace add thedotmack/claude-mem
/plugin install claude-mem
Restart Claude Code.
The useful part is selective retrieval:
- 
search returns a compact index with observation IDs.
- 
timeline shows context around promising results.
- 
get_observations retrieves full details for the IDs worth reading.
The README gives approximate sizes of 50 to 100 tokens per search result versus 500 to 1,000 for a full observation. Its roughly 10x savings claim concerns filtering before fetching details, not a guaranteed 90% reduction in your total bill. Memory search guide <https://docs.claude-mem.ai/usage/search-tools> 

 <https://substackcdn.com/image/fetch/$s_!e_Vd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F672a1481-25bb-4dcc-86a3-b49a4a32efcf_1520x855.jpeg> 
A two-session test:
In a practice project, make a harmless decision. For example, choose CSV rather than JSON for an export and explain why.
Start a new session and paste:
Search our saved session history for the export-format decision.
Start with the search index, inspect the surrounding timeline,
and retrieve only the observations needed to answer.

What did we choose, why, and which observation IDs support it?
If nothing was saved, say so. Don't invent a memory.
Check the answer against the original decision. Useful evidence beats confident recall.
If it doesn’t work: confirm the plugin is installed, restart, and use the project’s troubleshooting guide. Missing history and failed retrieval are different problems.
The plugin’s <private> tags exclude content from its storage. They don’t remove something you’ve already sent to a model provider or another logging system. Keep credentials out of the conversation.
Resources: Repository <https://github.com/thedotmack/claude-mem>  · Search workflow <https://docs.claude-mem.ai/usage/search-tools> 
## 3. Headroom: Stop Paying Attention to Repetitive Output

Type: Proxy or library. Use it when: logs, JSON responses, and repeated tool output fill your sessions.
Imagine asking about one failing test and sending hundreds of nearly identical log lines with it.
Headroom compresses context before the model receives it. Originals can be cached locally for retrieval through headroom_retrieve when detail matters. Headroom repository <https://github.com/headroomlabs-ai/headroom> 
The project’s reported examples show why workload matters:
- 
Code search: 21% fewer tokens.
- 
GitHub issue triage: 30% fewer.
- 
Codebase exploration: 42% fewer.
- 
Incident debugging: 57% fewer.
The repository also advertises 60% to 95% reductions for JSON. These are different tests, not a single savings rate you should expect. The separate benchmark documentation includes results for specific versions and payloads. Benchmark details <https://docs.headroomlabs.ai/docs/benchmarks> 
Install the CLI with uv:
uv tool install --python 3.13 "headroom-ai[all]"
headroom wrap claude
Already using a suitable Python environment? The documented alternative is:
pip install "headroom-ai[all]"
Choose one installation route. The npm package is a TypeScript library and doesn’t provide this CLI.
In another terminal:
headroom doctor
headroom perf
The wrapper also sets up Serena for code navigation by default. If you only want to test the context proxy, the documented opt-out is:
headroom wrap claude --code-memory none
For manual proxy setup, headroom proxy --port 8787 starts the service. Follow the installation and proxy docs for the matching upstream configuration. Headroom documentation <https://docs.headroomlabs.ai/> 
Run a fair before-and-after comparison:
Use the same saved log, model, and question in two fresh sessions. Paste:
Find the first actionable failure in this test log.
Give the exact error, file, and next diagnostic step.

Separate observed facts from guesses. If compression removed detail,
retrieve the original before quoting the error.
Don't change files.
Record tokens, elapsed time, and whether the answer found the right failure. Fewer tokens aren’t useful if the important clue disappears.
Skip it when: your sessions mostly contain short prompts and compact source files. Start with a workload that actually has repetition.
## 4. Claude Code Setup: Find the Automations Your Repo Needs

Type: Official Anthropic plugin. Use it when: you don’t know which hooks, integrations, or skills fit your project.
This is my first recommendation for someone who wants a practical starting point.
The plugin reads your codebase and recommends one or two automations in each category. The recommender is read-only. It doesn’t install everything it suggests. Official README <https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-code-setup/README.md> 
The five categories, in plain English:
- 
MCP servers: outside tools or information, such as Context7 for documentation or Playwright for browser work.
- 
Skills: reusable instructions for a task, such as frontend design.
- 
Hooks: actions triggered at defined moments, such as formatting after an edit.
- 
Subagents: specialist reviewers for security, performance, or accessibility.
- 
Slash commands: shortcuts for common workflows, such as a test or review command.
Those are examples from the plugin’s README, not promises about what your project needs.

 <https://substackcdn.com/image/fetch/$s_!F0TM!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd0692e8e-f00d-4333-8930-0de1a8936e00_1520x855.jpeg> 
Install inside Claude Code:
/plugin install claude-code-setup@claude-plugins-official
Then paste:
Recommend automations for this project. Keep the review read-only.
My recurring problem is: [describe it].

Choose the two recommendations most likely to help.
For each, cite a file or workflow that makes it relevant.
Explain its trigger, required permissions, and a verification step.

Tell me which one to try first. Don't install anything yet.
What a useful answer looks like: “This repository already uses a formatter. A post-edit formatting hook would address the formatting corrections you described.”
A list of ten fashionable integrations doesn’t count.
If installation fails, open /plugin and inspect the available marketplace entries. Plugin installation guide <https://code.claude.com/docs/en/discover-plugins> 
## 5. Task Observer: Turn Repeated Corrections Into Better Skills

Type: Skill. Use it when: the same missed step keeps appearing across your work.
This is the fifth tool from my script: Task Observer by Eoghan Henn / rebelytics, released under CC BY 4.0. It comes from the “One skill to rule them all” project. Original project and author <https://github.com/rebelytics/one-skill-to-rule-them-all> 
It looks for repeatable workflows, friction in existing skills, and opportunities to simplify how you work. Observations become proposed improvements you can review.
Think of a portfolio project where Claude repeatedly calls a page finished before anyone checks its mobile layout. That’s a candidate for a better review procedure.
Install from your terminal:
npx skills add rebelytics/one-skill-to-rule-them-all --skill task-observer
Follow the installer’s prompts for Claude Code and your preferred scope. Keep the full skill bundle, including its reference and helper files. Copying only SKILL.md can leave features missing. Installation and user guide <https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/USER-GUIDE.md> 
Activate it, then test a fresh session.
Use the project’s current environment and activation instructions <https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/references/environments.md>  to configure your CLAUDE.md. A concise instruction to adapt is:
At the start of a task-oriented session, invoke task-observer
and execute its Session Start Protocol before beginning the work.
Use our configured persistent workspace for observations.
Stage proposed skill changes for review; don't apply them automatically.
Installing a skill and running its startup procedure are separate steps. Verify the invocation in a new session, not just the session where you installed it.
Where the useful output goes:
- 
skill-observations/observation-log/: individual observation files in your configured workspace.
- 
skill-updates/: proposed skill updates for review and installation.
Older instructions mention skill-observations/log.md. The current guide describes one file per observation, with migration support for that older format.
At the end of a session, ask:
What useful observations did task-observer record in this session?
Show the saved file paths and the evidence behind each observation.
Separate repeated problems from one-off preferences.
Don't claim something was saved unless the file exists.
For your weekly review:
Review open Task Observer observations against my existing skills.
Group duplicates and select the three changes most worth making.

For each, show the supporting observation and proposed change.
Explain how we'll test it and when it shouldn't apply.
Stage the updates for my review. Don't overwrite live skills.
The current skill includes a review reminder when open observations remain and more than seven days have passed. You can also choose your own review cadence. The process needs persistent storage for file-based continuity; chat-only environments use a handoff document instead. Workflow and storage details <https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/USER-GUIDE.md> 
Small correction. Saved evidence. One better workflow.
## The Gotcha: OmniRoute and Headroom Need Deliberate Routing

Both tools can affect ANTHROPIC_BASE_URL. For a launched Claude Code process, that setting resolves to one endpoint.

 <https://substackcdn.com/image/fetch/$s_!W0lF!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb0ddadf5-67f3-4872-84f2-3b470557da69_1520x855.jpeg> 
Setting it twice doesn’t create this automatically:
Claude Code -> Headroom -> OmniRoute -> model provider
Start with one route:
- 
Availability is the problem: test OmniRoute first.
- 
Bulky tool output is the problem: test Headroom first.
To combine them, configure the upstream connection deliberately and check both services’ request records. Save your previous settings before changing them. Restore those settings and restart Claude Code if you need to revert. OmniRoute endpoint guide <https://github.com/diegosouzapw/OmniRoute/wiki/Claude-Code-Configuration> 
## Common Mistakes Worth Avoiding

- 
Installing all five at once. You’ll struggle to identify which change caused the improvement or failure. Add one, test it, then decide.
- 
Treating free-tier totals as your personal quota. Check the provider accounts, access rules, and limits you actually have.
- 
Adding /v1 to OmniRoute’s base URL. Use the gateway root described in its guide.
- 
Expecting memory to be infallible. Ask for the saved observation behind the answer.
- 
Installing Task Observer without checking activation. Confirm a fresh session runs the startup procedure and produces evidence.
- 
Accepting every recommendation. Keep the one that fixes a problem you’ve actually seen.
- 
Measuring only token count. Check correctness and time spent fixing the output, too.
## Your First 20 Minutes

Here’s the order I’d use, even though the tool sections follow my script:
- 
Minutes 0 to 5: inspect /memory and the project instructions.
- 
Minutes 5 to 10: ask Claude Code Setup for two relevant recommendations.
- 
Minutes 10 to 15: run a small representative task and note the corrections it needed.
- 
Minutes 15 to 20: choose one tool based on that evidence. Plan the installation and its verification test.
That’s a time budget, not a promise that every installation finishes in 20 minutes.
If you open Claude Code occasionally for small scripts, start with project instructions and the setup recommendation. A memory database or continuous observation process may be more upkeep than you need.
## Copy This Evaluation Note Into Your Project

Task I repeated:
Problem I wanted to fix:
Tool and version:
Model/provider used:
Baseline result:
Result after the change:
Tokens and elapsed time, if available:
Manual corrections still needed:
Evidence that the tool was active:
Keep, adjust, or remove:
For a portfolio project, this also gives you a concrete interview story. You can explain what changed, how you checked it, and where it still failed.
## Keep These Resources Handy

- 
OmniRoute: Repository <https://github.com/diegosouzapw/OmniRoute>  and Claude Code setup <https://github.com/diegosouzapw/OmniRoute/wiki/Claude-Code-Configuration> .
- 
claude-mem: Repository <https://github.com/thedotmack/claude-mem>  and memory search guide <https://docs.claude-mem.ai/usage/search-tools> .
- 
Headroom: Repository <https://github.com/headroomlabs-ai/headroom> , documentation <https://docs.headroomlabs.ai/> , and benchmark methodology <https://docs.headroomlabs.ai/docs/benchmarks> .
- 
Claude Code Setup: Official README <https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-code-setup/README.md>  and plugin installation help <https://code.claude.com/docs/en/discover-plugins> .
- 
Task Observer: Original project <https://github.com/rebelytics/one-skill-to-rule-them-all> , user guide <https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/USER-GUIDE.md> , and activation instructions <https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/references/environments.md> .
- 
Built-in project memory: Anthropic’s memory guide <https://code.claude.com/docs/en/memory> .
This issue is free. Model-provider charges and usage limits still apply. Commands and project claims were checked against the linked documentation on September 28, 2026; I haven’t independently benchmarked every combination.
Pick the correction you’re tired of typing. Fix that one first.
If you know someone who keeps rebuilding their Claude Code setup instead of finishing their project, please share this with them.
Share <https://abhijayvuyyuru.substack.com/p/dont-use-claude-code-without-these?action=share> 
That’s it from me today.
Till next time. Stay tuned as I will share best resources from both my Harvard and Google networks to bring the best to you. Let’s up skill together. Aspyre higher!

11
1
4

Share

Discussion about this post

CommentsRestacks

 <https://substack.com/profile/557612953-halfcycle> 

Halfcycle <https://substack.com/profile/557612953-halfcycle> Oct 12 <https://abhijayvuyyuru.substack.com/p/dont-use-claude-code-without-these/comment/359312154> 

The evaluation note is the best part, especially "manual corrections still needed". That line usually exposes the problem none of the tools touch: most of the instructions you repeat are decisions nobody wrote down, so memory brings back what was said rather than what was decided.
That is where Halfcycle fits: one install, npx halfcycle, inside Claude Code. It asks the open decisions before anything is built, records them for every session and agent, and sizes the process to the task, so there is no stack of tools to assemble and keep working. Worth running through your evaluation note alongside the five.
Abhijay, after a few weeks with these, which manual correction kept coming back?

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

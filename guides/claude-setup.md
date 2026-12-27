# Set Claude up properly

The same plugins turn up again and again in these reels. Installing them all makes Claude worse, because it has to choose between them. Do these in order and stop when your problem goes away.

## 1. Tell it how to talk to you

Settings, then the instructions box. This one is worth pasting. Two creators saved in this library use almost the same text ([reel](https://www.instagram.com/p/DZDR6Cpjqxo/)) ([reel](https://www.instagram.com/p/DeG5wEzEpfR/)), and this is our shorter version.

```text
Be my advisor, not my assistant. If my plan has a hole, say so first.
Mark claims as certain, likely or guessing. If most of it is a guess, tell me at the top.
If you disagree, give me the reason, what you would do instead, and what your way could cost me.
No flattery. Do not change your mind unless I give you something new.
```

## 2. Know which piece does what

| When | Use |
|---|---|
| You say the same thing every session | CLAUDE.md |
| You repeat the same job | a skill |
| Something must happen every single time | a hook |
| It needs data from another app | a connector |
| A big side job would fill up the chat | a subagent |

This table is from the Jack Roberts guide noted in `skills/saved-learnings/references/claude-tooling.md`.

## 3. Use a Project for anything that lasts

Put your files and rules in once. Then for bigger asks, say what the background is, say what you want, and ask Claude to criticise its own draft before it gives you the final one ([reel](https://www.instagram.com/reel/DdcxY44OeYW/)).

## 4. Turn a repeated job into a skill

Do it once together and correct as you go. Then ask for the skill. Type `/skill-creator` and describe the job ([reel](https://www.instagram.com/reel/DfuaROkO5ca/)). Test it on a new case, including one it should turn down.

Every couple of weeks, ask this. You do not need a plugin for it ([reel](https://www.instagram.com/reel/DgA1N4CEzOk/)).

```text
Look back over our recent sessions. List the mistakes you repeated, how I like to work, and the jobs worth turning into a skill.
Suggest changes. Do not make any until I say yes.
```

## 5. Add a connector only for a named reason

Playwright if Claude needs to open and test a page. Firecrawl if it needs clean text from sites. Context7 if it keeps using old code docs. Give each one the least access that works ([reel](https://www.instagram.com/reel/DfSKSKUNroJ/)).

## 6. If you install one skill pack, read it first

[Superpowers](https://github.com/obra/superpowers) is the one that comes up most for building, because it makes Claude plan and test before it codes ([reel](https://www.instagram.com/reel/DgX9Vr9yQz3/)). Before you install anything, open the repo. Look for install scripts and hooks, since those run by themselves. [SkillSpector](https://github.com/NVIDIA/SkillSpector) is a scanner made for this ([reel](https://www.instagram.com/reel/Dfpft-xO0GU/)). The sheet `library/github-repos.csv` says which repos we looked inside.

You already have about 150 skills in the `skills/` folder here. Check that before you go looking.

## What to skip

"Secret codes" like /godmode and L99. They are not real commands ([reel](https://www.instagram.com/reel/DZ5DkRFp6or/)) ([reel](https://www.instagram.com/p/DX1uVN7CTbJ/)). If you like one, write the request out in full or save it as your own command. Tools that send your work through other model providers, like OmniRoute, for anything private ([reel](https://www.instagram.com/reel/Dd2StfQvPij/)). And the skill that claims to strip hidden watermarks, which shows no evidence there are any ([reel](https://www.instagram.com/reel/DcKF9FNygnP/)).

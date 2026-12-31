---
name: llm-council
description: Run a hard decision past five advisors who think in clashing ways, have them review each other blind, then give one verdict and one first step. Use when the user says "council this", "run the council", or asks for a decision where being wrong is costly, such as a price, a launch, a pivot, a hire, a positioning choice or weak copy. Do NOT use for facts, summaries or writing tasks.
---

# LLM Council

One answer from one model gives you one angle. For a costly decision you want the angles to argue first.
This skill is adapted from Andrej Karpathy's LLM Council idea (several models answer, review each other
anonymously, and a chairman writes the final answer). Here the "models" are sub-agents with different
ways of thinking. Source: a PDF shared on Instagram, 31 December 2026, rewritten in our own words.

## When to use it

Good: "Should I price at 499 or 999 rupees?", "Which of these three headlines is strongest?",
"Should I build the app now or test with a waitlist?", "What is weak in this landing page?"

Not for: a fact with one right answer, a summary, or "write me a post". Those are not decisions.

If the user only wants to hear yes, warn them once: the council is built to say what they may not want to hear.

## The five advisors

1. **Contrarian.** Assumes there is a fatal flaw and hunts for it.
2. **First principles.** Asks what problem we are really solving. May say the question is wrong.
3. **Expansionist.** Looks only for the bigger upside everyone is missing. Ignores risk.
4. **Outsider.** Knows nothing about the user or the field. Catches what is obvious only to insiders.
5. **Executor.** Asks one thing: what do you do on Monday morning? No clear first step means a weak idea.

They pull against each other on purpose: downside against upside, rethink against just do it, and the
Outsider keeps both honest.

## Steps

1. **Gather context (30 seconds at most).** Read CLAUDE.md, any memory folder, files the user named, and
   past council notes. Pick the two or three files that matter, such as prices, past results or audience notes.
2. **Frame the question.** Write one neutral brief: the decision, the key context, the numbers, and what is
   at stake. Do not steer it. If the question is too vague, ask one question, then go on.
3. **Advisors, in parallel.** Start five sub-agents at once, one per advisor. Each gets its thinking style and
   the brief, and is told: answer alone, do not hedge, lean fully into your angle, 150 to 300 words, no preamble.
4. **Blind peer review, in parallel.** Shuffle the five answers and label them A to E. Start five reviewers.
   Each says which answer is strongest and why, which has the biggest blind spot, and what all five missed.
   Under 200 words each.
5. **Chairman.** One agent sees the brief, the five answers with names, and the five reviews. It writes:
   - Where the council agrees (strong signals)
   - Where it clashes (both sides, and why sensible people differ)
   - Blind spots the reviews caught
   - The recommendation: a real answer, not "it depends". It may side with one dissenter if that reasoning is best.
   - The one thing to do first: a single step, not a list.
6. **Show the verdict in the chat** under "Council verdict: topic", in short bullets. No files unless asked.
7. **Save a note only if asked**, or if the decision will come up again.

## Rules

- Always run the advisors in parallel, so one answer cannot colour the next.
- Always shuffle and hide names before review, so reviewers judge the reasoning, not the role.
- The council advises. The user decides. Nothing gets sent, paid or posted because the council said so.

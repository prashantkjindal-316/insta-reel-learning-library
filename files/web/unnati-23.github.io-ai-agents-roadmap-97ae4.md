# The AI Agents Roadmap — 6 Weeks, The Exact Order | @aiwithunnati

Source: https://unnati-23.github.io/ai-agents-roadmap/

AI With Unnati

Free Roadmap · AI Agents

# Six Weeks.
The Exact Order.

Most people don't fail at AI agents because it's hard. They fail because they learn it in the wrong order. This is the sequence I'd follow if I were starting from scratch today — every paper, doc and course, all free.

      6 Weeks
      100% Free
      Papers + Docs + Courses

Read This First

## Why the order matters

Jumping between random tutorials feels like progress, but it builds knowledge with holes in it. You end up wiring agents together without understanding why they fail — and agents fail constantly. This path is sequenced so every week stands on the one before it: you can't debug retrieval if you don't understand tokens, and you can't ship an agent if you've never written an eval.

One rule: build something small every single week. Reading alone won't get you there. Each week below ends with a checkpoint — don't move on until you clear it.

01Foundations

Goal: Understand what an LLM actually is

Everything an agent does is downstream of how the model processes tokens. Skip this and every later concept — context windows, RAG, tool calls — stays fuzzy forever. One week here saves you months later.

- Andrej Karpathy — Intro to Large Language Models <https://www.youtube.com/watch?v=zjkBMFhNj_g> The single best one-hour overview in existence. Watch it twice.

- Karpathy — Deep Dive into LLMs like ChatGPT <https://www.youtube.com/watch?v=7xTGNNLPyMI> Goes under the hood: tokenization, training, fine-tuning stages, hallucination. Dense but worth it.

- 3Blue1Brown — Transformers, visually explained <https://www.youtube.com/watch?v=wjZofJX0v4M> The attention mechanism as animation. Makes the paper below readable.

- Attention Is All You Need (2017) <https://arxiv.org/abs/1706.03762> The transformer paper. Read it after the video — you don't need every equation, you need the architecture diagram to make sense.

- Anthropic — Prompt Engineering docs <https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview> Prompting is your first tool as an agent builder. Learn it from the people who build the models.

Checkpoint

You can explain to a friend what a token is, why context windows are limited, and why the same prompt gives different answers.

02RAG & Context Engineering

Goal: Get the right information in front of the model

This is where 80% of real AI work happens, and it's the week almost everyone skips on the way to the shiny agent stuff. An agent with bad retrieval is just a confident liar. Learn embeddings, chunking, and how to think about the context window as a budget you spend.

- Retrieval-Augmented Generation (Lewis et al., 2020) <https://arxiv.org/abs/2005.11401> The paper that named the technique. The intro and diagrams are the useful part.

- Pinecone — Chunking Strategies <https://www.pinecone.io/learn/chunking-strategies/> Chunking decisions quietly make or break retrieval quality. This is the clearest guide.

- Anthropic — Contextual Retrieval <https://www.anthropic.com/news/contextual-retrieval> How production teams cut retrieval failures. Read after you've built a basic pipeline.

- DeepLearning.AI — free short courses on RAG <https://www.deeplearning.ai/short-courses/> Pick one RAG course and actually code along. They're free and 1–2 hours each.

Checkpoint

You've built a working "chat with your documents" pipeline — embeddings, a vector store, retrieval, answer. Small is fine. Working is mandatory.

03Agents

Goal: Understand the loop — reason, act, observe, repeat

An agent is not magic. It's a loop: the model reasons, calls a tool, reads the result, and decides what to do next. Once you see the loop clearly, every framework becomes readable — and you'll know when you don't need a framework at all.

- ReAct: Synergizing Reasoning and Acting (2022) <https://arxiv.org/abs/2210.03629> The paper behind almost every agent loop you'll ever see. Genuinely readable.

- Anthropic — Building Effective Agents <https://www.anthropic.com/research/building-effective-agents> The most important engineering blog of the agent era. Workflows vs agents, and why simple beats clever.

- Model Context Protocol (MCP) docs <https://modelcontextprotocol.io> MCP is becoming the standard way agents connect to tools and data. Learn it now, not later.

- Tool use / function calling docs <https://docs.claude.com> Read your model provider's tool-calling docs end to end. This is the mechanic underneath everything.

Checkpoint

You've built an agent with at least two tools — no framework, just an API and a loop you wrote yourself. You understand every line.

04Evals

Goal: Know whether your agent actually works

This is the week that separates a cool demo from a real product — and the skill that separates hobbyists from hires. "It looked right when I tried it" is not evidence. Evals are how you find out what breaks before your users do.

- Hamel Husain — Your AI Product Needs Evals <https://hamel.dev/blog/posts/evals/> The essay that convinced the industry. Start here.

- Eugene Yan — Patterns for Building LLM Systems <https://eugeneyan.com/writing/llm-patterns/> Evals, guardrails, monitoring — the full production picture from someone who ships.

- Langfuse docs <https://langfuse.com/docs> Open-source tracing and evals. Instrument your Week 3 agent with it.

Checkpoint

Your Week 3 agent has a test set of at least 20 cases and you can state its pass rate as a number. If you can't, it's not done.

05Security & Production

Goal: Ship something that survives contact with the real world

The moment your agent reads untrusted content — a webpage, an email, a document — it can be attacked through that content. Prompt injection is the defining security problem of this field, and knowing it well is genuinely rare. This week is what gets you hired.

- OWASP Top 10 for LLM Applications <https://genai.owasp.org/llm-top-10/> The industry-standard threat list. Know all ten.

- Simon Willison — Prompt Injection series <https://simonwillison.net/series/prompt-injection/> The person who named the problem, documenting it in real time. Read the whole series.

- Lilian Weng — Adversarial Attacks on LLMs <https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/> The deeper technical map of how models get attacked.

Checkpoint

You can explain prompt injection with a concrete example, and your agent logs every tool call so you can trace what it did and why.

06Proof of Work

Goal: Make your skills visible

Nobody hires a certificate. They hire proof. This week you take everything from Weeks 1–5 and turn it into two polished projects — deployed, documented, and written up so a recruiter who spends 30 seconds on your GitHub understands exactly what you built and why it's hard.

- 15 AI Engineering Projects That Actually Land Jobs <https://unnati-23.github.io/ai-engineer-courses-guide/15-ai-engineering-projects-that-land-jobs.html> My full guide — pick two projects that match the role you want and build them properly.

- Write the README like a case studyProblem → approach → architecture diagram → eval results → what you'd do next. Numbers beat adjectives.

- Ship in publicPost what you built and what broke. The learning-in-public loop compounds faster than any course.

Checkpoint

Two deployed projects, two case-study READMEs, one pinned repo. That's a portfolio most applicants don't have.

Notice What's Missing

## Fine-Tuning Is Not Here

That's on purpose. Most agent roles never touch fine-tuning — the work is retrieval, orchestration, evals and safety. Fine-tuning eats weeks of your learning time for a skill you'll rarely use early on. Learn it later, when a real problem demands it. Prompting, RAG and tools will take you further, faster.

## Follow the order.
Build every week.

Six weeks won't make you an expert — nothing will. But work through this in sequence and you'll be ahead of most people adding "AI" to their bio this year.
  Follow @aiwithunnati <https://www.instagram.com/aiwithunnati> 

Unnati Tripathi

@aiwithunnati · © 2026 All rights reserved

# AI agents and AI engineering

## Learning order (Unnati Tripathi, six weeks, build every week)

| Week | Topic | Pass when |
|---|---|---|
| 1 | LLM basics (Karpathy talks, 3Blue1Brown transformers, prompting docs) | Can explain tokens, context limits, why outputs vary |
| 2 | RAG and context engineering (chunking, contextual retrieval) | A working chat-with-documents pipeline |
| 3 | Agents (ReAct, Anthropic "Building Effective Agents", MCP, tool use) | An agent with two tools and a hand-written loop |
| 4 | Evals (Hamel Husain, Eugene Yan, Langfuse) | 20+ test cases and a stated pass rate |
| 5 | Security (OWASP LLM Top 10, prompt injection) | Tool calls logged; can show an injection example |
| 6 | Proof of work | Two deployed projects with case-study READMEs |

Fine-tuning is left out on purpose; most agent work is retrieval, orchestration, evals
and safety.

## Portfolio projects (pick two or three, build deeply)

Model regression detector; LLM cost router; failure forensics for pipelines; self-healing
docs; output arbitration; hybrid-search RAG; semantic cache; text-to-SQL with guardrails
and hallucination checks; prompt versioning and A/B tests; LoRA fine-tuning pipeline;
LLM gateway with fallback and observability; AI feature flags; eval dataset generator
from logs; document extraction with OCR and validation; agent orchestration with memory
and human approval.

Suggested first for a business and data profile: text-to-SQL with guardrails.
Full blueprints are in the saved projects guide (see `sources.md`).

Eval pattern worth reusing: 50 to 100 hand-written golden cases including awkward ones,
versioned prompts, score accuracy, latency and tokens, diff against the last run, warn at
a 3% drop and block at 8%, watch a 7-run rolling average, run in CI.

README: problem, approach, architecture diagram, eval numbers, one design decision, next steps.

## Designing agents that act on real data (six-agent CRM pattern)

- Modules share one permission-controlled database: organise, score, draft, track deals,
  summarise meetings, analyse.
- Scoring is a deterministic, visible rubric (example: fit 35, budget 25, engagement 25,
  urgency 15). Missing evidence is "unknown", never guessed.
- Totals and metrics are computed in code from stored records, not by the model.
- Previews before imports or merges; drafts only; a person approves anything outbound or
  destructive.
- Tenant isolation on every query, audit log, rate limits on costly AI actions.
- Start with synthetic data labelled DEMO; connect real accounts only after tests pass.
- No scraping private data, bulk unsolicited mail or guessed contact details.

## Added 24 Dec 2026: Jarvis building blocks (syntaix.ai)

Open-source parts for a home assistant like Friday or Jarvis: Silero VAD (hears when you
start talking), Whisper (speech to text), YOLO (camera vision), PaddleOCR (text in
images), Playwright MCP (browser tasks), Home Assistant (smart home), Piper or CosyVoice
(speech out, Piper runs offline). They are parts, not a product: add one at a time to a
working loop, keep approval before anything that sends, buys or deletes.

The user's forks of these repositories are on their GitHub, with copies in `~/Downloads/AI Repos/`.
What is installed and how to call it: `~/ai-tools/README.md`.

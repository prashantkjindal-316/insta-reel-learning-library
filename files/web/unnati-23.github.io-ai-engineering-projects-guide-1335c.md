# 15 AI Engineering Projects That Actually Land Jobs | Unnati Tripathi

Source: https://unnati-23.github.io/ai-engineering-projects-guide/

UNNATI TRIPATHI
@aiwithunnati

Career Build Guide

# 15 AI Engineering Projects That Actually Land Jobs

A step-by-step build guide for mid-level software engineers transitioning into AI engineering — architectural blueprints, not tutorials. Pick two or three, build them exceptionally well.

15 Project Blueprints
By Unnati Tripathi

## How To Use This Guide

This guide contains fifteen complete project build plans. Each one is designed to take a mid-level software engineer with 3–5 years of production experience and produce a portfolio project that demonstrates AI engineering competence at a level hiring managers are actively looking for.

These are not tutorials. They are architectural blueprints with enough detail for you to build each system independently, making your own implementation decisions along the way. That's intentional — the decisions you make during the build are what you'll talk about in interviews.

What Makes These Different

Every project solves a real operational problem AI teams face in production, not an academic exercise. They leverage your existing production engineering skills — Docker, CI/CD, APIs, databases — as a structural advantage. Each one demonstrates a different dimension of AI engineering competence: evaluation, cost optimization, observability, CI/CD integration, retrieval, fine-tuning, and multi-agent orchestration. None of them are "I called an LLM API and deployed a chatbot."

You don't need to build all fifteen. Pick the two or three that best align with the roles you're targeting and build those exceptionally well. Two deep, polished projects beat five shallow ones every time.

PROJECT 01 / 15

### Model Regression Detection System

What you're building: A CI/CD-style pipeline that continuously tests any LLM-powered feature against a golden dataset whenever a prompt or model changes, detects quality regressions, and alerts your team via Slack before bad outputs reach users.

Why This Lands Interviews
Every AI team ships prompt changes blind. This project proves you think about what happens after deployment — the exact mindset hiring managers are desperate for and almost no candidates demonstrate.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Industry standard for ML tooling

LLM ProviderOpenAI API (gpt-4o / gpt-4o-mini)Widely recognized; easy to swap later

Eval FrameworkCustom + RAGAS or DeepEvalShows you understand eval beyond accuracy

Data StorageSQLite + JSON filesZero infrastructure, portable, git-friendly

AlertingSlack WebhooksWhat real teams actually use

SchedulingGitHub ActionsRuns on every PR; free tier is enough

VisualizationStreamlit or HTML reportQuick dashboard for diff views

ContainerizationDockerShows production readiness

Phase 1 · Define the LLM Feature Under Test

- Build a simple LLM feature: a customer support email classifier returning category (billing, technical, account, general) + one-sentence summary. Wrap it in a function with the prompt as a configurable parameter.

- Version your prompts as YAML files in a /prompts directory — version ID, timestamp, system prompt, few-shot examples. This is the "code" your CI runs against.

- Define a PromptConfig dataclass for input (email text) → structured JSON output (category + summary), typed with Pydantic.

Phase 2 · Build the Golden Dataset

- Curate 50–100 hand-written test cases across all categories with correct labels and ideal summaries. Do NOT generate with an LLM — this is human-verified ground truth.

- Include deliberate edge cases: ambiguous, short, typo-ridden, mixed-language, sarcastic emails. Tag with an "expected_difficulty" field.

- Store as versioned JSON — stable ID, input, expected output, difficulty tag, notes field. Version the dataset file itself.

Interview Talking Point
Lead with how you built the golden dataset — hand-labeled first, then expanded using failure cases. This signals you understand evaluation quality is bounded by data quality, a production insight most candidates miss entirely.

Phase 3 · Build the Evaluation Engine

- Write a test runner that takes a PromptConfig and the golden dataset, runs every case through the feature, and collects outputs using async batching.

- Implement multi-dimensional scoring: exact category match, LLM-judged summary relevance (1–5), latency, token usage — stored per case.

- Build comparison/diff logic against the previous run: pass-rate delta, per-category accuracy delta, cases that flipped pass→fail and fail→pass.

- Add statistical significance thresholds: warning at 3% delta, critical at 8%, both configurable.

Phase 4 · Alerting and Reporting Layer

- Generate an HTML diff report: run metadata, scorecard vs. baseline, regressed cases side-by-side, trend chart over the last N runs.

- Wire up Slack alerts via incoming webhook: status, headline numbers, link to the full report.

- Add drift detection — a rolling 7-run moving average that fires a "slow drift" warning even when no single run trips an alert.

Phase 5 · Wire into CI/CD

- GitHub Action triggered on any PR touching /prompts: runs the eval, posts a PR comment, blocks merge on critical regressions.

- Containerize the eval runner, dataset, and reporting layer with env vars for API key, webhook URL, thresholds.

- Write onboarding-style README: setup, how to add test cases, how to adjust thresholds, architecture rationale.

Phase 6 · Polish for Portfolio

- Record a 3-minute Loom: change a prompt, trigger the eval, show the Slack alert, walk the diff report.

- Write a short README section on the problem, your approach, and one design decision you're proud of.

PROJECT 02 / 15

### LLM Cost Autopilot

What you're building: An intelligent routing layer that sits in front of multiple LLM providers, analyzes each request's complexity, routes it to the cheapest model capable of handling it, and continuously verifies routing decisions are correct.

Why This Lands Interviews
Every company running LLMs at scale is bleeding money on over-provisioned model calls. Building a cost optimizer signals you understand AI engineering as a business problem, not just a technical one — the gap between a junior hire and a senior one.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Ecosystem compatibility

LLM ProvidersOpenAI, Anthropic, OllamaMix of cloud and local models

RouterFastAPIAsync-native, production-grade

ClassifierScikit-learn / small modelLightweight complexity scoring

EvalCustom + LLM-as-judgeQuality verification loop

LoggingSQLite + JSON logsFull audit trail per request

DashboardStreamlit or GrafanaCost and quality visualization

ContainerizationDocker + docker-composeMulti-service orchestration

Phase 1 · Unified Model Interface

- Create a model registry: provider, model ID, cost per input/output token, avg latency, quality tier. Populate with real pricing for GPT-4o, GPT-4o-mini, Sonnet, Haiku, local Llama.

- Build one send_request(prompt, model_config) abstraction returning a standardized Response — output, tokens, latency, cost, model ID.

- Send the same 10 prompts to every registry model. Log outputs, costs, latencies as baseline data.

Phase 2 · Complexity Classifier

- Define three tiers: simple (extraction/basic Q&A), moderate (summarization/classification), complex (multi-step reasoning/creative generation).

- Build a labeled dataset of 200+ prompts across tiers with extracted features: token count, instruction verbs, constraint count, context presence, output complexity.

- Train a simple scikit-learn classifier (logistic regression / random forest). 80%+ accuracy on held-out data is fine for V1.

- Create a configurable YAML routing map: Tier 1 → cheapest model, Tier 2 → mid-tier, Tier 3 → highest quality.

Phase 3 · Async Quality Verification Loop

- Define "good enough" quality thresholds per use case (field coverage for extraction, judge score for summarization, label match for classification).

- Queue an async job after each response: re-run through the top-tier model and score agreement. Log divergence as a routing failure.

- Implement auto-escalation: on verifier failure, re-run with the higher-tier model and log the cost/quality delta.

- Feed failures back into the classifier's training data; retrain weekly to build the improvement flywheel.

Phase 4 · Logging and Cost Dashboard

- Log every request: timestamp, prompt hash, tier, routed model, cost, latency, quality score, escalation flag.

- Build a dashboard: cost per day/week vs. "everything on GPT-4o" baseline, routing distribution, quality distribution, escalation rate.

- Prominently display the cost-reduction percentage — this is your portfolio headline number.

Phase 5 · Expose as an API

- FastAPI POST /v1/completions — the router picks the model, response metadata shows which model and why.

- Add GET /v1/models, GET /v1/stats, PUT /v1/routing-config for live tuning without redeploy.

- Docker-compose the API, async worker, and SQLite DB. README with architecture diagram and the savings number up top.

Phase 6 · Polish for Portfolio

- Load test with 500–1,000 diverse prompts. Generate the final savings report and dashboard screenshots.

- Write the case study: "Reduced LLM API costs by X% while maintaining Y% quality parity." Lead with the number.

PROJECT 03 / 15

### Failure Forensics Tool for AI Pipelines

What you're building: An observability layer for multi-step AI pipelines that traces every intermediate step, pinpoints exactly where failures originate, and feeds flagged failures back into a growing evaluation dataset.

Why This Lands Interviews
When a multi-step pipeline produces garbage, most teams have no idea which step broke. You're building a mini LangSmith/Braintrust that answers "where did this go wrong?" — a senior-level signal.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Standard for ML tooling

Pipeline FrameworkCustom chain or LangChainDemonstrates orchestration knowledge

LLM ProviderOpenAI APIWidely available

TracingOpenTelemetry + custom spansIndustry-standard observability

StorageSQLite + JSON trace filesSimple, inspectable, git-friendly

VisualizationReact or StreamlitInteractive trace explorer

Feedback LoopSimple REST APIHumans flag bad outputs

ContainerizationDockerProduction packaging

Phase 1 · Multi-Step Pipeline

- Design a 4-step pipeline: Intake → Extraction (structured entities) → Classification (document type) → Summarization.

- Make each step a clean, typed function using Pydantic models for every intermediate structure.

- Inject realistic failure modes deliberately — you need failures to trace.

Phase 2 · Tracing Layer

- Create a Trace object per execution: unique trace_id, list of Span objects, final output, status.

- Instrument each step via a decorator that captures step name, input/output, prompt, response, tokens, latency, errors.

- Add self-reported confidence scoring (1–5) per LLM call — low-confidence spans are your primary suspects.

- Store traces as structured JSON, indexed in SQLite for queryable metadata.

Phase 3 · Backward Trace Analyzer

- Walk backward through spans on a failed trace using LLM-as-judge to score each step's transformation quality.

- Categorize failure types: Extraction Hallucination, Misclassification, Propagation Error, Prompt Failure, Context Loss.

- Produce a structured evidence-chain explanation for each diagnosed failure.

Phase 4 · Visual Trace Explorer

- Build a node-graph trace view color-coded by status; clicking a node shows full span details.

- Add a diff view: received vs. produced vs. expected, highlighting the divergence.

- Build a flagging interface that runs backward analysis and lets the user confirm or override the diagnosis.

Phase 5 · Feedback-to-Eval Loop

- Auto-generate a new eval case from every confirmed flag: input, failing step, bad output, human correction, category.

- Build regression tracking that re-runs accumulated cases and trends "known issues resolved" over time.

- Create failure analytics: most common failure types, riskiest step, failure rate trend, avg time-to-root-cause.

Phase 6 · Polish for Portfolio

- Process 50 documents ensuring 8–10 varied failures. Record a Loom showing diagnosis → flag → growing eval set.

- Write an architecture doc framed as reducing mean-time-to-root-cause from hours to seconds.

PROJECT 04 / 15

### Self-Healing Technical Documentation

What you're building: A GitHub Action that detects when code changes make documentation inaccurate, identifies the specific stale sections, and auto-generates a PR with corrected docs — or flags discrepancies for human review.

Why This Lands Interviews
This lives inside a CI/CD pipeline, not a demo. It solves a pain point every interviewer has personally felt, and demonstrates the full stack — embeddings, retrieval, generation, production deployment — in a tool people would actually install.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+ / TypeScriptBoth work in GitHub Actions

EmbeddingsOpenAI text-embedding-3-smallCheap, fast, high quality

Vector StoreChromaDB (file-based)No server needed; persists to disk

LLMGPT-4o or Claude SonnetStrong code understanding

Git IntegrationPyGithub + git diffPR creation and diff parsing

CI/CDGitHub ActionsNative integration, free tier

ContainerizationDockerReproducible runs

Phase 1 · Code-to-Docs Mapping

- Parse the codebase into semantic chunks: function signatures, class defs, endpoints, config schemas, CLI commands — each with a stable identifier.

- Split docs into sections by heading with heading path, raw content, and referenced code entities.

- Build a link graph: heuristic name matches first, then embedding cosine-similarity links.

- Persist the code-to-docs graph as JSON — your index for querying affected sections on change.

Phase 2 · Change Detection Pipeline

- Parse the git diff and map changes to affected code chunks.

- Filter for meaningful changes: skip comments/whitespace/refactors; focus on signature, config, and behavioral changes.

- Query the graph for affected doc sections — your "suspects."

- Verify staleness with an LLM given old code, new code, and doc content; filters false positives.

Phase 3 · Doc Repair Engine

- Generate targeted corrections that rewrite only stale parts, preserving style and structure.

- Run a second LLM validation pass checking accuracy, preservation, and style consistency.

- Auto-fix simple changes with high confidence; draft with TODO markers for complex changes needing human review.

Phase 4 · Build the GitHub Action

- Package as a Dockerfile + action.yml with configurable inputs, outputs, and PR triggers.

- High-confidence fixes: open a PR directly. Low-confidence: comment on the PR with links to flagged sections.

- Post a summary comment: verified / auto-fixed / flagged counts with links.

Phase 5 · Test on a Real Repository

- Fork a well-documented open-source project and deliberately invalidate docs with code changes.

- Measure true/false positives, false negatives, and correction quality. Report these numbers in your README.

Phase 6 · Polish for Portfolio

- Publish to the GitHub Actions marketplace — an installable tool is a different signal than a static repo.

- Record a sub-3-minute demo: code change → Action run → PR comment → auto-fix PR.

PROJECT 05 / 15

### LLM Output Arbitration System

What you're building: A multi-agent pipeline that routes any LLM output to competing critic models evaluating accuracy, consistency, and completeness, then synthesizes their critiques into a single confidence-scored verdict.

Why This Lands Interviews
Instead of generating answers, you're building a system that catches bad ones. This flips the script on typical portfolio projects and demonstrates the evaluation mindset teams are hiring for but rarely see.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Ecosystem standard

Agent FrameworkLangGraphTop-requested framework in AI eng roles

LLM ProvidersOpenAI + Anthropic + OllamaMulti-provider comparison is the point

Structured OutputPydantic + instructorType-safe LLM outputs

StorageSQLite + JSONAudit trail for every arbitration

APIFastAPIProduction-grade serving

VisualizationReact or StreamlitVerdict explorer UI

Phase 1 · Critic Agent Architecture

- Define three critic roles: Factual Accuracy, Logical Consistency, Completeness.

- Design a structured critique format (Pydantic, via instructor): dimension, score, issues with quotes/severity, self-confidence.

- Assign different models per critic (GPT-4o, Claude, local Llama) so disagreements reveal real signal, not shared blind spots.

Phase 2 · LangGraph Orchestration

- Define a state graph: input parsing → parallel critic dispatch → collection → disagreement detection → adjudication → verdict.

- Dispatch all three critics in parallel; fan in when complete.

- Build a disagreement detector flagging severity gaps >2 points or issues only one critic found.

- Handle edge cases: retry/degrade gracefully on critic API failure; short-circuit to a high-confidence pass when all agree.

Phase 3 · Adjudicator Agent

- Design an adjudication prompt that reasons through each disagreement explicitly.

- Implement evidence-based resolution: verify facts, trace reasoning chains, re-check completeness against the original question.

- Produce a structured verdict: overall score, confidence, confirmed issues, dismissed flags with reasoning, summary.

Phase 4 · Verdict Explorer UI

- Annotate the original output inline with color-coded markers per issue; click for the evidence chain.

- Build a side-by-side critic comparison panel highlighting agreement/disagreement.

- Add batch mode with a sortable results table.

Phase 5 · API and Analytics

- FastAPI: POST /v1/arbitrate, POST /v1/arbitrate/batch, GET /v1/arbitrations/{id}, with OpenAPI docs.

- Track critic behavior meta-analysis: who finds the most issues, who's overruled most, agreement rate.

- Docker-compose with a local Ollama service so reviewers can run it without paid keys for every provider.

Phase 6 · Polish for Portfolio

- Prepare four test cases: factually wrong, logically flawed, technically-correct-but-misses-the-point, and genuinely good.

- Write the narrative around AI models auditing each other's work, with the fan-out architecture diagram front and center.

PROJECT 06 / 15

### RAG Pipeline with Hybrid Search Over Internal Docs

What you're building: A production-grade RAG system that ingests internal docs, indexes with dense vector + sparse keyword search, retrieves the best context, and generates grounded answers with inline citations.

Why This Lands Interviews
RAG is the most requested AI engineering skill. Most candidates build a toy demo with a single PDF. You're building hybrid retrieval, chunking strategy decisions, and citation verification — the production concerns of a real RAG engineer.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Ecosystem standard

EmbeddingsOpenAI text-embedding-3-smallCost-effective, high quality

Vector StoreChromaDB or QdrantFile-based or containerized

Sparse SearchBM25 via rank_bm25Keyword matching for exact terms

LLMGPT-4o or Claude SonnetStrong grounding and citation

ChunkingLangChain text splittersConfigurable overlap and size

APIFastAPIAsync-native, production-grade

ContainerizationDockerReproducible deployment

Phase 1 · Ingestion and Chunking

- Build a multi-format loader (markdown, text, HTML, PDF) normalized to plaintext + metadata.

- Implement three switchable chunking strategies: fixed-size overlap, structure-aware, semantic.

- Embed every chunk, store in ChromaDB, build the BM25 index in parallel — kept in sync.

- Add near-duplicate detection (cosine >0.95) before insertion.

Phase 2 · Hybrid Retrieval Engine

- Dense retrieval: top-k by cosine similarity, k=10 baseline.

- Sparse retrieval: top-k via BM25 to catch exact keyword matches dense search misses.

- Fuse with Reciprocal Rank Fusion, configurable dense/sparse weighting.

- Add a cross-encoder / LLM-as-judge reranker on the top 20, keep top 5.

Phase 3 · Generation and Citation Layer

- Design a grounded generation prompt requiring bracketed citations [1][2] and explicit "not enough info" statements.

- Verify each citation-claim pair with LLM-as-judge; flag unsupported citations.

- Score answer confidence: retrieval confidence, citation coverage, completeness.

- Handle low-confidence gracefully — show what was found/not found rather than hallucinate.

Phase 4 · Evaluation Framework

- Write 50+ hand-crafted golden Q&A pairs, including multi-hop and no-answer questions.

- Automate correctness, faithfulness, retrieval relevance, and citation accuracy metrics.

- Run a chunking-strategy comparison and report which wins on which metric.

Phase 5 · API and Dashboard

- FastAPI: POST /v1/ask, GET /v1/documents, POST /v1/ingest with OpenAPI docs.

- Build a query dashboard with clickable citations, retrieved chunk ranking, confidence breakdown, hybrid vs. dense toggle.

- Docker-compose the API, ChromaDB, and frontend with a seed script.

Phase 6 · Polish for Portfolio

- Record a sub-4-minute demo including the citation verifier catching a hallucination.

- Write a case study leading with faithfulness % and citation accuracy % from your 50-question suite.

PROJECT 07 / 15

### Semantic Caching Layer for LLM APIs

What you're building: A middleware caching service that detects semantically similar requests already answered and serves cached responses instantly, cutting latency and reducing API costs by 30–60%.

Why This Lands Interviews
Every company running LLMs at scale has redundant API calls burning money and adding latency. This proves you think about infrastructure efficiency — engineering managers immediately understand the ROI.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Ecosystem compatibility

EmbeddingsOpenAI text-embedding-3-smallFast, cheap, high quality

Vector StoreRedis + RedisVL or QdrantSub-millisecond lookups

Proxy LayerFastAPIDrop-in API replacement

Cache PolicyCustom TTL + similarity thresholdTunable hit rate vs. freshness

MonitoringPrometheus + GrafanaReal-time hit rate dashboards

ContainerizationDocker + docker-composeMulti-service orchestration

Phase 1 · Cache Index and Similarity Engine

- Embed every prompt and store the embedding alongside the response in a vector store — no exact string matching.

- On each request, embed and query nearest neighbor; similarity above threshold (start 0.95) = cache hit.

- On a miss, forward to the LLM, capture the full response + metadata, and store it.

- Bind system prompt hash and generation parameters into the cache key to prevent cross-contamination.

Phase 2 · Drop-In Proxy API

- Mirror the OpenAI chat completions request/response contract exactly — zero code changes for callers.

- Add multi-provider routing behind the proxy based on the model field.

- Implement streaming: instant on hits, buffer-while-streaming on misses.

Phase 3 · Cache Policies and Eviction

- Configurable TTL tiers by content type — long for stable facts, short/disabled for time-sensitive queries.

- Add invalidation triggers on system-prompt or model-version changes, plus manual invalidation endpoints.

- Build a similarity-threshold tuner visualizing the hit-rate vs. accuracy tradeoff.

- Implement adaptive thresholds per request type (lower for classification, higher for creative generation).

Phase 4 · Monitoring and Analytics

- Instrument Prometheus metrics: hit rate, latency, cost savings, cache size, similarity distribution.

- Build Grafana panels: real-time hit rate, cumulative savings, latency P50/P95/P99, threshold effect over 7 days.

- Add a near-miss analyzer to inform threshold tuning and query normalization.

Phase 5 · Containerize and Load Test

- Docker-compose: proxy, Redis/RedisVL, Prometheus, Grafana, optional local Ollama, pre-configured dashboards.

- Load test with 2,000+ mixed unique/repeated requests. Measure hit-rate convergence, latency, total savings.

- Write the README as a business case: "here's what this would save us."

Phase 6 · Polish for Portfolio

- Record a demo showing fresh vs. cached vs. semantically-similar-cached queries and live cost savings.

- Lead with the number: "X% cost reduction, Y% P95 latency reduction on a 2,000-request load test."

PROJECT 08 / 15

### Text-to-SQL Interface with Guardrails and Hallucination Detection

What you're building: A natural language interface that translates English questions into SQL against a real database, executes safely with guardrails, validates the SQL actually answers the question, and shows a confidence score.

Why This Lands Interviews
Text-to-SQL is high-value and notoriously hard to get right. Guardrails plus hallucination detection prove you can ship AI features a compliance team would actually approve.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Standard for data tooling

LLMGPT-4o or Claude SonnetStrong structured output

DatabasePostgreSQL or DuckDBReal SQL engine, not a toy

Schema ExtractionSQLAlchemyAutomatic schema introspection

GuardrailsCustom middlewarePrevents destructive queries

ValidationLLM-as-judge + result checkHallucination detection

APIFastAPIProduction-grade serving

ContainerizationDocker + docker-composeDB + API orchestration

Phase 1 · Schema-Aware Prompt Engine

- Auto-extract schema via SQLAlchemy: tables, columns, keys, sample values.

- Build a dynamic prompt constructor with relevant schema, relationships, sample values, and few-shot examples.

- Filter schema by embedding similarity for large databases to keep prompts focused.

- Handle ambiguity explicitly — return a structured clarification request instead of guessing.

Phase 2 · SQL Generation and Safety Layer

- Generate structured SQL output (via instructor) with explanation, confidence, and accessed tables/columns.

- Build guardrail middleware: block DDL, block DML writes, enforce row limits, reject deep subqueries, block scans over N rows via EXPLAIN.

- Sandbox execution in a read-only, auto-rollback transaction with a SELECT-only DB user as a second layer of defense.

- Package results with execution time, row count, and EXPLAIN plan for auditability.

Phase 3 · Hallucination Detection

- Back-translate the SQL to a question and compare against the original — divergence flags misalignment.

- Add result sanity checks: plausible ranges, expected magnitudes, date ranges, NULL-heavy JOIN anomalies.

- Generate two independent SQL approaches for complex questions; agreement is a strong correctness signal.

- Combine signals into a single confidence score displayed alongside every result.

Phase 4 · Query Interface

- Build POST /v1/query, GET /v1/schema, GET /v1/history endpoints.

- Streamlit/React frontend with editable SQL, sortable results, confidence breakdown, and history panel.

- Add a correct/incorrect feedback loop feeding both the eval suite and future few-shot examples.

Phase 5 · Evaluation Suite

- Write 50+ golden natural-language-to-SQL test cases covering JOINs, aggregations, ambiguity, and unanswerable questions.

- Measure SQL exact match, execution match, hallucination detection rate, and guardrail effectiveness.

- Docker-compose Postgres + API + frontend; README leads with the eval numbers.

Phase 6 · Polish for Portfolio

- Record a demo showing the guardrail blocking a dangerous query and the hallucination detector catching a bad translation.

- Lead with safety: "zero unsafe queries executed across Z test cases."

PROJECT 09 / 15

### Prompt Versioning and A/B Testing Platform

What you're building: A platform that treats prompts as versioned artifacts, deploys multiple variants simultaneously, splits traffic, measures performance, and declares statistically significant winners — feature-flag rigor for prompts.

Why This Lands Interviews
Most teams change prompts in production and hope for the best. This shows prompt engineering at scale is an experimentation problem, not a guessing game — operational maturity that separates senior from junior AI engineers.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Standard for ML tooling

LLM ProviderOpenAI / AnthropicMulti-provider support

StoragePostgreSQLVersioning, experiments, results

Statisticsscipy.statsSignificance testing

APIFastAPIExperiment management + serving

DashboardReact or StreamlitExperiment monitoring

ContainerizationDocker + docker-composeFull stack orchestration

Phase 1 · Prompt Registry

- Version schema: ID, auto-incrementing version, text, few-shots, params, commit message, timestamp — git for prompts.

- Registry API: create prompt, create version, list versions with diffs, retrieve a specific version.

- Rollback support: switch "active" version with no code deploy; log every activation event.

- Template variables filled at request time — the template is versioned, not the filled prompt.

Phase 2 · Experiment Engine

- Schema: name, prompt ID, variants, traffic split, primary metric, target sample size, status.

- Traffic splitter with consistent hashing on user/session ID so users always see the same variant.

- Serving endpoint resolving the active/experiment variant, filling the template, logging assignment.

- Guardrails: auto-stop on error-rate spikes or a variant significantly underperforming baseline.

Phase 3 · Metrics and Analysis Layer

- Pluggable metric collectors: built-in (latency, tokens, cost, error rate) and custom (LLM-judge quality, task accuracy).

- Continuous significance testing: t-test or Mann-Whitney U, p-value, confidence interval, minimum detectable effect.

- Results dashboard: real-time comparisons, sample-size progress, trend lines, winner/no-winner status.

- Automated winner declaration at 95% confidence with a 24-hour hold before auto-promotion.

Phase 4 · Management Interface

- Dashboard to create experiments, configure splits/metrics, monitor, and promote winners in one click.

- Side-by-side prompt comparison tool for quick sanity checks before launching a full experiment.

- Full audit log answering "who changed the prompt that broke the feature last Tuesday?"

Phase 5 · Integration and Testing

- Demo: seed a classifier prompt with three variants (zero-shot, few-shot, chain-of-thought), run 500+ requests, converge to a winner.

- Docker-compose Postgres, API, dashboard, and metric worker with seed data.

- Integration tests: versioning/rollback, traffic split consistency, metric accuracy, significance correctness, auto-stop.

Phase 6 · Polish for Portfolio

- Record the full loop: create → launch → converge → declare winner → promote, including the audit log.

- Position it as infrastructure that brings feature-flagging rigor to LLM development.

PROJECT 10 / 15

### Fine-Tuning Pipeline with LoRA on a Domain-Specific Dataset

What you're building: An end-to-end pipeline that applies LoRA fine-tuning to an open-source base model on a domain dataset, evaluates against the base model, and packages the result for deployment with full experiment tracking.

Why This Lands Interviews
Fine-tuning is where AI engineering meets ML engineering. Most candidates can't fine-tune at all, or run a notebook once. A reproducible pipeline with evaluation proves you can own the full model customization lifecycle.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+ML ecosystem standard

Base ModelLlama 3 8B or Mistral 7BStrong open-source options

Fine-TuningHugging Face PEFT + TRLIndustry-standard LoRA tooling

TrainingUnsloth or QLoRAMemory-efficient on consumer GPU

DatasetCustom domain-specificYour unique value add

EvalCustom + lm-eval-harnessRigorous benchmarking

Experiment TrackingWeights & Biases or MLflowReproducible runs

DeploymentvLLM or OllamaFast inference serving

Phase 1 · Build the Training Dataset

- Pick a narrow, measurable task: clause classification, note summarization, review-comment generation, tone matching.

- Curate 500–2,000 high-quality instruction-format examples. Clean aggressively; quality over quantity.

- Build clean 80/10/10 train/val/test splits with zero leakage. Never touch the test set for tuning.

- Create a 30–50 example handcrafted eval benchmark for edge cases and failure modes, scored task-specifically.

Phase 2 · Training Pipeline

- Configure LoRA: target attention layers, rank 16, alpha 2x rank, dropout 0.05; QLoRA if VRAM-limited.

- Build a configurable training script logging hyperparameters, loss curves, and validation metrics to W&B/MLflow.

- Implement early stopping and checkpointing on validation loss plateau.

- Run a hyperparameter sweep (rank, learning rate, epochs) and produce a comparison table.

Phase 3 · Evaluate and Compare Models

- Establish the base-model baseline on your full benchmark first.

- Run the fine-tuned model head-to-head on the identical benchmark and scoring criteria.

- Add LLM-as-judge blind comparisons for a human-interpretable quality signal.

- Test for catastrophic forgetting on general-capability benchmarks; document any tradeoffs.

Phase 4 · Inference Pipeline

- Package the LoRA adapter separately from the base model for fast swapping.

- Deploy via vLLM or Ollama; benchmark tokens/sec, latency P50/P95, max concurrency.

- Build an A/B endpoint returning base vs. fine-tuned responses side by side with quality scores.

Phase 5 · Containerize and Document

- Package a fully reproducible pipeline: training script, data processor, eval harness, inference server.

- Write the experiment report: problem, dataset methodology, sweep results, head-to-head comparison, forgetting analysis.

Phase 6 · Polish for Portfolio

- Record base-model-struggles vs. fine-tuned-succeeds, W&B curves, and the A/B endpoint.

- Headline: "Improved task performance from X% to Y% while maintaining Z% of general capabilities."

PROJECT 11 / 15

### LLM Gateway with Rate Limiting, Fallback Routing, and Observability

What you're building: A production API gateway enforcing per-team rate limits and budgets, automatically falling back to alternative providers on outages, with unified observability across every LLM interaction.

Why This Lands Interviews
Every company with more than one LLM-using team ends up building something like this. It's infrastructure engineering applied to AI — exactly the skill set mid-level SWEs already have, applied where AI teams desperately need it.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+ or GoHigh-throughput proxy layer

ProxyFastAPI or net/httpAsync-native request handling

Rate LimitingRedis + token bucketDistributed, sub-ms enforcement

ConfigYAML + hot reloadNo-deploy policy changes

ObservabilityOpenTelemetry + PrometheusIndustry-standard tracing

DashboardGrafanaUnified metrics visualization

ProvidersOpenAI, Anthropic, OllamaMulti-provider support

ContainerizationDocker + docker-composeFull stack orchestration

Phase 1 · Unified Proxy Layer

- Build a provider abstraction normalizing OpenAI/Anthropic/Ollama into a standard request/response format.

- Authenticate via team API key; route based on team config (allowed models, limits, budget).

- Add transparent streaming passthrough that also logs the complete response for observability.

- Support request enrichment — injected system prompts, disclaimers, content filters — configurable per team.

Phase 2 · Rate Limiting and Budget Enforcement

- Redis-backed token bucket rate limiting per team, atomic and distributed-safe, with standard 429/Retry-After.

- Track spend per request and enforce daily/monthly budget caps with 80% warning thresholds.

- Priority queues so high-priority real-time requests beat low-priority batch jobs under load.

- Admin API for live limit/budget adjustment, spend dashboards, and threshold alerts.

Phase 3 · Fallback and Resilience Layer

- Continuous health checks per provider-model, tracking error rate and P99 latency in rolling windows.

- Automatic fallback routing to a configured alternative when the primary is degraded.

- Retry with exponential backoff before falling back; distinguish retryable vs. non-retryable errors.

- Circuit breakers with cooldown and half-open test requests; log every state change.

Phase 4 · Observability Layer

- OpenTelemetry spans across the full request lifecycle with team, model, tokens, latency, cost attributes.

- Export Prometheus metrics: RPS, error rate, latency percentiles, throughput, cost, fallback/circuit events.

- Build Operations / Business / Performance Grafana dashboards.

- Alert rules routed to Slack for error rate spikes, budget approach, SLA breaches, circuit breaker opens.

Phase 5 · Integration and Load Test

- Test rate limiting under concurrency, budget enforcement, simulated failovers, circuit breaker transitions, streaming integrity.

- Load test 5,000+ concurrent requests; measure gateway overhead (target <10ms) and dashboard accuracy.

- Docker-compose the gateway, Redis, Prometheus, Grafana, and mock providers with demo teams pre-seeded.

Phase 6 · Polish for Portfolio

- Record real-time metrics during a simulated outage, rate-limit trigger, and circuit breaker recovery.

- Lead with reliability numbers: "X requests/sec with <10ms overhead and automatic multi-provider failover."

PROJECT 12 / 15

### AI Feature Flag System with Gradual Rollout and Quality Monitoring

What you're building: A feature flag platform for AI features supporting gradual percentage rollouts, real-time quality monitoring, and automatic rollback when output quality degrades below threshold.

Why This Lands Interviews
Almost no team has adapted feature flags for AI, where "working" is a gradient, not binary. This proves you understand AI features need different operational patterns — and that you can build the tooling for it.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Standard for AI tooling

StoragePostgreSQL + RedisDurable config + fast evaluation

Quality EvalCustom + LLM-as-judgeReal-time quality scoring

SDKPython client libraryDrop-in integration for apps

DashboardReact or StreamlitRollout monitoring

AlertingSlack WebhooksRollback notifications

ContainerizationDocker + docker-composeFull stack orchestration

Phase 1 · Flag Evaluation Engine

- AI flag schema: rollout %, quality threshold, rollback trigger, baseline config, experimental config.

- SDK with flag_client.evaluate(): consistent hashing, cached configs, and graceful fallback to baseline on outage.

- Targeting rules: by segment, geography, request metadata, allowlist/blocklist.

- Flag management API: CRUD plus rollout, pause, and rollback endpoints, all logged.

Phase 2 · Quality Monitoring Layer

- Per-flag quality metrics: LLM-judge score, user feedback, latency, error rate.

- Async quality evaluator via background worker — never adds latency to the user-facing response.

- Rolling quality windows (100 evals / 1hr / 24hr) tracking mean, stdev, P10, and trend.

- Automatic rollback trigger with cooldown when P10 quality holds below threshold for a sustained window.

Phase 3 · Gradual Rollout Automation

- Staged rollout schedules (1% → 5% → 25% → 50% → 100%) auto-advancing on passing quality checks.

- Canary analysis via statistical testing against baseline before each stage advance.

- Rollout dashboard: current stage, quality comparison, upcoming transitions, pause/rollback history.

- Shadow-mode testing: run the experimental variant on all traffic without showing results, evaluate offline.

Phase 4 · Dashboard and Integration

- Flag management UI: status, real-time metrics, rollout progress, one-click rollback.

- Analytics view: historical quality, business impact, rollback causes, time-to-full-rollout.

- Write SDK docs showing a 3–5 line integration with common fallback/A-B/model-swap patterns.

Phase 5 · Integration Testing and Demo

- Build a demo app (e.g. AI email subject line generator) using the flag system.

- Test consistent assignment, auto-rollback triggers, staged advancement, and SDK outage handling.

- Docker-compose Postgres, Redis, flag service, quality evaluator, dashboard, and demo app.

Phase 6 · Polish for Portfolio

- Record the full lifecycle: create → rollout → auto-rollback on a bad variant → success on a good one.

- Narrative: traditional flags can't do this because AI features fail on a gradient, not a binary.

PROJECT 13 / 15

### Automated Eval Dataset Generator from Production Logs

What you're building: A system that mines production LLM logs, identifies edge-case and failure-mode interactions, and automatically converts them into labeled evaluation test cases — a self-growing eval dataset.

Why This Lands Interviews
The hardest part of evaluation isn't the harness, it's the dataset. Hand-curated golden sets go stale. You're solving the data supply problem by turning production traffic into eval data automatically — a force multiplier teams dream about.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Standard for ML pipelines

Log StoragePostgreSQL or ClickHouseQueryable log warehouse

Clusteringscikit-learn + HDBSCANInteraction pattern discovery

LLMGPT-4o or Claude SonnetLabeling and quality assessment

Eval RunnerCustom harnessRun evals against the dataset

DashboardStreamlitDataset explorer and curator

SchedulerCron or CeleryAutomated nightly processing

ContainerizationDocker + docker-composeFull pipeline orchestration

Phase 1 · Log Ingestion and Normalization

- Unified log schema: prompt, system prompt, model, response, latency, tokens, feedback signals, timestamp.

- Build adapters for JSON logs, OpenTelemetry traces, and direct DB reads, with PII redaction rules.

- Implement uniform, stratified, and signal-boosted sampling strategies, configurable per run.

Phase 2 · Interaction Classifier

- Embed and cluster prompts with HDBSCAN to reveal natural traffic categories.

- Flag outliers: poor clustering, low confidence, immediate retries, unusual length, filtered responses.

- LLM-as-judge quality scoring per interaction — positive and negative test case sourcing.

- Build a difficulty estimator: simple / moderate / hard / adversarial.

Phase 3 · Auto-Labeling Pipeline

- Generate reference answers with a strong model + chain-of-thought; use rubrics for subjective questions.

- Multi-dimensional labels: quality score, expected behavior, required/forbidden assertions, difficulty, category.

- Confidence-based routing: high-confidence labels auto-add, low-confidence go to human review.

- Deduplicate against existing eval data (cosine >0.92) and prioritize generation for under-represented clusters.

Phase 4 · Eval Runner and Regression Tracker

- Configurable eval harness scoring any model endpoint against the growing dataset.

- Regression detection comparing runs: new failures, new passes, score/category shifts.

- Dataset-growth dashboard: totals over time, category/difficulty distribution, freshness metric.

Phase 5 · Curation Dashboard

- Dataset explorer for browsing, approving, editing, or rejecting auto-generated labels.

- Review queue for low-confidence labels with quick-action buttons and reviewer throughput tracking.

- Docker-compose with a nightly cron job: sample → classify → auto-label → dedupe → add.

Phase 6 · Polish for Portfolio

- Record clustering, auto-labeling, a caught regression, and dataset growth over time.

- Headline: "X test cases across Y categories with Z% auto-label accuracy" generated automatically.

PROJECT 14 / 15

### Multi-Modal Document Processor with OCR, LLM Extraction, and Validation

What you're building: A document pipeline accepting PDFs, images, and scans, performing OCR, using LLMs to extract structured data, and validating every extraction against business rules — with human-in-the-loop review.

Why This Lands Interviews
Document processing is one of the largest categories of enterprise AI. It combines computer vision, NLU, and production engineering, touching every layer of the stack companies are actively paying to solve.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+ML ecosystem standard

OCRTesseract + EasyOCROpen-source, multi-engine

Vision ModelGPT-4o vision or ClaudeDirect image understanding

LLM ExtractionGPT-4o + instructorStructured output enforcement

ValidationPydantic + custom rulesType-safe business rules

QueueCelery + RedisAsync document processing

Review UIReact or StreamlitHuman-in-the-loop interface

ContainerizationDocker + docker-composeFull pipeline orchestration

Phase 1 · Ingestion and OCR Layer

- Auto-detect strategy per page: native PDF text extraction first, OCR fallback when text density is low.

- Run dual-engine OCR (Tesseract + EasyOCR) and reconcile via character-level alignment for higher confidence.

- Fall back to vision-model reading for handwriting, poor scans, or complex layouts.

- Preprocess: deskew, binarize, denoise, upscale — track effect on OCR confidence per page.

Phase 2 · LLM Extraction Engine

- Define Pydantic extraction schemas per document type (invoices, contracts, etc.), configurable and extensible.

- Classify document type, load the matching schema, extract via instructor-enforced structured output with few-shots.

- Chunk-and-merge for long documents; flag and surface conflicting field values across chunks.

- Compute per-field confidence from OCR clarity, model confidence, cross-chunk agreement, and format validation.

Phase 3 · Validation and Business Rules Engine

- Type-level Pydantic validation: valid dates, positive amounts, required fields, cross-field consistency.

- Domain-specific business rule checks (known vendors, expected ranges, standard terms, clause coverage).

- Anomaly detection against historical data for the same document type/source.

- Confidence-based routing: auto-approve / fast review / detailed review, with tracked accuracy over time.

Phase 4 · Human Review Interface

- Side-by-side review dashboard: source document image next to extracted data, color-coded by confidence.

- Inline editing that logs original vs. corrected values and whether it was an extraction or a rule error.

- Batch review workflows with a prioritized queue and keyboard shortcuts for throughput.

Phase 5 · Feedback Loops and Analytics

- Feed corrections back into few-shot examples, prompt fixes, and confidence-threshold tuning.

- Analytics dashboard: throughput, auto-approval rate, accuracy by type/field, review time, OCR engine comparison.

- Docker-compose the full pipeline with sample documents for demo purposes.

Phase 6 · Polish for Portfolio

- Record the full flow: upload → OCR → extraction → validation anomaly → correction → analytics.

- Lead with efficiency numbers: extraction accuracy, auto-approval rate, and time saved.

PROJECT 15 / 15

### Agent Orchestration System with Tool Use, Memory, and Human-in-the-Loop

What you're building: A multi-agent platform where a supervisor decomposes complex tasks, delegates to specialized tool-using agents, maintains persistent memory, and escalates to a human when confidence is low — with full observability into every decision.

Why This Lands Interviews
Agents are the frontier of AI engineering, and most candidate projects are single-agent toy demos. A multi-agent system with real tool use, memory, and human-in-the-loop escalation proves you can architect the autonomous systems companies are hiring for right now.

ComponentTool / LibraryWhy This Choice

LanguagePython 3.11+Ecosystem standard

OrchestrationLangGraphState machine for agent workflows

LLM ProvidersOpenAI + AnthropicMulti-model agent routing

Tool FrameworkCustom + MCPExtensible tool integration

MemoryPostgreSQL + ChromaDBShort-term + semantic long-term

QueueRedis + CeleryAsync task execution

Review UIReact or StreamlitHuman-in-the-loop interface

ContainerizationDocker + docker-composeFull system orchestration

Phase 1 · Agent Architecture

- Three-layer hierarchy: Supervisor (plans + delegates), Specialists (domain + tools), Reviewer (validates outputs).

- Task decomposition engine producing a structured, dependency-aware execution plan per subtask.

- Tool registry: web search, file I/O, sandboxed code execution, DB query, API calls — each logged on invocation.

- Wire agents into a LangGraph state machine with conditional retry, reject-and-revise, and escalation edges.

Phase 2 · Memory System

- Short-term working memory in Redis, scoped to a single task and cleared on completion.

- Long-term semantic memory in ChromaDB: what worked, tools used, facts discovered, user preferences.

- Memory retrieval injected into planning prompts for similar past tasks and known preferences.

- Memory management: importance scoring, consolidation, expiration, dashboard, and a delete endpoint.

Phase 3 · Human-in-the-Loop System

- Define escalation triggers: low plan confidence, repeated specialist failure, sensitive operations, low reviewer score, explicit request.

- Build an approval queue that pauses execution, packages full context, and notifies a reviewer.

- Granular approval levels: Notify, Approve action, Approve plan, Take over.

- Review interface with progress, decision context, agent reasoning, relevant memories, and a clarifying chat panel.

Phase 4 · Observability and Debugging

- Full execution tracing via OpenTelemetry spans across planning, tool calls, review, memory, and escalation.

- Visual trace explorer as a tree/graph, color-coded by status, expandable to full prompt/response context.

- Cost and performance tracking per task, aggregated by agent, tool, and escalation trends.

- Replay system to step through, modify, and compare past executions for debugging.

Phase 5 · Integration and End-to-End Testing

- Demo scenario: a research task needing search, extraction, analysis, and a written summary end to end.

- Docker-compose the API, Redis, Postgres, ChromaDB, Celery workers, trace explorer, and review UI.

- End-to-end tests: decomposition validity, tool use correctness, reviewer catches, memory-informed planning, escalation timing, graceful failure recovery.

Phase 6 · Polish for Portfolio

- Record the full lifecycle: request → plan → parallel execution with tools → review → human approval → memory saved → trace explorer.

- Narrative: "not a demo — production infrastructure for autonomous AI workflows," led by the agent hierarchy diagram.

## Picking Your Two

Don't build all fifteen. Pick two or three that align with the roles you're targeting, and build those exceptionally well.

- Targeting infra / platform roles → LLM Gateway (11), Semantic Caching Layer (7), Cost Autopilot (2)

- Targeting eval / quality roles → Model Regression Detection (1), Failure Forensics (3), Eval Dataset Generator (13)

- Targeting applied AI / product roles → RAG Pipeline (6), Text-to-SQL (8), Document Processor (14)

- Targeting agent / autonomy roles → Agent Orchestration (15), Output Arbitration (5), Feature Flag System (12)

Unnati Tripathi

@aiwithunnati

© 2026 Unnati Tripathi. All rights reserved. This guide may not be reproduced or redistributed without permission.

# Phase 1 — LLM app fundamentals + first RAG

Weeks 1–4 · Dec 7 – Jan 3 · ~6 h/week
Last reviewed: 2026-12-09

**Phase output:** `platform-copilot` v0.1 + baseline eval report:
retrieval hit@5, answer correctness on 30 questions, $ and p50 latency per query.

Team-guide vocabulary this phase uses (read the term, skip the rest):
[Token](../Guides/Basic%20AI%20training.md#token) ·
[Context window](../Guides/Basic%20AI%20training.md#context-window) ·
[Sampling](../Guides/Basic%20AI%20training.md#sampling) ·
[Word embedding](../Guides/Basic%20AI%20training.md#word-embedding) ·
[Vector DB](../Guides/Basic%20AI%20training.md#vector-db) ·
[RAG](../Guides/Basic%20AI%20training.md#rag---retrieval-augmented-generation) ·
[API fundamentals](../Guides/Building%20with%20AI.md#api-fundamentals)

---

## Week 1 — One client, any backend

**Intuition first.** A chat completion is a stateless HTTP call: you send the whole
conversation every time, the model returns the next tokens. Everything you pay for — money,
latency, memory — scales with tokens in + tokens out. "OpenAI-compatible" is the de facto
wire format: Ollama, llama.cpp server, vLLM, OpenShift AI and most providers speak it.

**Learn (~1.5 h)**
- Tokens, sampling (temperature, top_p), max_tokens, context window, input vs output pricing.
- The `/v1/chat/completions` request/response shape; the `usage` block; streaming (SSE).

**Build (~4.5 h)** — in [`platform-copilot/`](platform-copilot), already scaffolded:
- [ ] Get an API key from one cheap cloud provider; install Ollama locally and pull a small model (3–8B).
- [ ] Run `python -m platform_copilot.cli "hello"` against both backends by switching `.env`.
- [ ] Add streaming output to the CLI (print tokens as they arrive).
- [ ] Look at `logs/calls.jsonl`: compare tokens, latency and $ between backends for 10 identical prompts.
- [ ] Send the same prompt at temperature 0 and 1, five times each. Note what changes.

**Done when:** one env var switches backend, and every call is logged with tokens, latency, cost.

**Trap:** reaching for LangChain/LlamaIndex here. You need to see the raw request once.

---

## Week 2 — Structured output and the tool-call loop

**Intuition first.** The model never "runs" a tool. It returns a JSON request saying "call
`get_quota` with `{namespace: x}`"; *your* code runs it and sends the result back as
another message. An agent is that loop, plus a stop condition.

**Learn**
- Structured output / JSON schema responses; validating with Pydantic.
- Tool definitions (name, description, JSON-schema params) and the request → tool call →
  tool result → answer cycle.

**Build**
- [ ] Create `data/policies/*.yaml` — 5 fake namespaces with quota/limit-range/owner.
- [ ] Two tools: `get_namespace_policy(name)`, `list_namespaces(owner=None)`.
- [ ] Hand-written loop in `agent.py`: max 5 steps, tool errors returned to the model as text, overall timeout.
- [ ] Final answer validated against a Pydantic model (`answer`, `sources: list[str]`).
- [ ] 10 test questions incl. 2 that should fail gracefully ("namespace doesn't exist").

**Done when:** the loop handles bad tool args, unknown namespaces and step-limit hits without crashing.

**Trap:** letting the model decide when to stop with no step cap. Always cap.

---

## Week 3 — Naive RAG

**Intuition first.** An embedding turns text into a point in space where "close" means
"similar meaning". RAG = find the chunks closest to the question, paste them into the
prompt, ask the model to answer only from them. Every quality problem later comes from
one of three places: the chunk you needed wasn't retrieved, it was retrieved but buried,
or it was there and the model ignored it.

**Learn**
- Embeddings and cosine similarity; chunking (size, overlap, by heading).
- Why chunk boundaries matter more than the embedding model, early on.

**Build**
- [ ] Corpus: 100–200 pages of public OpenShift/Kubernetes docs (markdown) + ~20 synthetic runbooks you write in your team's style. **No internal content.**
- [ ] Vector store: pgvector (Postgres container) or Qdrant. Pick one, don't compare yet.
- [ ] `ingest.py`: chunk by heading, ~500 tokens, store text + source path + heading.
- [ ] `ask.py`: top-5 retrieval → prompt with numbered sources → answer with citations `[1]`.

**Done when:** answers cite their source chunks, and you can open the cited file.

**Trap:** tuning chunk size by eyeballing 3 answers. Next week you get a number.

---

## Week 4 — Baseline measurement

**Intuition first.** Without a fixed question set, every "improvement" is an anecdote.
30 hand-written questions with known answers is enough to start and beats any generic
benchmark for your use case.

**Learn**
- Retrieval vs generation failures; hit@k; why you measure retrieval separately.

**Build**
- [ ] Write 30 questions in [`platform-copilot/evals/golden_set.jsonl`](platform-copilot/evals/golden_set.jsonl):
      `question`, `expected_sources`, `key_facts`. Mix: 15 easy lookups, 10 multi-hop, 5 unanswerable.
- [ ] Script: hit@5 (did any expected source appear in top 5?).
- [ ] Score answer correctness by hand: key facts present? (yes/partial/no). Keep it manual this week.
- [ ] Record $ and p50 latency per query from the call log.
- [ ] Write `reports/v0.1-baseline.md` and tag `v0.1`.

**Done when:** you have three numbers — hit@5, correctness %, $/query — and a list of the 5 worst failures with a guess at why.

**Phase 1 checkpoint:** bring the baseline report for review.

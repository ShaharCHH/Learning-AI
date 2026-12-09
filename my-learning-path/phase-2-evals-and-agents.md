# Phase 2 — Eval-driven RAG + first agent

Weeks 5–8 · Jan 4 – Jan 31 · ~6 h/week
Last reviewed: 2026-12-09

**Phase output:** `platform-copilot` v0.2 with a CI eval gate, quality delta vs the v0.1
baseline, judge–human agreement %, agent task success rate.

Team-guide vocabulary: [Evals](../Outputs/Building%20with%20AI.md#evals) ·
[Retrieval](../Outputs/Building%20with%20AI.md#retrieval) ·
[Agents](../Outputs/Building%20with%20AI.md#agents) ·
[MCP](../Outputs/Building%20with%20AI.md#mcp) ·
[Observability](../Outputs/Building%20with%20AI.md#observability)

---

## Week 5 — Automated evals in CI

**Intuition first.** You can't grade 75 answers by hand every commit. So you use a model to
grade (LLM-as-judge) — but the judge is itself a model with biases (prefers longer answers,
its own style, the first option). Treat it like a flaky test until you've calibrated it (week 7).

**Learn**
- Retrieval metrics (context precision/recall) vs generation metrics (faithfulness, answer relevance).
- How Ragas and DeepEval compute them; cost: every metric is LLM calls (1,000 samples × 4 metrics ≈ 4,000 calls).

**Build**
- [ ] Grow the golden set to 75.
- [ ] Ragas for retrieval metrics + faithfulness; DeepEval for pytest-style assertions.
- [ ] `make eval` runs the suite and writes `reports/eval-<sha>.json`.
- [ ] GitHub Actions job runs evals on PRs (on a 20-question subset to cap cost).

**Done when:** a PR shows eval scores, and a deliberately broken prompt fails the gate.

**Trap:** using the most expensive model as judge on every PR. Subset + cheap judge in CI, full run weekly.

---

## Week 6 — Hybrid search + reranking

**Intuition first.** Dense vectors catch meaning but miss exact strings (`oc adm drain`,
error codes, CRD names). BM25 catches exact strings but misses paraphrases. Run both,
merge (RRF), then let a small cross-encoder reread the top ~50 and reorder. This is the
mature baseline in 2026 — agentic RAG and GraphRAG only earn their place on top of it.

**Learn**
- BM25, reciprocal rank fusion, cross-encoder rerankers (open-weight, runs on CPU for small corpora).

**Build**
- [ ] Add BM25 (Postgres full-text or a library) alongside dense retrieval; merge with RRF.
- [ ] Add an open-weight reranker over top-50 → top-5.
- [ ] One change at a time; run `make eval` after each; keep a before/after table in `reports/`.

**Done when:** a table shows each change's effect on hit@5 and faithfulness, and only positive changes are kept.

**Trap:** changing chunking, embedder and retrieval in one commit. You won't know what helped.

---

## Week 7 — Calibrate the judge

**Intuition first.** If the judge agrees with you 60% of the time, its scores are noise.
You find out by grading a sample yourself and comparing.

**Build**
- [ ] Label 40 answers yourself (pass/fail + one-line reason).
- [ ] Compare with judge verdicts; compute agreement %.
- [ ] Read every disagreement; fix the rubric (be specific: "fails if any claim isn't in the sources").
- [ ] Re-run; target ≥ 85% agreement before trusting the judge in CI.

**Done when:** agreement % is in the report, with the rubric version that produced it.

---

## Week 8 — Agent + MCP + traces

**Intuition first.** A workflow is a fixed pipeline you wrote; an agent picks the next step
itself. Agents cost more, are slower and fail in stranger ways — use one only where the
next step genuinely depends on intermediate results. "Should I search docs or check the
cluster?" qualifies.

**Learn**
- When workflow beats agent; MCP basics (server exposes tools; any MCP client can use them).
- Tracing: one trace per request, one span per LLM call / tool call.

**Build**
- [ ] MCP server (Python SDK) exposing: `search_docs`, `get_pods(namespace)`, `get_events(namespace)`, `describe_route(name)` — the last three read **mocked** `oc` output from fixtures. Read-only by construction.
- [ ] Agent chooses between docs and cluster tools; reuses the week-2 loop (step cap, timeout).
- [ ] Self-host Phoenix or Langfuse locally; instrument with OpenTelemetry.
- [ ] 20 scripted tasks with expected tool sequence or final answer; measure success rate.

**Done when:** success rate on 20 tasks is reported, and you can open a trace for any failure.

**Trap:** adopting an agent framework now because the loop got long. Adopt one only for a
specific pain: durable state / human-in-the-loop → LangGraph; typed outputs → Pydantic AI.

**Phase 2 checkpoint:** bring v0.2 report (delta vs baseline, judge agreement, agent success rate).

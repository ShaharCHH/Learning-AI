# 0 — Baseline, gaps, path choice

Last reviewed: 2026-12-09

## Baseline (Dec 2026)

Strong platform engineer who uses AI but hasn't built with it. No code written against an
LLM API yet; embeddings, KV cache, quantization and the tool-call loop aren't solid. The
gap is AI-specific, not engineering — it closes fast.

Assumptions:

- Compute: laptop + rented GPU hours; GPU serving is hands-on only via short rentals.
- Capstone target: on-prem/air-gap-compatible design (open-weight models, no hard cloud
  dependency). Cloud APIs are for learning speed only.
- Language: Python for the app layer.
- OpenShift: Red Hat Developer Sandbox (free, 30 days, renewable, has OpenShift AI with
  GPU-hosted models) + a local cluster for own manifests.

## Gaps

| Area | Today | 6-month target | Gap |
|---|---|---|---|
| Evals | None | Golden set, retrieval + answer metrics, judge calibrated vs human labels, CI gate | Largest |
| RAG design | Fuzzy | Hybrid retrieval + reranking, each choice tuned against evals and defensible | Large |
| GPU serving & sizing | CPU inference box | Size from model × context × concurrency; benchmark; pick a quantization | Large |
| Core concepts | Not solid | Use embeddings, KV cache, quantization in sizing/design decisions | Large, fast |
| LLM API fundamentals | Only via tools | Streaming, structured output, tool calls, retries, cost tracking | Large, fast |
| Agents, tools, MCP | Claude Code user | Tool-calling agent with step limits, read-only MCP server, traces | Medium |
| Cost/architecture defense | MBA + infra | TCO: API vs self-hosted at several traffic levels | Medium |
| OpenShift AI product | Strong platform skills | Deploy and operate the serving layer; know GA vs Tech Preview | Medium — the edge |
| Fine-tuning judgment | Unknown | Know when not to; one small LoRA comparison | Small |

## Paths considered

| Path | Sequence | Pros | Cons |
|---|---|---|---|
| **A. App-first (chosen)** | Months 1–2 APIs, RAG, evals, agents; month 3 serving judged by own evals | Fast feedback; evals early; serving choices get measured | Infra edge used later; GPU work compressed |
| B. Infra-first | vLLM, quantization, OpenShift AI serving first | Uses strengths; immediately useful at work | Without GPUs: expensive and abstract; tuning a server with no eval to define "good" |
| C. Course-first | Courses in sequence, project at end | Structured | Passive; certificates ≠ portfolio |

**Decision:** A. The biggest gaps are app-side, and serving decisions are only defensible
once an eval measures quality vs cost.

**Main trap:** tuning infrastructure before output quality can be measured.

## Highest-leverage ask at work

A lab namespace with even one GPU by month 4. If that becomes available earlier, replace
the week-10 rental in Phase 3 with it.

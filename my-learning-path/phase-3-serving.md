# Phase 3 — Serving & sizing on OpenShift AI

Weeks 9–13 · Feb 1 – Mar 7 · ~6 h/week · GPU budget ~$10–30
Last reviewed: 2026-12-09

**Phase output:** `platform-copilot` v0.3 running on OpenShift AI, a benchmark table,
a quality-vs-quantization result, an ADR and a 1-page cost model.

Team-guide vocabulary: [VRAM](../Outputs/Basic%20AI%20training.md#vram) ·
[Prefill](../Outputs/Basic%20AI%20training.md#prefill) ·
[Quantization](../Outputs/Basic%20AI%20training.md#quantization) ·
[Parameter count](../Outputs/Basic%20AI%20training.md#parameter-count) ·
[Performance & cost](../Outputs/Building%20with%20AI.md#performance--cost)

> If a lab GPU (e.g. a slot on the team's L40S) becomes available, use it for weeks 10–11
> instead of renting.

---

## Week 9 — The sizing math

**Intuition first.** GPU memory has two tenants: the weights (fixed: params × bytes per
param) and the KV cache (grows with every token of every concurrent request). An 8B model
at FP16 is ~16 GB of weights before a single user shows up. Long context × many users is
what actually runs you out of memory — not the model.

**Learn**
- [Fast & Efficient LLM Inference with vLLM](https://www.deeplearning.ai/short-courses/fast-and-efficient-llm-inference-with-vllm/) (free, ~1.5 h, built with Red Hat): KV cache, memory hierarchy, LLM Compressor, GuideLLM.

**Build**
- [ ] `sizing/sizing.py` (or a sheet): inputs = params, dtype, layers, KV heads, head dim, context, concurrency → weights GB, KV cache GB, total.
- [ ] Fill it for an 8B model at FP16 / FP8 / INT4, 8k context, 16 concurrent.
- [ ] Sanity-check against the course labs.

**Done when:** you can answer "how many concurrent 8k-context users fit on a 48 GB GPU at FP8?" with the math, no notes.

---

## Week 10 — Serve and benchmark

**Intuition first.** Throughput and latency pull against each other. Batching more requests
together raises total tokens/s but each user waits longer for the first token (TTFT).
You're choosing a point on that curve, not maximizing one number.

**Learn**
- vLLM knobs: `--max-model-len`, `--gpu-memory-utilization`, `--max-num-seqs`, prefix caching.
- Metrics: TTFT, inter-token latency, output tokens/s, $/1M tokens.

**Build** — rent one GPU (24 GB L4-class or 80 GB A100), ~6 h total, per-second billing:
- [ ] Script the pod setup so a session starts in < 10 min (avoid paying for setup time).
- [ ] Serve one 8B instruct model at FP16, then FP8 and/or INT4 variants.
- [ ] GuideLLM sweep per config; export results.
- [ ] Stop the pod and delete volumes at the end of every session.

**Done when:** a table of throughput, TTFT, ITL and $/1M tokens per config exists in `reports/`.

**Trap:** comparing configs at one concurrency level. Sweep it.

---

## Week 11 — Quantization vs *your* quality

**Intuition first.** Generic benchmarks say INT4 loses "~1–2 points". Your RAG might lose
nothing — or lose exactly the precise CLI flags your users ask about. Only your eval knows.

**Build**
- [ ] Point `platform-copilot` at each served variant (just the env var).
- [ ] Run the full Phase 2 eval suite against each.
- [ ] Plot quality vs $/1M tokens; pick a config and write the reason.

**Done when:** "We'd serve X at Y precision because Z" is written down with numbers.

---

## Week 12 — OpenShift AI deployment

**Learn**
- KServe InferenceService with the vLLM ServingRuntime; RawDeployment vs Knative.
- What's GA vs Tech Preview in OpenShift AI 3.x — see [maturity-map.md](maturity-map.md).
- Llama Stack (renamed OGX in 3.5), Models-as-a-Service, NeMo Guardrails — read, don't couple.

**Build**
- [ ] [Developer Sandbox](https://developers.redhat.com/developer-sandbox/get-started): deploy `platform-copilot` (container + vector DB) and point it at a sandbox-hosted model.
- [ ] Write `deploy/`: InferenceService, ServingRuntime ref, app Deployment, Route, and an ArgoCD `Application` — targeting your own cluster later.
- [ ] Run the eval suite against the sandbox deployment.

**Done when:** the app runs on OpenShift and the manifests apply cleanly via GitOps.

---

## Week 13 — Defend it

**Build**
- [ ] ADR (`reports/adr-001-serving.md`): context, options, decision, consequences.
- [ ] Cost model: cloud API vs self-hosted GPU at 3 traffic levels (e.g. 1k / 20k / 200k queries/day). Include GPU utilization assumption — that's where self-hosting wins or loses.
- [ ] Tag `v0.3`.

**Phase 3 checkpoint:** bring the ADR + cost model and expect pushback on every assumption.

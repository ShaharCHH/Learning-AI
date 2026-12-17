# Months 4–6 — To the capstone

Mar – Jun 2027
Last reviewed: 2026-12-09

Turns v0.3 into something defensible in a design review: air-gapped, guarded, measured
under production-like conditions. Detailed weekly breakdown gets written at the end of
Phase 3, based on what the evals showed.

| Month | Focus | Output |
|---|---|---|
| 4 (Mar) | Air-gap hardening: models as OCI images in a registry, mirrored images, fully open-weight stack (embedder, reranker, generator), zero egress | Disconnected-deploy runbook; evals re-run on the open-weight stack |
| 5 (Apr) | Production concerns: guardrails, auth via Models-as-a-Service or a gateway, observability, load test, online eval sampling. One LoRA on a 1–3B model for a narrow task vs prompting + RAG | Load-test results; guardrail eval; written verdict on fine-tuning |
| 6 (May–Jun) | Capstone defense: architecture review, demo, final eval report, cost model | Public repo (sanitized), ADRs, write-up/blog post, internal talk |

## Capstone "done" checklist

- [ ] Deployed on OpenShift AI from GitOps, no manual steps
- [ ] Runs with zero egress on open-weight models
- [ ] Eval suite: retrieval + answer + agent success, judge calibrated, gate in CI
- [ ] Benchmark + sizing for the chosen serving config
- [ ] Cost model: API vs self-hosted at 3 traffic levels
- [ ] Guardrails tested (prompt injection via retrieved docs, out-of-scope questions)
- [ ] Fine-tuning verdict with numbers
- [ ] Can answer "why not X?" for every major component

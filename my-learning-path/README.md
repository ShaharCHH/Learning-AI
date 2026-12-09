# My AI learning path

Owner: Shahar
Started: 2026-12-07
Last reviewed: 2026-12-09

Personal 6-month path from "uses AI tools daily" to "designs, deploys and defends an
end-to-end RAG/agent app on OpenShift AI". This is separate from the team onboarding
guides in [`Outputs/`](../Outputs) — where a week overlaps them, it links there instead
of repeating.

## Goal (June 2027)

Design, deploy and evaluate an end-to-end RAG/agent application on OpenShift AI, and
defend the architecture and cost tradeoffs in a design review.

## Constraints

- 5–7 h/week → planned at ~6 h: ~1.5 h learn, ~4.5 h build
- ≤ $50/month (APIs + GPU rental). Free/OSS first.
- Compute: laptop + rented GPU hours. No lab GPU yet.

## Approach: app-first, serving thread from day 1

Months 1–2 build the app and its evals against cheap APIs; month 3 does serving and
sizing, judged by those evals. All app code talks to an **OpenAI-compatible endpoint**
from week 1, so cloud model → local model → vLLM → OpenShift AI is an env var change.
Why this path over infra-first: see [00-baseline-and-gaps.md](00-baseline-and-gaps.md).

## Map

| # | File | Weeks | Dates | Output |
|---|---|---|---|---|
| 0 | [Baseline, gaps, path choice](00-baseline-and-gaps.md) | — | — | Decision record |
| 1 | [Phase 1 — LLM app fundamentals + first RAG](phase-1-fundamentals.md) | 1–4 | Dec 7 – Jan 3 | v0.1 + baseline eval report |
| 2 | [Phase 2 — eval-driven RAG + first agent](phase-2-evals-and-agents.md) | 5–8 | Jan 4 – Jan 31 | v0.2 + CI eval gate + agent success rate |
| 3 | [Phase 3 — serving & sizing on OpenShift AI](phase-3-serving.md) | 9–13 | Feb 1 – Mar 7 | v0.3 on OpenShift + benchmark + cost model |
| 4 | [Months 4–6 — to the capstone](months-4-6.md) | 14–26 | Mar – Jun | Air-gapped, guarded, defended |
| — | [Maturity map](maturity-map.md) | — | — | What's GA vs experimental |
| — | [Progress log](progress.md) | — | — | One row per week |

The project lives in [`platform-copilot/`](platform-copilot) and grows across all phases.

## Use case

Q&A over platform docs and runbooks → extended into a read-only cluster-ops agent.
Covers RAG + agents + serving in one project, and maps to AI Platform roles.

## Rules

1. **No internal or classified data** in cloud APIs, rented GPUs or this repo's project.
   Corpus = public OpenShift/Kubernetes docs + synthetic runbooks shaped like ours.
2. **Measure before tuning.** No retrieval/model/infra change without a before/after number.
3. **No framework until the pain is real.** Write the loop by hand first.
4. **Every week ends with a row in [progress.md](progress.md).** Metric, $ spent, blockers.
5. **Phase checkpoint:** bring the phase output (eval report) to a review session with Claude.

## Weekly cadence

- Sunday, 15 min: read the week's section, pick tasks, note the "done when".
- 2–3 sessions during the week.
- End of week: progress row, commit, tag phase releases (`v0.1`, `v0.2`, `v0.3`).

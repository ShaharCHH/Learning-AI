# AI Platform Team — Learning Guides: Plan & Decisions

Status: planning
Owner: Shahar
Created: 2026-09-17
Last reviewed: 2026-09-17 (rev 3)

Working doc. Decisions below are settled unless revisited explicitly.
Guides are NOT written yet — this is the plan they get written against.

---

## 1. Context

- Audience: AI platform engineering team members. Everyone reads everything.
- Purpose: common language + onboarding for new members who will implement and maintain the platform.
- Platform: RHOAI (OpenShift AI), on-prem, air-gapped, L40S + H200 hardware in hand.
- Team baseline: **zero** GPU/AI background.
- Authoring timeline: **self-imposed, no external forcing function.** Sequence is fixed, dates are not.
- New-member onboarding target: up to 3 months.
- Internal developers (platform consumers) are explicitly **out of scope for now**.

---

## 2. Decisions

### D1 — Content model: units, not monolithic guides
Deliverable is a **map of ~55 short units**, grouped into 4 tracks — not 4 long documents.

Rationale: units are independently shippable, reviewable, and parallelizable across team
members. Monolithic guides can only be written serially by one person, which is the main
reason the 1-month estimate was ~3x over.

Format reference: aihero.dev/learn — short standalone units, practical over theoretical,
one exercise per unit.

### D2 — Navigation: linear spine, then intent-indexed
- Track 1 (Foundations) is a **strict linear ladder**. Each unit depends on the previous one.
- Tracks 2–4 are **intent-indexed** (look up by question).

Rationale: pure intent-based wayfinding assumes the reader can form the query. A reader at
zero cannot. They get a spine first, a map after.

### D3 — Split axis: concept vs. our implementation
Not "generic vs on-prem" — that line was unusable since everything here is on-prem.

- **Concepts** (T2): vendor-neutral, slow decay, no RHOAI versions.
- **Our implementation** (T3): our mirror, our Trident classes, our node layout, our RHOAI
  version. Fast decay, versioned, named owner.

Predictability test for any split: *can a reader guess which track holds an answer in
under 5 seconds?* If not, the split is wrong.

### D4 — Don't rewrite Red Hat's documentation
Any unit that is "steps to install X" is a link + our delta. Guides carry only the
connective tissue Red Hat doesn't write:
- why this component exists and what it replaces
- which supported option we chose and why
- what breaks in **our** environment
- what a wrong answer looks like on a dashboard

Estimated to cut ~40% of page count while raising quality.

### D5 — Foundations filter (zero-baseline)
**Rule: if a concept doesn't change a decision they'll make or explain a number they'll see
on a dashboard, cut it.**

In: token, context window, weights & VRAM math, quantization, prefill vs decode, KV cache,
batching, why a GPU, inference vs fine-tuning vs RAG.
Out: backprop, attention math, training dynamics, architecture families, transformer history.

Result: Foundations is ~12 units, all load-bearing.

### D6 — The inference-serving bridge chapter is mandatory
Between "what is a model" and "operate a GPU cluster" sits: **how an inference server
actually serves a request** — KV cache, continuous batching, prefill vs decode, paged
attention, memory-bound vs compute-bound, what determines throughput and TTFT.

Plain version: an LLM server does not behave like a web server. It reads the prompt in one
burst (prefill), then writes the answer one token at a time (decode), and each token requires
re-reading the whole model from GPU memory. That single fact explains batching, the KV cache,
VRAM budgeting, why the GPU looks underused, and both latency metrics (TTFT, TPOT).

Every ops skill in T2/T3 depends on this mental model. Without it the team can't answer
"is 30% GPU utilization bad?", "how many users fit on this card?", or "why did latency spike?".
Lands at the end of T1 / start of T2 and is one of the longest units written. Non-negotiable.

### D7 — Hardware taught as shape + lookup, with one exception
Teach the method, not the numbers:
- VRAM budget = weights + KV cache + activations
- interconnect determines whether tensor-parallel across GPUs is viable
- sharing mode depends on SKU support

Per-SKU values live in a lookup table — the only thing that goes stale.

**Exception:** L40S vs H200 is an *architectural fork*, not a parameter. No MIG/no NVLink
vs MIG+NVLink changes whether you partition or time-slice, and whether a large model is
servable on a node at all. Taught as a decision tree in T2, not deferred.

### D8 — Single canonical glossary
One glossary file. Every unit links to it. **No unit redefines a term.** Enforced in
tickets, dashboards, PRs. The glossary is the common-language instrument — the guides
are not.

### D9 — Unit format — REVISED (rev 3)
~~Question-titled units of 800–1500 words with one exercise.~~

Superseded by **D15**. Format is term:explanation + linked video.

### D15 — Format: term : explanation + video (rev 3)
Shahar's call. Guides are term lists with a short explanation per term and an adjacent video
link for the concept. Anything beyond that, the learner researches on the web.

Conditions that make this work:
- **Terms ordered by dependency.** No entry may use a word defined later in the file.
  (Current draft defines KV Cache before token, context or VRAM — must be resequenced.)
- **D5 filter applies harder.** With no narrative, nothing justifies a term except its own
  usefulness. Every entry earns its slot or is cut.
- **Videos carry the explanatory load** the prose no longer does — they must be vetted, not
  just linked.

Open risk: depends on learners having web access (see Open Questions).

### D10 — Lab tiering
- T1 + most of T2: tiny model on the existing air-gapped CPU inference server
- Most of T3: L40S
- H200 / multi-GPU / fabric: only the handful of units that genuinely require it

Rationale: zero-baseline learners should not burn H200 time.

### D11 — T4 volatility quarantine
"Setup + dev loop" (Claude Code, agents, MCP, conventions) has a ~3-month half-life. Kept
**thin, at the front, clearly labeled volatile**. Architecture and evals units must not
cross-reference it, so one stale tooling unit doesn't poison trust in the rest.

### D12 — Evals are the core of T4
What separates a demo from production is evals, not architecture. T4 must be built around a
**real internal use case**, not a literature review.

### D13 — Decay handling (risk accepted)
Guides updated at a future date, no formal review cadence yet. Shahar accepted this risk.
Mitigation retained: every unit carries an owner + last-reviewed date, and D3 quarantines
fast-decay content in T3.

### D14 — Authoring while learning (risk accepted)
Shahar is learning the domain while authoring it. Risk of plausible-but-wrong content
becoming team canon is accepted. Mitigation retained: units are reviewed, and team members
co-author (which also serves the learning goal).

---

## 3. Rejected options (don't re-litigate without new information)

| Rejected | Why |
|---|---|
| 3 guides split by "level" (basic / platform / developer) | Level is not an audience or a job. Produced content ~60% irrelevant to any reader. |
| "AI Platform" vs "AI Platform On-Prem" as separate guides | Unstable boundary — everything is on-prem. Replaced by D3. |
| Monolithic long-form guides | Serial, unparallelizable, 3x over the time budget. See D1. |
| Consumer / internal-developer golden path | Deliberately deferred. Highest ROI for ticket load, but out of scope now. |
| Deep ML theory in Foundations | Fails the D5 filter. |
| Governance / model supply chain as a lead chapter | Deferred — "don't care right now". Note: may block platform approval later in a defense context. |

---

## 4. Unit map (~55 units)

### T1 — Foundations (~12 units) — linear spine
Concept ladder per D5. Ends with the D6 bridge unit.
Sample unit questions:
- What is a token, and why does it decide cost and latency?
- What is a context window actually limited by?
- Why does a model need a GPU?
- How much VRAM does a model need?
- What does quantization trade away?
- Inference, fine-tuning, or RAG — which problem does each solve?
- **How does an inference server serve a request?** (D6)

### T2 — Platform concepts (~14 units) — vendor-neutral, slow decay
- How does Kubernetes schedule a GPU?
- What are the GPU sharing modes and when does each apply?
- L40S vs H200: what changes architecturally? (D7 decision tree)
- What does a serving stack consist of?
- How do I size a model against hardware?
- What do I actually monitor for inference? (TTFT, TPOT, tokens/sec, queue depth, KV-cache util, DCGM)
- Why is my GPU at 30% utilization?
- How do I benchmark a model/hardware pairing?

### T3 — Our implementation / RHOAI on-prem (~16 units) — fast decay, versioned
- How does anything get into the air gap? (mirroring — prerequisite unit)
- Where do model weights live, and how do they reach a pod? (Trident, caching, cold start)
- What is our node layout and why?
- How is RHOAI assembled here — what did we choose and what did we skip?
- Day-2: upgrades, driver↔kernel coupling, draining nodes with long-lived inference pods
- Incident runbooks

### T4 — Building with AI (~12 units)
- Setup + tooling (VOLATILE — D11, thin, front)
- The development loop
- LLM app architecture
- **Evals** (D12, built on a real internal use case)

---

## 5. Build sequence (phases, not dates)

Timeline is self-imposed (see Section 1), so this is ordered by dependency. Each phase is
shippable on its own — stopping after any phase leaves something usable.

| Phase | Deliverable | Why here |
|---|---|---|
| P0 | Canonical glossary | D8. Everything links to it. Blocks everything else. |
| P1 | T1 complete (12 units), incl. the D6 bridge unit | The linear spine. Tested on an actual person, not assumed. |
| P2 | Lab environment, tier 1 (CPU / tiny model) | Needed to validate T1 exercises. Can overlap P1. |
| P3 | Full unit titles + questions for T2/T3/T4 | Unwritten. Cheap, makes gaps visible early. |
| P4 | T2 bodies (~14 units) | Slow-decay concepts. Safe to write before T3 settles. |
| P5 | T3 bodies (~16 units) | Fast decay — write last, closest to the real implementation. |
| P6 | T4 bodies (~12 units) | Needs the anchor use case first (Open Q). |

**Stop-and-ship line:** after P3, a new member has a working first two weeks plus a visible
map of what's coming. That's the minimum viable state.

Pace: at ~1–2 units/day for material you're learning first, P0–P3 is roughly 4–6 weeks solo,
less if tracks are assigned to co-authors (D1).

## 6. Effort reality check (why the above, and not 4 full guides)

- 4 guides at target depth ≈ 120–150 pages.
- Writing content you know cold: ~3–5 pages/day sustained.
- Writing content you're learning first: ~1–2 pages/day, before lab validation.
- 1 month ≈ 20 working days → ~30–50 pages of content worth standing behind.

Original plan was ~3x over. Failure mode was not missing the date — it was hitting the date
with one good guide and three confident-sounding filler guides that become canon.

---

## 7. Open questions

1. **Do team members have internet access on their desktops?** Blocking for D15 — if
   restricted, "research on the web" and YouTube links both fail and guides must be
   self-contained.
2. **Is the platform GenAI-only, or does it serve predictive AI too?** Decides whether the
   Predictive AI and Bias/fairness sections of the existing draft stay or get cut (~35%).
3. **What is the month-2 graduation task?** A 3-month onboarding is ~3–4 weeks of reading
   and labs; the remaining two months are real work. Without naming what the new person
   builds or owns in month 2, the "3 months" figure is decoration.
4. **Which internal use case anchors T4?** (D12 and P6 both depend on this.)
5. **Who co-authors which track?** D1's parallelism only pays off if units are assigned.
6. **Where does this live?** Extend the existing `paas-training` repo, or a new repo?

## 8. How to use this doc

When we resume: read this file first, then say which section we're working on. Changes to
Section 2 (Decisions) should be made explicitly, with the old decision struck rather than
silently replaced.

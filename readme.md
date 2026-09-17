# Welcome to the AI Platform team

Owner: Shahar
Last reviewed: 2026-09-17

Read this first. It takes 5 minutes and tells you what the next 3 months look like.

---

## What this team does

We run the AI platform — OpenShift AI (RHOAI) on our own hardware, air-gapped, on L40S and
H200 GPUs. Other teams build on top of it. We make sure the models run, stay up, and perform.

## What you're expected to know

Kubernetes/OpenShift at a working level. That's it.

You are **not** expected to arrive knowing anything about AI, GPUs, models or inference. Most
of the team started from zero here. The material below exists because of that.

## The four guides

| Guide | What it answers | When |
|---|---|---|
| **Basic AI training** | What all these words mean | Week 1–2 |
| **AI platform concepts** | How GPU serving works, independent of any product | Week 2–4 |
| **Our platform (RHOAI on-prem)** | How *we* built it, and why | Week 4–8 |
| **Building with AI** | Using AI to build tools, and building AI apps | Week 8+ |

Format: each guide is a list of terms with a short explanation and a video where one helps.
Anything you want to go deeper on, research it — the guides give you the map and the
vocabulary, not the whole territory.

## How to read them

**Read Basic AI training top to bottom, in order.** It's sequenced so nothing uses a word
you haven't met yet. Skipping around will not work.

After that, the other guides are lookup material. Read what you need when you need it.

## Rules

- **The glossary is canonical.** If a term is defined there, no guide redefines it. If you
  find two different definitions of the same word, that's a bug — report it.
- **Every page has an owner and a last-reviewed date.** If something looks stale or wrong,
  go to the owner. Don't work around it silently.
- **If a guide doesn't answer your question, that's a gap in the guide.** Tell the owner.
  You improving the guide while you learn is part of the job, not extra credit.

## The lab

You'll have a lab environment to try things in. Most exercises run on a small model on
CPU or a single L40S — you don't need the big hardware to learn the concepts, and we don't
want learning burning H200 time.

## What you should be able to do at the end

Not "have read everything." Specifically:

- Explain what happens when a model answers a request, end to end
- Answer "how many users fit on this GPU?" with math, not a guess
- Look at an inference dashboard and say whether it's healthy
- Deploy a model on our platform and debug it when it doesn't come up
- Know which questions belong to us and which belong to the app team

## Your first week

1. Read this page
2. Read **Basic AI training** — Parts 0 through 3, in order
3. Get your lab access working
4. Run your first model in the lab
5. Come back with a list of things that didn't make sense — that list is useful to us

## Month 2 onward

Reading stops being the point. You'll own a real piece of the platform.
*(TBD — the specific graduation task is still being defined.)*

## Who to ask

*(TBD — fill in names and channels.)*

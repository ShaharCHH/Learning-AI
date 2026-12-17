# platform-copilot

Learning project for [my AI learning path](../README.md). Grows from a one-file LLM client
(week 1) to a RAG + agent app on OpenShift AI (week 13+).

## Status

Week 1 scaffold: backend-agnostic chat client with token/latency/cost logging.

## Quick start

```bash
cd my-learning-path/platform-copilot
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env          # pick a backend block
pytest                        # runs without any server
python -m platform_copilot.cli "What does an OpenShift Route do?"
```

Local backend: install Ollama, then `ollama pull llama3.2:3b` (or any 3–8B instruct model)
and keep the Ollama block in `.env`.

## Layout (planned)

| Path | Added in | What |
|---|---|---|
| `src/platform_copilot/llm.py` | Week 1 | OpenAI-compatible client, logs every call |
| `src/platform_copilot/cli.py` | Week 1 | CLI; you add `--stream` |
| `src/platform_copilot/agent.py` | Week 2 | Hand-written tool-call loop |
| `data/policies/` | Week 2 | Fake namespace policies (YAML) |
| `src/platform_copilot/ingest.py`, `ask.py` | Week 3 | Naive RAG |
| `evals/` | Week 4+ | Golden set, eval scripts |
| `reports/` | Week 4+ | Baseline and per-change eval reports |
| `mcp_server/` | Week 8 | Read-only MCP server (mocked `oc`) |
| `sizing/` | Week 9 | GPU sizing math |
| `deploy/` | Week 12 | KServe + app manifests, ArgoCD Application |

## Rule

No internal or classified content anywhere in this project. Public docs + synthetic runbooks only.

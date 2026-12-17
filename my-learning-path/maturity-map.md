# Maturity map

As of 2026-12-09. Re-check every phase — this field moves monthly.

Rule: build on mature items; reach experimental ones only through stable interfaces
(OpenAI-compatible API, MCP) so churn stays out of the app code.

| Item | Status | How to treat it |
|---|---|---|
| [vLLM](https://github.com/vllm-project/vllm/releases) | Mature; de facto open serving engine; ~monthly releases (v0.2x) | Learn deeply; pin versions; read release notes before upgrading |
| Hybrid search + reranking | Mature baseline | Default retrieval design |
| [llm-d](https://redhat.com/en/blog/red-hat-ai-3-delivers-speed-accelerated-delivery-and-scale) | GA in OpenShift AI 3.0 | Learn concepts (KV-aware routing, split prefill/decode); needed at multi-replica scale |
| [NeMo Guardrails in OpenShift AI](https://docs.redhat.com/zh-cn/documentation/red_hat_openshift_ai_self-managed/3.4/html/release_notes/new-features-and-enhancements_relnotes) | GA since 3.4 | OK for the capstone |
| [MCP](https://aaif.io/blog/mcp-graduates-to-enterprise-infrastructure-stateless-architecture-formal-governance-and-security) | Standard under the Linux Foundation's Agentic AI Foundation; stateless revision 2026-07-28 with a deprecation policy | Use; target the current spec; watch auth |
| Eval libs (Ragas, DeepEval, promptfoo) | Usable OSS; LLM-as-judge has known biases | Use, but own the golden set and calibrate the judge |
| [Llama Stack → OGX](https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html/release_notes/technology-preview-features_relnotes) | Moving: renamed in 3.5 EA; Responses API Tech Preview in 3.4 | Learn it; don't couple app code to it |
| MLflow in OpenShift AI | Tech Preview | Learning only |
| Agent frameworks (LangGraph, Pydantic AI, OpenAI Agents SDK, Claude Agent SDK, CrewAI) | Crowded, churning; AutoGen reportedly in maintenance mode | Frameworkless first; adopt one for a specific pain |
| Agentic RAG, GraphRAG | Experimental; complexity must pay for itself | Only after hybrid + rerank plateaus on your evals |

## Sources

- [Red Hat AI 3 announcement](https://redhat.com/en/blog/red-hat-ai-3-delivers-speed-accelerated-delivery-and-scale)
- [OpenShift AI 3.4 new features](https://docs.redhat.com/zh-cn/documentation/red_hat_openshift_ai_self-managed/3.4/html/release_notes/new-features-and-enhancements_relnotes)
- [OpenShift AI 3.5 Tech Preview features](https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html/release_notes/technology-preview-features_relnotes)
- [vLLM releases](https://github.com/vllm-project/vllm/releases)
- [MCP 2026-07-28 update (AAIF)](https://aaif.io/blog/mcp-graduates-to-enterprise-infrastructure-stateless-architecture-formal-governance-and-security)
- [LLM eval frameworks compared](https://machinelearningmastery.com/llm-evaluation-frameworks-compared-how-to-actually-measure-what-your-model-does/)
- [Why RAG complexity should be earned](https://towardsdatascience.com/why-rag-complexity-should-be-earned/)
- [Agent frameworks 2026](https://agentmail.to/blog/best-ai-agent-frameworks-2026)
- [Runpod pricing](https://www.runpod.io/console/pricing)

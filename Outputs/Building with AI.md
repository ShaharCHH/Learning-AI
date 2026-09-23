# Building with AI

## Structure

1. AI dev environment (laptop setup)
2. Using AI for engineering work
3. Building AI apps
4. AI engineer (beyond platform)

---

## 1. AI dev environment (laptop setup)

### Tooling
- uv
- fnm / nvm
- direnv
- .env / secrets management
- 1Password CLI / macOS Keychain
- gitleaks / pre-commit hooks
- Devcontainers / sandboxing

### Harnesses
- Agent harness
- Claude Code
- Codex CLI / Gemini CLI / Cursor / OpenCode / Aider / Goose
- CLAUDE.md / memory hierarchy
- AGENTS.md
- settings.json / permission modes
- Hooks
- Slash commands
- Subagents
- Skills
- Plugins
- MCP config scopes (user / project / local)

### Model access
- OpenAI-compatible API
- ANTHROPIC_BASE_URL / OPENAI_BASE_URL
- LiteLLM
- OpenRouter


### Local models

[What is Ollama](https://www.youtube.com/watch?v=5RIOQuHOihY)

- **Ollama** : A lightweight, open-source toolchain that acts as a package manager and local inference server, allowing developers to easily download and run LLMs directly on their own hardware.
- **Ollama CLI** : The command-line interface that abstracts the complexity of model deployment into simple commands (like `ollama run`), mimicking the developer experience of Docker.
- **Modelfile** : A declarative configuration file (similar to a Dockerfile) used to customize base models with specific system prompts, parameters, and metadata.
- **Localhost REST API** : The background server Ollama spins up on port `11434`, allowing external orchestration frameworks (like LangChain) to interface with the local model exactly as they would with a cloud API.
- **Data Sovereignty / Privacy** : The primary enterprise use case for local tools like Ollama; ensuring sensitive data processed by an LLM never leaves the secure on-premise network perimeter.
- Ollama REST API (port 11434)
- LM Studio
- MLX
- Unified memory sizing

Advanced Architecture Concepts to Explore Next

- **GGUF (GPT-Generated Unified Format)** : The specific binary file format Ollama uses under the hood to store quantized models. It is optimized for rapid loading and execution on both CPUs and Apple Silicon (Metal) without requiring dedicated NVIDIA hardware.
- **KV Cache Offloading in `llama.cpp**` : The underlying C++ inference engine powering Ollama (`llama.cpp`) utilizes advanced memory management to seamlessly split a model across your GPU VRAM and your slower system CPU RAM if the model is too big for the GPU alone.
- **Open WebUI** : A highly popular, locally hosted web interface (often deployed as a container alongside Ollama) that provides a ChatGPT-like user experience for interacting with your locally running models, complete with built-in RAG document ingestion capabilities.


### Knowledge / context

[Obsidian Video](https://www.youtube.com/watch?v=4Hvkv_I8QDE)

[llm wiki](search cool llm wiki vid #TODO)

- **Obsidian Vault** : A local directory of plain-text Markdown files functioning as a highly connected, flat-file database that requires zero proprietary infrastructure to read or write.
- **Markdown (.md)** : The universal, lightweight markup language used by Obsidian, which is perfectly optimized for LLM context windows and native generation.
- **AI Second Brain** : A read-only RAG architecture where an AI agent ingests a user's personal vault to provide hyper-personalized answers and analysis based on their private notes.
- **LLM Wiki** : A fully autonomous agentic architecture where the LLM is completely responsible for ingesting raw data, generating interlinked concept pages, updating indexes, and maintaining the health of the file system.
- **Linting (Wiki Maintenance)** : An automated operation where an AI agent scans the vault to find contradictions, delete outdated claims, and fix orphaned pages to maintain the health of the Knowledge Graph.

Advanced Infrastructure Concepts to Explore Next

- **Markdown-Aware Semantic Chunking:** When deploying RAG over an Obsidian Vault, standard character-count chunking destroys the context. You must explore chunking strategies that respect Markdown headers (`##`) and bullet points to keep semantic meaning intact before vectorization.
- **Knowledge Graph (GraphRAG) Traversal:** Because Obsidian uses bi-directional links, you can deploy advanced GraphRAG architectures. Instead of relying solely on mathematical vector similarity, the agent can explicitly traverse the hard links between files to pull highly accurate, multi-hop context.
- **Local Agentic File I/O (stdio vs APIs):** When connecting agents like Claude Code to a local vault, the agent communicates via standard input/output streams (reading the OS file system directly) rather than making network requests over HTTP, bypassing massive latency and security bottlenecks.

### Local tracing
- Langfuse / Arize Phoenix

---

## 2. Using AI for engineering work

- Agentic coding
- Vibe coding vs agentic engineering
- Explore → Plan → Code → Commit workflow
- Plan mode
- Spec-driven development
- TDD with agents
- Verification loops / self-checking
- Context management (/clear, /compact, /context)
- Repo-level CLAUDE.md for infra repos
- Custom slash commands per repo
  - try: Matt Pocock's skill pack (aihero.dev, `/setup-matt-pocock-skills`) as a worked example of spec → tickets → implement → review
- Subagents for research / review
- Parallel agents
- git worktree
- Headless mode (`claude -p`)
- Claude Code in CI / GitHub Actions
- Reviewing AI-generated code / YAML / Helm
- Agent-safe cluster access (read-only kubeconfig, `--dry-run`, scoped ServiceAccount)
- Kubernetes MCP servers
- kubectl-ai / k8sgpt
- Token usage / cost awareness

---

## 3. Building AI apps

### API fundamentals
- Messages API / Chat Completions API
- Stateless conversation / message history
- Temperature / top_p
- max_tokens / stop reasons
- Streaming
- Token counting
- Prompt caching
- Batch API
- Structured outputs / JSON schema
- Tool calling / function calling
- Reasoning models / extended thinking / effort

### Prompt & context engineering
    
[Site, the introduction is enough](https://www.promptingguide.ai)

[Long Video](https://www.youtube.com/watch?v=eKuFqQKYRrA)

[Site 2 - COT](https://www.promptingguide.ai/techniques/cot)

 **Prompt Engineering** : The systematic process of designing and optimizing the natural language instructions sent to an LLM to reliably control its non-deterministic output and behavior.
- **Context Engineering** : The evolution of prompt engineering that focuses on programmatically constructing the full payload sent to the LLM, balancing dynamic user inputs, retrieved knowledge, and system instructions within finite token limits.
- **System Prompt** : The foundational, root-level instructions (usually hardcoded by the platform engineer) that define the AI agent's core identity, API output schemas, and security guardrails before it ever sees a user's request.
- **Few-Shot Prompting** : A technique where the engineer injects a small number of precise, perfectly formatted examples directly into the prompt to "teach" the model the exact structural pattern (like a specific nested JSON format) it must return.
- **Chain-of-Thought (CoT)** : An instructional tactic that forces the LLM to write out its step-by-step reasoning process *before* outputting the final answer, which drastically reduces mathematical and logical hallucination rates.
- Few-shot prompting
- XML tags in prompts
- Context rot
- Compaction
- Agent memory
- DSPy / automated prompt optimization

As you build out LLM routing layers and agentic workflows, prompt engineering intersects heavily with cluster security and optimization:

- **Prompt Injection / Jailbreaking** : A severe security vulnerability where a user crafts a malicious input designed to override your hardcoded System Prompt, hijacking the agent to execute unauthorized tool calls or leak sensitive system data.
- **Automated Prompt Engineering (APE)** : A programmatic MLOps technique where a secondary, "evaluator" LLM is used to automatically generate, test, and score thousands of prompt variations to find the mathematically optimal instruction set for your specific workload.
- **Context Window Optimization (Token Compression)** : The infrastructure science of filtering out noisy RAG data and compressing prompts at the gateway layer to maximize information density without blowing up the GPU's KV Cache limits or spiking inference latency.

### Agents
- Agent loop / ReAct
- Workflows vs agents
- Prompt chaining / routing / parallelization / orchestrator-workers / evaluator-optimizer
- Multi-agent orchestration
- Human-in-the-loop
- Claude Agent SDK
- Computer use
- A2A protocol

### MCP

[Video](https://www.youtube.com/watch?v=7j1t3UZA1TY)

[Video 2](https://www.youtube.com/watch?v=FLpS7OfD5-s)

**Model Context Protocol (MCP)** : An open standard that provides a universal, plug-and-play interface for connecting AI agents to external tools, databases, and data sources.


- **MCP Host** : The application running the AI model (such as Claude Code or a custom orchestrated workflow) that initiates the connection to gather context.
- **MCP Server** : A lightweight integration layer that wraps existing APIs or scripts and exposes them to the AI agent using standardized MCP primitives.
- **Tools** : Executable actions exposed by the server that the AI agent can intelligently choose to call to manipulate external systems.
- **Resources** : Read-only contextual data (like files or database schemas) exposed by the server for the AI agent to retrieve and read.
- **Dynamic Discovery** : The capability of an MCP server to publish a machine-readable catalog of its tools and resources, allowing AI agents to automatically adapt to new features without code changes.
- Tools / resources / prompts
- Sampling / roots / elicitation
- Transports: stdio / Streamable HTTP

Advanced Terms and Concepts to Learn Later

- **Server-Sent Events (SSE) Transport** : A unidirectional HTTP protocol used by remote MCP servers to stream real-time state changes and data back to the client without requiring constant polling.
- **JSON-RPC 2.0** : The underlying stateless, lightweight remote procedure call (RPC) protocol that MCP uses to format all messages and tool calls between the client and server.
- **Stateful vs. Stateless Connections** : How the transport layer handles memory; stateful connections (via SSE) remember prior interactions (like an ongoing database transaction), while stateless connections (via standard streamable HTTP) treat every request independently.
- **MCP Inspector** : A specialized developer debugging tool used to manually test and inspect the tools, resources, and message payloads of an MCP server before hooking it up to a live LLM.

### Retrieval
- Markdown-aware chunking
- Hybrid search / BM25
- Reranking
- Contextual retrieval
- GraphRAG
- Agentic search vs RAG
- Semantic router

### Frameworks

[LangGraph vs LangChain](https://www.youtube.com/watch?v=qAF1NjEVHhY)

- **LangChain** : An orchestration framework that strings LLM operations together sequentially using a Directed Acyclic Graph (DAG) architecture, ideal for predictable data-processing pipelines like standard RAG.
- **LangGraph** : A specialized extension of LangChain designed for multi-agent systems, utilizing a cyclical graph architecture that supports loops, conditional routing, and complex decision-making.
- **Nodes and Edges** : The structural components of LangGraph; Nodes represent specific actions or agents, while Edges define the conditional logic governing how execution transitions between Nodes.
- **State Component** : The core persistent memory object in LangGraph that is globally accessible, allowing all nodes to read and modify context dynamically throughout unpredictable execution loops.
- LlamaIndex
- Pydantic AI
- OpenAI Agents SDK

Advanced Framework Concepts to Explore Next

- **Human-in-the-Loop (HITL) Checkpoints** : A LangGraph feature that allows the execution graph to halt at a specific node, serialize its state to a database, and wait for explicit human API approval before proceeding to a dangerous action (like executing infrastructure code).
- **Multi-Agent Orchestration** : Designing a LangGraph topology where multiple distinct LLM instances (e.g., a "Coder" agent and a "Reviewer" agent) converse and critique each other's work recursively until the global state passes a quality threshold.
- **LangSmith** : The observability and tracing platform built by the LangChain team; it is critical for debugging cyclical LangGraph applications by visualizing the exact sequence of nodes visited, the state mutations, and the token usage per step.
- **Semantic Router** : An optimization technique used at the head of a LangChain or LangGraph pipeline that uses fast, cheap embedding models (rather than slow LLMs) to mathematically classify the user's intent and route the request to the correct sub-graph.

### Evals
- Golden dataset
- Code-based scorers
- LLM-as-judge
- Human review
- Regression evals
- pass@k
- promptfoo / Inspect / RAGAS / DeepEval

### Observability
- Tracing / spans
- OpenTelemetry GenAI semantic conventions
- LangSmith

### Security (minimal)
- Prompt injection (direct / indirect)
- Lethal trifecta
- Least-privilege tools

### Prototype UIs
- Streamlit / Gradio / Open WebUI

---

## 4. AI engineer (beyond platform)

### How models are made
- Pretraining
- SFT
- RLHF / DPO / RLAIF
- Distillation
- Synthetic data

### Adapting models
- LoRA / QLoRA / PEFT
- Catastrophic forgetting

### Choosing models
- Benchmarks / contamination
- SWE-bench / LMArena
- Open-weight vs closed models
- Model licenses / model cards
- Small language models
- Model routing / cascades

### Performance & cost
- TTFT / tokens-per-second
- Throughput vs latency
- Cost per task

### ML basics for evals
- Precision / recall / F1
- Train/test leakage / overfitting

### Data & multimodal
- Document parsing / Docling / OCR
- Multimodal / vision input
- Whisper / speech-to-text

### Language
- Hebrew tokenization
- Multilingual embeddings

### Reliability
- Grounding / citations / faithfulness
- Abstention  

[Choosing the right LLM - failure analysis on a toaster](https://developers.redhat.com/articles/2025/09/02/your-llm-too-large-how-i-generate-production-ready-failure-analysis-toaster#)
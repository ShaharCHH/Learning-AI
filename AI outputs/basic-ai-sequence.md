# Basic AI Training — dependency sequence

Rule (D15): **no term may use a word defined later.**
This is the order to reorganize the existing draft into. Same content, resequenced.
Terms marked **[ADD]** don't exist in the draft yet and are load-bearing — without them the
later parts define jargon with jargon.

---

## Part 0 — Ground floor
Nothing else can be read before these.

- **[ADD] Model** — what the artifact actually is: a file of numbers
- Weights (Parameters) *(move up from Neural Networks)*
- **[ADD] Parameter count (7B / 70B)** — and how it maps to file size
- Tensors *(move up)*
- **[ADD] Token** — the unit everything is measured in
- **[ADD] Context window**
- **[ADD] VRAM** — why GPU memory is the scarce resource
- AI Accelerators *(move up from Inferencing)*
- **[ADD] Training vs Inference** — the one-line distinction, before either is detailed

## Part 1 — How a network computes
- Neural Network
- Forward Propagation
- Forward Pass (Inference)
- Loss Function
- Gradient Descent
- Weights and Biases
- Backpropagation (Training)
- Static vs. Recurrent Backpropagation
- **[ADD] Transformer** *(your loose-end note — belongs here)*

## Part 2 — Two workload families
The fork everything downstream depends on.

- Predictive AI Workloads
- GenAI Workloads
- Inferencing
- **[ADD] Autoregressive Generation** *(exists in draft under Inferencing-advanced — promote it, it's the hinge of the whole guide)*
- **[ADD] Prefill vs Decode**
- **[ADD] Memory-bound vs Compute-bound**
- Inference Hardware

## Part 3 — Serving GenAI
This part only makes sense after Part 2. It is the core of the guide.

- KV Cache
- PagedAttention
- Continuous / In-Flight Batching
- Dynamic Batching *(moved here for contrast with continuous batching)*
- Inference Engines (vLLM) *(your "vllm" loose end resolves here)*
- **[ADD] TTFT (Time to First Token)** — referenced in the RAG section but never defined
- **[ADD] TPOT / tokens-per-second**
- **[ADD] Batch size**
- FlashAttention
- Chunked Prefill
- Speculative Decoding
- Mixture of Experts (MoE)
- KV Cache Quantization
- KV Cache Offloading
- Cold Start Latency

## Part 4 — Making models smaller and faster
- Model Compression
- Quantization
- Pruning
- Graph Fusion
- **[ADD] Model formats (safetensors / GGUF)** — also a security point: some formats execute code on load
- ONNX
- TensorRT

## Part 5 — Scaling across GPUs
- Tensor Parallelism
- Parallel Tensors
- Pipeline Parallelism
- Multi-Instance GPU (MIG)
- Topology-Aware Scheduling
- RDMA / RoCE
- Ring-AllReduce
- DeepSpeed ZeRO / FSDP
- GPUDirect Storage (GDS)
- **HBM3** *(your loose end — define here as one line; the platform guide owns the depth)*

## Part 6 — Embeddings and vectors
Must precede RAG. RAG is unreadable without it.

- Vector Embedding *(broad concept first)*
- Word Embeddings
- Semantic Gap
- TF-IDF
- Word2Vec
- GloVe
- Contextual-Based Embeddings
- Document Embedding
- Multimodal Embedding
- Sentence-BERT (SBERT)
- Cross-Encoders vs. Bi-Encoders
- Vector Database
- Vector Indexing (ANN)
- HNSW
- Distance Metrics (Cosine vs. L2)
- Product Quantization (PQ)
- Hybrid Search (Dense + Sparse)
- Embedding Model Quantization
- Vector DB Sharding Architecture

## Part 7 — Changing what a model produces
- Prompt Engineering
- **[ADD] System prompt**
- **[ADD] Temperature / sampling**
- **[ADD] Hallucination**
- Chain-of-Thought (CoT) Prompting
- Fine-Tuning
- Catastrophic Forgetting
- LoRA / QLoRA
- RAG (Retrieval-Augmented Generation) — *the decision framing: prompt vs RAG vs fine-tune*
- RAG Architecture
- Ingestion Pipeline
- Semantic Chunking
- Retrieval Phase
- Generation Phase
- Re-Ranking (Cross-Encoders)
- Parent-Child Retrieval (Small-to-Big)
- Self-Querying Retrieval
- HyDE
- GraphRAG
- Semantic Caching
- KV Cache Impact *(depends on Part 3 — correctly placed late)*
- RAGAs

## Part 8 — Predictive AI / MLOps
- Serving Engines (KServe / Triton)
- Data Pipelines
- Model Registry
- Continuous Training (CT)
- Data Drift vs. Concept Drift
- Multi-Armed Bandit (MAB) Routing

## Part 9 — Bias and governance
- Bias
- ML Observability
- Payload Logging
- Proxy Variables
- Demographic Parity & Equalized Odds
- SHAP
- Counterfactual Testing
- Shadow Deployments
- Adversarial Debiasing
- Data Poisoning
- Model Cards

## Part 10 — Agents and integration
- **[ADD] Agent** *(your loose end — define before MCP; MCP is meaningless without it)*
- **[ADD] Tool calling**
- Model Context Protocol (MCP)
- MCP Host
- MCP Server
- Tools
- Resources
- Dynamic Discovery
- **[ADD] Skill** *(your loose end)*
- **[ADD] Harness** *(your loose end)*
- JSON-RPC 2.0
- Server-Sent Events (SSE) Transport
- Stateful vs. Stateless Connections
- MCP Inspector

---

## Moves out of this guide

| Term | Goes to |
|---|---|
| llm-d | T3 (our implementation) |
| HBM3 depth | T2 / T3 |
| GPUDirect Storage depth | T3 (storage & model data path) |
| MIG provisioning *practice* | T3 — keep only the concept here |

## Biggest gaps in the current draft

1. **Token, context window, VRAM, prefill are never defined** — yet Chunked Prefill, KV Cache and TTFT all assume them. This is the single largest ordering defect.
2. **Autoregressive Generation is buried in an "advanced" list.** It is the hinge concept: it explains the KV cache, batching, memory-bound behaviour and both latency metrics. It belongs early in Part 2.
3. **TTFT is used before it is defined** (RAG section).
4. **Agent is never defined** but MCP is explained in depth.

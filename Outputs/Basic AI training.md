### GenAI

* **GenAI Workloads** : Massive, highly stateful matrix multiplication pipelines entirely bound by GPU VRAM, in stark contrast to stateless, CPU-bound microservices.
* **KV Cache** : The crucial memory state that stores previously computed context, preventing the GPU from recalculating the entire sequence for every new generated token.
* **Inference Engines** : Specialized schedulers and memory managers (such as vLLM) that sit directly above the hardware to route and execute GenAI requests.
* **PagedAttention** : A memory management technique used by inference engines to handle the KV Cache without VRAM fragmentation, operating much like an OS managing virtual memory pages.
* **Continuous Batching** : A dynamic scheduling method that injects new requests into the GPU pipeline the exact millisecond another finishes, maximizing hardware utilization.
* **Tensor Parallelism** : The practice of distributing massive model weights across multiple GPUs, which requires high-bandwidth, microsecond-latency East-West cluster networking.
* **MCP Servers** : Agentic integration bridges that safely connect the probabilistic GenAI model to your deterministic cluster environments, databases, or CI/CD pipelines.

Here are the advanced Generative AI infrastructure and serving concepts to explore as you scale your clusters:

* **FlashAttention** : An IO-aware algorithmic optimization that drastically reduces the memory reads and writes required by the GPU during the attention mechanism, allowing much larger context windows to fit within limited VRAM.
* **Speculative Decoding** : An inference acceleration technique where a smaller, highly efficient "draft" model predicts multiple upcoming tokens, and the massive primary model verifies them in parallel, significantly boosting tokens-per-second throughput.
* **Mixture of Experts (MoE)** : A model architecture (used in models like Mixtral) where a router network activates only a specific subset of specialized "expert" layers for each token, maintaining high reasoning quality while reducing the active compute overhead per request.
* **KV Cache Quantization** : The process of compressing the massive memory footprint of the Key-Value Cache by reducing its mathematical precision (e.g., from 16-bit to 8-bit), allowing inference engines to handle drastically larger batch sizes on existing hardware.
* **Chunked Prefill** : An advanced scheduling optimization used in engines like vLLM that splits massive incoming prompts into smaller pieces, interleaving them with ongoing token generation so that a new 100k-token prompt doesn't stall the entire cluster.
* **KV Cache Offloading** : A memory management strategy that automatically shuttles inactive context data from expensive GPU VRAM down to the host CPU RAM via the PCIe bus, retrieving it only when the specific sequence becomes active again.

---

### PredictiveAI

* **Predictive AI Workloads** : High-throughput, stateless mathematical operations that run a single forward pass to output a probability or classification, maintaining a static memory footprint.
* **Inference Hardware** : Standardized compute environments that utilize CPUs or smaller, cost-effective GPUs (like T4s or L4s), as they are compute and IO-bound rather than VRAM-bound.
* **Serving Engines** : Frameworks like KServe or Triton Inference Server that scale horizontally based on traditional Kubernetes metrics (such as RPS or CPU utilization) and optimize for strict, sub-50-millisecond latency.
* **Data Pipelines** : Event-streaming architectures (utilizing tools like Kafka or Flink) that continuously ingest user activity and calculate features at high velocity for real-time model context.
* **Continuous Training (CT)** : Automated GitOps pipelines that constantly retrain models on fresh data and deploy updates to combat rapid data drift and changing user behaviors.

Here are the advanced Predictive AI and MLOps infrastructure concepts to explore as you build out your serving platforms:

* **ONNX (Open Neural Network Exchange)** : A standardized model serialization format that decouples the data scientist's training framework (like PyTorch or XGBoost) from the platform engineer's serving engine, allowing you to deploy models uniformly across different hardware backends.
* **TensorRT** : A deep learning inference SDK that optimizes predictive models specifically for their underlying NVIDIA hardware by fusing network layers and calibrating mathematical precision, drastically increasing cluster throughput and lowering latency.
* **Model Registry** : The machine learning equivalent of a container image registry (using tools like MLflow); it tracks the lineage, hyperparameters, versioning, and lifecycle states of predictive models before they are promoted to serving pods.
* **Data Drift vs. Concept Drift** : The two primary triggers for automated Kubernetes retraining pipelines. Data drift occurs when the statistical distribution of input data changes, while concept drift occurs when the underlying mathematical relationship between the inputs and the target variable fundamentally shifts.
* **Multi-Armed Bandit (MAB) Routing** : An advanced deployment strategy executed at the Service Mesh layer that routes live traffic across multiple competing model versions simultaneously, dynamically shifting more traffic to the version generating the best real-world accuracy in real-time.
* **SHAP (SHapley Additive exPlanations)** : An algorithmic framework integrated into ML Observability sidecars that mathematically calculates exactly how much each input feature contributed to a model's final prediction, which is critical for auditing highly regulated predictive systems.

---

### Bias

* **Bias** : A systematic error or skew in a machine learning model's outputs caused by flawed or unrepresentative training data, requiring specialized cluster infrastructure to detect and mitigate.
* **ML Observability** : Specialized monitoring services that calculate statistical data distributions and fairness metrics, filling the gap left by standard APM tools that only track deterministic hardware utilization.
* **Payload Logging** : Asynchronous streaming pipelines that capture and store inference inputs and outputs into a data lake for retrospective bias auditing, without adding latency to real-time requests.
* **Shadow Deployments** : A network-level traffic mirroring strategy using a Service Mesh to duplicate live requests to a new model version, allowing teams to test for biased outcomes safely before production release.

Here are the advanced concepts regarding algorithmic bias and ML governance to explore as you build out your ML Observability pipelines:

* **Proxy Variables** : Seemingly neutral data points (such as a user's zip code or browser type) that strongly correlate with protected demographic attributes, requiring automated scanning in your Feature Store to prevent hidden bias from leaking into production.
* **Demographic Parity & Equalized Odds** : The strict mathematical formulas and fairness metrics that your ML Observability sidecars (like Evidently AI or Fiddler) are continuously calculating against your payload logs to determine if an alert should be triggered.
* **Counterfactual Testing** : An automated CI/CD evaluation step that deliberately flips a sensitive attribute in a test payload (e.g., changing "male" to "female" while keeping all other data identical) to ensure the model's prediction remains completely unchanged before promoting the container to production.
* **Adversarial Debiasing** : A complex, multi-model training workload where a secondary neural network actively attempts to guess protected attributes based on the primary model's outputs, forcing the primary model to mathematically strip biased signals from its predictions during backpropagation.
* **Data Poisoning** : A security and bias vulnerability where malicious actors or flawed upstream systems subtly alter the continuous event streams (like Kafka topics) to intentionally introduce skewed or discriminatory behavior into your next automated Continuous Training (CT) run.
* **Model Cards** : Standardized, machine-readable metadata files stored in your Model Registry (alongside the container image and model weights) that explicitly document the training data's demographic breakdown, known limitations, and bias test results for automated cluster governance checks.

--- 

### RAG - Retrieval Augmented Generation
[Video](https://www.youtube.com/watch?v=T-D1OfcDW1M)

* **RAG Architecture** : A composite infrastructure pattern that bridges deterministic enterprise storage with probabilistic models by injecting private data into the LLM’s context window at runtime.
* **Ingestion Pipeline** : An offline data-engineering workflow that chunks raw documents and passes them through compute-efficient embedding models to extract their semantic meaning.
* **Vector Embeddings** : Long arrays of floating-point numbers generated by the embedding model that mathematically represent the context of the ingested text.
* **Vector Database** : A highly Memory/RAM-bound stateful component (like Milvus or Qdrant) that uses in-memory indexes to rapidly calculate the distance between vectors.
* **Retrieval Phase** : The real-time operation where an orchestration layer converts a user's prompt into a vector to query the Vector DB for the nearest, most relevant data chunks.
* **Generation Phase** : The final step where the user query is concatenated with the retrieved data and routed to the inference engine.
* **KV Cache Impact** : The primary infrastructure cost of RAG, as the heavily augmented, massive prompts consume significantly more GPU VRAM and place heavy pressure on the cluster's Time-to-First-Token (TTFT) performance.

Here are the advanced Retrieval-Augmented Generation (RAG) architecture and pipeline optimization concepts to explore as you scale your systems:

* **Semantic Caching** : An infrastructure optimization (using tools like Redis or GPTCache) that stores previous LLM responses and serves them for new queries that are mathematically similar in vector space, bypassing the expensive retrieval and generation phases entirely.
* **GraphRAG** : An advanced retrieval architecture that augments or replaces standard vector databases with Knowledge Graphs (like Neo4j), allowing the model to traverse explicit, deterministic relationships between entities rather than relying solely on mathematical proximity.
* **HyDE (Hypothetical Document Embeddings)** : A query transformation pipeline where the LLM first generates a "fake" hypothetical answer to the user's prompt, and the system embeds *that* fake answer to query the Vector DB, which often yields much higher retrieval accuracy than embedding the raw question.
* **Self-Querying Retrieval** : An orchestration step where the system parses a user's natural language query to automatically extract hard metadata filters (like dates, authors, or categories) to apply alongside the semantic vector search, drastically reducing the database search space and improving precision.
* **Semantic Chunking** : An ingestion pipeline strategy that breaks documents apart based on their actual meaning and natural sentence boundaries (often using a smaller embedding model to detect topic shifts) rather than arbitrary character counts, preventing critical context from being split across two different database entries.
* **Parent-Child Retrieval (Small-to-Big)** : An indexing architecture where the Vector DB stores and searches against tiny, highly precise data chunks, but upon a match, returns the much larger parent document to the LLM to ensure the model has maximum surrounding context for generation.

---

### Inferencing
[Video](https://www.youtube.com/watch?v=XtT5i0ZeHHE)

* **Inferencing** : The production phase where a trained AI model goes to work, applying its learned weights to evaluate new, real-time data and return an actionable prediction or output.
* **Model Compression** : Software-layer optimization techniques applied before deployment to reduce a model's compute and memory footprint.
* **Pruning** : A compression method that strips out unnecessary weights from a model to reduce its overall size without significantly degrading its accuracy.
* **Quantization** : A compression technique that reduces the mathematical precision of a model's weights (e.g., dropping from 32-bit floating-point to 8-bit integers) to massively speed up computation and lower memory requirements.
* **Graph Fusion** : A middleware optimization that reduces the number of nodes in a computational graph, minimizing latency-heavy communication round-trips between CPUs and GPUs.
* **Parallel Tensors** : A middleware strategy that splits a massive model's computational graph into strategic chunks, allowing it to execute simultaneously across multiple GPUs when it exceeds the VRAM of a single chip.
* **AI Accelerators** : Specialized hardware chips optimized specifically to handle the massive matrix multiplication operations required for deep learning, offering better speed and energy efficiency than traditional CPUs or standard GPUs.

Here are the advanced infrastructure and scheduling concepts to explore as you build out high-performance inference serving layers on your clusters:

* **Dynamic Batching** : An infrastructure-level optimization (heavily used in Triton Inference Server) that intentionally pauses incoming asynchronous requests for a few milliseconds to group them into a single, larger tensor, maximizing GPU compute efficiency without violating strict latency SLAs.
* **In-Flight (Continuous) Batching** : A dynamic scheduling algorithm unique to LLM inference engines (like vLLM or TGI) that injects new requests into the GPU's processing pipeline the exact millisecond another request finishes, preventing the GPU from idling while waiting for a full batch to complete.
* **Pipeline Parallelism** : A distributed inference architecture that splits a massive model layer-by-layer across multiple GPUs—acting like an assembly line across your cluster—as opposed to Tensor Parallelism, which mathematically splits the calculations within a single layer.
* **Autoregressive Generation** : The specific iterative inference loop where a GenAI model predicts a single token, appends it to the input, and runs the entire forward pass again. This loop is what creates the massive, stateful memory requirements (the KV Cache) that separate GenAI from standard Predictive AI workloads.
* **Cold Start Latency** : The severe cluster bottleneck that occurs when a new inference pod scales up and must pull tens or hundreds of gigabytes of model weights from network storage and load them into GPU VRAM before serving its first request.
* **GPUDirect Storage (GDS)** : A hardware-level networking protocol that allows network-attached storage (like NVMe-oF) to bypass the host CPU and system RAM entirely, streaming massive model weights directly into the GPU's VRAM via the PCIe switch to drastically reduce cold start latency.

---

### Neural networks
[Video](https://www.youtube.com/watch?v=jmmW0F0biz0)

* **Neural Network** : A massive computational graph composed of multi-dimensional arrays that executes chained matrix multiplications across specialized hardware.
* **Weights (Parameters)** : The actual state of the model; billions of floating-point numbers that dictate the baseline GPU VRAM required just to load the network onto the silicon.
* **Tensors** : The fundamental data structure of AI; multi-dimensional arrays of numbers that flow through the network's mathematical operations.
* **Forward Pass (Inference)** : The production execution phase where data propagates through the network layers to generate a prediction, primarily bottlenecked by GPU memory bandwidth rather than pure compute.
* **Backpropagation (Training)** : The highly resource-intensive phase of updating the network's weights by calculating errors backward, requiring massive VRAM to store intermediate states and microsecond-latency cluster networking to synchronize distributed GPUs.

As you scale these workloads across cluster platforms, here are the advanced topological and distributed computing concepts you will encounter:

* **Ring-AllReduce** : A distributed communication algorithm used in multi-node training to synchronize gradients across GPUs without relying on a bottlenecked centralized parameter server.
* **RDMA / RoCE (RDMA over Converged Ethernet)** : High-throughput, microsecond-latency network protocols that allow GPUs across different worker nodes to bypass the CPU and OS kernel to exchange memory directly.
* **DeepSpeed ZeRO / FSDP (Fully Sharded Data Parallel)** : Distributed memory-optimization frameworks that shard a model's weights, gradients, and optimizer states across multiple cluster nodes to fit models that drastically exceed a single node's VRAM.
* **Multi-Instance GPU (MIG) Provisioning** : A hardware-level feature that allows you to slice a single massive physical GPU (like an H100) into multiple, fully isolated smaller instances to optimize hardware utilization for smaller workloads across a multi-tenant cluster.
* **Topology-Aware Scheduling** : Advanced cluster scheduling logic where pods are placed not just based on available CPU/RAM, but on the physical PCIe switch topology and NVLink bridges connecting specific GPUs to maximize East-West bandwidth.

---

### Vector DB
[Video](https://www.youtube.com/watch?v=gl1r1XV0SLw)

* **Vector Database** : A specialized stateful workload engineered to store, index, and query high-dimensional mathematical arrays, enabling semantic similarity searches instead of rigid keyword matching.
* **Semantic Gap** : The fundamental mismatch between how humans intuitively understand unstructured data (images, text) and how traditional relational databases attempt to store it.
* **Vector Embeddings** : High-dimensional arrays of floating-point numbers generated by embedding models that mathematically capture the abstract semantic features of unstructured data.
* **Vector Indexing (ANN)** : Approximate Nearest Neighbor algorithms that trade a marginal amount of mathematical accuracy for massive computational speedups when searching across millions of vectors.
* **HNSW (Hierarchical Navigable Small World)** : A highly popular, memory-intensive ANN algorithm that builds multi-layered graphs to rapidly navigate vector space, requiring massive pod memory limits to avoid disk paging.

As you deploy Vector Databases at enterprise scale, you will need to optimize for massive memory consumption and cluster distributed systems. Here are the concepts to explore next:

* **Product Quantization (PQ)** : An advanced vector compression technique that reduces the memory footprint of your database by dividing high-dimensional vectors into smaller sub-vectors and clustering them. This is critical for keeping your K8s memory limits from spiraling out of control.
* **Distance Metrics (Cosine Similarity vs. L2/Euclidean Distance)** : The underlying mathematical formulas the database uses to calculate how "close" two vectors are. Different embedding models require different distance metrics to function correctly.
* **Hybrid Search (Dense + Sparse Vectors)** : An architecture that combines standard keyword search (BM25 / Sparse Vectors) with semantic search (Dense Vectors) to provide the most accurate retrieval, often requiring complex indexing strategies in databases like Milvus or Pinecone.
* **Vector DB Sharding Architecture** : Enterprise vector databases like Milvus are heavily distributed microservice architectures themselves. You will need to understand how to independently scale their specific components: Proxy Nodes (routing), Query Nodes (in-memory search execution), and Data Nodes (storage and indexing).

---

### Word Embedding
[Video](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

* **Word Embeddings** : A mathematical technique that represents words as dense arrays of floating-point numbers (vectors) so that machine learning algorithms can process them, positioning semantically similar words close together in vector space.
* **TF-IDF** : A legacy, frequency-based embedding method that scores words based on how often they appear in a specific document compared to the entire dataset, failing to capture deep contextual meaning.
* **Word2Vec** : A prediction-based model developed by Google that generates fixed-length dense vectors by training a shallow neural network to predict words based on their immediate neighbors (CBOW) or vice versa (Skip-gram).
* **GloVe** : A prediction-based model developed by Stanford that generates word vectors by analyzing how frequently words co-occur across an entire global corpus of text.
* **Contextual-Based Embeddings** : The modern approach used by Transformers where a word's numeric vector dynamically changes at runtime based on the specific sentence it is in, resolving ambiguities like multiple word definitions.


Advanced Infrastructure Concepts to Explore Next

* **Embedding Model Quantization:** Techniques to reduce the precision of the embedding vectors (e.g., from `float32` to `int8`) specifically to reduce the RAM required to store hundreds of millions of vectors in your Vector DB.
* **Sentence-BERT (SBERT):** A modification of the BERT network that derives semantically meaningful sentence embeddings (rather than just single words), which is the standard compute engine for most enterprise RAG ingestion pipelines.
* **Cross-Encoders vs. Bi-Encoders:** Architectural patterns for embedding models. Bi-encoders (faster, used for indexing) create embeddings independently, while Cross-encoders (slower, compute-heavy) process two sentences simultaneously to output a highly accurate similarity score, often used in a re-ranking pipeline.

---

### Vector Embedding

* **Vector Embedding** : The broad architectural concept of converting any unstructured data (text, images, audio, documents) into a high-dimensional mathematical array for machine learning consumption.
* **Word Embedding** : A specific, narrower subset of vector embeddings that maps only individual, isolated words to static numeric vectors.
* **Document Embedding** : A vector representation of an entire sentence or paragraph, forming the foundation of enterprise RAG chunking pipelines.
* **Multimodal Embedding** : A vector space where entirely different data types (like text and images) are mapped into the same coordinate system, enabling cross-format semantic search.

---

### Backpropagation
[Video](https://www.youtube.com/watch?v=S5AGN9XfPK4)

* **Backpropagation** : The foundational algorithm used to train neural networks by calculating the output error and distributing it backward through the layers to update parameters.
* **Weights and Biases** : The core parameters of a network; weights define the connection strength between nodes, while biases shift the activation function to increase flexibility.
* **Loss Function** : The mathematical equation that computes the exact difference (the error) between the network's generated prediction and the actual ground-truth label.
* **Gradient Descent** : The optimization algorithm used during backpropagation to iteratively adjust weights in the mathematical direction that reduces the error most rapidly.
* **Forward Propagation** : The initial phase where input data traverses the network in a single direction to generate a prediction before the backward error-correction pass occurs.
* **Static vs. Recurrent Backpropagation** : Static backpropagation is used for standard feed-forward networks (like image classification), while recurrent backpropagation handles loops in the network for sequential data (like time-series forecasting).

As you begin managing distributed training workloads and optimizing clusters, here are the advanced mathematical and infrastructure concepts to explore:

* **Automatic Differentiation (AutoDiff)** : The programmatic engine inside modern ML frameworks (like PyTorch and TensorFlow) that dynamically calculates the complex chain-rule derivatives required for backpropagation so engineers don't have to derive them manually.
* **Vanishing / Exploding Gradients** : Critical training stability issues where the backward-flowing error signal either shrinks to zero (halting the learning process) or grows exponentially large (causing mathematical instability and crashing the training job).
* **Advanced Optimizers (Adam, RMSProp)** : Modern alternatives to basic Gradient Descent that adaptively adjust the learning rate for each specific parameter, significantly speeding up model convergence.
* **Gradient Clipping** : A safety mechanism that caps the maximum size of a gradient during the backward pass to prevent the "exploding gradient" problem from destroying the model's weights.
* **Learning Rate Schedulers** : Algorithms that dynamically adjust the step size of gradient descent over time, often starting large to learn quickly and shrinking (annealing) later to fine-tune the parameters without overshooting the optimal values.

---

### Gradient Descent

* **Gradient Descent** : The primary optimization algorithm running on GPUs that iteratively adjusts a neural network's weights in the mathematical direction that minimizes the cost function (error).
* **Cost Function** : A mathematical representation of how inaccurate a model's predictions are, visualized as a landscape where the lowest point (the minimum) represents the highest accuracy.
* **Learning Rate** : A crucial hyperparameter that dictates the "step size" the algorithm takes downhill; if too low, training takes forever; if too high, the algorithm overshoots the minimum and becomes unstable.
* **Mini-Batch Gradient Descent** : The standard cluster training method that splits data into smaller chunks, requiring platform engineers to tune the batch size to perfectly saturate GPU VRAM without causing Out-of-Memory crashes.
* **Exploding / Vanishing Gradients** : Mathematical training failures where the calculated error updates become either exponentially too large (crashing the job) or infinitesimally too small (halting the learning process entirely).

Advanced Training Concepts to Explore Next

* **Adam Optimizer (Adaptive Moment Estimation)** : The modern evolution of basic Gradient Descent. Instead of a single static learning rate, Adam dynamically calculates a custom, adaptive learning rate for every individual parameter in the network, significantly speeding up convergence.
* **Gradient Clipping** : An infrastructure-level safety mechanism applied during training that enforces a hard mathematical ceiling on gradient values to prevent the "exploding gradient" problem from destroying days of GPU compute.
* **Learning Rate Warmup & Annealing** : A scheduling technique where the learning rate starts near zero, slowly ramps up to full speed (warmup) to prevent early instability, and then gradually decays (annealing) to settle precisely into the global minimum.

---

### Loss function

[Video](https://www.youtube.com/watch?v=v_ueBW_5dLg)

* **Loss Function** : The mathematical equation that tracks the degree of error between an AI model's predicted output and the actual ground-truth value, serving as the feedback mechanism that guides the learning process.
* **Ground Truth** : The actual, correct label or value in your supervised training dataset that the model's predictions are constantly measured against.
* **MSE (Mean Squared Error)** : A regression loss function that squares the differences between predictions and reality, heavily penalizing large errors and outliers.
* **MAE (Mean Absolute Error)** : A regression loss function that calculates the absolute difference without squaring, providing a stable metric that isn't overly skewed by extreme data outliers.
* **Cross-Entropy Loss** : The standard classification loss function that calculates the gap in uncertainty between the model's predicted probability and the absolute certainty of the ground-truth label.
* **Hinge Loss** : A classification loss function that encourages a model to be confidently correct by maximizing the mathematical margin separating binary categories.

Advanced Evaluation & Optimization Concepts to Explore Next

* **Log-Cosh Loss** : An advanced regression loss function that works similarly to Huber Loss but is mathematically smoother, making it highly preferred for certain gradient-based optimization algorithms that require continuous second derivatives.
* **Focal Loss** : A specialized classification loss function designed specifically for highly imbalanced datasets (e.g., detecting a rare disease where 99% of the data is healthy), forcing the model to heavily penalize errors on the minority class.
* **Regularization Terms (L1/L2)** : Mathematical penalties added directly to the loss function equation during training that force the model to keep its weights small, preventing the model from "memorizing" the training data (overfitting).
* **Contrastive Loss** : The specific loss function used to train Embedding Models (like CLIP). Instead of comparing to a ground truth, it mathematically forces similar data points closer together in vector space while pushing dissimilar points further apart.

---

### RAG vs Fine Tuning vs Prompt Engineering
[Video](https://www.youtube.com/watch?v=zYGDpG-pTho)

* **Prompt Engineering** : The zero-infrastructure approach of structuring the input text to guide a model's behavior and activate specific patterns already present within its frozen weights.
* **RAG (Retrieval-Augmented Generation)** : A stateful, data-pipelining architecture that searches an external database for factual context and dynamically injects it into the prompt at runtime, guaranteeing data freshness without altering the model.
* **Fine-Tuning** : A compute-heavy training process that permanently alters a model's internal weights by feeding it thousands of examples, embedding deep domain expertise and ensuring fast inference at the cost of high maintenance.
* **Catastrophic Forgetting** : The primary risk of fine-tuning, where a model inadvertently overwrites or loses its general reasoning capabilities while hyper-optimizing for a narrow, specialized task.

As you scale these systems in a platform environment, here are the advanced engineering concepts you will encounter:

* **LoRA (Low-Rank Adaptation) / QLoRA** : A highly efficient fine-tuning technique that freezes the massive original model weights and trains only a tiny, newly injected set of parameters. It allows you to fine-tune massive models on a single GPU instead of a massive cluster.
* **Chain-of-Thought (CoT) Prompting** : An advanced prompt engineering technique that forces the model to generate intermediate reasoning steps before outputting an answer, significantly improving its logic and math capabilities.
* **Hybrid Search** : An advanced RAG retrieval strategy that combines standard keyword search (BM25) with semantic vector search to maximize the accuracy of document retrieval.
* **Re-Ranking (Cross-Encoders)** : A two-stage RAG pipeline where a fast vector database returns the top 20 documents, and then a heavy, highly accurate Machine Learning model (the Re-Ranker) scores and re-orders those documents before sending the top 3 to the LLM.
* **RAGAs (RAG Assessment)** : A framework for evaluating the performance of your RAG pipelines programmatically, measuring metrics like "context relevance" and "answer faithfulness" to detect hallucinations.

---

### MCP - Model context protocol (vs API - Application programming interface)
[Video](https://www.youtube.com/watch?v=7j1t3UZA1TY)

[Video 2](https://www.youtube.com/watch?v=FLpS7OfD5-s)

* **Model Context Protocol (MCP)** : An open standard that provides a universal, plug-and-play interface for connecting AI agents to external tools, databases, and data sources.
* **MCP Host** : The application running the AI model (such as Claude Code or a custom orchestrated workflow) that initiates the connection to gather context.
* **MCP Server** : A lightweight integration layer that wraps existing APIs or scripts and exposes them to the AI agent using standardized MCP primitives.
* **Tools** : Executable actions exposed by the server that the AI agent can intelligently choose to call to manipulate external systems.
* **Resources** : Read-only contextual data (like files or database schemas) exposed by the server for the AI agent to retrieve and read.
* **Dynamic Discovery** : The capability of an MCP server to publish a machine-readable catalog of its tools and resources, allowing AI agents to automatically adapt to new features without code changes.

Advanced Terms and Concepts to Learn Later

* **Server-Sent Events (SSE) Transport** : A unidirectional HTTP protocol used by remote MCP servers to stream real-time state changes and data back to the client without requiring constant polling.
* **JSON-RPC 2.0** : The underlying stateless, lightweight remote procedure call (RPC) protocol that MCP uses to format all messages and tool calls between the client and server.
* **Stateful vs. Stateless Connections** : How the transport layer handles memory; stateful connections (via SSE) remember prior interactions (like an ongoing database transaction), while stateless connections (via standard streamable HTTP) treat every request independently.
* **MCP Inspector** : A specialized developer debugging tool used to manually test and inspect the tools, resources, and message payloads of an MCP server before hooking it up to a live LLM.

---

### LangChain & LangGraph

[Video](https://www.youtube.com/watch?v=qAF1NjEVHhY)

* **LangChain** : An orchestration framework that strings LLM operations together sequentially using a Directed Acyclic Graph (DAG) architecture, ideal for predictable data-processing pipelines like standard RAG.
* **LangGraph** : A specialized extension of LangChain designed for multi-agent systems, utilizing a cyclical graph architecture that supports loops, conditional routing, and complex decision-making.
* **Nodes and Edges** : The structural components of LangGraph; Nodes represent specific actions or agents, while Edges define the conditional logic governing how execution transitions between Nodes.
* **State Component** : The core persistent memory object in LangGraph that is globally accessible, allowing all nodes to read and modify context dynamically throughout unpredictable execution loops.

Advanced Framework Concepts to Explore Next

* **Human-in-the-Loop (HITL) Checkpoints** : A LangGraph feature that allows the execution graph to halt at a specific node, serialize its state to a database, and wait for explicit human API approval before proceeding to a dangerous action (like executing infrastructure code).
* **Multi-Agent Orchestration** : Designing a LangGraph topology where multiple distinct LLM instances (e.g., a "Coder" agent and a "Reviewer" agent) converse and critique each other's work recursively until the global state passes a quality threshold.
* **LangSmith** : The observability and tracing platform built by the LangChain team; it is critical for debugging cyclical LangGraph applications by visualizing the exact sequence of nodes visited, the state mutations, and the token usage per step.
* **Semantic Router** : An optimization technique used at the head of a LangChain or LangGraph pipeline that uses fast, cheap embedding models (rather than slow LLMs) to mathematically classify the user's intent and route the request to the correct sub-graph.

---

### Ollama

[Video](https://www.youtube.com/watch?v=5RIOQuHOihY)

* **Ollama** : A lightweight, open-source toolchain that acts as a package manager and local inference server, allowing developers to easily download and run LLMs directly on their own hardware.
* **Ollama CLI** : The command-line interface that abstracts the complexity of model deployment into simple commands (like `ollama run`), mimicking the developer experience of Docker.
* **Modelfile** : A declarative configuration file (similar to a Dockerfile) used to customize base models with specific system prompts, parameters, and metadata.
* **Localhost REST API** : The background server Ollama spins up on port `11434`, allowing external orchestration frameworks (like LangChain) to interface with the local model exactly as they would with a cloud API.
* **Data Sovereignty / Privacy** : The primary enterprise use case for local tools like Ollama; ensuring sensitive data processed by an LLM never leaves the secure on-premise network perimeter.

Advanced Architecture Concepts to Explore Next

* **GGUF (GPT-Generated Unified Format)** : The specific binary file format Ollama uses under the hood to store quantized models. It is optimized for rapid loading and execution on both CPUs and Apple Silicon (Metal) without requiring dedicated NVIDIA hardware.
* **KV Cache Offloading in `llama.cpp**` : The underlying C++ inference engine powering Ollama (`llama.cpp`) utilizes advanced memory management to seamlessly split a model across your GPU VRAM and your slower system CPU RAM if the model is too big for the GPU alone.
* **Open WebUI** : A highly popular, locally hosted web interface (often deployed as a container alongside Ollama) that provides a ChatGPT-like user experience for interacting with your locally running models, complete with built-in RAG document ingestion capabilities.

---

### LLM Evaluation, Benchmarking & Local testing

[Video](https://www.youtube.com/watch?v=pYax2rupKEY)

* **Cost-Speed-Intelligence Trade-off** : The core infrastructure compromise where massive foundation models deliver superior reasoning at the expense of high VRAM consumption and slower token throughput, whereas smaller models maximize concurrency and lower latency for defined workloads.
* **Chatbot Arena (LMSYS)** : A crowdsourced evaluation platform that ranks models using blind, randomized human A/B testing and an Elo rating system, measuring real-world utility while avoiding static benchmark gaming.
* **Artificial Analysis** : An independent benchmarking platform that indexes commercial and open-weight models across key operational metrics: tokens-per-second, time-to-first-token (TTFT), cost per million tokens, and reasoning quality.
* **Open LLM Leaderboard** : Hugging Face's standardized evaluation platform for open-source models, providing filtering by parameter size, precision, and architectural attributes to determine whether a model can fit onto target hardware.

Advanced Evaluation and Selection Concepts to Explore Next

* **LLM-as-a-Judge** : An automated evaluation architecture where a high-parameter frontier model programmatically scores the responses of smaller, domain-specific models against defined rubrics, hallucinations, and ground-truth references.
* **Model Cascading / Dynamic Routing** : An inference gateway pattern that inspects incoming prompt complexity to route lightweight queries to fast, low-cost 8B models while escalating ambiguous or high-reasoning tasks to larger 70B+ models.
* **Automated Evals Pipeline (Promptfoo / DeepEval)** : Continuous Integration test frameworks that execute regression suites against LLM outputs, enforcing schema validation, guardrails, and latency SLAs prior to deploying model updates.
* **Data Contamination Analysis** : Auditing techniques used to detect whether benchmark questions were present in a model's pre-training corpus, identifying false-positive performance spikes on public leaderboards.
* **MT-Bench & Arena-Hard** : Multi-turn evaluation benchmarks specifically designed to measure a model's ability to maintain context, follow complex multi-step instructions, and adapt to feedback across ongoing conversational sessions.

[Artificial Analysis site](https://artificialanalysis.ai)

[Arena AI](https://arena.ai)

[Hugging Face](https://huggingface.co)

[Open LLM leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/)

[Ollama](https://ollama.com)

---

### LLM & AI Agents

[Video](https://www.youtube.com/watch?v=_pEEJu-2KKM) - kind of a confusing video yet the key points worth it.

* **Large Language Model (LLM)** : A stateless, highly parameterized neural network (transformer) that maps language into multi-dimensional math to probabilistically predict text based on massive pre-training.
* **AI Agent** : An autonomous, event-driven microservice wrapper around an LLM that is given a specific role, access to external tools, and the ability to make non-deterministic execution decisions.
* **Agentic Workflow** : An asynchronous, non-linear architecture where multiple specialized agents (e.g., Extraction, Splitting, Matching) collaborate on an event bus rather than executing in a rigid, traditional sequential pipeline.
* **Document Intelligence** : The process of combining computer vision (OCR), NLP, and LLM-powered extraction agents to transform massive, messy unstructured files (PDFs, tables) into clean, structured data models.

Advanced Architecture Concepts to Explore Next

* **Multi-Agent Communication Protocols:** How agents actually talk to each other on the cluster. While humans use chat, agents often use standardized JSON schemas or framework-specific communication buses (like AutoGen or LangGraph's global state) to pass context.
* **Agent Tool Calling (Function Calling):** The specific LLM capability where a model is fine-tuned to output a precise JSON object matching a REST API signature, allowing the Agent to autonomously execute commands.
* **Reflexion and Self-Correction:** An agentic pattern where an "Actor" agent generates an output, and a separate "Critic" agent evaluates it against a rubric. If it fails, the Critic sends the error back to the Actor to try again before passing the final data downstream.
* **Stateful Memory Management:** Since LLMs are stateless, platform engineers must build external memory architectures (short-term memory in Redis, long-term semantic memory in Vector DBs) that the Agent can query to maintain context over long-running asynchronous tasks.

---

### Obsidian - should be at the building with AI guide?

[Video](https://www.youtube.com/watch?v=4Hvkv_I8QDE)

* **Obsidian Vault** : A local directory of plain-text Markdown files functioning as a highly connected, flat-file database that requires zero proprietary infrastructure to read or write.
* **Markdown (.md)** : The universal, lightweight markup language used by Obsidian, which is perfectly optimized for LLM context windows and native generation.
* **AI Second Brain** : A read-only RAG architecture where an AI agent ingests a user's personal vault to provide hyper-personalized answers and analysis based on their private notes.
* **LLM Wiki** : A fully autonomous agentic architecture where the LLM is completely responsible for ingesting raw data, generating interlinked concept pages, updating indexes, and maintaining the health of the file system.
* **Linting (Wiki Maintenance)** : An automated operation where an AI agent scans the vault to find contradictions, delete outdated claims, and fix orphaned pages to maintain the health of the Knowledge Graph.

Advanced Infrastructure Concepts to Explore Next

* **Markdown-Aware Semantic Chunking:** When deploying RAG over an Obsidian Vault, standard character-count chunking destroys the context. You must explore chunking strategies that respect Markdown headers (`##`) and bullet points to keep semantic meaning intact before vectorization.
* **Knowledge Graph (GraphRAG) Traversal:** Because Obsidian uses bi-directional links, you can deploy advanced GraphRAG architectures. Instead of relying solely on mathematical vector similarity, the agent can explicitly traverse the hard links between files to pull highly accurate, multi-hop context.
* **Local Agentic File I/O (stdio vs APIs):** When connecting agents like Claude Code to a local vault, the agent communicates via standard input/output streams (reading the OS file system directly) rather than making network requests over HTTP, bypassing massive latency and security bottlenecks.

---

HBM3 - should at AI platform training?

---

vLLM - should be in AI platform training?

--- 

llm-d - should be in AI platform training?

--- 

Transformers - here

---

Harness - should be at building with AI?

---

Skill - should be at the building with AI?

---

Quantization - should be at AI platform training?
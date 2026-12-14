# Topic 2: LLM Fundamentals and Internal Working

Large Language Models are one of the most important topics for your AI Engineer interview. You should be able to explain not only how to integrate an LLM using an API but also how it works internally, its limitations and how to use it efficiently in business applications.

## 2.1 What is a Large Language Model (LLM)?

A Large Language Model is a deep learning model trained on large amounts of data to understand, process and generate human-like language.

Most modern generative LLMs are based on the **Transformer architecture** and learn to predict the next token in a sequence.

Examples include:

| LLM | Developed by |
|---|---|
| GPT | OpenAI |
| Claude | Anthropic |
| Gemini | Google |
| Llama | Meta |
| DeepSeek | DeepSeek |
| Mistral | Mistral AI |
| Nemotron | NVIDIA |
| Qwen | Alibaba |

### Why is it called a Large Language Model?

- **Large:** Contains millions or billions of learned parameters and is typically trained on substantial datasets.
- **Language:** Processes and generates language.
- **Model:** A mathematical system that learns patterns from data.

---

## 2.2 How does an LLM work internally?

Suppose you provide the following input:

> The capital of India is

The model calculates probabilities for possible next tokens.

| Possible next token | Illustrative probability |
|---|---:|
| New | 94% |
| Mumbai | 3% |
| Delhi | 2% |
| Other | 1% |

The model selects a token according to its decoding configuration.

```text
The capital of India is New
```

It repeats the process.

```text
The capital of India is New Delhi
```

This process continues until the model generates a stopping token, reaches a configured stopping condition or exceeds its output token limit.

This is known as **autoregressive generation**.

### Complete internal flow

```text
User Input
     ↓
Tokenization
     ↓
Token IDs
     ↓
Token Embeddings
     ↓
Positional Information
     ↓
Transformer Layers
 ┌───────────────────────┐
 │ Self-Attention        │
 │ Feed-Forward Network  │
 │ Normalization         │
 │ Residual Connections  │
 └───────────────────────┘
     ↓
Output Logits
     ↓
Probability Distribution
     ↓
Token Selection
     ↓
Repeat Until Completion
     ↓
Final Response
```

We will explore tokenization, embeddings and transformer architecture in detail in Topic 3.

---

## 2.3 What are model parameters?

Parameters are numerical values learned by the model during training.

They primarily consist of weights and, where applicable, biases within the neural network.

Consider a simplified mathematical model:

```python
output = weight * input + bias
```

Here, `weight` and `bias` are parameters.

An LLM contains billions of such learned values distributed across its neural network.

| Model size | Number of parameters |
|---|---:|
| 1B | 1 billion |
| 3B | 3 billion |
| 7B | 7 billion |
| 8B | 8 billion |
| 14B | 14 billion |
| 70B | 70 billion |
| 120B | 120 billion |

### Does a larger model always perform better?

No.

Performance also depends on training data quality, architecture, training methodology, reasoning capabilities, domain specialization and post-training techniques.

A specialized 7B model may outperform a general-purpose 70B model on a particular extraction task.

### Parameters vs Hyperparameters

| Parameters | Hyperparameters |
|---|---|
| Learned during training | Configured before or during training |
| Weights and biases | Learning rate |
| Stored within the model | Batch size |
| Updated through optimization | Number of layers |
| Determine learned behavior | Training epochs |

Temperature and top-p are examples of **inference-time generation settings**, rather than learned model parameters.

---

# 2.4 How are LLMs trained?

LLM development typically involves multiple stages.

```text
Raw Training Data
        ↓
Cleaning and Preprocessing
        ↓
Pretraining
        ↓
Base Language Model
        ↓
Supervised Fine-Tuning
        ↓
Preference Alignment
        ↓
Evaluation and Safety Testing
        ↓
Deployment
```

## Stage 1: Pretraining

During pretraining, a generative language model learns language patterns, relationships, grammar and factual associations from large datasets.

### Example

Training sentence:

```text
Python is a popular programming language.
```

The model learns predictions such as:

```text
Python → is
Python is → a
Python is a → popular
Python is a popular → programming
Python is a popular programming → language
```

This is called **self-supervised learning** because training targets can be generated from the text itself.

### What happens when the prediction is wrong?

The model calculates a loss that measures the difference between its prediction and the expected token.

Using backpropagation and an optimizer, it adjusts its weights to reduce future prediction errors.

```text
Input Data
     ↓
Model Prediction
     ↓
Calculate Loss
     ↓
Backpropagation
     ↓
Update Weights
     ↓
Repeat
```

## Stage 2: Supervised Fine-Tuning (SFT)

A pretrained model can predict language but may not reliably follow user instructions.

Supervised fine-tuning teaches the model how to respond to instructions using curated input-output examples.

Example training data:

```json
{
  "instruction": "Extract invoice details",
  "input": "Invoice INV-101 for Rs. 5000",
  "output": {
    "invoice_number": "INV-101",
    "amount": 5000,
    "currency": "INR"
  }
}
```

Fine-tuning can help the model learn specific response formats, terminology and task behavior.

## Stage 3: Preference Alignment

Preference alignment helps models generate responses that are more useful, appropriate and consistent with desired behavior.

### RLHF — Reinforcement Learning from Human Feedback

A simplified RLHF process:

```text
Generate Multiple Responses
            ↓
Humans Rank Responses
            ↓
Train Reward Model
            ↓
Optimize Language Model
```

Suppose a model generates two answers.

**Response A:** Accurate, clear and concise.

**Response B:** Incorrect and unnecessarily complicated.

Human preference data helps the training system favor responses similar to Response A.

### DPO — Direct Preference Optimization

DPO uses preferred and rejected response pairs to directly optimize the language model without requiring a separate reward-model training stage and reinforcement-learning loop.

| RLHF | DPO |
|---|---|
| Commonly uses a reward model | Directly uses preference pairs |
| Involves reinforcement learning | Uses direct optimization |
| More complex training pipeline | Comparatively simpler pipeline |
| Optimizes preferred behavior | Optimizes preferred behavior |

---

# 2.5 What is inference?

Inference is the process of using a trained model to generate predictions or responses.

When you call Claude, GPT or a local LLM, you are performing inference.

```python
response = client.messages.create(
    model=MODEL_ID,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "Summarize this business report."
        }
    ]
)
```

During normal inference, the model's weights are not updated.

### Training vs Inference

| Feature | Training | Inference |
|---|---|---|
| Purpose | Teach the model | Use the model |
| Weights updated | Yes | Normally no |
| Computational requirement | Very high | Comparatively lower |
| Input | Training dataset | User prompt |
| Output | Trained model | Generated response |
| Duration | Hours, days or months | Typically milliseconds to minutes |

### Does an LLM learn from every conversation?

Not in the sense of immediately updating its model weights.

It can use previous messages as context, or an application can store information in external memory, but this is different from training.

---

# 2.6 Two phases of LLM inference

This is an important technical concept, particularly for your **OfflineLM project** and performance optimization discussions. 

## Phase 1: Prefill

The model processes the input prompt and prepares internal representations required for generation.

For example:

```text
Analyze this 50-page business report and identify revenue trends.
```

The complete input must be processed before the model begins generating its response.

Longer inputs generally increase prefill processing requirements.

## Phase 2: Decode

The model generates output tokens sequentially.

```text
The
The revenue
The revenue increased
The revenue increased by
The revenue increased by 15%
```

| Prefill | Decode |
|---|---|
| Processes input tokens | Generates output tokens |
| Can process prompt tokens in parallel | Standard autoregressive generation is sequential |
| Affects time to first token | Affects generation speed |
| Large prompts increase workload | Long responses increase workload |

### Important performance metrics

| Metric | Meaning |
|---|---|
| TTFT | Time to First Token |
| TPS | Tokens Per Second |
| TPOT | Time Per Output Token |
| End-to-end latency | Total response completion time |
| Throughput | Total workload processed per unit of time |

### What is KV Cache?

KV stands for **Key-Value Cache**.

During transformer-based generation, attention uses key and value representations of previously processed tokens.

Instead of recalculating these representations for every generated token, the model stores and reuses them.

**Without KV Cache:**

```text
Generate Token 1 → Process previous sequence
Generate Token 2 → Reprocess previous sequence
Generate Token 3 → Reprocess previous sequence
```

**With KV Cache:**

```text
Process Prompt → Store Keys and Values
Generate Token 1 → Reuse Cache
Generate Token 2 → Reuse and Extend Cache
Generate Token 3 → Reuse and Extend Cache
```

KV caching improves generation efficiency but consumes additional memory.

This is particularly important when running models locally on machines with limited RAM or VRAM.

---

# 2.7 What is a context window?

A context window is the maximum amount of tokenized information a model can consider within a request or generation sequence, subject to the model's specific limits.

The context can include:

- System instructions.
- Conversation history.
- User prompts.
- Retrieved documents.
- Tool definitions and tool results.
- Generated output.

Suppose a model has a context window of 32,000 tokens.

| Component | Tokens |
|---|---:|
| System prompt | 2,000 |
| Conversation history | 5,000 |
| Documents | 20,000 |
| User question | 500 |
| Available context budget for response | 4,500 |
| **Total** | **32,000** |

The actual output may also be restricted by a separate model-specific output limit.

### What happens when the context window is exceeded?

Depending on the application and provider, the request may be rejected, truncated or processed using a context-management strategy.

### How can you handle large documents?

| Technique | Purpose |
|---|---|
| Chunking | Divide documents into smaller pieces |
| RAG | Retrieve only relevant information |
| Summarization | Reduce the amount of input information |
| Sliding window | Process overlapping text sections |
| Map-Reduce | Analyze sections and combine results |
| Conversation compression | Summarize previous messages |
| External memory | Store information outside the model context |

You can connect this directly to your Interact module, where you handle large documents using retrieval, chunking, overlapping tokens and batch processing. 

### Context window vs Max Output Tokens

| Context Window | Max Output Tokens |
|---|---|
| Overall token capacity | Maximum generated response length |
| Includes input and generated context | Restricts generation |
| Model-specific limitation | Often configurable within model limits |
| Affects how much information is available | Affects how long the answer can be |

---

# 2.8 Important LLM configuration settings

## A. Temperature

Temperature controls how sharply or broadly the model samples from its next-token probability distribution.

Consider the following prompt:

```text
Suggest a name for a business analytics application.
```

| Temperature | Typical behavior |
|---|---|
| 0 | Greedy or highly deterministic selection, depending on implementation |
| 0.2 | Focused and consistent |
| 0.5 | Balanced |
| 0.8 | More varied |
| 1.0 | Greater sampling diversity |
| Above 1.0 | Flatter probability distribution |

### When should you use different temperatures?

| Use case | Suggested starting temperature |
|---|---:|
| Invoice extraction | 0–0.2 |
| Document classification | 0–0.2 |
| SQL generation | 0–0.2 |
| Financial report generation | 0–0.3 |
| Customer support | 0.2–0.5 |
| Brainstorming | 0.7–1.0 |
| Creative writing | 0.7–1.0 |

These are starting points, not universal rules. Some models do not expose temperature or support different ranges.

**Interview trap:** Does setting temperature to zero eliminate hallucination?

No. Lower temperature reduces sampling randomness but does not guarantee factual accuracy or fully reproducible responses.

---

## B. Top-K

Top-K restricts token selection to the K most probable candidate tokens.

Consider this probability distribution:

| Token | Probability |
|---|---:|
| Good | 40% |
| Great | 25% |
| Excellent | 15% |
| Nice | 10% |
| Amazing | 6% |
| Wonderful | 4% |

If `top_k = 3`, only these tokens remain eligible:

```text
Good
Great
Excellent
```

The remaining probabilities are normalized before selection.

---

## C. Top-P (Nucleus Sampling)

Top-P considers the smallest set of highest-probability tokens whose cumulative probability reaches or exceeds the configured threshold.

Using the same example:

| Token | Probability | Cumulative probability |
|---|---:|---:|
| Good | 40% | 40% |
| Great | 25% | 65% |
| Excellent | 15% | 80% |
| Nice | 10% | 90% |
| Amazing | 6% | 96% |
| Wonderful | 4% | 100% |

If `top_p = 0.8`, eligible tokens are:

```text
Good
Great
Excellent
```

### Temperature vs Top-K vs Top-P

| Setting | Controls |
|---|---|
| Temperature | Shape of probability distribution |
| Top-K | Maximum number of candidate tokens |
| Top-P | Cumulative probability of candidate tokens |
| Max tokens | Maximum response length |
| Stop sequences | Conditions that terminate generation |
| Repetition penalty | Repeated token generation |
| Seed | Random sampling initialization, where supported |

---

# 2.9 What are LLM hallucinations?

Hallucination occurs when an LLM generates incorrect, fabricated or unsupported information and presents it as a valid answer.

### Why do hallucinations occur?

An LLM is fundamentally trained to generate plausible token sequences. Its generation mechanism does not inherently guarantee that every statement is factually correct.

Common causes include insufficient context, ambiguous prompts, incorrect retrieval, outdated training information and requests for information the model does not know.

### Business example

Suppose the available sales data is:

```json
{
  "january_revenue": 1000000,
  "february_revenue": 1200000
}
```

You ask:

> Why did February revenue increase?

The model responds:

> Revenue increased because of a successful marketing campaign and increased customer acquisition.

However, no marketing or customer acquisition data was provided.

This explanation is a hallucination or unsupported inference.

A better response would be:

> Revenue increased by 20%. The underlying reasons cannot be determined from the available data.

### How to reduce hallucinations

| Technique | Purpose |
|---|---|
| RAG | Provide relevant source information |
| Tool calling | Retrieve authoritative information |
| Structured output | Enforce response format |
| Output validation | Verify generated information |
| Source citations | Make claims traceable |
| Deterministic calculations | Use Python or SQL for numerical results |
| Prompt constraints | Restrict unsupported assumptions |
| Human review | Validate high-risk outputs |
| Evaluation framework | Measure factual accuracy systematically |

Structured output ensures format compliance but does not independently ensure factual correctness.

---

# 2.10 Fine-Tuning vs RAG vs Prompt Engineering

This is one of the most frequently discussed concepts in LLM application development.

Suppose a company wants to build an AI assistant that answers questions about its internal HR policies.

### Approach 1: Prompt Engineering

Provide the relevant policy directly in the prompt.

```text
Use the following company policy to answer the question.

Company policy:
Employees receive 20 annual paid leaves.

Question:
How many paid leaves do employees receive?
```

Suitable when the required information is small and readily available.

### Approach 2: RAG

Store company policies in a searchable knowledge base.

```text
Employee Question
        ↓
Search Knowledge Base
        ↓
Retrieve Relevant Policy
        ↓
Provide Policy to LLM
        ↓
Generate Grounded Answer
```

Suitable when information is large, frequently updated or requires source citations.

### Approach 3: Fine-Tuning

Train the model further using examples of company-specific tasks or desired response behavior.

Suitable when the objective is to improve task performance, terminology, consistency or specialized behavior.

### Comparison

| Feature | Prompt Engineering | RAG | Fine-Tuning |
|---|---|---|---|
| Changes model weights | No | No | Yes |
| Requires training | No | No | Yes |
| Supports updated information | Yes | Yes | Requires additional training or external context |
| Suitable for large knowledge bases | Limited | Yes | Not ideal as a knowledge database |
| Response behavior customization | Moderate | Moderate | High |
| Implementation complexity | Low | Medium | High |
| Initial cost | Low | Low to medium | Medium to high |
| Source citations | Possible | Well suited | Not inherent |

**Interview answer:** I would generally start with prompt engineering, introduce RAG when external knowledge is required, and consider fine-tuning when evaluations show that specialized behavior or task performance cannot be sufficiently achieved through prompting and retrieval.

---

# 2.11 What is quantization?

Quantization reduces the numerical precision used to represent model weights and, in some implementations, activations or cache values.

This reduces memory consumption and can make local inference more practical.

| Precision | Bits per weight | Approximate weight memory for 7B model |
|---|---:|---:|
| FP32 | 32 | 28 GB |
| FP16 | 16 | 14 GB |
| INT8 | 8 | 7 GB |
| INT4 | 4 | 3.5 GB |

These are theoretical weight-only estimates. Actual runtime memory includes KV cache, quantization metadata, intermediate tensors and runtime overhead.

### Common quantization-related terms

| Term | Meaning |
|---|---|
| GGUF | Model file format commonly used by llama.cpp |
| GPTQ | Post-training weight quantization method |
| AWQ | Activation-aware weight quantization method |
| Q4_K_M | A mixed quantization variant commonly used in GGUF models |
| Q8_0 | An 8-bit quantization variant |
| BF16 | 16-bit floating-point representation |

### Advantages

Reduced RAM and VRAM requirements, easier local deployment and potentially faster inference on supported hardware.

### Disadvantages

Potential accuracy degradation, hardware-dependent performance and possible quality loss at lower precision.

Quantization is especially relevant to your OfflineLM project, where the application needs to select models based on available system resources. 

---

# 2.12 Dense Models vs Mixture of Experts (MoE)

## Dense Model

In a dense transformer, the standard feed-forward layers use their shared parameters for processing each token.

```text
Input Token
     ↓
Transformer Layers
     ↓
Output
```

## Mixture of Experts

An MoE model contains multiple expert networks and a router that selects a subset of experts for processing each token.

```text
Input Token
      ↓
    Router
      ↓
 ┌────┬────┬────┬────┐
 │ E1 │ E2 │ E3 │ E4 │
 └────┴────┴────┴────┘
        ↓     ↓
    Selected Experts
          ↓
        Output
```

For example, a hypothetical model may have:

| Metric | Parameters |
|---|---:|
| Total parameters | 120B |
| Active parameters per token | 12B |

Only a subset of expert parameters is activated for each token, along with the model's shared components.

This can reduce computation relative to a similarly sized dense model, although storing or loading the complete model may still require substantial memory.

| Dense | MoE |
|---|---|
| Shared dense computation | Selective expert computation |
| Simpler architecture | Requires routing mechanism |
| More predictable computation | Routing-dependent computation |
| Parameters broadly participate | Only selected experts participate per token |

---

# 2.13 How to select an LLM for a business application

You should not select a model solely based on its popularity or parameter count.

| Factor | What to evaluate |
|---|---|
| Accuracy | Does it perform the required task correctly? |
| Cost | What is the cost per completed task? |
| Latency | How quickly does it respond? |
| Context window | Can it handle the required input size? |
| Privacy | Can confidential information be processed safely? |
| Structured output | Can it reliably return machine-readable data? |
| Tool calling | Can it interact with external systems? |
| Deployment | Cloud, on-premises or local device |
| Multimodality | Does it support images and documents? |
| Scalability | Can it handle concurrent users? |
| Licensing | Is commercial use permitted? |
| Reliability | Does it consistently meet business requirements? |

### Cloud LLM vs Local LLM

| Cloud LLM | Local LLM |
|---|---|
| API-based access | Runs on your infrastructure or device |
| Minimal hardware setup | Requires suitable hardware |
| Often usage-based pricing | Hardware and operational costs |
| Requires network access | Can operate offline |
| Provider manages infrastructure | You manage infrastructure |
| Data sent to external service | Data can remain within local environment |
| Easier initial scaling | Scaling requires infrastructure planning |

---

# 2.14 Practical example: AI-powered business reporting

Suppose the interviewer asks:

**How would you use an LLM to automate monthly sales reporting?**

A good solution separates data processing from language generation.

```text
Excel / Database / REST API
             ↓
       Python Extraction
             ↓
      Pandas Data Cleaning
             ↓
        KPI Calculation
             ↓
     Generate Structured JSON
             ↓
          LLM Analysis
             ↓
       Validate Responses
             ↓
       Dashboard / Report
             ↓
      Management Distribution
```

### Python implementation

```python
import pandas as pd
import json

df = pd.DataFrame({
    "month": ["January", "February", "March"],
    "revenue": [1000000, 1200000, 900000],
    "expenses": [700000, 800000, 800000]
})

df["profit"] = df["revenue"] - df["expenses"]

df["revenue_growth_pct"] = (
    df["revenue"].pct_change() * 100
).round(2)

df["profit_margin_pct"] = (
    df["profit"] / df["revenue"] * 100
).round(2)

business_data = df.to_json(orient="records")

prompt = f"""
You are a business data analyst.

Analyze the following verified business metrics.

Data:
{business_data}

Generate:
1. Executive summary
2. Revenue trends
3. Profitability analysis
4. Potential business risks
5. Recommended investigation areas

Rules:
- Use only the supplied data.
- Do not invent facts or business events.
- Clearly distinguish facts from hypotheses.
- Do not claim causation without supporting evidence.
"""

# Pass the prompt to the selected LLM.
```

### Expected output

```json
{
  "executive_summary": "March experienced a decline in revenue and profitability.",
  "revenue_growth_pct": -25,
  "profit_decline_pct": 75,
  "risk_level": "high",
  "findings": [
    "Revenue declined compared with February.",
    "Expenses remained unchanged.",
    "Profit margin decreased significantly."
  ],
  "recommendations": [
    "Investigate declining sales.",
    "Review operating expenses.",
    "Analyze product-level revenue."
  ]
}
```

The recommended production approach is to calculate and validate all numerical metrics using Python and use the LLM for interpretation and communication.

---

# 2.15 Important Interview Questions and Answers

### Q1. How does an LLM generate text?

An LLM tokenizes the input, converts tokens into embeddings and processes them through transformer layers. It generates a probability distribution for the next token and selects a token using its decoding strategy. This process repeats until a stopping condition is reached.

### Q2. What is the difference between pretraining and fine-tuning?

Pretraining teaches the model general language patterns and representations using large datasets. Fine-tuning adapts a pretrained model to specific tasks, domains or desired behaviors using additional training examples.

### Q3. Why do LLMs hallucinate?

LLMs optimize for plausible token generation rather than guaranteed factual correctness. Without sufficient grounding or validation, they can generate unsupported information. Retrieval, tool calling and verification can reduce this risk.

### Q4. What is the difference between temperature and top-p?

Temperature adjusts the shape of the token probability distribution, while top-p limits sampling to a dynamically selected set of tokens based on cumulative probability.

### Q5. Can we achieve 100% deterministic output by setting temperature to zero?

Not necessarily. Temperature zero typically enables greedy decoding, but infrastructure differences, numerical precision and provider implementations can still introduce variation.

### Q6. What is the difference between RAG and fine-tuning?

RAG retrieves external information at inference time without modifying model weights. Fine-tuning modifies model weights to improve specialized behavior or task performance.

### Q7. How would you reduce LLM API costs?

I would use smaller models for simpler tasks, remove unnecessary prompt content, retrieve only relevant document chunks, limit output lengths, use caching where appropriate and leverage batch processing for non-interactive workloads.

I would evaluate the resulting cost savings against accuracy and latency requirements.

### Q8. How would you process a document larger than the model's context window?

I would divide the document into manageable chunks and choose between retrieval-based processing and hierarchical analysis depending on the task. For comprehensive analysis, I would process sections independently and consolidate the results.

### Q9. What is the difference between streaming and batch processing?

| Streaming | Batch processing |
|---|---|
| Delivers partial output as generated | Processes requests in grouped workloads |
| Suitable for interactive applications | Suitable for non-interactive bulk processing |
| Improves perceived responsiveness | Can improve throughput and reduce costs |
| Example: AI chatbot | Example: analyzing thousands of invoices |

### Q10. What is the difference between KV cache, prompt caching and semantic caching?

| Cache | Stores |
|---|---|
| KV cache | Internal attention key-value representations |
| Prompt caching | Reusable computation for matching prompt prefixes |
| Semantic caching | Previously generated responses for semantically similar requests |

Semantic caching requires careful similarity thresholds, access controls and invalidation strategies to avoid returning irrelevant or unauthorized answers.

### Q11. What is LoRA?

LoRA stands for Low-Rank Adaptation. It is a parameter-efficient fine-tuning technique that freezes the original model weights and trains smaller low-rank matrices to adapt the model's behavior.

### Q12. What is QLoRA?

QLoRA combines a quantized, frozen base model with trainable low-rank adapters. This reduces memory requirements during fine-tuning compared with conventional full-model fine-tuning.

### Q13. How do you evaluate an LLM for information extraction?

I would prepare a representative dataset containing expected outputs and measure field-level accuracy, precision, recall, F1 score, JSON validity, hallucination rate, latency and cost per document.

### Q14. How would you explain your experience working with LLMs?

You can structure your answer using your existing professional experience:

> I have worked with LLM-powered document interaction systems using Python, FastAPI, Django, AWS Bedrock and Anthropic Claude.
>
> My responsibilities include retrieval-based document analysis, structured information extraction, prompt engineering, asynchronous inference, streaming responses and batch processing.
>
> For large documents, I have implemented chunking and overlapping strategies to manage context limitations. I have also worked with citation-backed responses, token usage tracking and different execution strategies based on workload requirements.
>
> My approach is to combine deterministic Python processing with LLM capabilities to build scalable and reliable AI applications.

Use this answer as a starting point and include only the implementation details and results you can confidently explain during the interview. 

---

# 2.16 Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| LLM | Large neural language model |
| Parameters | Learned numerical weights |
| Pretraining | Learning general patterns from large datasets |
| SFT | Learning desired behavior from examples |
| RLHF | Aligning behavior using human preferences and reinforcement learning |
| DPO | Direct optimization using preference pairs |
| Inference | Using a trained model |
| Prefill | Processing input tokens |
| Decode | Generating output tokens |
| KV Cache | Reusing attention representations |
| Context Window | Token capacity available to the model |
| Temperature | Controls sampling distribution |
| Top-K | Limits the number of token candidates |
| Top-P | Limits candidates by cumulative probability |
| Hallucination | Unsupported or fabricated information |
| Quantization | Reducing numerical precision |
| MoE | Selective activation of expert networks |
| LoRA | Parameter-efficient fine-tuning |
| QLoRA | LoRA with a quantized base model |
| RAG | Retrieval-augmented generation |
| TTFT | Time to first token |
| TPS | Tokens per second |
| SLM | Small Language Model |
| Autoregressive | Generating tokens conditioned on previous tokens |
| Logits | Raw model scores before probability normalization |

---

**Preparation progress: 2/48 topics (4.2%)**

Completed:
- ✅ Topic 1: AI, ML, Deep Learning and Generative AI
- ✅ Topic 2: LLM Fundamentals and Internal Working

**Next: Topic 3 — Tokens, Embeddings, Transformers and Attention**

We will cover tokenization algorithms, embedding dimensions, vector similarity, cosine similarity, semantic search, positional encoding, Query-Key-Value matrices, self-attention, multi-head attention and the transformer architecture with mathematical and Python examples.

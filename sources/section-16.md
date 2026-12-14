# Topic 16: LLM Cost, Latency and Performance Optimization

This is one of the most technically important topics for your AI Engineer interview, particularly given your experience with Claude batch processing, AWS Bedrock retrieval, asynchronous LLM execution, Redis Streams and large-scale judicial document processing.

An interviewer may ask:

- How would you reduce LLM API costs by 50%?
- How would you handle thousands of concurrent AI requests?
- What is the difference between latency and throughput?
- How would you process millions of documents efficiently?
- What are RPM and TPM limits?
- How does prompt caching work?
- How do inference engines such as vLLM optimize model execution?
- How would you optimize a local LLM application for limited RAM and VRAM?

We will cover optimization at the application, infrastructure and model-inference levels.

# Part A: LLM Performance Fundamentals

## 16.1 What is LLM performance optimization?

LLM performance optimization is the process of improving the speed, cost, scalability, resource utilization and reliability of an LLM-powered application while maintaining acceptable output quality.

There are five major objectives.

| Objective | Meaning |
|---|---|
| Reduce latency | Generate responses faster |
| Increase throughput | Process more requests or tokens |
| Reduce cost | Spend less per completed task |
| Reduce memory consumption | Use less RAM and VRAM |
| Maintain quality | Avoid sacrificing accuracy for performance |

### Example

Suppose you have three implementations of a document analysis application.

| Metric | Version A | Version B | Version C |
|---|---:|---:|---:|
| Accuracy | 95% | 94% | 75% |
| Response time | 15 sec | 5 sec | 2 sec |
| Cost per request | ₹10 | ₹3 | ₹1 |

Version C is the fastest and cheapest, but its accuracy may be unacceptable.

Version B offers a potentially better balance between quality, cost and latency.

**Optimization is not simply about making the application faster. It is about achieving the best trade-off for the business requirements.**

---

## 16.2 Latency vs throughput

These are two fundamental performance concepts.

### Latency

Latency is the time required to complete an individual request.

```text
User submits question
        ↓
Application processes request
        ↓
User receives complete answer

Total time: 5 seconds
```

Latency = 5 seconds.

### Throughput

Throughput measures how much work a system completes within a particular period.

Examples:

- 500 requests per minute.
- 10,000 output tokens per second.
- 50,000 documents per day.

### Layman's example

Imagine a restaurant.

One customer receives their food in 10 minutes. That is latency.

The restaurant serves 100 customers every hour. That is throughput.

| Latency | Throughput |
|---|---|
| Time required for one request | Work completed per unit of time |
| Lower is generally better | Higher is generally better |
| Important for interactive chat | Important for batch processing |
| Measured in milliseconds or seconds | Measured in requests, tokens or documents per second |

Increasing throughput does not necessarily reduce latency. Processing larger batches may improve overall throughput while increasing the waiting time of individual requests.

---

# Part B: LLM Inference Performance Metrics

## 16.3 Time to First Token (TTFT)

TTFT measures the time between submitting an LLM request and receiving its first generated token.

```text
Request Submitted
        ↓
Queue Waiting
        ↓
Process Input Prompt
        ↓
First Token Generated
```

TTFT affects how responsive a chatbot feels.

Suppose:

```text
Request submitted: 0 seconds
First token received: 0.8 seconds
Complete answer received: 8 seconds
```

TTFT = 800 milliseconds.

### Factors affecting TTFT

| Factor | Impact |
|---|---|
| Input token count | Longer prompts generally require more prefill computation |
| Model size | Larger models may require more computation |
| Queue waiting | Busy servers delay execution |
| Network latency | Remote inference introduces communication delays |
| Prompt caching | Can reduce repeated input processing |
| Hardware | Faster accelerators can improve prefill |
| Retrieval latency | Delays application-level first-token delivery |

You should distinguish **model-level TTFT** from **application-level TTFT**, which may include authentication, document retrieval and other preprocessing.

---

## 16.4 Time Per Output Token (TPOT)

TPOT measures the average time required to generate subsequent output tokens after the first token.

Suppose:

```text
First token received: 1 second
Last token received: 11 seconds
Total output tokens: 201
```

There are 200 token-generation intervals after the first token.

\[
TPOT=\frac{11-1}{201-1}
\]

\[
=0.05\text{ seconds}=50\text{ milliseconds}
\]

The model produces one additional token approximately every 50 milliseconds.

---

## 16.5 Tokens per second (TPS)

TPS measures the token generation or processing rate.

For output generation:

\[
TPS=\frac{Output\ Tokens}{Generation\ Time}
\]

Using the previous decoding example:

\[
TPS=\frac{200}{10}=20
\]

Approximately 20 output tokens per second after the first token.

### TTFT vs TPOT vs TPS

| Metric | Meaning | Preferred direction |
|---|---|---|
| TTFT | Time before first token appears | Lower |
| TPOT | Time between output tokens | Lower |
| TPS | Tokens generated per second | Higher |
| End-to-end latency | Complete request duration | Lower |
| Throughput | Combined system processing capacity | Higher |

---

## 16.6 End-to-end latency

For a simple streaming generation request:

\[
Total\ Latency \approx TTFT+(N-1)\times TPOT
\]

Where \(N\) is the number of output tokens.

Suppose:

| Parameter | Value |
|---|---:|
| TTFT | 0.8 seconds |
| Output tokens | 500 |
| TPOT | 20 milliseconds |

\[
Latency=0.8+499\times0.02
\]

\[
=10.78\text{ seconds}
\]

Reducing unnecessary output length can substantially reduce response time.

For agentic applications, total latency may also include several model calls, retrieval operations and tool executions.

---

## 16.7 P50, P95 and P99 latency

Average latency does not tell the complete story.

Suppose an application has the following performance:

| Metric | Response time |
|---|---:|
| Average | 3 seconds |
| P50 | 2 seconds |
| P95 | 8 seconds |
| P99 | 25 seconds |

This means approximately:

- 50% of requests complete within 2 seconds.
- 95% complete within 8 seconds.
- 99% complete within 25 seconds.

The slowest requests may significantly affect user experience even when average performance looks acceptable.

This is called **tail latency**.

### Python implementation

```python
import numpy as np

latencies = [
    1.2, 1.4, 1.8, 2.0,
    2.1, 2.5, 3.0, 4.0,
    8.0, 25.0
]

print("Mean:", np.mean(latencies))
print("P50:", np.percentile(latencies, 50))
print("P95:", np.percentile(latencies, 95))
print("P99:", np.percentile(latencies, 99))
```

For production monitoring, calculate these metrics over sufficiently large, representative request samples.

---

# Part C: Understanding LLM Inference Bottlenecks

## 16.8 Prefill and decode phases

An autoregressive LLM typically has two major inference phases.

```text
Input Prompt
      ↓
Prefill Phase
      ↓
First Token
      ↓
Decode Phase
      ↓
Token 2 → Token 3 → Token 4 → ...
```

### Prefill

The model processes the input prompt and creates the initial KV cache.

Characteristics:

| Property | Description |
|---|---|
| Input | Prompt tokens |
| Parallelism | Many input tokens can be processed together |
| Bottleneck | Often computation-bound for sufficiently large workloads |
| Impact | Time to first token |

### Decode

The model generates output tokens iteratively.

Characteristics:

| Property | Description |
|---|---|
| Input | Previous generated tokens and cached context |
| Execution | Autoregressive generation |
| Bottleneck | Frequently memory-bandwidth-bound at low batch sizes |
| Impact | Token generation speed |

These bottlenecks depend on model architecture, hardware, batch size and sequence length.

### Interview question

**Why does a 100,000-token input prompt take longer to begin generating an answer?**

The model must process a large input sequence during prefill, perform attention computations and construct its KV cache before generation can begin.

---

## 16.9 Compute-bound vs memory-bound workloads

### Compute-bound

Performance is primarily limited by the number of mathematical operations the hardware can perform.

Example:

```text
GPU computation capacity is fully utilized,
but memory bandwidth is not saturated.
```

### Memory-bound

Performance is primarily limited by how quickly model weights, KV cache or intermediate data can be transferred.

Example:

```text
GPU execution units are waiting for model
weights to arrive from GPU memory.
```

| Compute-bound | Memory-bound |
|---|---|
| Limited by computation capacity | Limited by data movement |
| Faster arithmetic may help | Higher memory bandwidth may help |
| Often associated with large prefill workloads | Often associated with low-batch decoding |
| Optimization: efficient kernels | Optimization: quantization and caching |

This distinction is particularly important when understanding local LLM inference.

---

# Part D: LLM API Cost Calculation

## 16.10 How is LLM API pricing calculated?

Most commercial LLM APIs charge according to token consumption, with input and output tokens frequently priced differently.

| Token category | Meaning |
|---|---|
| Input tokens | System instructions, user messages, documents and tool definitions |
| Output tokens | Information generated by the model |
| Cache-write tokens | Input tokens written into a supported prompt cache |
| Cache-read tokens | Input tokens retrieved from a supported prompt cache |
| Reasoning tokens | Internal reasoning computation represented as billable tokens by certain models |

Additional charges may apply for search tools, embeddings, storage, retrieval, image processing or other services.

### Basic cost formula

\[
Cost=\frac{Input\ Tokens}{1,000,000}\times Input\ Price
+\frac{Output\ Tokens}{1,000,000}\times Output\ Price
\]

### Example pricing

Assume a hypothetical model charges:

| Token type | Price per million tokens |
|---|---:|
| Input | $3 |
| Output | $15 |

These are illustrative prices, not a current quotation for a specific model.

Suppose one request consumes:

```text
Input tokens: 10,000
Output tokens: 2,000
```

Input cost:

\[
\frac{10000}{1000000}\times3=\$0.03
\]

Output cost:

\[
\frac{2000}{1000000}\times15=\$0.03
\]

Total:

\[
\$0.06
\]

Despite generating substantially fewer output tokens, the output cost equals the input cost.

---

## 16.11 Python implementation for calculating API costs

```python
from decimal import Decimal


def calculate_llm_cost(
    input_tokens,
    output_tokens,
    input_price,
    output_price
):

    million = Decimal("1000000")

    input_cost = (
        Decimal(input_tokens)
        / million
        * Decimal(str(input_price))
    )

    output_cost = (
        Decimal(output_tokens)
        / million
        * Decimal(str(output_price))
    )

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": input_cost + output_cost
    }


result = calculate_llm_cost(
    input_tokens=10000,
    output_tokens=2000,
    input_price=3,
    output_price=15
)

print(result)
```

Expected output:

```python
{
    "input_cost": Decimal("0.03"),
    "output_cost": Decimal("0.03"),
    "total_cost": Decimal("0.06")
}
```

---

## 16.12 Monthly LLM cost estimation

Suppose a SaaS application receives 100,000 requests per month.

Average request:

| Parameter | Value |
|---|---:|
| Input tokens | 8,000 |
| Output tokens | 1,000 |
| Input price per million | $3 |
| Output price per million | $15 |

Monthly input tokens:

\[
100000\times8000=800,000,000
\]

Monthly output tokens:

\[
100000\times1000=100,000,000
\]

| Component | Monthly cost |
|---|---:|
| Input tokens | $2,400 |
| Output tokens | $1,500 |
| **Total** | **$3,900** |

Now suppose context optimization reduces average input tokens from 8,000 to 4,000, and concise response generation reduces output tokens from 1,000 to 600.

| Component | Before | After |
|---|---:|---:|
| Input cost | $2,400 | $1,200 |
| Output cost | $1,500 | $900 |
| Total | $3,900 | $2,100 |

Cost reduction:

\[
\frac{3900-2100}{3900}\times100
=46.15\%
\]

This demonstrates how substantial savings can be achieved without changing the underlying model, provided evaluation confirms that output quality remains acceptable.

---

## 16.13 Cost per request vs cost per successful task

Cost per request does not always reflect the actual economics of an AI application.

Suppose two models are evaluated on 1,000 document extraction tasks.

| Metric | Model A | Model B |
|---|---:|---:|
| Cost per request | $0.02 | $0.03 |
| Task success rate | 50% | 95% |
| Total cost | $20 | $30 |
| Successful tasks | 500 | 950 |
| Cost per successful task | $0.040 | $0.0316 |

Although Model B costs more per request, it costs less per successful task.

### Formula

\[
Cost\ per\ successful\ task=
\frac{Total\ execution\ cost}{Number\ of\ successful\ tasks}
\]

Include retry costs, fallback model costs, validation, retrieval and human-review costs when evaluating complete business workflows.

---

# Part E: Rate Limits — RPM, TPM and Concurrency

## 16.14 What are rate limits?

Rate limits restrict the amount of work an application can submit to an API within a defined period.

| Limit | Full form | Meaning |
|---|---|---|
| RPM | Requests Per Minute | Number of permitted requests per minute |
| TPM | Tokens Per Minute | Number of permitted tokens per minute |
| ITPM | Input Tokens Per Minute | Input token processing allowance |
| OTPM | Output Tokens Per Minute | Output token generation allowance |
| RPD | Requests Per Day | Daily request allowance |
| TPD | Tokens Per Day | Daily token allowance |
| Concurrency | — | Number of simultaneous active requests |

These limits are provider-, model- and account-specific.

---

## 16.15 How RPM and TPM work together

Assume a model has the following hypothetical limits:

```text
RPM: 1,000
TPM: 600,000

Average input tokens: 4,000
Average output tokens: 2,000
```

Average total consumption per request:

\[
4000+2000=6000
\]

Maximum token-limited request rate:

\[
\frac{600000}{6000}=100
\]

Therefore, your effective request capacity is approximately:

\[
\min(1000,100)=100\ requests/minute
\]

Although the RPM limit allows 1,000 requests, TPM becomes the bottleneck.

This calculation assumes combined input/output token accounting and a steady workload.

---

## 16.16 Separate input and output token quotas

Suppose a provider uses separate quotas.

| Parameter | Value |
|---|---:|
| RPM | 1,000 |
| ITPM | 500,000 |
| OTPM | 100,000 |
| Average input tokens | 5,000 |
| Average output tokens | 2,000 |

Input-limited capacity:

\[
\frac{500000}{5000}=100\ RPM
\]

Output-limited capacity:

\[
\frac{100000}{2000}=50\ RPM
\]

Effective request capacity:

\[
\min(1000,100,50)=50\ RPM
\]

Output token generation is the bottleneck.

### AWS Bedrock example

AWS Bedrock distinguishes between its `bedrock-runtime` and `bedrock-mantle` inference endpoints. Runtime uses model-specific token quotas and, for some models, request quotas. Mantle uses separate input and output token quotas for models with published limits.

Some runtime models also apply different quota consumption multipliers to output tokens. Consequently, billing tokens and quota-consumption tokens should not automatically be treated as identical. [AWS Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/scaling-throughput-best-practices.html?utm_source=chatgpt.com)

This is important when designing your large-scale judicial analysis pipeline.

---

## 16.17 Rate limiting vs concurrency limiting

These are different concepts.

Suppose you allow 10 concurrent requests.

If every request finishes in one second, you could potentially execute:

\[
10\times60=600\ requests/minute
\]

If every request takes ten seconds:

\[
\frac{10\times60}{10}=60\ requests/minute
\]

| Rate limiting | Concurrency limiting |
|---|---|
| Controls requests or tokens over time | Controls simultaneously active operations |
| Protects API quotas | Protects application resources |
| Example: 100 requests/minute | Example: 10 active requests |
| Token bucket or sliding window | Semaphore or worker pool |

Production applications often need both.

**A semaphore alone does not enforce an RPM or TPM limit.**

---

## 16.18 Little's Law

Little's Law relates average concurrency, throughput and time spent in a stable system.

\[
L=\lambda W
\]

Where:

- \(L\) is the average number of requests in the system.
- \(\lambda\) is the average throughput.
- \(W\) is the average time spent in the system.

Suppose an application processes 20 requests per second, and each request spends an average of five seconds in the system.

\[
L=20\times5=100
\]

Approximately 100 requests are in flight or waiting at a given time.

This helps estimate required concurrency and queue capacity, provided the workload is reasonably stable.

---

# Part F: Asynchronous and Parallel LLM Processing

## 16.19 Synchronous LLM processing

```python
def process_documents(documents):

    results = []

    for document in documents:

        result = call_llm(document)

        results.append(result)

    return results
```

Suppose you have ten documents, and each LLM request takes five seconds.

Sequential processing time:

\[
10\times5=50\ seconds
\]

---

## 16.20 Asynchronous LLM processing

```python
import asyncio


async def process_documents(documents):

    results = await asyncio.gather(

        *[
            call_llm_async(document)

            for document in documents
        ]
    )

    return results
```

If all ten independent requests can execute simultaneously, ideal completion time approaches five seconds plus coordination overhead.

However, submitting thousands of requests simultaneously may exceed provider quotas, exhaust network connections or overwhelm the application.

---

## 16.21 Using asyncio.Semaphore

A semaphore limits the number of concurrently executing operations.

```python
import asyncio
import os

from anthropic import AsyncAnthropic


client = AsyncAnthropic()

semaphore = asyncio.Semaphore(10)


async def analyze_document(document):

    async with semaphore:

        response = await client.messages.create(

            model=os.environ["ANTHROPIC_MODEL"],

            max_tokens=1000,

            messages=[
                {
                    "role": "user",
                    "content": document
                }
            ]
        )

        return response


async def process_documents(documents):

    return await asyncio.gather(

        *[
            analyze_document(document)

            for document in documents
        ],

        return_exceptions=True
    )
```

At most ten requests can hold the semaphore simultaneously within this process.

For very large datasets, use a bounded queue or process documents in manageable groups rather than creating millions of asyncio tasks at once.

For distributed workers, introduce shared rate-limit coordination because each process may have its own semaphore.

---

## 16.22 Token bucket rate limiting

A token bucket allows controlled traffic while accommodating limited bursts.

### Layman's explanation

Imagine a bucket that receives 100 tokens every minute.

Every API request consumes one token.

If no tokens remain, the application must wait for the bucket to refill.

For an LLM TPM limiter, a request may consume thousands of budget tokens instead of one request token.

### Simple asynchronous implementation

```python
import asyncio
import time


class TokenBucket:

    def __init__(self, capacity, refill_per_second):

        self.capacity = capacity

        self.tokens = capacity

        self.refill_rate = refill_per_second

        self.updated_at = time.monotonic()

        self.lock = asyncio.Lock()

    async def acquire(self, amount=1):

        if amount <= 0 or amount > self.capacity:
            raise ValueError("Invalid token amount")

        while True:

            async with self.lock:

                now = time.monotonic()

                elapsed = now - self.updated_at

                self.tokens = min(
                    self.capacity,
                    self.tokens
                    + elapsed * self.refill_rate
                )

                self.updated_at = now

                if self.tokens >= amount:

                    self.tokens -= amount

                    return

                wait_time = (
                    amount - self.tokens
                ) / self.refill_rate

            await asyncio.sleep(wait_time)
```

Example:

```python
request_limiter = TokenBucket(
    capacity=20,
    refill_per_second=100 / 60
)

token_limiter = TokenBucket(
    capacity=60000,
    refill_per_second=600000 / 60
)
```

Before a request:

```python
await token_limiter.acquire(
    estimated_input_tokens
    + reserved_output_tokens
)

await request_limiter.acquire(1)
```

This demonstrates the mechanism for local rate limiting. It assumes positive refill rates and does not provide atomic reservation across multiple buckets.

A production implementation should reconcile estimated and actual token consumption, coordinate distributed workers and respect provider-specific burst rules and rate-limit headers.

---

## 16.23 Handling HTTP 429 errors

HTTP 429 commonly indicates that a request has exceeded a rate limit.

### Recommended workflow

```text
LLM Request
      ↓
Rate Limit Exceeded
      ↓
Inspect Retry Instructions
      ↓
Exponential Backoff + Jitter
      ↓
Retry Within Budget
      ↓
Reduce Concurrency if Necessary
      ↓
Requeue or Fail Gracefully
```

Do not retry indefinitely.

Retries can amplify traffic and increase the cost of an already overloaded system.

### Adaptive concurrency

Instead of hardcoding 100 concurrent requests, an application can adjust concurrency according to:

| Signal | Possible adjustment |
|---|---|
| Frequent 429 errors | Reduce request submission |
| Increasing queue delay | Investigate capacity and demand |
| Stable low error rate | Gradually increase concurrency |
| Increasing P95 latency | Reduce load or add capacity |
| Memory pressure | Reduce active workloads |
| High token consumption | Reduce request frequency |

---

# Part G: Batch Inference vs Real-Time Inference

## 16.24 Real-time inference

Real-time inference is appropriate when the user expects an immediate response.

```text
User Request
      ↓
LLM API
      ↓
Streaming Response
      ↓
Frontend
```

Examples include chatbots, interactive document questions, coding assistants and conversational data analysis.

---

## 16.25 Batch inference

Batch inference submits multiple independent requests for asynchronous processing.

```text
Thousands of Documents
         ↓
Create Batch Requests
         ↓
Submit Batch Job
         ↓
Provider Processes Requests
         ↓
Retrieve Completed Results
         ↓
Validate and Persist
```

Examples include judicial metadata extraction, bulk invoice processing, offline evaluation datasets and large-scale document classification.

Amazon Bedrock provides batch inference for supported models and workloads. Job sizes and other limits vary by model and configuration. [AWS Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html?utm_source=chatgpt.com)

---

## 16.26 Batch inference vs parallel requests

| Batch inference | Parallel real-time requests |
|---|---|
| Provider manages asynchronous batch processing | Application manages simultaneous requests |
| Suitable for non-interactive workloads | Suitable for low-latency workloads |
| Results retrieved after processing | Results received individually |
| May offer discounted pricing | Standard pricing generally applies |
| Completion latency may be higher | Lower individual response latency |
| Batch IDs and per-request identifiers | Individual request identifiers |

### Important distinction

Batch inference, application-level parallelism and GPU-level inference batching are three different concepts.

Do not confuse submitting a Claude Message Batch with continuous batching inside a GPU inference engine.

---

## 16.27 Batch cost savings example

Suppose 100,000 documents require analysis.

Assume:

| Parameter | Value |
|---|---:|
| Average input tokens | 5,000 |
| Average output tokens | 500 |
| Input price per million | $3 |
| Output price per million | $15 |

Regular inference cost:

\[
500M\times\$3/M=\$1500
\]

\[
50M\times\$15/M=\$750
\]

Total:

\[
\$2250
\]

If an available batch service offers a hypothetical 50% discount for this workload:

\[
Batch\ Cost=\$1125
\]

Savings:

\[
\$1125
\]

Actual discounts and model availability must be checked against the provider's pricing and batch API documentation.

---

## 16.28 Applying batch inference to your Interact architecture

Your existing architecture already contains useful concepts for separating interactive and non-interactive processing.

```text
Document Interaction Request
            ↓
Estimate Workload
            ↓
    Execution Router
       /          \
Interactive       Batch
    ↓               ↓
Async LLM       Submit Job
Streaming           ↓
    ↓          Persist Batch ID
    ↓               ↓
Frontend       Poll / Retrieve Results
    ↓               ↓
    └───────┬───────┘
            ↓
      Validate Results
            ↓
        PostgreSQL
```

### Recommended routing criteria

| Condition | Preferred processing |
|---|---|
| User expects immediate answer | Interactive |
| Small document collection | Interactive |
| Millions of independent records | Batch |
| Offline evaluation | Batch |
| Recurring metadata extraction | Batch |
| Large exhaustive analysis | Chunked or batch workflow |
| Urgent complex request | Interactive with controlled execution |

Your existing `batch_audit_log`, session IDs, Claude batch requests, status polling and SSE notifications provide practical examples of how these execution modes can be coordinated.

---

# Part H: LLM Caching

Caching is one of the most effective ways to reduce repeated computation, API costs and response latency.

## 16.29 Types of caching in LLM applications

| Caching type | What is cached? | Purpose |
|---|---|---|
| Exact response caching | Previously generated answer | Avoid repeated model calls |
| Semantic caching | Answers to semantically similar questions | Reuse relevant responses |
| Prompt caching | Computation associated with repeated prompt prefixes | Reduce repeated prefill |
| KV caching | Attention key and value representations | Accelerate autoregressive generation |
| Embedding caching | Previously generated embeddings | Avoid repeated embedding requests |
| Retrieval caching | Previously retrieved document chunks | Reduce knowledge base queries |
| Tool-result caching | Results from external tools | Avoid repeated API/database operations |

These techniques operate at different layers of an AI application.

---

## 16.30 Exact response caching

Suppose three users ask the same general question:

```text
What is the formula for profit margin?
```

Without caching:

```text
Question 1 → LLM → Answer
Question 2 → LLM → Answer
Question 3 → LLM → Answer
```

With caching:

```text
Question 1 → LLM → Answer → Store in Cache
Question 2 → Cache → Answer
Question 3 → Cache → Answer
```

Only the first request requires model execution.

### Redis implementation

```python
import hashlib
import json

import redis


cache = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


def generate_cache_key(
    organization_id,
    user_id,
    question,
    model,
    prompt_version,
    document_versions
):

    payload = {

        "organization_id": organization_id,

        "user_id": user_id,

        "question": question,

        "model": model,

        "prompt_version": prompt_version,

        "document_versions": document_versions
    }

    serialized = json.dumps(
        payload,
        sort_keys=True
    )

    digest = hashlib.sha256(
        serialized.encode()
    ).hexdigest()

    return f"llm:response:{digest}"
```

### Retrieve or generate response

```python
async def get_cached_response(
    cache_key,
    question
):

    cached = cache.get(cache_key)

    if cached is not None:

        return {
            "source": "cache",
            "answer": cached
        }

    answer = await call_llm_async(
        question
    )

    cache.setex(

        cache_key,

        3600,

        answer
    )

    return {
        "source": "llm",
        "answer": answer
    }
```

For an asynchronous FastAPI application, use an asynchronous Redis client rather than the synchronous client shown in this simplified example.

Production cache keys should also account for relevant permissions, conversation context, model parameters and tool-data versions.

---

## 16.31 Cache invalidation

Suppose a user asks:

> What is our company's current revenue?

The system caches:

```text
₹50 lakh
```

The company's revenue changes to ₹55 lakh.

If the cached response remains active, the system returns outdated information.

### Cache invalidation strategies

| Strategy | Explanation |
|---|---|
| TTL | Automatically expire cached results |
| Version-based invalidation | Include document or data version in the key |
| Event-based invalidation | Remove cache entries when source data changes |
| Manual invalidation | Explicitly clear affected entries |
| Permission-based invalidation | Prevent reuse after access rights change |

### Example

```text
contract:101:version:1:question_hash

contract:101:version:2:question_hash
```

When a contract changes, the new version produces a different cache key.

**For legal and financial applications, returning outdated cached information can be more damaging than making an additional LLM call.**

---

## 16.32 What is semantic caching?

Semantic caching retrieves previous answers based on similarity in meaning rather than an exact question match.

Consider:

```text
Question 1:
What is the termination notice period?

Question 2:
How much advance notice is required to terminate
the agreement?
```

These questions have similar meanings.

An exact cache treats them as different strings. A semantic cache may recognize their similarity.

### Architecture

```text
User Question
      ↓
Generate Embedding
      ↓
Search Previous Questions
      ↓
Calculate Semantic Similarity
      ↓
Suitable Cached Result?
      /             \
    Yes              No
     ↓                ↓
Return Answer      Call LLM
                      ↓
                  Store Answer
```

### Important limitation

Consider these questions:

```text
What is the notice period for Agreement A?

What is the notice period for Agreement B?
```

The questions may have highly similar embeddings but completely different correct answers.

Semantic caching should therefore use strict metadata filtering.

```json
{
  "organization_id": "org_101",
  "document_id": "agreement_A",
  "document_version": 3,
  "question_embedding": [],
  "answer": "90 days"
}
```

The cache must not reuse the answer for another agreement simply because the questions are semantically similar.

---

## 16.33 Cache hit rate

Cache hit rate measures the percentage of eligible requests successfully served from cache.

\[
Cache\ Hit\ Rate=
\frac{Cache\ Hits}{Total\ Cache\ Lookups}
\times100
\]

Suppose:

```text
Total requests: 100,000
Cache hits: 35,000
Cache misses: 65,000
```

Cache hit rate:

\[
35\%
\]

If each avoided LLM request costs $0.04:

\[
35000\times0.04=\$1400
\]

Potential gross API savings are $1,400, before considering cache infrastructure and other associated costs.

---

# Part I: Prompt Caching

## 16.34 What is prompt caching?

Prompt caching allows supported inference systems to reuse computation associated with previously processed input prefixes.

Suppose your application sends the same 20,000-token document to an LLM for every question.

```text
Request 1:
System Prompt + Document + Question 1

Request 2:
System Prompt + Document + Question 2

Request 3:
System Prompt + Document + Question 3
```

The system instructions and document are identical.

Without prompt caching, the inference system may repeatedly process the entire prefix.

With prompt caching, the system can reuse eligible computation from the unchanged prefix.

```text
Shared Prefix
      ↓
Process Once
      ↓
Cache Eligible Computation
      ↓
Reuse for Subsequent Questions
```

This can reduce input processing latency and, depending on provider pricing, input token costs.

---

## 16.35 Prompt caching vs response caching

| Prompt caching | Response caching |
|---|---|
| Reuses previous input computation | Reuses the final answer |
| Model still generates a response | May completely avoid model execution |
| Useful for repeated documents | Useful for repeated questions |
| Can support different questions | Requires suitable equivalent requests |
| Reduces prefill overhead | Avoids most inference overhead |
| Usually managed by inference runtime/provider | Usually managed by application |

### Example

```text
Same contract, different questions
→ Prompt caching

Same contract, same question
→ Response caching
```

---

## 16.36 How to structure prompts for caching

Place relatively static content before dynamic content where compatible with the provider's caching mechanism.

### Less cache-friendly structure

```text
Current timestamp
User question
System instructions
Large document
```

The changing content appears before the reusable prefix.

### Better structure

```text
System instructions
Tool definitions
Large document
Current user question
Current request metadata
```

The stable prefix can potentially be reused across requests.

In Claude's documented prompt-caching mechanism, the reusable prefix follows the ordering of tools, system instructions and messages. Cache breakpoints and automatic caching behavior depend on the selected configuration. [Claude Platform](https://platform.claude.com/docs/en/build-with-claude/prompt-caching?cms_guid=false\&fcdaa149_sort_date=desc\&lang=null\&onlycontent=1\&utm_source=chatgpt.com)

---

## 16.37 Claude prompt caching implementation

The following illustrates explicit cache control for a repeated document.

```python
import os

from anthropic import AsyncAnthropic


client = AsyncAnthropic()


async def analyze_document(
    document_text,
    question
):

    response = await client.messages.create(

        model=os.environ["ANTHROPIC_MODEL"],

        max_tokens=1000,

        system=[
            {
                "type": "text",
                "text": (
                    "You are a document analyst. "
                    "Use supplied evidence only."
                )
            }
        ],

        messages=[
            {
                "role": "user",
                "content": [

                    {
                        "type": "text",

                        "text": document_text,

                        "cache_control": {
                            "type": "ephemeral"
                        }
                    },

                    {
                        "type": "text",

                        "text": question
                    }
                ]
            }
        ]
    )

    return {

        "answer": "".join(
            block.text
            for block in response.content
            if block.type == "text"
        ),

        "usage": response.usage.model_dump()
    }
```

### Usage

```python
result1 = await analyze_document(
    document_text,
    "Who is the lessor?"
)

result2 = await analyze_document(
    document_text,
    "What is the lease duration?"
)
```

The repeated document prefix may be eligible for a cache hit.

You must check model support, minimum cacheable token length, expiration and actual usage information.

---

## 16.38 Prompt caching cost calculation

Consider the following illustrative pricing:

| Token category | Price per million |
|---|---:|
| Regular input | $3 |
| Cache write | $3.75 |
| Cache read | $0.30 |
| Output | $15 |

These represent example multipliers of 1.25× for cache writes and 0.1× for reads. Anthropic documents these multipliers for certain caching configurations, with exceptions depending on model and cache duration. [Claude Platform](https://platform.claude.com/docs/en/build-with-claude/prompt-caching?e45d281a_page=2\&utm_source=chatgpt.com)

Suppose:

```text
Shared document: 20,000 tokens
Number of questions: 10
Each question: 100 tokens
Each answer: 500 tokens
```

### Without caching

Total input tokens:

\[
10\times20100=201000
\]

Input cost:

\[
0.201\times3=\$0.603
\]

Output cost:

\[
5000/1000000\times15=\$0.075
\]

Total:

\[
\$0.678
\]

### With caching

| Component | Cost |
|---|---:|
| First document cache write | $0.075 |
| Nine document cache reads | $0.054 |
| Ten dynamic questions | $0.003 |
| Output generation | $0.075 |
| **Total** | **$0.207** |

Percentage savings:

\[
\frac{0.678-0.207}{0.678}\times100
=69.47\%
\]

This assumes all nine subsequent requests achieve cache hits and no additional prefix tokens are charged.

---

## 16.39 Can prompt caching and batch processing work together?

Yes, where supported.

For example:

```text
Shared Extraction Instructions
              ↓
Prompt Cache
              ↓
Thousands of Independent Documents
              ↓
Batch Inference
              ↓
Structured Outputs
```

Anthropic's Message Batches documentation describes support for combining prompt caching with batch pricing discounts. Cache reuse is workload-dependent and should be verified from actual usage records. [Claude Platform](https://platform.claude.com/docs/en/build-with-claude/batch-processing?2f226f2c_page=1\&b7eea976_page=2\&utm_source=chatgpt.com)

This could be relevant to your judicial metadata extraction pipeline, where thousands of documents may share the same lengthy extraction instructions.

---

# Part J: Context and RAG Optimization

## 16.40 Reduce unnecessary input tokens

Suppose your application sends the following context for every request.

| Component | Tokens |
|---|---:|
| System prompt | 5,000 |
| Conversation history | 10,000 |
| Retrieved documents | 20,000 |
| Tool definitions | 5,000 |
| User question | 100 |
| **Total** | **40,100** |

An optimized implementation might look like:

| Component | Optimized tokens |
|---|---:|
| System prompt | 2,000 |
| Conversation summary | 1,500 |
| Relevant retrieved documents | 6,000 |
| Relevant tool definitions | 1,000 |
| User question | 100 |
| **Total** | **10,600** |

Token reduction:

\[
\frac{40100-10600}{40100}\times100
=73.57\%
\]

This does not automatically imply identical cost or latency savings, but substantially reduces the amount of input being supplied.

---

## 16.41 RAG retrieval optimization

Suppose a knowledge base contains 10 million document chunks.

The retriever returns 100 chunks, each containing approximately 500 tokens.

\[
100\times500=50000\text{ tokens}
\]

Not every chunk may be necessary.

### Optimized architecture

```text
User Query
     ↓
Metadata Filtering
     ↓
Hybrid Search
     ↓
Retrieve Candidate Chunks
     ↓
Rerank Candidates
     ↓
Remove Duplicate Evidence
     ↓
Select Context Within Token Budget
     ↓
LLM
```

### Optimization techniques

| Technique | Benefit |
|---|---|
| Metadata filtering | Restrict search scope |
| ANN indexing | Efficient vector search |
| Hybrid retrieval | Combine lexical and semantic evidence |
| Reranking | Improve relevance of top results |
| Deduplication | Remove repeated passages |
| Context compression | Reduce irrelevant content |
| Dynamic Top-K | Adapt retrieval depth to task |
| Retrieval caching | Reuse eligible search results |
| Query decomposition | Improve evidence coverage for complex queries |

### Important distinction

Reducing Top-K can lower costs but may also reduce recall.

For exhaustive document analysis, retrieving fewer chunks may cause critical information to be missed. Use evaluation datasets to determine appropriate retrieval configurations.

---

## 16.42 Dynamic Top-K retrieval

Instead of using a fixed number of retrieved chunks for every question:

```python
top_k = 20
```

Consider routing based on task requirements.

| Question | Illustrative retrieval strategy |
|---|---|
| Who is the lessor? | Small, focused retrieval |
| What is the rental amount? | Small, focused retrieval |
| Explain termination conditions | Larger clause-focused retrieval |
| Compare ten contracts | Per-document retrieval |
| Identify all contractual obligations | Exhaustive processing or validated comprehensive retrieval |

These are examples rather than universal Top-K recommendations.

For your Interact application, individual document comparison and overall multi-document analysis may require different retrieval strategies.

---

## 16.43 Reduce unnecessary output tokens

Longer outputs generally increase generation time and cost.

Instead of asking:

```text
Explain everything about this contract in maximum detail.
```

Specify the actual requirement:

```text
Extract the termination notice period.

Return:

{
    "value": integer,
    "unit": string,
    "supporting_clause": string
}
```

### Example

| Output format | Illustrative output tokens |
|---|---:|
| Verbose explanation | 1,200 |
| Structured JSON | 150 |
| Short table cell | 30 |

For document extraction workflows, structured output can improve consistency while significantly reducing unnecessary text generation.

Your `minimised_answer` and `authoritative_answer` design can be evaluated using this principle: generate and retain the information required for each presentation without unnecessarily duplicating content.

---

# Part K: Dynamic Model Routing

## 16.44 What is model routing?

Model routing selects an appropriate LLM according to the complexity, cost, latency and quality requirements of a task.

Not every request needs the most powerful model.

```text
User Request
      ↓
Task Classification
      ↓
Model Router
      │
      ├── Simple Task → Small Model
      │
      ├── Moderate Task → Medium Model
      │
      ├── Complex Task → Powerful Model
      │
      └── Deterministic Task → Python / SQL
```

### Examples

| Task | Suitable processing |
|---|---|
| Generate conversation title | Small model |
| Classify email category | Small model or classifier |
| Calculate revenue | SQL or Python |
| Extract invoice fields | Evaluated extraction model |
| Analyze a complex legal agreement | More capable model |
| Compare conflicting legal provisions | Strong reasoning model |
| Convert structured data to Excel | Python |

---

## 16.45 Cost-saving example

Suppose 100,000 tasks are processed monthly.

| Task category | Percentage | Cost per task |
|---|---:|---:|
| Simple | 60% | $0.005 |
| Moderate | 30% | $0.02 |
| Complex | 10% | $0.06 |

If every request uses the expensive model:

\[
100000\times0.06=\$6000
\]

With model routing:

| Category | Cost |
|---|---:|
| Simple tasks | $300 |
| Moderate tasks | $600 |
| Complex tasks | $600 |
| **Total** | **$1,500** |

Potential savings:

\[
\frac{6000-1500}{6000}\times100=75\%
\]

This hypothetical example assumes that the routing decisions are correct and each selected model meets the required quality threshold.

---

## 16.46 Cascading models

A model cascade initially uses an economical model and escalates difficult cases to a stronger model.

```text
User Request
      ↓
Small Model
      ↓
Output Validation
      ↓
Passed?
  /        \
Yes         No
 ↓           ↓
Return    Strong Model
Answer        ↓
          Validation
              ↓
          Final Answer
```

### Pseudocode

```python
async def execute_with_fallback(task):

    response = await call_small_model(task)

    if validate_response(response):

        return {
            "model": "small",
            "response": response
        }

    response = await call_large_model(task)

    if not validate_response(response):
        raise ValueError(
            "Response failed validation"
        )

    return {
        "model": "large",
        "response": response
    }
```

Validation might include schema checks, citation verification, deterministic numerical checks and calibrated evaluators.

Do not rely solely on the smaller model saying it is confident.

### Model routing vs fallback vs cascade

| Technique | Purpose |
|---|---|
| Routing | Select the appropriate model before execution |
| Fallback | Switch models following an execution failure |
| Cascade | Escalate when initial output fails quality requirements |

---

# Part L: Streaming Performance Optimization

## 16.47 Does streaming make an LLM faster?

Not necessarily.

Suppose a model requires ten seconds to generate an answer.

### Without streaming

```text
0 seconds ───────────── 10 seconds
                          ↓
                    Complete Answer
```

### With streaming

```text
0 sec     1 sec      4 sec      10 sec
            ↓          ↓           ↓
         First       Partial     Complete
         Token       Answer      Answer
```

The total generation time may remain approximately ten seconds.

However, the user can begin reading earlier.

Streaming improves **perceived latency and time to useful output**.

---

## 16.48 Streaming architectures

### Server-Sent Events (SSE)

SSE allows a server to continuously send events to a client over an HTTP connection.

```text
LLM
 ↓
FastAPI StreamingResponse
 ↓
SSE Events
 ↓
Frontend
```

SSE is particularly suitable for server-to-client text streaming.

### WebSockets

WebSockets provide bidirectional communication.

```text
Frontend ←────────→ Backend
```

They are useful when the client and server need continuous two-way communication.

### Redis Streams

Redis Streams can support event delivery and coordination between backend services.

```text
FastAPI LLM Service
        ↓
Redis Stream
        ↓
Django Streaming Service
        ↓
Frontend
```

| Technology | Primary purpose |
|---|---|
| SSE | Server-to-client HTTP event delivery |
| WebSocket | Bidirectional communication |
| Redis Streams | Backend event storage and distribution |
| StreamingResponse | FastAPI response streaming abstraction |

These technologies can be combined rather than treated as direct replacements.

---

## 16.49 Streaming optimization strategies

| Problem | Solution |
|---|---|
| Every individual token creates an event | Buffer small groups of tokens where appropriate |
| Excessive Redis writes | Coalesce small text deltas |
| Frontend re-renders too frequently | Batch UI state updates |
| Slow consumer | Apply bounded buffering and backpressure |
| Client disconnects | Cancel upstream work where possible |
| Long inactive connections | Use heartbeat events |
| Reverse proxy buffers output | Configure streaming-compatible proxy behavior |
| Incomplete responses | Persist partial results with correct status |
| Duplicate events after reconnect | Use event IDs and deduplication |

### Example

Suppose a model produces 5,000 output tokens.

Writing every token separately to Redis could create thousands of events.

Buffering approximately ten tokens per event could reduce this to around 500 events.

The trade-off is that excessive buffering may make streaming appear less responsive.

---

## 16.50 Cancellation

Cancellation is essential for cost and resource management.

```text
User clicks Stop
       ↓
Frontend sends cancellation request
       ↓
Backend locates active session
       ↓
Signal cancellation
       ↓
Close upstream stream / cancel task
       ↓
Persist partial response
       ↓
Release resources
```

### Python example

```python
import asyncio


async def stream_response(
    source_stream,
    cancel_event
):

    try:

        async for chunk in source_stream:

            if cancel_event.is_set():
                return

            yield chunk

    except asyncio.CancelledError:

        raise

    finally:

        await source_stream.aclose()
```

This assumes an asynchronous stream exposing `aclose()`.

Production cancellation must also account for requests blocked while waiting for the next chunk, distributed workers and provider-specific cancellation behavior.

Stopping frontend rendering alone does not necessarily stop upstream inference or billing.

---

# Part M: KV Cache and Inference Optimization

## 16.51 What is KV cache?

KV cache stands for **Key-Value Cache**.

During transformer generation, attention requires key and value representations for previous tokens.

Without caching, the model would repeatedly calculate historical key and value representations.

```text
Generate Token 1:
Process previous context

Generate Token 2:
Reuse historical KV representations

Generate Token 3:
Reuse historical KV representations
```

KV caching avoids much of this repeated computation.

### Important limitation

KV caching consumes memory, and its size generally grows with context length for conventional full-attention transformers.

---

## 16.52 KV cache memory calculation

For a conventional transformer using a full KV cache:

\[
KV\ Bytes =
2\times L\times H_{KV}\times D\times S\times B\times N
\]

Where:

| Symbol | Meaning |
|---|---|
| 2 | Keys and values |
| \(L\) | Number of model layers |
| \(H_{KV}\) | Number of KV attention heads |
| \(D\) | Head dimension |
| \(S\) | Cached sequence length |
| \(B\) | Bytes per cached value |
| \(N\) | Number of equally sized active sequences |

### Example

Assume:

```text
Layers: 32
KV heads: 8
Head dimension: 128
Context length: 8192
Precision: FP16 (2 bytes)
Sequences: 1
```

\[
KV=2\times32\times8\times128\times8192\times2
\]

\[
=1,073,741,824\ bytes
\]

Approximately **1 GiB**.

### Context length comparison

| Context length | Estimated KV cache |
|---|---:|
| 2,048 | 256 MiB |
| 4,096 | 512 MiB |
| 8,192 | 1 GiB |
| 16,384 | 2 GiB |
| 32,768 | 4 GiB |

These estimates apply to the specified hypothetical architecture. Other architectures, sliding-window attention and cache precision can change memory requirements.

This is particularly important for your OfflineLM project.

---

## 16.53 Multi-Head Attention vs MQA vs GQA

| Architecture | KV head arrangement | KV cache requirement |
|---|---|---|
| MHA | Each query head generally has corresponding KV heads | Higher |
| MQA | Query heads share one KV head | Lower |
| GQA | Groups of query heads share KV heads | Between MHA and MQA |

### Example

Assume a model has 32 query heads.

| Architecture | KV heads |
|---|---:|
| MHA | 32 |
| GQA | 8 |
| MQA | 1 |

With otherwise identical dimensions, GQA using eight KV heads requires one-quarter of the KV cache storage of MHA using 32 KV heads.

This can improve inference scalability by allowing more sequences or longer contexts within the available memory budget.

---

## 16.54 KV cache quantization

KV cache quantization stores cached attention representations using reduced numerical precision.

| Precision | Approximate bytes per value |
|---|---:|
| FP32 | 4 |
| FP16/BF16 | 2 |
| FP8/INT8 | 1 |
| 4-bit | 0.5 before overhead |

Suppose FP16 KV cache consumes 4 GiB.

An idealized 8-bit representation requires approximately 2 GiB before additional metadata and runtime overhead.

Potential benefits include reduced memory consumption, increased context capacity and greater serving concurrency.

Potential disadvantages include quantization error and hardware-dependent performance trade-offs.

### Weight quantization vs KV cache quantization

| Weight quantization | KV cache quantization |
|---|---|
| Compresses model parameters | Compresses cached attention representations |
| Primarily reduces model storage | Primarily reduces runtime context memory |
| Useful when loading large models | Useful for long contexts and concurrent sequences |

A 4-bit quantized model does not automatically imply that its KV cache also uses 4-bit precision.

---

# Part N: PagedAttention

## 16.55 What is PagedAttention?

PagedAttention is a technique for efficiently managing KV cache memory using blocks rather than requiring each request to reserve a large contiguous memory region.

It is closely associated with vLLM.

### Traditional allocation problem

Suppose three users request inference.

| User | Reserved context capacity | Actual usage |
|---|---:|---:|
| A | 8,192 tokens | 500 tokens |
| B | 8,192 tokens | 1,000 tokens |
| C | 8,192 tokens | 2,000 tokens |

A naive allocation strategy might reserve much more memory than necessary.

### PagedAttention approach

```text
Physical KV Memory Blocks:

[B1] [B2] [B3] [B4] [B5] [B6]

Request A → B1
Request B → B2, B4
Request C → B3, B5, B6
```

Logical sequence blocks can map to non-contiguous physical memory blocks.

### Layman's analogy

Think about operating-system virtual memory.

Instead of allocating one large uninterrupted memory region for every process, the operating system can manage memory using pages.

PagedAttention applies a related block-management concept to attention cache storage.

### Benefits

- Reduces memory fragmentation.
- Allows more flexible memory allocation.
- Supports more efficient sharing of eligible cache blocks.
- Improves serving capacity when KV memory is a bottleneck.

vLLM combines efficient KV memory management with scheduling and other inference optimizations. [docs.vllm.ai](https://docs.vllm.ai/en/v0.6.2/?utm_source=chatgpt.com)

---

# Part O: Inference Batching

## 16.56 What is GPU batching?

GPU batching allows an inference engine to process multiple requests together, improving hardware utilization.

```text
Request A ──┐
Request B ──┼── Batch → GPU → Results
Request C ──┘
```

Instead of processing every request independently, the GPU can perform operations across multiple sequences.

---

## 16.57 Static batching

Static batching groups a fixed set of requests together.

```text
Batch:

Request A: 50 output tokens
Request B: 100 output tokens
Request C: 300 output tokens
```

In a naive static batching implementation, completed sequences may leave unused capacity while the longest request continues.

This can waste resources.

---

## 16.58 Continuous batching

Continuous batching allows the inference scheduler to admit new requests and remove completed requests during generation.

```text
Iteration 1:
A, B, C

Iteration 2:
A, B, C

A completes.

Iteration 3:
D, B, C

B completes.

Iteration 4:
D, E, C
```

Instead of waiting for the entire batch to finish, the scheduler continuously manages available execution slots.

### Static vs continuous batching

| Static batching | Continuous batching |
|---|---|
| Fixed group of requests | Dynamically changing group |
| Less flexible scheduling | Flexible request admission |
| Completed requests may leave idle capacity | Completed requests free capacity |
| Simpler implementation | More advanced scheduling |
| Suitable for controlled batches | Suitable for high-throughput LLM serving |

Continuous batching is an important optimization for serving many concurrent LLM requests efficiently.

---

## 16.59 Chunked prefill

A large prompt can monopolize GPU computation during prefill and delay existing requests that are decoding.

Chunked prefill divides large input processing into smaller portions that can be scheduled alongside other requests.

```text
Large Input Prompt
      ↓
Prefill Chunk 1
      ↓
Other Requests Decode
      ↓
Prefill Chunk 2
      ↓
Other Requests Decode
```

Potential benefits include improved scheduling fairness and better control of inter-token latency under mixed workloads.

The optimal configuration depends on hardware and workload characteristics.

---

# Part P: Speculative Decoding

## 16.60 What is speculative decoding?

Speculative decoding accelerates autoregressive generation by proposing several candidate tokens and verifying them using the target model.

A common implementation uses a smaller draft model.

### Traditional decoding

```text
Large Model → Token 1
Large Model → Token 2
Large Model → Token 3
Large Model → Token 4
```

The large model performs sequential generation steps.

### Speculative decoding

```text
Draft Model
    ↓
Predict several candidate tokens
    ↓
Target Model verifies candidates together
    ↓
Accept valid candidate prefix
    ↓
Correct rejected predictions
    ↓
Continue generation
```

### Example

The generated sentence begins:

```text
The company reported...
```

A draft model predicts:

```text
a significant increase in revenue
```

The target model verifies the proposed continuation.

If several proposed tokens are accepted, fewer sequential target-model decoding steps may be required.

### Benefits and limitations

| Benefits | Limitations |
|---|---|
| Can improve output generation speed | Requires additional proposal computation |
| Reduces sequential target-model steps | Depends on acceptance rate |
| Useful for some memory-bound workloads | May offer limited gains under heavy batching |
| Can preserve target distribution with correct algorithms | Implementation complexity |

vLLM documents speculative decoding as a technique particularly relevant to reducing inter-token latency in certain serving workloads. Its effectiveness depends on the selected method and workload. [docs.vllm.ai](https://docs.vllm.ai/en/latest/features/speculative_decoding/?utm_source=chatgpt.com)

---

## 16.61 Speculative decoding acceptance rate

Suppose a draft model proposes 100 candidate tokens across multiple verification steps.

The target model accepts 80.

\[
Acceptance\ Rate=\frac{80}{100}\times100=80\%
\]

Higher acceptance rates can improve the potential efficiency of speculative decoding.

However, acceptance rate alone does not establish speedup. Draft-model cost, target verification cost and scheduling overhead also matter.

---

# Part Q: FlashAttention and Attention Optimization

## 16.62 What is FlashAttention?

FlashAttention is an IO-aware attention computation approach designed to reduce costly data movement between different levels of GPU memory.

Standard attention implementations may materialize large intermediate attention matrices.

For a sequence of length \(n\), the attention matrix contains approximately:

\[
n^2
\]

elements per head.

FlashAttention uses tiled computation and efficient memory access to avoid materializing the entire attention matrix in high-bandwidth memory.

### Important distinction

FlashAttention improves the efficiency of computing attention.

It does not generally change full-attention computational complexity from quadratic to linear.

---

## 16.63 FlashAttention vs PagedAttention vs KV cache

| Technique | Primary optimization |
|---|---|
| FlashAttention | Efficient attention computation and memory movement |
| PagedAttention | Efficient KV cache memory allocation |
| KV cache | Avoid recomputing historical keys and values |
| KV quantization | Reduce cached representation size |
| Continuous batching | Improve request scheduling and GPU utilization |
| Speculative decoding | Reduce sequential target-model decoding steps |
| Prefix caching | Reuse computation across repeated input prefixes |

This comparison is worth memorizing because these terms are frequently confused.

---

# Part R: LLM Serving Infrastructure

## 16.64 Popular LLM inference engines

| Technology | Suitable use |
|---|---|
| llama.cpp | Local and resource-constrained model inference |
| vLLM | High-throughput model serving |
| TensorRT-LLM | NVIDIA GPU-optimized LLM inference |
| SGLang | Efficient model serving and structured generation workflows |
| Ollama | Convenient local model management and inference |
| Hugging Face Transformers | Flexible model experimentation and inference |
| ONNX Runtime | Optimized inference for supported exported models |

These tools serve different hardware environments and deployment objectives.

### For your two interview projects

| Project | Relevant approach |
|---|---|
| OfflineLM | llama.cpp or another resource-efficient local runtime |
| Enterprise AI reporting platform | Hosted inference API or scalable inference server |

---

## 16.65 What is vLLM?

vLLM is an inference and serving system designed to efficiently execute supported language models.

Its optimization capabilities include efficient KV memory management, request scheduling, prefix caching and speculative decoding. [docs.vllm.ai](https://docs.vllm.ai/en/v0.6.2/?utm_source=chatgpt.com)

### Typical architecture

```text
Client Applications
        ↓
Inference API
        ↓
Request Scheduler
        ↓
Continuous Batching
        ↓
Model Execution Engine
        ↓
KV Cache Manager
        ↓
GPU
```

### Example serving command

```bash
vllm serve \
    /path/to/model \
    --tensor-parallel-size 2 \
    --max-model-len 8192
```

This is an illustrative command for a compatible vLLM installation, model and two-GPU configuration.

Check supported arguments, dependencies and hardware compatibility for the installed version.

---

## 16.66 Tensor parallelism

Tensor parallelism divides individual model-layer computations across multiple GPUs.

```text
Model Layer
     │
     ├── GPU 1: Part of computation
     └── GPU 2: Part of computation
                  ↓
          Combined Result
```

It is useful when a model is too large to fit comfortably on one GPU or when distributing computations can improve performance.

However, communication between GPUs introduces overhead.

---

## 16.67 Pipeline parallelism

Pipeline parallelism assigns different groups of model layers to different GPUs.

```text
GPU 1
Layers 1–10
     ↓
GPU 2
Layers 11–20
     ↓
GPU 3
Layers 21–30
```

Each GPU processes its assigned portion of the model.

Pipeline utilization depends on scheduling and the number of active workloads.

---

## 16.68 Data parallelism

For inference serving, data parallelism commonly involves deploying multiple model replicas that process independent requests.

```text
                 Load Balancer
                       ↓
       ┌───────────────┼───────────────┐
       ↓               ↓               ↓
 Model Replica 1  Model Replica 2  Model Replica 3
       ↓               ↓               ↓
   Requests A      Requests B      Requests C
```

### Comparison

| Parallelism | What is distributed? |
|---|---|
| Tensor parallelism | Computation within model layers |
| Pipeline parallelism | Groups of model layers |
| Data parallelism | Independent input workloads across replicas |
| Expert parallelism | Experts in supported mixture-of-experts architectures |

### Interview question

**How would you serve a model that cannot fit on one GPU?**

I would evaluate weight quantization, tensor parallelism, pipeline parallelism and appropriate hardware configurations. If the objective is supporting more independent requests rather than fitting a larger model, additional model replicas may be more appropriate.

---

# Part S: Scaling LLM Applications

## 16.69 Vertical vs horizontal scaling

### Vertical scaling

Increase the resources of a single server.

```text
16 GB RAM → 64 GB RAM

One GPU → Larger GPU
```

### Horizontal scaling

Increase the number of servers or workers.

```text
One Worker
     ↓
Four Workers
     ↓
Ten Workers
```

| Vertical scaling | Horizontal scaling |
|---|---|
| More powerful individual machine | More machines or replicas |
| Simpler architecture | Requires workload distribution |
| Hardware capacity limits | Greater distributed-system complexity |
| Useful for fitting larger models | Useful for increasing throughput |

---

## 16.70 Load balancing

A load balancer distributes incoming requests across available application or inference servers.

```text
Incoming Requests
        ↓
Load Balancer
        │
        ├── AI Server 1
        ├── AI Server 2
        └── AI Server 3
```

### Common strategies

| Strategy | Explanation |
|---|---|
| Round robin | Distribute requests sequentially |
| Least connections | Prefer server with fewer active connections |
| Weighted routing | Allocate according to server capacity |
| Queue-aware routing | Consider pending workload |
| Token-aware routing | Consider estimated token processing requirements |
| Cache-aware routing | Prefer servers holding useful reusable prefixes |

For LLM inference, request count alone may be misleading.

One request containing 100,000 input tokens can consume substantially more resources than several short requests.

---

## 16.71 Autoscaling

Autoscaling dynamically changes the number of workers or replicas according to workload.

### Useful scaling signals

| Signal | Purpose |
|---|---|
| Queue depth | Detect increasing backlog |
| Queue waiting time | Detect insufficient capacity |
| GPU utilization | Measure accelerator activity |
| GPU memory utilization | Detect memory pressure |
| Active sequences | Measure concurrent workload |
| Token throughput | Measure inference capacity |
| P95 TTFT | Detect degraded responsiveness |
| Requests per second | Measure traffic volume |

CPU utilization alone is often insufficient for scaling GPU-based inference workloads.

---

## 16.72 Cold starts

A cold start occurs when a newly started service must initialize before it can process requests.

For LLM inference, this can include:

```text
Start Server
     ↓
Download / Locate Model
     ↓
Load Model Weights
     ↓
Initialize GPU Runtime
     ↓
Allocate KV Cache
     ↓
Warm Up Model
     ↓
Accept Requests
```

Large models can require substantial initialization time.

### Mitigation

Use preloaded model artifacts, minimum warm replicas, readiness probes, appropriate model placement and predictive scaling where justified.

---

# Part T: Large-Scale Document Processing

This section directly relates to your judicial data ingestion and analysis architecture.

## 16.73 Processing one million documents

Suppose you need to analyze 1 million judicial documents.

Assume:

| Parameter | Value |
|---|---:|
| Documents | 1,000,000 |
| Average input tokens | 4,000 |
| Average output tokens | 500 |
| Input price per million | $3 |
| Output price per million | $15 |

Total input tokens:

\[
1,000,000\times4,000=4\ billion
\]

Total output tokens:

\[
1,000,000\times500=500\ million
\]

### Estimated inference cost

| Component | Cost |
|---|---:|
| Input tokens | $12,000 |
| Output tokens | $7,500 |
| **Total** | **$19,500** |

If the selected model offers a 50% batch discount, under otherwise identical assumptions:

\[
\$9750
\]

This excludes OCR, embedding generation, S3 storage, networking, retries, validation and infrastructure costs.

---

## 16.74 Estimate processing duration

Assume your system can sustainably process 1,000 documents per minute.

\[
\frac{1000000}{1000}=1000\ minutes
\]

\[
=16.67\ hours
\]

However, your token quota must also support the workload.

At 4,500 tokens per document:

\[
1000\times4500=4,500,000\ tokens/minute
\]

If the provider allows only 900,000 combined tokens per minute:

\[
\frac{900000}{4500}=200\ documents/minute
\]

Processing duration becomes:

\[
\frac{1000000}{200}=5000\ minutes
\]

Approximately 83.33 hours under ideal sustained utilization.

Actual processing time also depends on failures, quota accounting, document length variability, batch scheduling and infrastructure capacity.

---

## 16.75 Why deduplication should happen before LLM processing

Suppose your dataset contains one million documents, including 200,000 duplicates.

Average processing cost:

```text
$0.02 per document
```

Without deduplication:

\[
1000000\times0.02=\$20000
\]

After deduplication:

\[
800000\times0.02=\$16000
\]

Savings:

\[
\$4000
\]

In addition to cost savings, deduplication improves processing throughput and reduces unnecessary indexing and storage.

Your proposed judicial pipeline already includes canonical document selection and metadata-based deduplication before Nemotron processing. This is a good architectural decision to explain in the interview as a cost and data-quality optimization.

---

## 16.76 Recommended high-volume processing architecture

```text
                 Raw S3 Documents
                         ↓
                Metadata Validation
                         ↓
                    Deduplication
                         ↓
                  Canonical Records
                         ↓
             Text Extraction / OCR
                         ↓
                 Token Estimation
                         ↓
                 Workload Routing
                         ↓
                   Task Queue
                         ↓
          ┌──────────────┼──────────────┐
          ↓              ↓              ↓
       Worker 1       Worker 2       Worker 3
          ↓              ↓              ↓
                  LLM Processing
                         ↓
                  JSON Validation
                         ↓
                Retry Failed Records
                         ↓
                PostgreSQL / S3
                         ↓
                 Search Indexing
                         ↓
               Monitoring Dashboard
```

### Optimization opportunities

| Pipeline stage | Optimization |
|---|---|
| Document ingestion | Concurrent authorized downloads |
| Deduplication | Hashes, canonical identifiers and normalized metadata |
| OCR | Process only documents requiring OCR |
| Text extraction | Cache extracted text |
| Model selection | Route tasks by complexity |
| LLM inference | Batch processing |
| Prompt construction | Reuse static prompt prefixes |
| Output generation | Concise structured output |
| Validation | Deterministic schema and business rules |
| Retry | Reprocess failed records only |
| Persistence | Bulk database operations |
| Indexing | Bulk search-engine ingestion |

---

# Part U: Performance Monitoring and Cost Dashboards

## 16.77 What should you monitor?

For a production LLM application, separate metrics into four categories.

| Category | Metrics |
|---|---|
| Quality | Accuracy, faithfulness, schema adherence |
| Performance | TTFT, TPOT, P95 latency, throughput |
| Cost | Input tokens, output tokens, cache cost, total cost |
| Reliability | Error rate, retry rate, timeout rate, task success |

---

## 16.78 Suggested LLM usage database model

```python
from django.db import models


class LLMUsageLog(models.Model):

    session_id = models.UUIDField(
        db_index=True
    )

    module = models.CharField(
        max_length=50
    )

    model_name = models.CharField(
        max_length=100
    )

    input_tokens = models.BigIntegerField(
        default=0
    )

    output_tokens = models.BigIntegerField(
        default=0
    )

    cache_read_tokens = models.BigIntegerField(
        default=0
    )

    cache_write_tokens = models.BigIntegerField(
        default=0
    )

    cost_usd = models.DecimalField(
        max_digits=18,
        decimal_places=8,
        default=0
    )

    ttft_ms = models.PositiveIntegerField(
        null=True
    )

    duration_ms = models.PositiveIntegerField()

    status = models.CharField(
        max_length=30
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True
    )
```

In production, include organization and user relationships, provider, pricing version, request identifiers, retries and relevant usage metadata.

The meaning of `input_tokens` should be explicitly defined so cached tokens are not accidentally counted twice.

---

## 16.79 Track usage by application module

This is particularly relevant to your existing Ask, Interact and Draft modules.

Illustrative monthly usage:

| Module | Requests | Input tokens | Output tokens | Cost |
|---|---:|---:|---:|---:|
| Ask | 50,000 | 100M | 30M | $750 |
| Interact | 20,000 | 200M | 40M | $1,200 |
| Draft | 10,000 | 30M | 20M | $390 |
| Mira | 30,000 | 20M | 10M | $210 |
| **Total** | **110,000** | **350M** | **100M** | **$2,550** |

This assumes the same illustrative $3 input and $15 output prices per million tokens and no caching discounts.

A monitoring dashboard should identify which application modules consume the most resources and whether their cost per successful task is improving.

---

## 16.80 PostgreSQL usage aggregation

```sql
SELECT
    module,
    DATE_TRUNC('day', created_at) AS day,
    COUNT(*) AS requests,
    SUM(input_tokens) AS input_tokens,
    SUM(output_tokens) AS output_tokens,
    SUM(cost_usd) AS total_cost,
    AVG(duration_ms) AS average_latency
FROM llm_usage_log
GROUP BY module, day
ORDER BY day DESC;
```

### Calculate P95 latency

```sql
SELECT
    module,

    PERCENTILE_CONT(0.95)
    WITHIN GROUP (
        ORDER BY duration_ms
    ) AS p95_latency

FROM llm_usage_log

GROUP BY module;
```

For reporting systems processing large amounts of usage data, consider incremental aggregations or appropriate analytical storage.

---

## 16.81 Cost dashboard features

| Dashboard section | Information |
|---|---|
| KPI cards | Total cost, tokens, requests, success rate |
| Usage trends | Hourly, daily, monthly and yearly consumption |
| Module analysis | Ask, Interact, Draft and other modules |
| Model analysis | Cost and performance per model |
| Customer analysis | Usage per authorized organization |
| Cache analytics | Cache hit rate and estimated savings |
| Batch analytics | Batch cost and completion performance |
| Performance monitoring | TTFT, TPOT and P95 latency |
| Failure analysis | Rate limits, retries and timeouts |
| Budget monitoring | Actual spending against configured budget |
| Optimization trends | Before-vs-after performance comparisons |

This is an excellent practical example combining LLM engineering, data analytics, dashboards and MIS reporting.

---

# Part V: Practical Performance Benchmarking

## 16.82 Benchmark asynchronous LLM requests

A simple benchmark can measure the impact of different concurrency settings.

```python
import asyncio
import time

import numpy as np


async def benchmark(
    documents,
    concurrency
):

    semaphore = asyncio.Semaphore(
        concurrency
    )

    async def execute(document):

        async with semaphore:

            started = time.perf_counter()

            try:

                await call_llm_async(
                    document
                )

                return {

                    "success": True,

                    "latency": (
                        time.perf_counter()
                        - started
                    )
                }

            except Exception:

                return {

                    "success": False,

                    "latency": (
                        time.perf_counter()
                        - started
                    )
                }

    start = time.perf_counter()

    results = await asyncio.gather(

        *[
            execute(document)
            for document in documents
        ]
    )

    elapsed = (
        time.perf_counter()
        - start
    )

    successful = [
        item
        for item in results
        if item["success"]
    ]

    latencies = [
        item["latency"]
        for item in successful
    ]

    return {

        "concurrency": concurrency,

        "total_duration": elapsed,

        "success_rate": (
            len(successful) / len(results)
            if results else 0
        ),

        "throughput": (
            len(successful) / elapsed
        ),

        "average_latency": (
            float(np.mean(latencies))
            if latencies else None
        ),

        "p95_latency": (
            float(np.percentile(latencies, 95))
            if latencies else None
        )
    }
```

Run experiments at different permitted concurrency levels.

```python
for concurrency in [1, 5, 10, 20]:

    result = await benchmark(
        documents,
        concurrency
    )

    print(result)
```

### Hypothetical benchmark results

| Concurrency | Throughput | P95 latency | Success rate |
|---:|---:|---:|---:|
| 1 | 0.2 req/sec | 5.2 sec | 100% |
| 5 | 0.95 req/sec | 5.8 sec | 100% |
| 10 | 1.8 req/sec | 6.5 sec | 100% |
| 20 | 2.1 req/sec | 12 sec | 94% |
| 50 | 1.7 req/sec | 25 sec | 78% |

Concurrency 10 may offer a better operational balance than concurrency 50.

The benchmark measures execution latency after semaphore admission; measure queue waiting separately to obtain complete request latency.

It should also incorporate provider rate limits, representative workloads and detailed error classification before being used for production capacity decisions.

---

# Part W: OfflineLM Performance Optimization

For your OfflineLM interview project, you should demonstrate both application-level optimization and local inference-level optimization.

## 16.83 Local inference optimization checklist

| Optimization | Purpose |
|---|---|
| Weight quantization | Reduce model memory requirement |
| GPU offloading | Use available accelerator capacity |
| Context budgeting | Prevent excessive KV memory consumption |
| KV cache quantization | Reduce long-context memory pressure |
| Conversation summarization | Reduce repeated prompt processing |
| Local embedding cache | Avoid repeated embedding computation |
| Model unloading | Release memory when switching models |
| Memory monitoring | Detect resource constraints |
| Thread configuration | Optimize CPU inference |
| Batch configuration | Improve prompt processing |
| Streaming | Improve user responsiveness |
| Cancellation | Stop unnecessary generation |
| Model compatibility checks | Prevent unsuitable model configurations |
| Local RAG | Avoid sending entire documents in every prompt |

---

## 16.84 Model memory estimation

A simplified estimate of model weight storage is:

\[
Weight\ Memory=
\frac{Parameters\times Bits\ per\ parameter}{8}
\]

For a hypothetical 7-billion-parameter model:

| Weight precision | Idealized weight storage |
|---|---:|
| FP32 | 28 GB |
| FP16 | 14 GB |
| INT8 | 7 GB |
| 4-bit | 3.5 GB |

Actual model file size and inference memory requirements can be higher because of quantization metadata, unquantized tensors, runtime buffers and other allocations.

### Total runtime memory

\[
Total\ Memory\approx Weights+KV\ Cache+Runtime\ Overhead
\]

Example:

| Component | Memory |
|---|---:|
| Quantized model | 4.5 GiB |
| KV cache | 1 GiB |
| Runtime overhead | 1 GiB |
| Total | 6.5 GiB |

The model file fitting into RAM does not guarantee that inference will run successfully.

---

## 16.85 Features you can demonstrate during the OfflineLM interview

| Feature | Engineering knowledge demonstrated |
|---|---|
| Live tokens-per-second counter | Decode performance |
| Time-to-first-token display | Prefill and responsiveness |
| RAM usage monitor | System resource management |
| VRAM usage monitor | Accelerator memory management |
| Model size estimation | Quantization fundamentals |
| Configurable context length | KV cache optimization |
| Model loading progress | Runtime lifecycle management |
| Stop generation button | Cancellation |
| Model benchmarking screen | Performance evaluation |
| CPU/GPU configuration | Hardware-aware inference |
| Automatic context trimming | Context engineering |

A performance dashboard inside OfflineLM would make the project much stronger than a basic local chat interface because you can demonstrate measurable engineering characteristics.

---

# Part X: Important Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is latency?** | Time required to complete an individual request. |
| **2. What is throughput?** | Amount of work completed per unit of time. |
| **3. What is TTFT?** | Time between submitting a request and receiving the first generated token. |
| **4. What is TPOT?** | Average time required to generate subsequent output tokens. |
| **5. What is TPS?** | Number of tokens processed or generated per second. |
| **6. What is RPM?** | Requests Per Minute, a common API rate-limit dimension. |
| **7. What is TPM?** | Tokens Per Minute, a limit on token processing within a time interval. |
| **8. What is the difference between concurrency and rate limiting?** | Concurrency limits simultaneous active requests; rate limiting controls submissions or token consumption over time. |
| **9. How do you handle HTTP 429 errors?** | Respect retry instructions, use bounded exponential backoff with jitter, coordinate rate limits and adjust request submission. |
| **10. How do you reduce LLM costs?** | Optimize input and output tokens, cache reusable information, route models, use batch processing and eliminate unnecessary inference. |
| **11. What is prompt caching?** | Reusing computation associated with previously processed input prefixes. |
| **12. What is semantic caching?** | Reusing eligible previous answers based on semantic similarity and appropriate metadata constraints. |
| **13. What is KV cache?** | Stored attention key and value representations that avoid repeated historical computation during generation. |
| **14. Does streaming reduce total latency?** | Not necessarily. It primarily improves time to visible output and perceived responsiveness. |
| **15. What is batch inference?** | Asynchronously processing a collection of independent model requests. |
| **16. What is continuous batching?** | Dynamically admitting and removing requests during inference to improve hardware utilization. |
| **17. What is PagedAttention?** | Block-based KV cache management that improves memory allocation efficiency. |
| **18. What is FlashAttention?** | An IO-aware approach for efficiently computing attention while reducing costly memory movement. |
| **19. What is speculative decoding?** | Proposing candidate tokens and verifying them with the target model to reduce sequential generation steps. |
| **20. What is model routing?** | Selecting an appropriate model according to task complexity, quality, cost and latency requirements. |
| **21. What is model cascading?** | Starting with a cheaper model and escalating when the result fails quality requirements. |
| **22. What is quantization?** | Representing model values using reduced numerical precision to reduce memory and potentially improve performance. |
| **23. What is tensor parallelism?** | Distributing computation within model layers across multiple devices. |
| **24. What is pipeline parallelism?** | Assigning different groups of model layers to different devices. |
| **25. What is tail latency?** | Latency experienced by the slowest portion of requests, commonly measured using P95 or P99. |
| **26. Why is average latency insufficient?** | It can hide a small but important proportion of very slow requests. |
| **27. How do you optimize RAG performance?** | Metadata filtering, efficient indexes, reranking, deduplication, caching and evaluated context budgeting. |
| **28. How do you scale LLM inference?** | Use appropriate model replicas, batching, distributed execution, parallelism, queues and workload-aware autoscaling. |
| **29. What is cost per successful task?** | Total execution cost divided by the number of correctly completed tasks. |
| **30. How do you verify that an optimization works?** | Compare quality, latency, throughput, memory, reliability and cost using representative benchmark workloads. |

---

# Part Y: Scenario-Based Interview Questions

## Scenario 1: Your company's monthly LLM cost is too high

**Interviewer:**

> Our LLM application costs $10,000 per month. How would you reduce this cost?

**Suggested answer:**

I would first break down costs by application module, model, input tokens, output tokens, retries and task type.

Then I would identify unnecessary inference, repeated prompts, oversized retrieval contexts and verbose outputs.

I would introduce prompt caching for repeated content, response caching where appropriate, model routing for simpler tasks and batch inference for non-interactive workloads.

Finally, I would compare the optimized system against a golden evaluation dataset to ensure that cost reductions do not materially affect accuracy or reliability.

---

## Scenario 2: Process one million documents efficiently

**Interviewer:**

> How would you design a system that extracts structured information from one million PDFs?

**Suggested answer:**

I would build a distributed ingestion pipeline with object storage, metadata normalization and deduplication before model inference.

Documents requiring OCR would be identified and processed separately. Extracted text would be stored for reuse.

I would estimate token consumption, route workloads according to document complexity and use batch inference for independent requests.

Outputs would undergo schema and business validation, while failed records would be selectively retried.

The system would monitor throughput, token usage, processing cost, queue depth and extraction accuracy.

---

## Scenario 3: Your chatbot takes 20 seconds to respond

I would first measure the latency of each component rather than immediately switching models.

```text
Authentication
      ↓
Query Processing
      ↓
Document Retrieval
      ↓
Reranking
      ↓
Prompt Construction
      ↓
LLM Prefill
      ↓
LLM Decode
      ↓
Response Streaming
```

If retrieval is slow, optimize indexes and filters.

If TTFT is high, investigate context size, queue waiting and prompt caching.

If decoding is slow, evaluate output length, model selection and serving infrastructure.

If the frontend appears slow, investigate buffering and rendering behavior.

---

## Scenario 4: Increasing concurrency makes the application slower

This can happen when provider rate limits, network connections, worker memory or downstream infrastructure become saturated.

I would benchmark different concurrency levels, introduce bounded queues, coordinate RPM and TPM limits and select an execution capacity that maximizes successful throughput rather than simply maximizing simultaneous requests.

---

## Scenario 5: Your local LLM crashes on a laptop with limited RAM

I would inspect model weight memory, KV cache requirements, runtime overhead and available system memory.

I would consider a smaller or more heavily quantized model, lower context length, conversation summarization and appropriate CPU/GPU offloading.

I would also monitor actual memory usage rather than relying exclusively on theoretical model-size calculations.

---

## Scenario 6: Your application repeatedly processes the same contract

I would cache the extracted document text, reuse document embeddings, cache eligible retrieval results and use prompt caching for repeated document prefixes.

For repeated equivalent questions, I would consider response caching with document versioning and permission-aware cache keys.

---

## Scenario 7: A cheaper model generates invalid JSON

I would introduce structured output constraints, schema validation and selective retry or fallback to a stronger model.

I would evaluate the total cost per successful extraction rather than comparing only raw token prices.

A cheaper model may become more expensive if it frequently fails or requires repeated correction.

---

# Part Z: Relating This Topic to Your Professional Experience

You already have practical exposure to several LLM optimization concepts.

| Your existing work | Optimization concept |
|---|---|
| Claude asynchronous streaming | Concurrent inference and perceived latency |
| Claude batch API | High-volume non-interactive processing |
| AWS Bedrock retrieval | Context reduction through RAG |
| Narrative chunking | Large-context management |
| Tabular tool calling | Structured extraction |
| `minimised_answer` | Output token efficiency |
| `batch_audit_log` | Batch execution monitoring |
| Redis Streams | Event-driven architecture |
| SSE | Streaming delivery |
| Cancellation APIs | Resource management |
| Judicial document deduplication | Avoid unnecessary inference |
| Selective OCR | Reduce preprocessing cost |
| Nemotron processing pipeline | Large-scale model inference |
| JSON parse error fixing | Failure recovery |
| LLM usage dashboards | Token and cost monitoring |
| OfflineLM | Local inference and hardware optimization |

### How to explain your experience in the interview

> In my current role, I have worked on LLM-powered document processing using asynchronous Python, Anthropic Claude, AWS Bedrock, Redis and FastAPI.
>
> My experience includes separating interactive and batch workloads, managing large document contexts, implementing streaming responses, tracking execution sessions and handling cancellation.
>
> For large-scale document processing, I understand the importance of deduplication before inference, selective OCR, token estimation, structured extraction and selective retries.
>
> My approach to optimization is to evaluate quality, cost, latency and throughput together. I would use prompt caching, model routing, context optimization, appropriate concurrency control and batch processing where supported.
>
> For local LLM applications, I also consider model quantization, KV cache memory requirements, hardware utilization and dynamic context budgeting.

Present additional optimizations as proposed improvements unless you have actually implemented and benchmarked them.

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| Latency | Time required to complete a request |
| Throughput | Work completed per unit time |
| TTFT | Time to First Token |
| TPOT | Time Per Output Token |
| TPS | Tokens Per Second |
| P50 | Median latency |
| P95 | 95th-percentile latency |
| P99 | 99th-percentile latency |
| Prefill | Process input context |
| Decode | Generate output tokens |
| RPM | Requests Per Minute |
| TPM | Tokens Per Minute |
| Concurrency | Simultaneously active requests |
| Semaphore | Restricts concurrent execution |
| Token bucket | Rate-limiting mechanism |
| Backpressure | Control excessive incoming workloads |
| Batch inference | Asynchronous collection of inference requests |
| Response caching | Reuse previously generated answers |
| Semantic caching | Reuse answers based on semantic relevance |
| Prompt caching | Reuse repeated input-prefix computation |
| KV cache | Stored attention keys and values |
| PagedAttention | Block-based KV cache management |
| FlashAttention | Efficient attention computation |
| Continuous batching | Dynamic inference request batching |
| Chunked prefill | Schedule large input processing in portions |
| Speculative decoding | Propose and verify multiple candidate tokens |
| Quantization | Reduce numerical precision |
| GQA | Grouped-Query Attention |
| MQA | Multi-Query Attention |
| Model routing | Select model according to task |
| Model cascade | Escalate to stronger model when necessary |
| Tensor parallelism | Split computation within model layers |
| Pipeline parallelism | Split groups of model layers |
| Data parallelism | Distribute independent workloads |
| Autoscaling | Dynamically adjust serving capacity |
| Cold start | Initialization delay before service readiness |
| Cache hit rate | Percentage of lookups served from cache |
| Cost per successful task | Cost normalized by correct task completion |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| LLM cost calculations | Very High |
| Input vs output token pricing | Very High |
| RPM and TPM | Very High |
| Asyncio and concurrency | Very High |
| Batch vs real-time inference | Very High |
| Prompt caching | Very High |
| Redis response caching | Very High |
| Model routing | Very High |
| Context optimization | Very High |
| TTFT, TPOT and TPS | Very High |
| Latency vs throughput | Very High |
| P95 and P99 latency | Very High |
| Large-scale document processing | Very High |
| KV cache | Very High |
| Quantization | Very High |
| Streaming and cancellation | Very High |
| Cost monitoring dashboards | Very High |
| Continuous batching | High |
| PagedAttention | High |
| FlashAttention | High |
| Speculative decoding | High |
| vLLM | High |
| Load balancing | High |
| Autoscaling | High |
| Tensor parallelism | Medium to High |
| Pipeline parallelism | Medium to High |
| Little's Law | Medium |

The pricing examples, performance benchmarks and capacity calculations in this lesson use hypothetical assumptions. The API examples have not been executed against live services here. Actual performance should be verified using your selected models, hardware and workloads.

---

## The most important takeaway

A production LLM optimization strategy operates at multiple levels.

```text
APPLICATION LEVEL
├── Eliminate unnecessary LLM calls
├── Optimize prompts and retrieval context
├── Cache eligible responses
├── Route tasks to appropriate models
└── Validate structured outputs

WORKLOAD LEVEL
├── Asynchronous execution
├── Concurrency control
├── Rate limiting
├── Batch processing
└── Retry management

INFERENCE LEVEL
├── Quantization
├── KV cache optimization
├── Continuous batching
├── PagedAttention
├── FlashAttention
└── Speculative decoding

INFRASTRUCTURE LEVEL
├── Load balancing
├── Autoscaling
├── GPU utilization
├── Distributed processing
└── Performance monitoring
```

**The goal is not the cheapest or fastest LLM application. The goal is the most efficient application that consistently meets business quality and reliability requirements.**

---

# Preparation Progress: 16/48 Topics (33.33%)

| Topic | Status |
|---|---|
| 1. AI, ML, Deep Learning and Generative AI | ✅ |
| 2. LLM Fundamentals and Internal Working | ✅ |
| 3. Tokens, Embeddings, Transformers and Attention | ✅ |
| 4. Prompt Engineering | ✅ |
| 5. Structured Output and Function Calling | ✅ |
| 6. Retrieval-Augmented Generation | ✅ |
| 7. AI Agents and Agentic AI | ✅ |
| 8. Single-Agent and Multi-Agent Systems | ✅ |
| 9. Agent Memory and Context Management | ✅ |
| 10. MCP, Agent Tools and Skills | ✅ |
| 11. AI Workflow Automation | ✅ |
| 12. AI-Powered Data Analysis | ✅ |
| 13. AI-Powered Automated Reporting | ✅ |
| 14. AI-Assisted Coding and Development | ✅ |
| 15. LLM Evaluation, Hallucinations and Guardrails | ✅ |
| 16. LLM Cost, Latency and Performance Optimization | ✅ |
| 17. Local LLMs, Quantization and Inference | Up next |

# Next: Topic 17 — Local LLMs, Quantization and Inference

This will be the final topic in our **AI and Automation phase**, and one of the most important topics for your OfflineLM project.

We will cover local inference, model architectures, model weights, GGUF, Safetensors, GGML, llama.cpp, Ollama, Hugging Face, FP32, FP16, BF16, INT8, INT4, GPTQ, AWQ, GGUF quantization formats, Q4_K_M vs Q5_K_M vs Q8_0, CPU vs GPU inference, CUDA, Metal, Vulkan, GPU offloading, RAM and VRAM estimation, model compatibility, local embeddings, offline RAG, model downloading, streaming, local inference servers, desktop application architecture and how to explain OfflineLM from end to end during your interview.

After that, we will begin **Phase 2: Python Development**, starting with core Python interview concepts.
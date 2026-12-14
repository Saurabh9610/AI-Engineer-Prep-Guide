# Topic 3: Tokens, Embeddings, Transformers and Attention

This topic is essential for understanding how LLMs work internally, how RAG systems retrieve relevant documents, and how to optimize LLM applications.

By the end of this topic, you should be able to explain the complete journey from a user's text input to an LLM-generated response, including the mathematics behind attention and vector similarity.

# Part A: Tokenization

## 3.1 What is a token?

An LLM cannot directly understand human language. It processes numerical representations of text.

A tokenizer breaks text into smaller units called **tokens** and assigns a numerical ID to each token.

For example:

```text
Input: Artificial Intelligence is powerful.

Tokens:
["Artificial", " Intelligence", " is", " powerful", "."]
```

Illustrative token IDs:

```python
[12045, 8923, 318, 5621, 13]
```

Actual token IDs and token boundaries depend on the tokenizer.

A token can represent a complete word, part of a word, punctuation, whitespace or other characters.

### Are tokens and words the same?

No.

| Text | Possible tokenization |
|---|---|
| Hello | Hello |
| Running | Run + ning |
| Unbelievable | Un + believ + able |
| AI-powered | AI + - + powered |
| 2026 | 202 + 6 |
| Python | Python |

For ordinary English text, one token is approximately four characters on average, although this varies significantly across languages, models and content types.

---

## 3.2 Why don't LLMs simply use words?

Suppose we create a vocabulary containing every possible English word.

We would need separate entries for:

```text
Develop
Developer
Developers
Developing
Development
Developments
Underdeveloped
```

This would result in a very large vocabulary and difficulties processing unfamiliar words.

Instead, subword tokenization allows the model to reuse smaller units.

```text
Develop + er
Develop + ers
Develop + ing
Develop + ment
```

This helps manage vocabulary size and represent words that were not individually present in the training vocabulary.

---

## 3.3 Types of tokenization

| Tokenization | How it works | Limitation |
|---|---|---|
| Character-level | Splits individual characters | Produces long sequences |
| Word-level | Splits complete words | Large vocabulary and unknown words |
| Subword-level | Splits words into reusable units | Token boundaries may be unintuitive |
| Byte-level | Represents text using bytes or byte-derived units | Some characters require multiple tokens |

Modern LLMs commonly use subword tokenization, often with byte-level representations or byte fallback.

---

## 3.4 Tokenization algorithms

### A. Byte Pair Encoding (BPE)

BPE builds a vocabulary by repeatedly merging frequently occurring adjacent units.

Suppose our training vocabulary contains:

```text
low
lower
lowest
```

Initially, consider each character separately.

```text
l o w
l o w e r
l o w e s t
```

The algorithm identifies frequently occurring pairs and merges them.

```text
Iteration 1: l + o → lo
Iteration 2: lo + w → low
Iteration 3: low + e → lowe
```

Eventually, the vocabulary might contain:

```text
low
lowe
r
st
```

The tokenizer can then use these learned units to represent words.

**Advantage:** Frequently occurring words or patterns can be represented using fewer tokens.

### B. WordPiece

WordPiece also builds reusable subword units, but its merge-selection strategy differs from BPE and considers how strongly units are associated.

It is commonly associated with BERT.

Example:

```text
unbelievable

["un", "##believ", "##able"]
```

The `##` indicates that the token continues an existing word in this style of tokenizer.

### C. Unigram Language Model

Unlike BPE, which builds larger units through merges, Unigram starts with a large candidate vocabulary and gradually removes less useful tokens.

It uses probabilities to determine an appropriate segmentation of the input.

### D. SentencePiece

SentencePiece is a tokenization library and framework that supports algorithms including BPE and Unigram.

It can process raw text without requiring conventional whitespace-based word splitting.

### Comparison

| Algorithm | Main concept |
|---|---|
| BPE | Merge frequently occurring adjacent units |
| WordPiece | Build statistically useful subwords |
| Unigram | Select probable segmentations from a vocabulary |
| SentencePiece | Framework for training and applying tokenizers |

---

## 3.5 Tokenization using Python

You can inspect tokenization using `tiktoken`.

```bash
pip install tiktoken
```

```python
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = "Artificial Intelligence automates business processes."

tokens = encoding.encode(text)

print("Token IDs:", tokens)
print("Token Count:", len(tokens))

for token in tokens:
    print(token, encoding.decode([token]))
```

To reconstruct the original text:

```python
decoded_text = encoding.decode(tokens)

print(decoded_text)
```

### Why is token counting important?

In production applications, token counting helps with:

- Estimating LLM API costs.
- Managing context windows.
- Preventing oversized requests.
- Splitting large documents.
- Optimizing prompts.
- Managing token usage limits.
- Selecting local models based on memory requirements.

Use the tokenizer corresponding to the target model whenever possible.

---

## 3.6 Token-based chunking

Suppose you have a document containing 100,000 tokens, but your processing pipeline works best with chunks of 1,000 tokens.

Instead of splitting based on characters, you can split based on tokens.

```python
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")


def chunk_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 100
) -> list[str]:

    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    tokens = encoding.encode(text)
    step = chunk_size - overlap

    chunks = []

    for start in range(0, len(tokens), step):

        end = start + chunk_size

        chunks.append(
            encoding.decode(tokens[start:end])
        )

        if end >= len(tokens):
            break

    return chunks
```

### Why do we need overlapping tokens?

Consider this document:

```text
The agreement shall commence on 1 January 2026
and remain valid for a period of 36 months.
```

Without overlap:

```text
Chunk 1:
The agreement shall commence on 1 January 2026

Chunk 2:
and remain valid for a period of 36 months.
```

Each chunk may lose part of the context.

With overlap:

```text
Chunk 1:
The agreement shall commence on 1 January 2026

Chunk 2:
commence on 1 January 2026 and remain valid
for a period of 36 months.
```

The second chunk preserves more context.

Overlap improves continuity but increases storage, processing and token consumption.

This is directly relevant to the large-document chunking and overlapping-token strategy you have implemented in your Interact module. 

---

# Part B: Embeddings and Vector Similarity

## 3.7 What is an embedding?

An embedding is a numerical vector representing information such as a word, sentence, document, image or other input.

The objective of a semantic embedding model is to represent inputs with similar meanings using vectors that are close to each other in the embedding space.

For example, consider these imaginary three-dimensional embeddings:

```python
king   = [0.91, 0.82, 0.12]
queen  = [0.89, 0.85, 0.15]

python = [0.12, 0.24, 0.93]
java   = [0.15, 0.21, 0.91]
```

The vectors for King and Queen are relatively similar.

The vectors for Python and Java are also relatively similar.

These numbers are illustrative. Real embeddings are learned by a model and commonly contain hundreds or thousands of dimensions.

## 3.8 Why do we need embeddings?

Suppose a user searches:

> How much money did the company earn last month?

A company document contains:

> The organization generated ₹50 lakh in revenue during November.

Traditional keyword matching may struggle because the sentences use different words.

An embedding-based search system can recognize that:

```text
Money earned ≈ Revenue
Company ≈ Organization
```

This enables **semantic search**, which retrieves information based on meaning rather than only exact keyword matches.

Resolving phrases such as "last month" to a specific date may require additional date-processing logic.

---

## 3.9 Token embeddings vs sentence embeddings

This distinction is frequently asked in interviews.

| Feature | Token Embeddings | Sentence/Document Embeddings |
|---|---|---|
| Represents | Individual tokens | Sentences, paragraphs or documents |
| Purpose | Internal neural network processing | Semantic search and similarity |
| Generated by | LLM embedding layer | Dedicated embedding model or pooling architecture |
| Common usage | Transformer processing | RAG, recommendation, clustering |
| Output | Multiple vectors for multiple tokens | Often one vector per input |

### Token embedding example

```text
Input: I love Python

I       → [0.12, 0.46, 0.78]
love    → [0.43, 0.98, 0.16]
Python  → [0.78, 0.24, 0.32]
```

### Sentence embedding example

```text
I love Python → [0.34, 0.56, 0.92, ...]
```

The sentence embedding attempts to represent the overall meaning of the sentence.

A regular LLM's internal token embeddings are not automatically suitable for high-quality semantic search.

---

## 3.10 What are embedding dimensions?

An embedding dimension refers to the number of numerical values in an embedding vector.

```python
embedding = [0.1, 0.5, 0.3, 0.8]

print(len(embedding))
```

Output:

```text
4
```

This is a four-dimensional vector.

Common embedding dimensions include:

| Dimensions | Raw memory per vector using float32 |
|---:|---:|
| 384 | 1,536 bytes |
| 768 | 3,072 bytes |
| 1,024 | 4,096 bytes |
| 1,536 | 6,144 bytes |
| 3,072 | 12,288 bytes |

### Storage calculation

Suppose you have one million documents, with one 1,536-dimensional float32 embedding per document.

```python
documents = 1_000_000
dimensions = 1536
bytes_per_dimension = 4

storage = documents * dimensions * bytes_per_dimension

print(storage / 10**9)
```

Output:

```text
6.144 GB
```

This is only raw vector storage. Vector indexes, metadata, replication and database overhead require additional storage.

### Do higher-dimensional embeddings always perform better?

No. Retrieval quality depends on training methodology, model architecture, domain suitability, training data and query characteristics.

Higher dimensions can provide greater representational capacity, but they also increase storage and computational requirements.

---

# 3.11 How do we compare embeddings?

Three commonly used similarity or distance measures are:

| Metric | Measures |
|---|---|
| Cosine similarity | Similarity in vector direction |
| Euclidean distance | Straight-line distance between vectors |
| Dot product | Vector alignment influenced by magnitude |

## A. Cosine Similarity

Cosine similarity measures the cosine of the angle between two vectors.

The formula is:

\[
\text{Cosine Similarity}(A,B)
=
\frac{A \cdot B}{\|A\|\|B\|}
\]

The value generally ranges from -1 to 1 for nonzero real vectors.

| Score | Mathematical interpretation |
|---:|---|
| 1 | Same direction |
| 0.9 | Strongly aligned |
| 0.5 | Moderately aligned |
| 0 | Orthogonal |
| -1 | Opposite directions |

Actual semantic relevance thresholds must be determined using the specific embedding model and dataset.

### Mathematical example

Consider:

\[
A=[1,2,3]
\]

\[
B=[2,4,6]
\]

Step 1: Calculate dot product.

\[
A \cdot B=(1\times2)+(2\times4)+(3\times6)=28
\]

Step 2: Calculate magnitudes.

\[
\|A\|=\sqrt{1^2+2^2+3^2}=\sqrt{14}
\]

\[
\|B\|=\sqrt{2^2+4^2+6^2}=\sqrt{56}
\]

Step 3: Calculate cosine similarity.

\[
\frac{28}{\sqrt{14}\sqrt{56}}=1
\]

Even though the vector values differ, they point in exactly the same direction.

### Python implementation

```python
import numpy as np


def cosine_similarity(a, b):

    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        raise ValueError("Similarity undefined for zero vectors")

    return np.dot(a, b) / denominator


a = [1, 2, 3]
b = [2, 4, 6]

print(cosine_similarity(a, b))
```

Output:

```text
1.0
```

---

## B. Euclidean Distance

Euclidean distance calculates the straight-line distance between two vectors.

\[
d(A,B)=\sqrt{\sum_{i=1}^{n}(A_i-B_i)^2}
\]

Example:

\[
A=[1,2]
\]

\[
B=[4,6]
\]

\[
d=\sqrt{(4-1)^2+(6-2)^2}=5
\]

Python:

```python
import numpy as np

a = np.array([1, 2])
b = np.array([4, 6])

distance = np.linalg.norm(a - b)

print(distance)
```

Output:

```text
5.0
```

Lower Euclidean distance indicates that vectors are closer.

---

## C. Dot Product

Dot product multiplies corresponding vector components and adds the results.

\[
A \cdot B=\sum_{i=1}^{n}A_iB_i
\]

Python:

```python
import numpy as np

a = [1, 2, 3]
b = [2, 4, 6]

print(np.dot(a, b))
```

Output:

```text
28
```

Unlike cosine similarity, dot product is influenced by vector magnitude.

### Comparison

| Metric | Higher or lower is closer? | Affected by magnitude? |
|---|---|---|
| Cosine similarity | Higher | No |
| Euclidean distance | Lower | Yes |
| Dot product | Higher alignment score | Yes |

**Important interview point:** For unit-normalized vectors, cosine similarity equals dot product, and Euclidean distance produces an equivalent similarity ranking.

---

# 3.12 Practical implementation: Semantic search

Imagine a company wants employees to search internal business reports using natural language.

Install the required libraries:

```bash
pip install sentence-transformers numpy
```

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "The company generated revenue of 50 lakh in November.",
    "Employee productivity increased by 15 percent.",
    "Operating expenses decreased by 10 percent.",
    "The marketing department hired five employees.",
    "Customer complaints increased during October."
]

document_embeddings = model.encode(
    documents,
    normalize_embeddings=True
)

query = "How much money did the company earn?"

query_embedding = model.encode(
    query,
    normalize_embeddings=True
)

scores = document_embeddings @ query_embedding

ranked_indices = scores.argsort()[::-1]

for idx in ranked_indices[:3]:

    print({
        "document": documents[idx],
        "similarity": round(float(scores[idx]), 4)
    })
```

### Expected behavior

The document discussing company revenue should be a strong match, even though the query does not explicitly contain the word "revenue".

### What happened internally?

```text
Business Documents
        ↓
Embedding Model
        ↓
Document Vectors
        ↓
User Query
        ↓
Same Embedding Model
        ↓
Query Vector
        ↓
Similarity Calculation
        ↓
Rank Relevant Documents
```

This is the fundamental retrieval mechanism behind many RAG applications.

---

# 3.13 What is a vector database?

A vector database is a system designed to store, index and search numerical vectors efficiently.

Suppose a company has 10 million document embeddings.

Comparing every vector against every user query can become computationally expensive.

Vector indexes help retrieve relevant vectors efficiently without necessarily comparing every stored vector.

### Common vector search technologies

| Technology | Description |
|---|---|
| FAISS | Vector similarity search library |
| Chroma | Embedding-oriented database |
| Qdrant | Vector database |
| Milvus | Vector database designed for large-scale search |
| Weaviate | Vector database with search capabilities |
| Pinecone | Managed vector database service |
| pgvector | PostgreSQL extension for vector search |
| OpenSearch | Search engine supporting vector and hybrid search |

## 3.14 Exact Search vs Approximate Nearest Neighbor

### Exact nearest-neighbor search

Compares a query against every candidate vector.

```text
Query → Compare all vectors → Return nearest vectors
```

Advantages include exact nearest-neighbor results under the chosen similarity metric.

The limitation is computational cost as the dataset grows.

### Approximate Nearest Neighbor (ANN)

Uses specialized indexes to identify likely nearest neighbors without exhaustively searching every vector.

```text
Query → Navigate vector index → Return likely nearest vectors
```

ANN trades some retrieval recall for improved performance.

### Common vector indexing algorithms

| Algorithm | Concept |
|---|---|
| Flat | Exhaustive vector comparison |
| HNSW | Hierarchical graph-based navigation |
| IVF | Groups vectors into clusters |
| PQ | Compresses vectors using product quantization |
| IVF-PQ | Combines clustered retrieval and vector compression |

### What is HNSW?

HNSW stands for **Hierarchical Navigable Small World**.

Think of navigating a country using a road network.

```text
National Highways
        ↓
State Highways
        ↓
City Roads
        ↓
Local Streets
        ↓
Destination
```

Similarly, HNSW builds multiple layers of interconnected vectors.

Search begins in a sparse upper layer and gradually moves to more detailed lower layers to find nearby vectors.

It generally offers fast retrieval and strong recall, at the cost of additional index memory.

---

## 3.15 Semantic search vs keyword search vs hybrid search

Suppose a user searches:

> Find cases related to termination of employment under Section 25F.

| Search method | Strength | Weakness |
|---|---|---|
| Keyword search | Exact words, section numbers, identifiers | May miss paraphrased concepts |
| Semantic search | Meaning and conceptual similarity | May miss exact identifiers |
| Hybrid search | Combines keyword and semantic relevance | Additional implementation complexity |

### What is BM25?

BM25 is a keyword-ranking algorithm that calculates relevance using factors such as:

- Frequency of query terms in a document.
- Rarity of those terms across documents.
- Document length.
- Saturation of term frequency.

For legal documents, invoice numbers, employee IDs, statutory sections and product codes, keyword retrieval can be particularly important.

For your judicial document search and analysis use cases, hybrid search can combine conceptual understanding with exact legal references. 

### What is reranking?

Reranking takes initially retrieved candidates and applies a more sophisticated relevance model to reorder them.

```text
User Query
     ↓
Hybrid Search
     ↓
Retrieve Top 50 Candidates
     ↓
Reranker
     ↓
Select Top 5 Candidates
     ↓
Provide Context to LLM
```

A common reranker is a cross-encoder that processes the query and candidate document together.

| Bi-encoder | Cross-encoder |
|---|---|
| Encodes query and documents separately | Processes query and document together |
| Document embeddings can be precomputed | Usually requires computation for each query-document pair |
| Fast retrieval | Slower but potentially more accurate relevance scoring |
| Suitable for large-scale search | Suitable for reranking smaller candidate sets |

---

# Part C: Transformer Architecture

## 3.16 What is a Transformer?

A Transformer is a neural network architecture introduced in the 2017 research paper *Attention Is All You Need*.

It uses attention mechanisms to process relationships between tokens in a sequence.

Before Transformers, language-processing systems commonly relied on recurrent architectures such as RNNs and LSTMs.

### RNN vs Transformer

| Feature | RNN/LSTM | Transformer |
|---|---|---|
| Processing | Sequential | Parallelizable during training |
| Long-range dependencies | Can be challenging | Direct attention between tokens |
| Training scalability | Comparatively limited | Highly scalable |
| Main mechanism | Recurrent hidden states | Attention |
| Standard attention complexity | Not applicable | Quadratic with sequence length |

Standard autoregressive Transformer inference still generates output tokens sequentially.

---

## 3.17 Types of Transformer architecture

### A. Encoder-only architecture

Designed primarily for understanding input information.

Example: BERT.

```text
Input Text
     ↓
Encoder Layers
     ↓
Contextual Representations
     ↓
Classification / Extraction
```

Common applications include sentiment analysis, document classification, named entity recognition and embedding generation.

### B. Decoder-only architecture

Designed primarily for autoregressive text generation.

Examples include GPT and Llama.

```text
Input Tokens
     ↓
Decoder Layers
     ↓
Predict Next Token
     ↓
Repeat
```

Common applications include chatbots, code generation, report generation and AI agents.

### C. Encoder-decoder architecture

Uses an encoder to process the input and a decoder to generate output.

Examples include T5 and BART.

```text
Input Text
     ↓
Encoder
     ↓
Encoded Representation
     ↓
Decoder
     ↓
Generated Output
```

Common applications include translation, summarization and text-to-text transformation.

### Comparison

| Architecture | Example | Primary purpose |
|---|---|---|
| Encoder-only | BERT | Understanding |
| Decoder-only | GPT, Llama | Generation |
| Encoder-decoder | T5, BART | Input-to-output transformation |

---

# 3.18 Complete Transformer architecture

A simplified decoder-only Transformer used in modern LLMs works as follows:

```text
Input Text
     ↓
Tokenizer
     ↓
Token IDs
     ↓
Token Embeddings
     ↓
Positional Information
     ↓
┌───────────────────────────────┐
│       Transformer Block       │
│                               │
│  Normalization                │
│       ↓                       │
│  Masked Multi-Head Attention  │
│       ↓                       │
│  Residual Connection          │
│       ↓                       │
│  Normalization                │
│       ↓                       │
│  Feed-Forward Network         │
│       ↓                       │
│  Residual Connection          │
└───────────────────────────────┘
     ↓
Repeat for Multiple Layers
     ↓
Final Normalization
     ↓
Linear Output Layer
     ↓
Logits
     ↓
Token Selection
     ↓
Generated Token
```

Exact normalization placement, positional methods and feed-forward architectures vary by model.

---

# Part D: Positional Encoding

## 3.19 Why do Transformers need positional information?

Consider these two sentences:

```text
The dog chased the cat.

The cat chased the dog.
```

Both sentences contain the same words, but their meanings differ because the word order is different.

Self-attention by itself does not provide sufficient explicit information about token positions.

Transformers incorporate positional information so that they can distinguish word order and relative positions.

### Simple conceptual example

```text
Token      Position

The           0
dog           1
chased        2
the           3
cat           4
```

Positional methods allow the model to account for these relationships.

### Common positional methods

| Method | Meaning |
|---|---|
| Sinusoidal encoding | Uses mathematical sine and cosine functions |
| Learned positional embeddings | Learns position vectors during training |
| Relative positional encoding | Represents distances between tokens |
| RoPE | Rotates query and key representations based on position |
| ALiBi | Adds distance-dependent biases to attention scores |

## 3.20 What is RoPE?

RoPE stands for **Rotary Positional Embedding**.

Instead of simply adding a position vector to the token embedding, RoPE applies position-dependent rotations to query and key representations.

The attention calculation can therefore incorporate information about relative token positions.

Conceptually:

```text
Token Representation
        ↓
Query and Key Projection
        ↓
Position-dependent Rotation
        ↓
Attention Calculation
```

RoPE is used in many modern LLM architectures.

It is also relevant to techniques for extending context windows, although changing positional scaling alone does not guarantee reliable long-context performance.

---

# Part E: Attention Mechanism

## 3.21 What is attention?

Attention allows a model to combine information from relevant tokens when constructing contextual representations.

Consider the sentence:

> The employee submitted the report because she had completed the analysis.

When processing the word **she**, the model may benefit from information associated with **employee**.

When processing the word **report**, it may benefit from information associated with **submitted** and **analysis**.

Attention assigns weights to token relationships and combines information accordingly.

### Layman's example

Imagine you are reading a 100-page annual business report and someone asks:

> What was the company's total revenue?

You naturally focus on the financial statements and revenue sections rather than giving every paragraph equal importance.

Attention provides a mathematical mechanism for weighted information selection within a model.

---

# 3.22 Query, Key and Value (Q, K, V)

These three concepts are central to Transformer attention.

Think of searching a database.

Suppose your requirement is:

```text
Find information about monthly sales.
```

| Component | Layman's meaning |
|---|---|
| Query (Q) | What information am I looking for? |
| Key (K) | What information might this item match? |
| Value (V) | What information can this item contribute? |

Consider the following analogy:

| Key | Value |
|---|---|
| Employee salary | ₹50,000 |
| Monthly revenue | ₹10 lakh |
| Operating expenses | ₹7 lakh |

Your query matches the monthly revenue key, making its associated value particularly relevant.

Actual neural attention uses learned vectors rather than literal database keys.

### Where do Q, K and V come from?

Given an input representation matrix \(X\):

\[
Q=XW_Q
\]

\[
K=XW_K
\]

\[
V=XW_V
\]

Here:

| Symbol | Meaning |
|---|---|
| \(X\) | Input token representations |
| \(W_Q\) | Learned query projection weights |
| \(W_K\) | Learned key projection weights |
| \(W_V\) | Learned value projection weights |

The model learns these projection weights during training.

---

# 3.23 Scaled Dot-Product Attention

This is one of the most important Transformer formulas to remember.

\[
\boxed{
Attention(Q,K,V)=
softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
}
\]

Let us understand every component.

| Component | Purpose |
|---|---|
| \(Q\) | Query vectors |
| \(K\) | Key vectors |
| \(K^T\) | Transpose of the key matrix |
| \(V\) | Value vectors |
| \(QK^T\) | Compatibility scores |
| \(d_k\) | Key/query vector dimension |
| \(\sqrt{d_k}\) | Scaling factor |
| Softmax | Converts scores into normalized weights |

## Step-by-step mathematical example

Suppose we have three tokens:

```text
I love Python
```

For one query, assume:

\[
Q=[1,0]
\]

Keys:

\[
K=
\begin{bmatrix}
1&0\\
0&1\\
1&1
\end{bmatrix}
\]

Values:

\[
V=
\begin{bmatrix}
1&2\\
2&1\\
3&4
\end{bmatrix}
\]

### Step 1: Calculate attention scores

\[
QK^T=[1,0,1]
\]

### Step 2: Scale the scores

Since \(d_k=2\):

\[
\frac{QK^T}{\sqrt{2}}
=
[0.707,0,0.707]
\]

### Step 3: Apply softmax

The approximate result is:

\[
[0.401,0.198,0.401]
\]

These are attention weights.

Their sum is approximately 1.

### Step 4: Calculate the weighted sum of values

\[
Output =
0.401[1,2]
+
0.198[2,1]
+
0.401[3,4]
\]

\[
Output \approx [2.0,2.604]
\]

The output is a new contextual representation formed by combining the available value vectors.

---

## 3.24 Attention implementation from scratch using NumPy

```python
import numpy as np


def softmax(x, axis=-1):

    x = x - np.max(x, axis=axis, keepdims=True)

    exp_x = np.exp(x)

    return exp_x / np.sum(
        exp_x,
        axis=axis,
        keepdims=True
    )


def scaled_dot_product_attention(Q, K, V):

    d_k = K.shape[-1]

    scores = Q @ K.T

    scaled_scores = scores / np.sqrt(d_k)

    attention_weights = softmax(scaled_scores)

    output = attention_weights @ V

    return output, attention_weights


Q = np.array([
    [1, 0]
])

K = np.array([
    [1, 0],
    [0, 1],
    [1, 1]
])

V = np.array([
    [1, 2],
    [2, 1],
    [3, 4]
])

output, weights = scaled_dot_product_attention(Q, K, V)

print("Attention weights:", weights)
print("Output:", output)
```

Approximate output:

```text
Attention weights:
[[0.401 0.198 0.401]]

Output:
[[2.000 2.604]]
```

## 3.25 Why do we divide by the square root of the key dimension?

Without scaling, dot products can become large as vector dimensions increase.

Large scores can cause softmax to become overly concentrated around particular values.

For example:

```text
Scores: [100, 50, 20]

Softmax: Approximately [1, 0, 0]
```

This can result in poor gradient behavior during training.

Dividing by \(\sqrt{d_k}\) helps stabilize the distribution of attention scores.

## 3.26 What is softmax?

Softmax converts a set of numerical scores into nonnegative weights that sum to 1.

\[
softmax(x_i)=\frac{e^{x_i}}{\sum_j e^{x_j}}
\]

Example:

```python
import numpy as np

scores = np.array([2.0, 1.0, 0.1])

exp_scores = np.exp(scores - scores.max())

probabilities = exp_scores / exp_scores.sum()

print(probabilities)
```

Output:

```text
[0.6590, 0.2424, 0.0986]
```

Softmax is commonly used both in attention calculations and in converting output logits into token probability distributions.

---

# 3.27 Self-Attention vs Cross-Attention

## Self-Attention

Queries, keys and values are derived from the same input sequence.

```text
Input: The employee submitted the report.

Q → Input sequence
K → Input sequence
V → Input sequence
```

This allows tokens to incorporate information from other tokens in the same sequence.

## Cross-Attention

Queries come from one sequence, while keys and values come from another representation.

Example: English-to-French translation.

```text
English Input → Encoder → Keys and Values
                                ↓
French Decoder → Queries → Cross-Attention
```

### Comparison

| Self-Attention | Cross-Attention |
|---|---|
| Q, K, V from same sequence | Q from one source; K, V from another |
| Understands relationships within a sequence | Connects different sequences or modalities |
| Used throughout Transformer architectures | Common in encoder-decoder and multimodal architectures |

---

# 3.28 What is Multi-Head Attention?

A single attention operation may capture only certain kinds of relationships.

Multi-head attention allows the model to learn multiple attention projections in parallel.

For the sentence:

> The manager approved the employee's report yesterday.

Different heads might capture relationships involving grammatical structure, entities, actions or temporal information.

These are illustrative possibilities; individual attention heads do not necessarily have a fixed or easily interpretable role.

```text
Input Representation
         ↓
┌────────┬────────┬────────┬────────┐
│ Head 1 │ Head 2 │ Head 3 │ Head 4 │
└────────┴────────┴────────┴────────┘
         ↓
Concatenate Head Outputs
         ↓
Linear Projection
         ↓
Final Representation
```

### Mathematical representation

\[
MultiHead(Q,K,V)
=
Concat(head_1,\ldots,head_h)W_O
\]

Where each head uses its own learned query, key and value projections.

### Example

Suppose:

| Configuration | Value |
|---|---:|
| Model hidden dimension | 4,096 |
| Attention heads | 32 |
| Typical head dimension | 128 |

Calculation:

\[
4096/32=128
\]

Each head operates on projected representations with a dimension of 128 in this conventional configuration.

---

# 3.29 MHA vs MQA vs GQA

These are particularly important for LLM inference optimization and local model deployment.

## Multi-Head Attention (MHA)

Each query head has corresponding key and value heads.

```text
Q1 → K1, V1
Q2 → K2, V2
Q3 → K3, V3
Q4 → K4, V4
```

This provides separate key-value representations but requires a larger KV cache.

## Multi-Query Attention (MQA)

All query heads share a single key head and a single value head.

```text
Q1 ──┐
Q2 ──┤
Q3 ──┼── Shared K, V
Q4 ──┘
```

This significantly reduces KV cache memory requirements.

## Grouped-Query Attention (GQA)

Groups of query heads share corresponding key-value heads.

```text
Q1 ──┐
Q2 ──┘── K1, V1

Q3 ──┐
Q4 ──┘── K2, V2
```

GQA offers a compromise between the flexibility of MHA and the memory efficiency of MQA.

### Comparison

| Feature | MHA | GQA | MQA |
|---|---|---|---|
| Query heads | Multiple | Multiple | Multiple |
| KV heads | One per query head | One per group | One shared |
| KV cache memory | Higher | Medium | Lower |
| Inference memory bandwidth | Higher | Reduced | Lower |
| Representational flexibility | Higher | Balanced | More constrained |

For example, consider a model with 32 query heads.

| Architecture | KV heads |
|---|---:|
| MHA | 32 |
| GQA | 8 |
| MQA | 1 |

All else being equal, GQA with eight KV heads requires approximately one-quarter of the KV cache memory compared with MHA using 32 KV heads.

---

# 3.30 What is causal masking?

During autoregressive language generation, the model must not access future tokens.

Consider:

```text
I love Python
```

When predicting the next token after "I", the model should not already see "love Python".

A causal attention mask prevents attention to future positions.

| Query token | I | love | Python |
|---|---:|---:|---:|
| I | Allowed | Blocked | Blocked |
| love | Allowed | Allowed | Blocked |
| Python | Allowed | Allowed | Allowed |

The mathematical mask is typically added to attention scores before applying softmax.

\[
Attention=
softmax\left(
\frac{QK^T}{\sqrt{d_k}}+M
\right)V
\]

Here, \(M\) contains zero for allowed positions and negative infinity, or an appropriate very negative value, for blocked positions.

### Bidirectional vs causal attention

| Bidirectional Attention | Causal Attention |
|---|---|
| Can access surrounding tokens | Can access current and previous tokens |
| Common in encoder models | Common in decoder-only models |
| Useful for contextual understanding | Useful for autoregressive generation |
| Example: BERT | Example: GPT |

---

# Part F: Other Transformer Components

## 3.31 Feed-Forward Network (FFN)

After attention combines contextual information, the feed-forward network applies nonlinear transformations to each token representation.

A simplified FFN is:

\[
FFN(x)=W_2\sigma(W_1x+b_1)+b_2
\]

Where \(\sigma\) represents an activation function.

Example architecture:

```text
Input: 4096 dimensions
          ↓
Linear Projection
          ↓
Intermediate: 16384 dimensions
          ↓
Activation Function
          ↓
Linear Projection
          ↓
Output: 4096 dimensions
```

### Attention vs FFN

| Attention | FFN |
|---|---|
| Combines information across token positions | Transforms each token representation independently |
| Captures contextual relationships | Learns nonlinear feature transformations |
| Operates across the sequence | Applies shared transformations per position |

Common activation functions and gated architectures include ReLU, GELU, SiLU and SwiGLU.

---

## 3.32 Residual connections

Residual connections add a layer's input to its transformed output.

\[
Output=x+F(x)
\]

Instead of:

```text
Input → Layer → Output
```

A residual connection works like:

```text
Input ──────────────┐
   ↓                │
Transformation      │
   ↓                │
   + ←──────────────┘
   ↓
Output
```

Residual connections help preserve information and improve gradient flow in deep neural networks.

---

## 3.33 Layer Normalization vs RMSNorm

Normalization helps stabilize numerical values and training behavior.

### Layer Normalization

Normalizes activations using their mean and variance.

\[
LayerNorm(x)=
\gamma\frac{x-\mu}{\sqrt{\sigma^2+\epsilon}}+\beta
\]

### RMSNorm

Uses root mean square normalization without explicitly subtracting the mean.

\[
RMSNorm(x)=
\gamma\frac{x}{\sqrt{mean(x^2)+\epsilon}}
\]

| LayerNorm | RMSNorm |
|---|---|
| Uses mean and variance | Uses root mean square |
| Centers and scales | Primarily scales |
| More normalization operations | Comparatively simpler |
| Common in traditional Transformers | Common in modern LLMs |

---

# Part G: Attention Performance and Optimization

## 3.34 Why is standard attention computationally expensive?

Suppose an input sequence contains \(n\) tokens.

Standard self-attention computes relationships between token pairs.

The attention score matrix has dimensions:

\[
n\times n
\]

For a fixed head dimension, the sequence-length complexity is approximately:

\[
O(n^2)
\]

| Input tokens | Attention score entries per head |
|---:|---:|
| 1,000 | 1 million |
| 10,000 | 100 million |
| 100,000 | 10 billion |
| 1,000,000 | 1 trillion |

A naïvely materialized attention matrix can consume enormous memory.

Optimized implementations do not necessarily store the entire matrix simultaneously.

This explains why efficiently processing very large documents is a major engineering challenge.

---

## 3.35 What is FlashAttention?

FlashAttention is an optimized algorithm for calculating exact attention while reducing expensive memory transfers between GPU memory and faster on-chip memory.

### Traditional attention

```text
Calculate QKᵀ
      ↓
Store Attention Matrix
      ↓
Apply Softmax
      ↓
Store Intermediate Results
      ↓
Multiply by V
```

### FlashAttention

```text
Divide Input into Blocks
          ↓
Load Blocks into Fast Memory
          ↓
Compute Attention Incrementally
          ↓
Combine Results
          ↓
Return Exact Attention Output
```

### Advantages

| Feature | Benefit |
|---|---|
| Tiling | Processes smaller blocks |
| Reduced memory transfers | Improves GPU efficiency |
| Avoids full matrix materialization | Reduces memory requirements |
| Kernel fusion | Reduces intermediate operations |

**Important interview point:** FlashAttention does not generally change dense attention's quadratic computational complexity into linear complexity. It primarily improves memory efficiency and execution performance.

---

## 3.36 Sliding Window Attention

Instead of allowing every token to attend to every previous token, sliding window attention restricts attention to a limited local window.

For a window of 4,096 tokens, each token directly attends only to a restricted set of nearby tokens.

```text
Full Attention:
Token → All Eligible Previous Tokens

Sliding Window:
Token → Recent 4096 Tokens
```

For fixed window size \(w\), attention computation scales approximately as:

\[
O(nw)
\]

This reduces computation and memory requirements, but direct access to distant tokens is restricted.

Some architectures combine local attention with global attention layers or other mechanisms to preserve long-range information.

### Other optimization techniques

| Technique | Purpose |
|---|---|
| FlashAttention | Efficient exact attention calculation |
| Sliding window | Restrict attention to local context |
| Sparse attention | Compute selected token relationships |
| Linear attention | Use alternative formulations to reduce sequence complexity |
| GQA | Reduce key-value heads |
| KV cache | Reuse previous key-value representations |
| PagedAttention | Manage KV cache memory efficiently |

---

# 3.37 KV Cache Memory Calculation

This is an excellent technical concept to demonstrate when discussing your OfflineLM project.

A simplified KV cache memory formula is:

\[
Memory =
2\times L\times H_{KV}\times D\times T\times B\times S
\]

Where:

| Symbol | Meaning |
|---|---|
| 2 | Keys and values |
| L | Number of Transformer layers |
| \(H_{KV}\) | Number of key-value heads |
| D | Head dimension |
| T | Cached sequence length |
| B | Batch size |
| S | Bytes per stored value |

Consider a hypothetical model:

```python
layers = 32
kv_heads = 8
head_dim = 128
context_length = 8192
batch_size = 1
bytes_per_value = 2

kv_cache_bytes = (
    2
    * layers
    * kv_heads
    * head_dim
    * context_length
    * batch_size
    * bytes_per_value
)

print(kv_cache_bytes / 1024**3)
```

Output:

```text
1.0 GiB
```

### Memory at different context lengths

Using the same hypothetical model configuration:

| Context length | KV cache memory |
|---:|---:|
| 4,096 | 512 MiB |
| 8,192 | 1 GiB |
| 16,384 | 2 GiB |
| 32,768 | 4 GiB |
| 65,536 | 8 GiB |
| 131,072 | 16 GiB |

These calculations assume full KV caching at 16-bit precision, a batch size of one and no additional cache overhead.

### Why is this important for OfflineLM?

Suppose a user has a laptop with 8 GB of RAM and downloads a quantized 7B model.

Even if model weights occupy approximately 4 GB, the application must also accommodate:

| Component | Illustrative memory |
|---|---:|
| Model weights | 4 GB |
| KV cache | 1 GB |
| Runtime overhead | 0.5 GB |
| Operating system and other applications | 3 GB |
| Total | 8.5 GB |

The system may experience swapping, poor performance or out-of-memory errors.

Therefore, a local LLM application should consider available RAM, model quantization, context length, batch size, GPU offloading and runtime overhead rather than relying only on model file size.

This would be a strong technical feature to discuss while presenting your OfflineLM project. 

---

# Part H: Interview Questions and Answers

## Q1. What is the difference between a token and an embedding?

A token is a discrete unit of text represented by a numerical ID. An embedding is a continuous numerical vector representing information associated with a token, sentence or other input.

## Q2. Why do we use embeddings in RAG?

Embeddings allow us to retrieve relevant documents based on semantic similarity, even when the user query and document use different words to express similar concepts.

## Q3. What is cosine similarity?

Cosine similarity measures the angle-based similarity between two nonzero vectors, independent of their magnitudes. It is commonly used to compare semantic embeddings.

## Q4. What happens if we change the embedding model in an existing vector database?

Generally, existing documents need to be re-embedded using the new model because different embedding models may produce incompatible vector spaces, even if their output dimensions are identical.

I would create a new index, migrate document embeddings, evaluate retrieval quality and switch traffic after validation.

## Q5. What are Q, K and V in a Transformer?

Queries represent what information a token seeks, keys represent how available tokens can match those queries, and values contain the information combined according to attention weights. All three are generated using learned projections.

## Q6. Explain the attention formula.

\[
Attention(Q,K,V)=
softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

We calculate query-key compatibility scores, scale them for numerical stability, normalize them using softmax, and calculate a weighted combination of value vectors.

## Q7. Why are Transformers better than RNNs for modern LLMs?

Transformers provide direct attention between token positions and support parallel processing during training. This makes them well suited for learning complex relationships and scaling to large datasets.

## Q8. Why do we use multiple attention heads?

Multiple attention heads allow the model to learn different projections and relationships within the same input sequence, providing richer contextual representations.

## Q9. What is the purpose of positional encoding?

Positional encoding provides information about token ordering or relative positions, allowing the model to distinguish sequences containing the same words in different orders.

## Q10. What is the difference between attention and KV cache?

Attention calculates contextual representations using queries, keys and values. KV caching is an inference optimization that stores previously computed key-value representations to avoid recalculating them.

## Q11. How would you optimize an LLM for a low-memory device?

I would choose an appropriately sized quantized model, limit context length, use efficient KV caching, configure batch sizes, use hardware acceleration where available and monitor memory consumption dynamically.

## Q12. What is the difference between MHA, MQA and GQA?

MHA uses separate key-value heads for each query head. MQA shares a single set of key-value heads across all query heads. GQA shares key-value heads within groups of query heads, balancing quality and memory efficiency.

## Q13. What is the difference between semantic search and attention?

| Semantic search | Attention |
|---|---|
| Retrieves relevant external information | Combines information within model representations |
| Works across stored documents | Works across token representations |
| Commonly uses document embeddings | Uses learned Q, K and V projections |
| Used in RAG pipelines | Used inside Transformers |

## Q14. Can embeddings be converted back into the original text?

Embeddings generally do not provide a guaranteed lossless reverse mapping to the original text. However, embedding inversion attacks can sometimes recover information about the original input, so embeddings should not be treated as automatically anonymous or privacy-safe.

## Q15. Does cosine similarity of 0.9 mean a document is 90% relevant?

No. A cosine similarity score is a mathematical similarity measure, not a calibrated probability of relevance.

Thresholds should be selected based on empirical evaluation of the embedding model and business dataset.

## Q16. What is the difference between retrieval top-K and LLM sampling top-K?

Retrieval top-K determines how many candidate documents or chunks are retrieved.

LLM sampling top-K limits next-token generation to the K highest-scoring candidate tokens.

They are entirely different concepts despite sharing a name.

---

# Part I: Business Scenario-Based Interview Questions

## Scenario 1: Employees cannot find relevant information in thousands of business reports.

**How would you solve this?**

I would build a semantic or hybrid document search system using the following architecture:

```text
PDF / Excel / Word Documents
              ↓
       Text Extraction
              ↓
     Cleaning and Chunking
              ↓
      Generate Embeddings
              ↓
 Store in Vector Search System
              ↓
      Employee Question
              ↓
    Keyword + Vector Search
              ↓
          Reranking
              ↓
       Relevant Results
              ↓
      LLM-Generated Answer
```

I would also implement document-level permissions, metadata filtering, citations and retrieval evaluation.

## Scenario 2: Your vector search is returning irrelevant documents.

I would investigate the following:

| Possible problem | Solution |
|---|---|
| Poor chunking | Improve semantic boundaries and chunk size |
| Wrong embedding model | Evaluate domain-suitable models |
| Missing exact keywords | Introduce hybrid search |
| Too many retrieved documents | Optimize retrieval top-K |
| Poor candidate ranking | Introduce reranking |
| Weak similarity threshold | Calibrate using labelled examples |
| Missing metadata filters | Filter by department, date or document type |
| Outdated embeddings | Re-index updated documents |
| Unclear queries | Apply query rewriting or clarification |

## Scenario 3: Your LLM is very slow when analyzing large reports.

I would first determine whether the bottleneck is retrieval, prefill, decoding, network latency or memory pressure.

Then I would consider document chunking, relevant-context retrieval, prompt caching, context compression, smaller models, efficient attention implementations and batch processing for non-interactive workloads.

## Scenario 4: A local AI application crashes when users increase the context window.

The likely issue could be increased KV cache memory or other runtime memory consumption.

I would calculate estimated memory requirements before loading the model, monitor available RAM and VRAM, dynamically restrict context length when necessary and provide users with compatible model recommendations.

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| Token | Discrete unit of input or output |
| Tokenizer | Converts text into token IDs |
| BPE | Repeatedly merges frequent adjacent units |
| WordPiece | Learns statistically useful subword units |
| Embedding | Continuous numerical representation |
| Vector dimensions | Number of values in a vector |
| Cosine similarity | Direction-based vector similarity |
| Euclidean distance | Straight-line distance between vectors |
| Dot product | Sum of corresponding component products |
| ANN | Approximate nearest-neighbor search |
| HNSW | Graph-based vector search index |
| BM25 | Keyword-based relevance ranking |
| Hybrid search | Combines lexical and semantic retrieval |
| Reranking | Reorders initially retrieved candidates |
| Bi-encoder | Encodes inputs independently |
| Cross-encoder | Processes query-document pairs jointly |
| Transformer | Attention-based neural network architecture |
| Query | What information is sought |
| Key | Representation used for matching |
| Value | Information combined by attention |
| Self-attention | Attention within the same sequence |
| Cross-attention | Attention between different representations |
| Multi-head attention | Multiple learned attention projections |
| MQA | Shared key-value heads |
| GQA | Grouped sharing of key-value heads |
| RoPE | Position-dependent rotation of queries and keys |
| Softmax | Converts scores into normalized weights |
| Causal mask | Prevents access to future tokens |
| FFN | Nonlinear per-token transformation |
| Residual connection | Adds input to transformed output |
| RMSNorm | Root mean square normalization |
| FlashAttention | Memory-efficient exact attention |
| Sliding window attention | Attention within a restricted local window |
| KV Cache | Stored key-value representations |

# What should you prioritize for this interview?

Considering the job responsibilities, you are more likely to be evaluated on practical AI implementation than on implementing a complete Transformer from scratch.

| Concept | Interview preparation priority |
|---|---|
| Token counting and context management | Very High |
| Embeddings and semantic search | Very High |
| Cosine similarity | Very High |
| Vector databases | High |
| Chunking and overlapping | Very High |
| Hybrid search and reranking | High |
| Transformer architecture | High |
| Q, K, V and self-attention | High |
| Attention mathematics | Medium |
| Positional encoding | Medium |
| KV cache and inference optimization | High |
| MHA, MQA and GQA | Medium |
| FlashAttention | Medium |
| FFN and normalization mathematics | Low to Medium |

Understand the mathematics, but spend more preparation time on explaining how you would use these concepts to solve actual business problems.

---

**Preparation progress: 3/48 topics (6.25%)**

Completed:

- ✅ Topic 1: AI, ML, Deep Learning and Generative AI
- ✅ Topic 2: LLM Fundamentals and Internal Working
- ✅ Topic 3: Tokens, Embeddings, Transformers and Attention

**Next: Topic 4 — Prompt Engineering**

We will cover zero-shot prompting, few-shot prompting, system prompts, role prompting, reasoning-oriented prompting, prompt templates, prompt chaining, prompt optimization, prompt injection, context engineering and practical production-grade prompts for business automation and data analysis.

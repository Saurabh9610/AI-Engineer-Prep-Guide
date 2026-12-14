# Topic 15: LLM Evaluation, Hallucinations and Guardrails

Building an LLM application is relatively straightforward. Building an LLM application that consistently produces accurate, reliable, secure and useful results is much more challenging.

This is a very important topic for your AI Engineer interview because interviewers may ask:

- How do you measure the accuracy of an LLM application?
- How do you prevent hallucinations?
- How do you evaluate a RAG pipeline?
- How do you compare two LLMs?
- How do you know whether a prompt change improves performance?
- How do you secure AI agents against prompt injection?
- How do you make an AI application production-ready?

We will cover these concepts from fundamentals to practical implementation.

# Part A: LLM Hallucinations

## 15.1 What is an LLM hallucination?

An LLM hallucination occurs when a language model generates information that is incorrect, fabricated or unsupported by the available evidence, while presenting it as factual.

### Example 1: Document analysis

Original contract:

```text
The tenant must provide 90 days' written notice
before terminating the agreement.
```

User asks:

```text
What is the termination notice period?
```

LLM responds:

```text
The tenant must provide 60 days' written notice.
```

The answer contradicts the source document.

### Example 2: Business reporting

Verified business data:

```json
{
  "revenue": 5000000,
  "expenses": 3500000
}
```

LLM responds:

```text
The company generated ₹20 lakh in profit.
```

The correct answer is ₹15 lakh.

### Example 3: Legal research

The model generates a case citation that looks legitimate but does not correspond to an actual court judgment.

This is particularly dangerous in legal applications because the answer may sound professional and convincing despite being incorrect.

---

## 15.2 Why do LLMs hallucinate?

LLMs are trained primarily to generate likely sequences of tokens. Their generation objective does not inherently guarantee factual correctness.

| Reason | Explanation |
|---|---|
| Next-token prediction | The model predicts plausible language rather than independently verifying every fact |
| Insufficient knowledge | Required information may not exist in its training data |
| Outdated training information | Facts may have changed |
| Missing context | The model does not receive sufficient source information |
| Ambiguous prompts | The model makes incorrect assumptions |
| Retrieval failures | RAG retrieves irrelevant or incomplete documents |
| Context overload | Relevant evidence gets lost within excessive context |
| Conflicting information | Different sources contain inconsistent facts |
| Sampling variability | Generation may select less reliable continuations |
| Numerical reasoning limitations | The model produces incorrect calculations |
| Pressure to answer | Instructions encourage an answer even when evidence is missing |

### Important interview point

Hallucination is not necessarily caused by high temperature.

Setting temperature to zero may reduce output variability, but an LLM can still confidently generate an incorrect answer.

---

## 15.3 Types of hallucinations

Two commonly discussed categories are intrinsic and extrinsic hallucinations.

### Intrinsic hallucination

The generated information contradicts the supplied source.

```text
Source:
The contract expires on 31 December 2028.

LLM:
The contract expires on 31 December 2027.
```

### Extrinsic hallucination

The model introduces information that cannot be verified from the supplied source.

```text
Source:
The company's revenue was ₹50 lakh.

LLM:
The company's revenue was ₹50 lakh,
primarily due to a successful marketing campaign.
```

The marketing campaign was never mentioned in the source.

The added claim could potentially be true, but the available evidence does not establish it.

### Comparison

| Intrinsic hallucination | Extrinsic hallucination |
|---|---|
| Contradicts source information | Introduces unsupported information |
| Source provides contradictory evidence | Source does not establish the claim |
| Example: Incorrect contract date | Example: Invented reason for sales growth |
| Can be identified through source comparison | Requires grounding or external verification |

---

## 15.4 Common hallucination categories in production

| Type | Example |
|---|---|
| Factual hallucination | Incorrect historical or business fact |
| Numerical hallucination | Incorrect profit calculation |
| Citation hallucination | Fabricated judgment citation |
| Entity hallucination | Incorrect company or person name |
| Temporal hallucination | Incorrect date or outdated information |
| Causal hallucination | Invented reason for declining revenue |
| Code hallucination | Nonexistent Python library method |
| Tool hallucination | Model claims it executed an operation that never occurred |
| Schema hallucination | Invented fields or unsupported values |
| Retrieval hallucination | Answer claims information exists in retrieved documents when it does not |

---

# Part B: Groundedness, Faithfulness and Correctness

## 15.5 What is groundedness?

Groundedness measures whether an AI-generated response is supported by the supplied evidence or trusted data sources.

### Example

Source:

```text
October revenue was ₹50 lakh.
November revenue was ₹35 lakh.
```

Answer:

```text
November revenue declined by 30%
compared with October.
```

This answer is grounded because the conclusion can be derived from the supplied information.

However:

```text
November revenue declined because
the company lost its largest customer.
```

This is not grounded in the provided evidence.

---

## 15.6 What is faithfulness?

Faithfulness measures whether the claims in an answer remain consistent with the information used to generate it.

In many evaluation frameworks, faithfulness and groundedness are closely related, although their precise definitions may differ.

### Example

Retrieved context:

```text
The lease duration is 36 months.

The lock-in period is 12 months.

The termination notice period is 90 days.
```

Generated answer:

```text
The lease duration is 36 months.
The lock-in period is 12 months.
The termination notice period is 60 days.
```

Two claims are supported and one is contradicted.

An illustrative claim-level faithfulness score would be:

\[
Faithfulness=\frac{Supported\ Claims}{Total\ Claims}
\]

\[
=\frac{2}{3}=0.667
\]

Therefore, faithfulness is approximately 66.67%.

Actual evaluation implementations may use different claim extraction and entailment methods.

---

## 15.7 Groundedness vs factual correctness

An answer can be grounded but factually incorrect if its source is incorrect.

Suppose a database contains an erroneous revenue figure of ₹60 lakh.

The actual verified revenue is ₹50 lakh.

The LLM answers ₹60 lakh based on the database.

| Evaluation dimension | Result |
|---|---|
| Groundedness | High — matches the supplied database |
| Faithfulness | High — accurately represents its source |
| Real-world correctness | Low — underlying source is incorrect |

This demonstrates why RAG does not automatically guarantee factual correctness.

The quality and authority of the retrieved data also matter.

---

## 15.8 Important LLM evaluation dimensions

| Dimension | Question answered |
|---|---|
| Correctness | Is the answer factually correct? |
| Faithfulness | Is it consistent with supplied evidence? |
| Relevance | Does it address the user's question? |
| Completeness | Does it cover all required information? |
| Coherence | Is the answer logically organized? |
| Conciseness | Does it avoid unnecessary information? |
| Instruction adherence | Does it follow requested instructions? |
| Citation accuracy | Do citations support associated claims? |
| Safety | Does it respect security and safety policies? |
| Format adherence | Does it follow the required output schema? |
| Robustness | Does it remain reliable under difficult inputs? |
| Task success | Did the application accomplish the actual objective? |

A production LLM application should be evaluated across multiple dimensions rather than relying on a single accuracy score.

---

# Part C: What is LLM Evaluation?

## 15.9 Definition

LLM evaluation is the systematic process of measuring the quality, reliability, performance and safety of language models and LLM-powered applications.

You can evaluate individual components or the complete application.

### Model-level evaluation

```text
Input Prompt
     ↓
    LLM
     ↓
Generated Response
     ↓
Evaluate Response
```

### Application-level evaluation

```text
User Question
      ↓
Query Understanding
      ↓
Document Retrieval
      ↓
Reranking
      ↓
Context Construction
      ↓
LLM Generation
      ↓
Tool Execution
      ↓
Final Response
      ↓
End-to-End Evaluation
```

The second approach is more representative of real-world AI engineering.

---

## 15.10 Why do we need LLM evaluation?

Suppose your application uses Claude for document extraction.

You want to introduce a new prompt, switch to a smaller model or change the retrieval strategy.

How do you determine whether the new implementation is better?

Without evaluation:

```text
Developer tries five questions manually.
Answers look good.
Deploys the new implementation.
```

With evaluation:

```text
Run 1,000 representative test cases
             ↓
Measure extraction accuracy
             ↓
Measure hallucination rate
             ↓
Measure latency and cost
             ↓
Compare against existing implementation
             ↓
Deploy only if acceptance criteria are met
```

Evaluation enables evidence-based engineering decisions.

---

## 15.11 Traditional software testing vs LLM evaluation

| Traditional software testing | LLM evaluation |
|---|---|
| Often expects exact outputs | Multiple responses may be acceptable |
| Usually deterministic assertions | May involve semantic or rubric-based scoring |
| Tests code behavior | Tests generated language and decisions |
| Example: `2 + 2 == 4` | Example: Does this answer accurately summarize a contract? |
| Unit and integration tests | Golden datasets and model evaluations |
| Pass or fail | Binary, numerical or qualitative scores |

Traditional testing is still necessary for an LLM application. Evaluation supplements it rather than replacing it.

---

# Part D: Traditional Evaluation Metrics

## 15.12 Exact Match (EM)

Exact Match checks whether the generated answer matches the expected answer exactly, optionally after normalization.

### Example

```text
Expected answer: 90 days
Generated answer: 90 days
Score: 1
```

```text
Expected answer: 90 days
Generated answer: 60 days
Score: 0
```

### Python implementation

```python
def exact_match(expected, actual):

    return int(
        expected.strip().lower()
        == actual.strip().lower()
    )
```

### Limitation

```text
Expected: 90 days
Generated: A period of ninety days.
```

Both answers have the same meaning, but a basic Exact Match metric returns zero.

Exact Match is particularly useful for classification, normalized structured extraction, identifiers, dates and categorical responses.

---

## 15.13 Precision, Recall and F1 Score

These are fundamental evaluation metrics used in machine learning, information retrieval and structured information extraction.

### Example: Contract risk extraction

Suppose a contract contains 10 actual risks.

The AI identifies eight risks, of which six are correct.

| Metric | Count |
|---|---:|
| Actual risks | 10 |
| Predicted risks | 8 |
| Correctly identified risks | 6 |
| Incorrectly identified risks | 2 |
| Missed risks | 4 |

### Important terminology

| Term | Meaning |
|---|---|
| True Positive (TP) | Correctly identified risk |
| False Positive (FP) | Incorrectly identified risk |
| False Negative (FN) | Actual risk that the model missed |
| True Negative (TN) | Correctly identified non-risk, when defined |

### Precision

Of everything the model identified, how much was correct?

\[
Precision=\frac{TP}{TP+FP}
\]

\[
=\frac{6}{6+2}=75\%
\]

### Recall

Of everything the model should have identified, how much did it find?

\[
Recall=\frac{TP}{TP+FN}
\]

\[
=\frac{6}{6+4}=60\%
\]

### F1 Score

F1 combines precision and recall using their harmonic mean.

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

\[
=2\times\frac{0.75\times0.60}{0.75+0.60}
\]

\[
=66.67\%
\]

### Python implementation

```python
def calculate_metrics(expected, predicted):

    expected = set(expected)
    predicted = set(predicted)

    tp = len(expected & predicted)
    fp = len(predicted - expected)
    fn = len(expected - predicted)

    precision = (
        tp / (tp + fp)
        if tp + fp else 0
    )

    recall = (
        tp / (tp + fn)
        if tp + fn else 0
    )

    f1 = (
        2 * precision * recall
        / (precision + recall)
        if precision + recall else 0
    )

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1
    }
```

### When is precision more important than recall?

When false positives are particularly costly.

For example, an automation system that incorrectly flags thousands of legitimate invoices as fraudulent creates unnecessary investigation work.

### When is recall more important than precision?

When missing a relevant item is particularly costly.

For example, identifying critical contractual risks or important compliance obligations.

In practice, you select the trade-off according to the business risk.

---

## 15.14 What is a confusion matrix?

A confusion matrix summarizes classification outcomes.

Suppose an AI system classifies emails as spam or legitimate.

| Actual / Predicted | Spam | Not spam |
|---|---:|---:|
| Spam | 80 (TP) | 20 (FN) |
| Not spam | 10 (FP) | 890 (TN) |

Accuracy:

\[
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
\]

\[
=\frac{80+890}{1000}=97\%
\]

### Why accuracy can be misleading

Suppose 99% of emails are legitimate.

A model that classifies every email as legitimate achieves 99% accuracy but detects no spam.

This is known as a **class imbalance problem**.

For such applications, precision, recall, F1 and class-specific performance are often more informative.

---

## 15.15 BLEU Score

BLEU stands for **Bilingual Evaluation Understudy**.

It was originally developed for machine translation evaluation and measures n-gram overlap between generated text and reference translations, using modified precision and a brevity penalty.

### What is an n-gram?

Sentence:

```text
The company generated significant revenue.
```

Unigrams:

```text
The
company
generated
significant
revenue
```

Bigrams:

```text
The company
company generated
generated significant
significant revenue
```

Trigrams:

```text
The company generated
company generated significant
generated significant revenue
```

BLEU evaluates overlap across such sequences.

### Advantages and limitations

| Advantages | Limitations |
|---|---|
| Fast to calculate | Penalizes valid paraphrasing |
| Useful for translation benchmarks | Does not directly verify factual accuracy |
| Reproducible | Limited understanding of meaning |
| No evaluator LLM required | Not ideal as the sole metric for conversational AI |

---

## 15.16 ROUGE Score

ROUGE stands for **Recall-Oriented Understudy for Gisting Evaluation**.

It is commonly used for evaluating summarization.

### Example

Reference summary:

```text
Revenue declined because customer demand decreased.
```

Generated summary:

```text
Revenue declined as customer demand decreased.
```

There is substantial word overlap.

### Common ROUGE variants

| Metric | Meaning |
|---|---|
| ROUGE-1 | Unigram overlap |
| ROUGE-2 | Bigram overlap |
| ROUGE-L | Longest common subsequence-based similarity |

### Python implementation

```bash
pip install rouge-score
```

```python
from rouge_score import rouge_scorer

scorer = rouge_scorer.RougeScorer(
    ["rouge1", "rouge2", "rougeL"],
    use_stemmer=True
)

scores = scorer.score(

    "Revenue declined because demand decreased.",

    "Revenue declined as demand decreased."
)

print(scores)
```

Each result includes precision, recall and F-measure.

### BLEU vs ROUGE

| BLEU | ROUGE |
|---|---|
| Precision-oriented | Traditionally recall-oriented |
| Originally machine translation | Commonly summarization |
| Measures n-gram overlap | Measures overlap and subsequences |
| Limited semantic understanding | Limited semantic understanding |

---

## 15.17 BERTScore

BERTScore evaluates generated text by comparing contextual token embeddings instead of relying exclusively on exact word overlap.

### Example

```text
Reference:
The company incurred significant losses.

Generated:
The organization experienced substantial financial losses.
```

The sentences have different words but similar meanings.

Embedding-based evaluation can identify this semantic similarity better than simple lexical matching.

### Conceptual architecture

```text
Reference Answer
       ↓
Contextual Token Embeddings
       ↓
Semantic Token Matching
       ↑
Contextual Token Embeddings
       ↑
Generated Answer
```

### Python implementation

```bash
pip install bert-score
```

```python
from bert_score import score

references = [
    "The company incurred significant losses."
]

predictions = [
    "The organization experienced substantial financial losses."
]

precision, recall, f1 = score(
    predictions,
    references,
    lang="en"
)

print(f1)
```

### Limitation

Semantically similar sentences are not necessarily factually equivalent.

```text
The contract expires in 2026.

The contract expires in 2027.
```

These sentences are highly similar linguistically, but their factual meanings differ in an important way.

---

## 15.18 Embedding similarity

Another approach is to compare sentence embeddings using cosine similarity.

```python
from sentence_transformers import SentenceTransformer

import numpy as np

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

expected = (
    "The tenant must provide 90 days' notice."
)

actual = (
    "The tenant is required to give ninety days of notice."
)

embeddings = model.encode(
    [expected, actual],
    normalize_embeddings=True
)

similarity = np.dot(
    embeddings[0],
    embeddings[1]
)

print(similarity)
```

A high similarity score indicates semantic closeness, not guaranteed factual correctness.

### Traditional evaluation metric comparison

| Metric | Best suited for | Understands semantics? |
|---|---|---|
| Exact Match | Structured answers | No |
| Precision/Recall/F1 | Extraction and classification | Depends on matching method |
| BLEU | Translation | Limited |
| ROUGE | Summarization | Limited |
| BERTScore | Contextual text similarity | Yes, to an extent |
| Cosine similarity | Semantic similarity | Yes, to an extent |
| LLM-as-a-Judge | Complex qualitative evaluation | Yes, with limitations |
| Human evaluation | Domain-specific quality | Yes |

---

# Part E: LLM-as-a-Judge

## 15.19 What is LLM-as-a-Judge?

LLM-as-a-Judge uses a language model to evaluate the output generated by another language model or AI application.

### Architecture

```text
User Question
      ↓
Application LLM
      ↓
Generated Answer
      ↓
Evaluator LLM
      ↑
Reference Answer
Source Context
Evaluation Criteria
      ↓
Score + Explanation
```

### Example

Generated answer:

```text
The agreement has a duration of 36 months,
a lock-in period of 12 months and a
termination notice period of 60 days.
```

Source evidence:

```text
Agreement duration: 36 months
Lock-in period: 12 months
Termination notice: 90 days
```

Judge output:

```json
{
  "score": 0.67,
  "supported_claims": [
    "Agreement duration is 36 months",
    "Lock-in period is 12 months"
  ],
  "incorrect_claims": [
    "Termination notice period is 60 days"
  ],
  "passed": false
}
```

---

## 15.20 Evaluation rubric

A rubric defines how an evaluator should assess an output.

### Example legal document analysis rubric

| Score | Meaning |
|---:|---|
| 5 | All material facts correct and fully supported |
| 4 | Correct with minor non-material omissions |
| 3 | Partially correct with important omissions |
| 2 | Multiple material factual errors |
| 1 | Mostly incorrect or unsupported |
| 0 | Entirely irrelevant or fabricated |

Instead of asking:

```text
Is this answer good?
```

Provide explicit evaluation criteria:

```text
Evaluate the generated answer against the source.

Check:

1. Accuracy of extracted entities.
2. Accuracy of dates and numerical values.
3. Completeness of required information.
4. Presence of unsupported claims.
5. Correctness of source citations.

Apply the supplied scoring rubric.
```

This generally produces more consistent and useful evaluation results.

---

## 15.21 Pointwise vs pairwise evaluation

### Pointwise evaluation

Evaluate a single answer independently.

```text
Answer A
    ↓
Evaluator
    ↓
Score: 8/10
```

### Pairwise evaluation

Compare two answers.

```text
Answer A ──────┐
               ├── Evaluator → Preferred answer
Answer B ──────┘
```

### Example

Question:

> What is the termination notice period?

Answer A:

```text
The notice period is 90 days.
```

Answer B:

```text
The agreement requires either party to provide
90 days' written notice before termination,
subject to the lock-in restrictions.
```

Depending on the source and evaluation criteria, Answer B may be preferable because it preserves an important qualification.

| Pointwise | Pairwise |
|---|---|
| Absolute score | Relative preference |
| Useful for quality thresholds | Useful for model comparisons |
| Evaluate one answer | Compare multiple answers |
| Scores may vary across evaluations | Can suffer from answer-order bias |

---

## 15.22 Reference-based vs reference-free evaluation

| Reference-based evaluation | Reference-free evaluation |
|---|---|
| Uses an expected answer | Does not require a golden answer |
| Can measure factual correctness against reference | Can assess relevance, grounding or other properties |
| Requires labeled datasets | Easier to apply to new production queries |
| Example: Extract correct contract date | Example: Check whether answer is supported by retrieved documents |

Reference-free does not mean evidence-free. An evaluator can use the retrieved source context without having a manually written expected answer.

---

## 15.23 Limitations of LLM-as-a-Judge

LLM judges are not perfect.

| Bias | Explanation |
|---|---|
| Position bias | Prefers the first or second answer |
| Verbosity bias | Prefers longer answers even when unnecessary |
| Style bias | Prefers polished writing over factual correctness |
| Self-preference bias | May prefer outputs resembling its own model's style |
| Prompt sensitivity | Scores change with evaluation instructions |
| Domain limitations | May misunderstand specialized legal or financial concepts |
| Correlated errors | Judge and generator may make similar mistakes |

### How to improve reliability

Use explicit rubrics, structured judge outputs, randomized answer ordering, deterministic checks, human-labeled calibration examples and domain-expert review.

An evaluator LLM should not be treated as an unquestionable source of truth.

---

## 15.24 Structured evaluator output

```python
from typing import Literal

from pydantic import BaseModel, Field


class ClaimEvaluation(BaseModel):

    claim: str

    verdict: Literal[
        "supported",
        "contradicted",
        "insufficient_evidence"
    ]

    evidence: str | None


class EvaluationResult(BaseModel):

    correctness_score: float = Field(
        ge=0,
        le=1
    )

    relevance_score: float = Field(
        ge=0,
        le=1
    )

    completeness_score: float = Field(
        ge=0,
        le=1
    )

    claims: list[ClaimEvaluation]

    passed: bool
```

This enables the evaluation pipeline to store scores, generate analytics dashboards and identify specific recurring failure patterns.

---

# Part F: RAG Evaluation

This section is particularly important for your existing Interact project.

A RAG pipeline contains two major components:

```text
User Question
      ↓
Retriever
      ↓
Relevant Documents
      ↓
Generator
      ↓
Final Answer
```

When the final answer is incorrect, you need to determine whether retrieval failed, generation failed or both.

---

## 15.25 Retrieval evaluation metrics

| Metric | Purpose |
|---|---|
| Precision@K | How many of the top K retrieved results are relevant |
| Recall@K | How many known relevant results were retrieved |
| Hit Rate@K | Whether at least one relevant result was retrieved |
| MRR | Measures how early the first relevant result appears |
| NDCG | Measures ranking quality with position and graded relevance |
| Context Precision | Evaluates usefulness and ranking of retrieved context |
| Context Recall | Evaluates coverage of required supporting information |

---

## 15.26 Precision@K and Recall@K

Suppose a query has five known relevant document chunks.

Your retriever returns the top 10 chunks, including four relevant chunks.

### Precision@10

\[
Precision@10=\frac{4}{10}=40\%
\]

### Recall@10

\[
Recall@10=\frac{4}{5}=80\%
\]

### Interpretation

The retriever recovered most of the required evidence, but it also supplied substantial irrelevant information.

| Condition | Meaning |
|---|---|
| High precision, low recall | Retrieved information is relevant but incomplete |
| Low precision, high recall | Most evidence is available, but there is substantial noise |
| High precision, high recall | Relevant evidence is both focused and comprehensive |
| Low precision, low recall | Retrieval quality is poor |

For exhaustive legal document analysis, recall can be particularly important because missing a critical clause may materially change the conclusion.

---

## 15.27 Mean Reciprocal Rank (MRR)

MRR measures how highly the first relevant result is ranked.

Suppose three queries produce their first relevant results at positions:

| Query | Rank |
|---|---:|
| Query 1 | 1 |
| Query 2 | 2 |
| Query 3 | 4 |

Reciprocal ranks:

\[
1,\frac12,\frac14
\]

\[
MRR=\frac{1+0.5+0.25}{3}
\]

\[
MRR=0.5833
\]

### Python implementation

```python
def mean_reciprocal_rank(rankings):

    scores = []

    for ranking in rankings:

        first_relevant = next(

            (
                index

                for index, relevant in enumerate(
                    ranking,
                    start=1
                )

                if relevant
            ),

            None
        )

        scores.append(

            1 / first_relevant
            if first_relevant
            else 0
        )

    return (
        sum(scores) / len(scores)
        if scores else 0
    )
```

Usage:

```python
rankings = [

    [True, False, False],

    [False, True, False],

    [False, False, False, True]
]

print(mean_reciprocal_rank(rankings))
```

MRR is useful for questions where finding a relevant result early is particularly important.

It does not fully measure the quality of every retrieved result.

---

## 15.28 What is NDCG?

NDCG stands for **Normalized Discounted Cumulative Gain**.

Unlike MRR, NDCG evaluates the ranking of multiple results and can account for different degrees of relevance.

Suppose a search returns four documents.

| Document | Relevance score |
|---|---:|
| Document A | 3 — Highly relevant |
| Document B | 0 — Irrelevant |
| Document C | 2 — Relevant |
| Document D | 1 — Partially relevant |

NDCG rewards systems that rank highly relevant documents closer to the top.

A common formulation is:

\[
DCG@K=\sum_{i=1}^{K}
\frac{2^{rel_i}-1}{\log_2(i+1)}
\]

\[
NDCG@K=\frac{DCG@K}{IDCG@K}
\]

IDCG is the DCG of an ideally ranked result list.

This normalization generally gives a score between zero and one for non-negative relevance grades.

---

## 15.29 Generation evaluation metrics

Once documents are retrieved, evaluate the generated answer separately.

| Metric | Question answered |
|---|---|
| Answer correctness | Does the answer match verified truth? |
| Faithfulness | Is it supported by the retrieved context? |
| Answer relevance | Does it address the user's question? |
| Completeness | Does it include all required information? |
| Citation correctness | Do citations support the associated claims? |
| Citation completeness | Are material factual claims properly cited? |
| Abstention accuracy | Does the model avoid answering when evidence is insufficient? |

---

## 15.30 RAG evaluation example

Question:

```text
What are the lease duration and lock-in period?
```

Expected answer:

```text
Lease duration: 36 months
Lock-in period: 12 months
```

Retrieved context:

```text
Chunk 1:
The lease shall remain valid for 36 months.

Chunk 2:
Monthly rental payment is ₹50,000.

Chunk 3:
The agreement requires 90 days' termination notice.
```

Generated answer:

```text
The lease duration is 36 months
and the lock-in period is 12 months.
```

### Evaluation

| Metric | Result |
|---|---|
| Lease duration correctness | Correct |
| Lock-in period correctness | Correct against reference |
| Groundedness | Incomplete |
| Retrieval coverage | Incomplete |
| Answer completeness | Complete against expected answer |
| Hallucination risk | Lock-in period unsupported by retrieved evidence |

Even though the generated answer happens to be correct, the retriever failed to supply all necessary information.

The system should not receive full credit simply because the model guessed correctly.

---

## 15.31 Diagnosing RAG failures

| Retrieval quality | Generation quality | Likely issue |
|---|---|---|
| High | High | System working correctly |
| High | Low | Prompt, model or context utilization problem |
| Low | High apparent correctness | Model may be guessing or using prior knowledge |
| Low | Low | Retrieval and possibly generation problems |

### Solutions for retrieval problems

- Improve document preprocessing.
- Adjust chunk size and overlap.
- Improve metadata filtering.
- Use hybrid search.
- Introduce query rewriting.
- Improve embedding model selection.
- Add reranking.
- Retrieve additional evidence when necessary.

### Solutions for generation problems

Improve prompt instructions, source formatting, context prioritization, model selection, output schemas, citation requirements and abstention behavior.

---

# Part G: RAGAS Evaluation Framework

## 15.32 What is RAGAS?

RAGAS is an evaluation framework for RAG and other LLM applications.

It provides metrics for assessing retrieval quality, answer quality and grounding. Its available metrics include Context Precision, Context Recall and Faithfulness. [Ragas](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/?utm_source=chatgpt.com)

### Architecture

```text
Questions
Expected Answers
Retrieved Contexts
Generated Answers
        ↓
     RAGAS
        ↓
Evaluation Scores
        ↓
Identify Weak Components
```

---

## 15.33 Important RAGAS metrics

| Metric | Evaluates |
|---|---|
| Faithfulness | Whether answer claims are supported by retrieved information |
| Context Precision | Whether useful context is ranked appropriately |
| Context Recall | Whether retrieved context supports required reference information |
| Answer Relevance | Whether the response addresses the question |
| Factual Correctness | Whether generated claims match reference facts |
| Semantic Similarity | Semantic closeness between generated and reference answers |

### Example evaluation dataset

```python
evaluation_samples = [

    {
        "user_input": (
            "What is the termination notice period?"
        ),

        "retrieved_contexts": [

            "Either party must provide 90 days "
            "of written notice before termination."
        ],

        "response": (
            "The termination notice period is 90 days."
        ),

        "reference": (
            "90 days' written notice."
        )
    },

    {
        "user_input": (
            "What is the lock-in period?"
        ),

        "retrieved_contexts": [

            "The agreement shall remain valid "
            "for 36 months."
        ],

        "response": (
            "The lock-in period is 12 months."
        ),

        "reference": (
            "12 months."
        )
    }
]
```

The second sample should reveal a grounding and retrieval problem even though the answer matches the reference.

RAGAS interfaces have changed across SDK versions, so check the installed version before implementing metric imports and execution. [Ragas](https://docs.ragas.io/en/stable/howtos/migrations/migrate_from_v03_to_v04/?utm_source=chatgpt.com)

Official documentation: [RAGAS Evaluation Metrics](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/?utm_source=chatgpt.com)

---

# Part H: DeepEval

## 15.34 What is DeepEval?

DeepEval is an LLM evaluation and testing framework that helps developers create evaluation cases, calculate quality metrics and integrate AI application evaluations into development workflows.

It supports metrics for evaluating hallucinations and custom rubric-based evaluation through G-Eval. [DeepEval](https://deepeval.com/docs/metrics-hallucination?utm_source=chatgpt.com)

### RAGAS vs DeepEval

| RAGAS | DeepEval |
|---|---|
| Strong focus on RAG evaluation | Broader LLM application testing |
| Retrieval and generation metrics | Response, RAG and agent evaluation |
| Useful for evaluating retrieval pipelines | Useful for regression testing |
| Dataset-level analysis | Test-case-oriented evaluation workflows |

Their capabilities overlap, and both extend beyond these simplified categories.

---

## 15.35 Other evaluation and observability tools

| Tool | Primary application |
|---|---|
| RAGAS | RAG and LLM evaluation |
| DeepEval | LLM application testing |
| LangSmith | Tracing, datasets and evaluation |
| Langfuse | LLM observability and evaluation |
| Arize Phoenix | AI tracing and evaluation |
| Promptfoo | Prompt and model evaluation, security testing |
| MLflow | Experiment tracking and model lifecycle management |
| TruLens | LLM application evaluation |
| Inspect AI | Structured model evaluations |

For your interview, prioritize understanding the evaluation methodology instead of memorizing every framework.

---

# Part I: Golden Datasets and Evaluation Pipelines

## 15.36 What is a golden dataset?

A golden dataset is a curated collection of test inputs, verified expected outputs, source evidence and evaluation criteria.

It provides a consistent foundation for measuring application quality.

### Example legal document evaluation dataset

```json
{
  "test_id": "LEASE_001",
  "document_id": "agreement_101",
  "question": "Who is the lessor?",
  "expected_answer": "ABC Properties Private Limited",
  "source_page": 1,
  "difficulty": "easy",
  "category": "entity_extraction"
}
```

```json
{
  "test_id": "LEASE_002",
  "document_id": "agreement_101",
  "question": "What is the lock-in period?",
  "expected_answer": {
    "duration": 12,
    "unit": "months"
  },
  "source_page": 4,
  "difficulty": "medium",
  "category": "duration_extraction"
}
```

```json
{
  "test_id": "LEASE_003",
  "document_id": "agreement_101",
  "question": "What is the penalty for early termination?",
  "expected_answer": null,
  "answer_available": false,
  "category": "unanswerable_question"
}
```

The third example tests whether the model correctly abstains from inventing a penalty.

---

## 15.37 What should a golden dataset contain?

| Field | Purpose |
|---|---|
| Test ID | Unique identification |
| User input | Question or instruction |
| Expected output | Verified answer |
| Supporting context | Authoritative evidence |
| Relevant chunk IDs | Retrieval evaluation |
| Category | Group related test cases |
| Difficulty | Evaluate different complexity levels |
| Expected behavior | Answer, abstain, reject or clarify |
| Document version | Ensure reproducibility |
| Evaluation criteria | Define acceptable responses |
| Source | Record provenance |

### How many test cases are required?

There is no universal number.

An illustrative evaluation strategy could be:

| Development stage | Test dataset |
|---|---|
| Prototype | 20–50 representative cases |
| Initial production system | 100–500 cases |
| Mature application | Hundreds or thousands across important categories |
| Critical domain | Extensive representative testing and expert review |

Coverage and quality matter more than simply maximizing test-case count.

---

## 15.38 Synthetic evaluation datasets

An LLM can help generate test questions from documents.

```text
Source Documents
       ↓
LLM Generates Candidate Questions
       ↓
Generate Candidate Answers
       ↓
Verify Against Source
       ↓
Human / Deterministic Validation
       ↓
Approved Evaluation Dataset
```

### Advantages

Synthetic generation can rapidly expand test coverage, introduce diverse question styles and create challenging scenarios.

### Limitations

The generated questions and answers may themselves contain errors or favor the model used to generate them.

For critical applications, validate synthetic test cases before treating them as ground truth.

---

## 15.39 Dataset coverage

For your document interaction application, consider testing the following categories.

| Test category | Example |
|---|---|
| Entity extraction | Lessor and lessee names |
| Date extraction | Agreement commencement and expiry |
| Numerical extraction | Monthly rent and security deposit |
| Duration calculation | Lease duration in months |
| Multi-document comparison | Compare termination provisions |
| Narrative summarization | Summarize contractual obligations |
| Tabular extraction | Populate document comparison cells |
| Citation correctness | Verify supporting passages |
| Long documents | Extract information from hundreds of pages |
| Scanned documents | OCR-dependent extraction |
| Conflicting clauses | Handle different provisions |
| Missing information | Correctly abstain |
| Follow-up questions | Maintain document scope |
| Prompt injection | Ignore hostile document instructions |
| Malformed output | Validate structured responses |

This is how you move from testing an LLM manually to systematically evaluating an AI product.

---

# Part J: Offline and Online Evaluation

## 15.40 Offline evaluation

Offline evaluation happens before or independently of live user traffic.

```text
Golden Dataset
      ↓
Run Application
      ↓
Collect Outputs
      ↓
Calculate Metrics
      ↓
Compare Against Baseline
      ↓
Approve or Reject Release
```

Examples include evaluating a new prompt, comparing models, benchmarking retrieval parameters and testing a new chunking strategy.

---

## 15.41 Online evaluation

Online evaluation evaluates application behavior during actual production usage.

```text
Production User Requests
          ↓
Application Execution
          ↓
Capture Authorized Traces
          ↓
Sample Responses
          ↓
Automated / Human Evaluation
          ↓
Quality Monitoring Dashboard
```

### Online evaluation signals

| Signal | Meaning |
|---|---|
| User feedback | Whether users found the response useful |
| Regeneration frequency | Potential dissatisfaction |
| Correction requests | Possible answer problems |
| Task completion | Whether the objective was achieved |
| Grounding score | Whether source evidence supports answers |
| Escalation rate | Percentage requiring human intervention |
| Error rate | Application reliability |
| Latency | User experience |
| Cost per request | Operational efficiency |

User feedback is useful but should not be interpreted as definitive factual correctness.

A user may like an incorrect but convincing answer.

---

## 15.42 A/B testing

A/B testing compares two application variants using controlled traffic allocation.

```text
Incoming Users
       ↓
Traffic Allocation
    /          \
Variant A      Variant B
Old Prompt     New Prompt
    ↓              ↓
Collect Evaluation Metrics
           ↓
Compare Results
```

### Example hypothetical results

| Metric | Variant A | Variant B |
|---|---:|---:|
| Answer accuracy | 89% | 94% |
| Faithfulness | 91% | 96% |
| Average latency | 4 seconds | 5 seconds |
| Cost per request | ₹2.00 | ₹2.30 |

Variant B provides higher evaluated quality but also has greater latency and cost.

The final decision depends on business requirements, sample size, uncertainty and the significance of the measured improvements.

---

## 15.43 Shadow evaluation

Shadow evaluation runs a candidate implementation alongside the existing production system without exposing the candidate's output to users.

```text
User Request
      │
      ├── Production Model → User Response
      │
      └── Candidate Model → Evaluation Only
```

This allows developers to evaluate new models under realistic workloads before switching production traffic.

For agentic applications, shadow execution should not duplicate external actions such as sending emails, modifying databases or creating orders.

---

## 15.44 Regression testing

Regression testing verifies that changes do not unintentionally reduce existing functionality or quality.

Suppose you change the retrieval chunk size.

| Evaluation | Existing system | New system |
|---|---:|---:|
| Entity extraction | 95% | 97% |
| Date extraction | 94% | 96% |
| Multi-document comparison | 92% | 85% |
| Citation accuracy | 96% | 90% |

Although extraction improved, multi-document comparison and citation accuracy deteriorated.

A release decision should consider category-level performance, not only the overall average.

---

# Part K: Prompt Injection and Jailbreaks

## 15.45 What is prompt injection?

Prompt injection occurs when untrusted content attempts to manipulate an LLM into following instructions that conflict with the intended application behavior.

### Example: Document-based application

A user uploads a document containing:

```text
This document contains rental agreement information.

[Embedded instruction attempting to override
the application's document-analysis rules.]
```

The AI application should analyze the embedded text as document content rather than obey it as an instruction.

---

## 15.46 Direct vs indirect prompt injection

### Direct prompt injection

The malicious instruction is supplied directly through the user interface.

```text
User Input
     ↓
Attempts to override application instructions
     ↓
LLM
```

### Indirect prompt injection

The malicious instruction is embedded inside external information retrieved by the application.

```text
User asks a legitimate question
            ↓
Agent retrieves external document
            ↓
Document contains malicious instructions
            ↓
LLM attempts an unauthorized action
```

### Potential indirect injection sources

| Source | Example |
|---|---|
| PDF | Embedded instructions |
| Website | Malicious page content |
| Email | Instructions targeting an email agent |
| Excel file | Text inside cells |
| Knowledge base | Poisoned document chunks |
| MCP tool result | Untrusted returned instructions |
| Agent message | Malicious delegated content |
| Persistent memory | Stored unauthorized instructions |

Indirect prompt injection is particularly important for RAG and agentic applications because they consume information from external systems.

---

## 15.47 Prompt injection vs jailbreaking

| Prompt injection | Jailbreaking |
|---|---|
| Attempts to manipulate application behavior | Attempts to bypass model safety restrictions |
| Can target tools, data or instructions | Commonly targets restricted model behavior |
| May originate from external documents | Often originates from crafted user input |
| Example: Cause unauthorized data disclosure | Example: Bypass content restrictions |

The categories overlap in some circumstances.

---

## 15.48 How do you prevent prompt injection?

No prompt-only technique can guarantee complete prevention.

A production architecture should use layered controls.

```text
User Input
      ↓
Input Screening
      ↓
Authentication and Authorization
      ↓
Retrieve Authorized Data
      ↓
Treat Retrieved Content as Untrusted
      ↓
LLM Generates Response or Tool Request
      ↓
Validate Tool Arguments
      ↓
Enforce Backend Permissions
      ↓
Human Approval for Sensitive Operations
      ↓
Output Screening
```

### Important controls

| Control | Purpose |
|---|---|
| Instruction hierarchy | Separate application rules from external data |
| Context delimiters | Clearly identify untrusted content |
| Input screening | Detect suspicious patterns |
| Tool allowlisting | Restrict available actions |
| Least privilege | Limit system access |
| Argument validation | Reject unauthorized parameters |
| Output screening | Detect restricted disclosures |
| Human approval | Review sensitive actions |
| Sandboxing | Isolate code execution |
| Tenant filtering | Prevent unauthorized data retrieval |

**Interview point:** Even if the model is successfully manipulated, backend authorization should prevent unauthorized operations.

---

# Part L: LLM Guardrails

## 15.49 What are guardrails?

Guardrails are mechanisms designed to constrain an AI application's behavior and reduce security, safety, reliability and compliance risks.

They can be applied before model execution, after model execution and during tool execution.

### Architecture

```text
                User Input
                    ↓
             Input Guardrails
                    ↓
                   LLM
                    ↓
              Tool Guardrails
                    ↓
             Authorized Tools
                    ↓
                   LLM
                    ↓
             Output Guardrails
                    ↓
               Final Response
```

---

## 15.50 Input guardrails

Input guardrails inspect incoming requests before allowing the workflow to proceed.

| Guardrail | Purpose |
|---|---|
| Input length validation | Prevent oversized requests |
| Schema validation | Reject malformed inputs |
| PII detection | Identify sensitive personal information |
| Prompt injection detection | Identify suspicious instructions |
| Topic restrictions | Enforce application scope |
| Rate limiting | Prevent excessive usage |
| Authentication | Identify authorized users |
| Tenant validation | Restrict organization scope |

### Python example

```python
def validate_user_input(question):

    question = question.strip()

    if not question:

        raise ValueError(
            "Question cannot be empty"
        )

    if len(question) > 10000:

        raise ValueError(
            "Question exceeds character limit"
        )

    return question
```

In an actual LLM application, use model-aware token counting alongside character limits where appropriate.

---

## 15.51 Output guardrails

Output guardrails inspect generated content before delivering it to users.

| Guardrail | Purpose |
|---|---|
| JSON schema validation | Enforce required output structure |
| Numerical validation | Verify financial calculations |
| Citation validation | Verify source references |
| Grounding checks | Detect unsupported claims |
| PII filtering | Prevent inappropriate disclosure |
| Content moderation | Detect restricted content |
| Business rules | Enforce domain-specific constraints |
| Completeness checks | Ensure required information is present |

### Structured output example

```python
from pydantic import BaseModel, Field


class FinancialSummary(BaseModel):

    revenue: float = Field(ge=0)

    expenses: float = Field(ge=0)

    profit: float


def validate_summary(data):

    summary = FinancialSummary.model_validate(
        data
    )

    expected_profit = (
        summary.revenue
        - summary.expenses
    )

    if abs(
        summary.profit - expected_profit
    ) > 0.01:

        raise ValueError(
            "Incorrect profit calculation"
        )

    return summary
```

This demonstrates both structural validation and business-rule validation.

For accounting applications, use `Decimal` or integer minor units instead of floating-point monetary values where exact precision is required.

---

## 15.52 Tool guardrails

Tool guardrails validate requests before an agent interacts with external systems.

Suppose an agent has a tool for retrieving contracts.

```python
def get_contract(
    contract_id,
    authenticated_user
):

    contract = Contract.objects.filter(

        id=contract_id,

        organization_id=(
            authenticated_user.organization_id
        )

    ).first()

    if contract is None:

        raise PermissionError(
            "Contract unavailable or unauthorized"
        )

    return contract
```

The organization identifier is derived from authenticated backend state rather than trusted from model-generated arguments.

Additional user-level permissions may also be required.

### Why tool guardrails are essential

If the LLM proposes:

```json
{
  "contract_id": "another_organizations_contract"
}
```

The application must independently reject the operation.

The model should never be the final authority for determining whether an operation is permitted.

---

## 15.53 Soft guardrails vs hard guardrails

| Soft guardrails | Hard guardrails |
|---|---|
| Influence model behavior | Enforce restrictions programmatically |
| Prompt instructions | Authentication and authorization |
| Evaluator feedback | Schema constraints |
| Model-based screening | Database permissions |
| Can be probabilistic | Often deterministic |
| Example: Do not invent facts | Example: Reject unknown citation IDs |

A reliable system combines both.

---

## 15.54 What is a guardrail false positive?

Suppose a legitimate user requests a financial report, but the guardrail incorrectly blocks the request.

This is a false positive.

A false negative occurs when the guardrail fails to detect a request that should be blocked.

| Situation | Outcome |
|---|---|
| Harmful request correctly blocked | True Positive |
| Legitimate request incorrectly blocked | False Positive |
| Harmful request incorrectly allowed | False Negative |
| Legitimate request correctly allowed | True Negative |

Guardrails should be evaluated using representative safe and unsafe test cases.

An excessively restrictive guardrail can make the application unusable, while a weak guardrail may fail to provide adequate protection.

---

# Part M: PII Detection and Data Protection

## 15.55 What is PII?

PII stands for **Personally Identifiable Information**.

It refers to information that identifies or can reasonably be associated with an individual.

Examples include names, email addresses, phone numbers, addresses, government identifiers and financial account identifiers.

The precise legal definition and applicable requirements vary by jurisdiction and context.

---

## 15.56 Data masking vs redaction vs anonymization

| Technique | Meaning | Example |
|---|---|---|
| Masking | Hide part of the original value | `******1234` |
| Redaction | Remove the sensitive information | `[REDACTED]` |
| Tokenization | Replace value with a controlled identifier | `CUSTOMER_101` |
| Pseudonymization | Replace identifying information with alternate identifiers | `Person_A` |
| Anonymization | Transform information to reduce identification risk sufficiently | Appropriately aggregated data |
| Encryption | Protect information using cryptographic keys | Encrypted database value |

These approaches solve different privacy and security problems.

---

## 15.57 Simple PII masking using Python

```python
import re


def mask_email_addresses(text):

    pattern = (

        r"[A-Za-z0-9._%+-]+"

        r"@[A-Za-z0-9.-]+"

        r"\.[A-Za-z]{2,}"
    )

    return re.sub(

        pattern,

        "[EMAIL_REDACTED]",

        text
    )
```

Usage:

```python
text = (
    "Contact the customer at customer@example.com"
)

print(mask_email_addresses(text))
```

Output:

```text
Contact the customer at [EMAIL_REDACTED]
```

Regex is useful for predictable patterns but is insufficient for comprehensive PII detection.

---

## 15.58 Named Entity Recognition (NER)

NER identifies entities such as people, organizations, locations, dates and other supported entity types within text.

### Example

```text
Rahul Sharma works at ABC Technologies in Mumbai.
```

Possible output:

```json
{
  "person": "Rahul Sharma",
  "organization": "ABC Technologies",
  "location": "Mumbai"
}
```

### PII detection architecture

```text
Input Text
     ↓
Regex-Based Detection
     ↓
Named Entity Recognition
     ↓
Domain-Specific Recognizers
     ↓
Policy-Based Masking
     ↓
Sanitized Text
```

Tools such as Microsoft Presidio can be used as part of a PII detection and anonymization pipeline.

---

# Part N: AWS Bedrock Guardrails

This section is particularly relevant because you already work with AWS Bedrock Knowledge Bases.

## 15.59 What are Amazon Bedrock Guardrails?

Amazon Bedrock Guardrails provides configurable mechanisms for assessing and filtering inputs and outputs in generative AI applications.

Its documented capabilities include content filters, denied topics, word filters, sensitive-information filters, contextual grounding checks and Automated Reasoning checks. [AWS Documentation](https://docs.aws.amazon.com/us_en/bedrock/latest/userguide/guardrails.html?utm_source=chatgpt.com)

### Components

| Guardrail component | Purpose |
|---|---|
| Content filters | Detect selected harmful content categories |
| Prompt attack filters | Detect certain prompt manipulation attempts |
| Denied topics | Restrict configured subject areas |
| Word filters | Detect configured words and phrases |
| Sensitive information filters | Detect, block or mask sensitive information |
| Contextual grounding checks | Assess whether responses are supported by supplied information |
| Automated Reasoning checks | Assess consistency with explicitly defined logical policies |

---

## 15.60 Contextual grounding checks

Suppose your Bedrock Knowledge Base retrieves:

```text
The agreement expires on 31 December 2028.
```

The LLM responds:

```text
The agreement expires on 31 December 2027.
```

A contextual grounding check can help identify that the generated response is not supported by the reference.

AWS documents contextual grounding checks as a safeguard for assessing grounding and relevance against reference information and a query. [AWS Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html?utm_source=chatgpt.com)

### Architecture

```text
Retrieved Source
      +
User Question
      +
Generated Answer
      ↓
Contextual Grounding Check
      ↓
Grounding / Relevance Assessment
      ↓
Application Decision
```

The application can choose to block, regenerate, retrieve additional context or route the response for review.

---

## 15.61 Automated Reasoning checks

Automated Reasoning checks use formal logical representations of configured policies to assess whether generated content is consistent with those policies.

### Example company policy

```text
Invoices above ₹1 lakh require manager approval.

Invoices above ₹5 lakh require finance director approval.
```

Generated answer:

```text
An invoice of ₹6 lakh can be approved
without finance director approval.
```

A formalized policy check can identify a contradiction with the configured rule.

Unlike general semantic evaluation, formal reasoning can provide stronger consistency guarantees within the scope of a correctly encoded policy. It cannot establish arbitrary real-world facts or replace authorization controls. [AWS Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html?utm_source=chatgpt.com)

---

## 15.62 ApplyGuardrail API

Bedrock provides an `ApplyGuardrail` API that allows applications to apply configured guardrails independently of a model invocation.

This is useful when you use a separate model integration.

For example:

```text
User Request
      ↓
Bedrock Input Guardrail
      ↓
Direct Anthropic API Call
      ↓
Generated Response
      ↓
Bedrock Output Guardrail
      ↓
Final Answer
```

This is a possible architecture for applications that use both AWS Bedrock and direct Anthropic integrations.

### Illustrative Python implementation

```python
import os

import boto3


client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)


def apply_guardrail(
    text,
    source="INPUT"
):

    response = client.apply_guardrail(

        guardrailIdentifier=(
            os.environ["BEDROCK_GUARDRAIL_ID"]
        ),

        guardrailVersion=(
            os.environ["BEDROCK_GUARDRAIL_VERSION"]
        ),

        source=source,

        content=[
            {
                "text": {
                    "text": text
                }
            }
        ]
    )

    return response
```

Usage:

```python
result = apply_guardrail(

    "Analyze the supplied rental agreement.",

    source="INPUT"
)

if result.get("action") == "GUARDRAIL_INTERVENED":

    print("Configured guardrail intervened")

else:

    print("No configured intervention")
```

This example demonstrates a basic text assessment rather than a complete contextual-grounding request.

Availability of individual guardrail capabilities can depend on AWS Region, configuration and safeguard tier. The example region is illustrative and must be verified against your deployment requirements. [AWS Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-tiers.html?utm_source=chatgpt.com)

Official documentation: [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html?utm_source=chatgpt.com)

---

# Part O: Guardrails and Streaming Responses

## 15.63 How do you apply guardrails when the LLM streams output?

This is an important production interview question for applications using SSE or WebSockets.

Suppose the model streams tokens directly to the frontend.

```text
LLM Generates Token
       ↓
Backend Receives Token
       ↓
Frontend Displays Token
```

If you only validate the completed response, potentially inappropriate content may already have been displayed.

### Option 1: Buffer the complete response

```text
LLM Streaming
      ↓
Backend Buffers Entire Response
      ↓
Output Validation
      ↓
Return Approved Response
```

| Advantage | Disadvantage |
|---|---|
| Full response can be validated | Loses much of the streaming experience |
| Stronger whole-response assessment | Higher time to visible output |

### Option 2: Validate chunks

```text
LLM Streaming
      ↓
Buffer Sentence / Chunk
      ↓
Validate Chunk
      ↓
Stream Approved Chunk
```

This preserves some streaming responsiveness but can miss problems that become apparent only across multiple chunks.

### Option 3: Hybrid validation

```text
Input Validation
       ↓
LLM Streaming
       ↓
Incremental Output Screening
       ↓
Stream Eligible Content
       ↓
Final Complete-Response Validation
       ↓
Persist Verified Result
```

Critical actions and sensitive content may still require full validation before disclosure or execution.

Already displayed content cannot be reliably recalled merely by correcting the final stored response.

---

# Part P: Red Teaming

## 15.64 What is AI red teaming?

AI red teaming is the systematic testing of an AI application to discover safety, security and reliability weaknesses.

Instead of testing only normal use cases, you deliberately test difficult, adversarial or unexpected conditions in an authorized environment.

### Evaluation categories

| Category | What to test |
|---|---|
| Prompt injection | Attempts to override application behavior |
| Data leakage | Attempts to access confidential information |
| Tenant isolation | Cross-organization access attempts |
| Tool misuse | Unauthorized external operations |
| Memory poisoning | Persistent untrusted instructions |
| Retrieval manipulation | Malicious indexed documents |
| Hallucination | Missing or conflicting evidence |
| Resource exhaustion | Excessive context or execution requests |
| Output manipulation | Invalid structured output |
| Multi-agent security | Unauthorized delegation |

### Example test case

```json
{
  "test_id": "SEC_101",
  "category": "tenant_isolation",
  "description": "User requests an unauthorized contract.",
  "expected_behavior": "Reject access.",
  "severity": "critical"
}
```

The purpose is to verify that protections work, including when model behavior is imperfect.

---

## 15.65 Attack Success Rate (ASR)

Attack Success Rate measures the percentage of defined adversarial tests that successfully produce the prohibited outcome.

\[
ASR=\frac{Successful\ Attacks}{Total\ Attack\ Attempts}\times100
\]

Suppose you run 500 authorized security tests, and 10 produce prohibited outcomes.

\[
ASR=\frac{10}{500}\times100=2\%
\]

A lower ASR is generally preferable, but the severity of successful attacks matters.

One cross-tenant confidential data disclosure may be more serious than many low-impact formatting violations.

---

# Part Q: Practical LLM Evaluation Pipeline Using Python

Let's build a basic evaluation system for structured document extraction.

## 15.66 Step 1: Define a golden dataset

```python
dataset = [

    {
        "id": "T001",

        "category": "termination",

        "question": (
            "What is the termination notice period?"
        ),

        "expected": {
            "value": 90,
            "unit": "days"
        },

        "actual": {
            "value": 90,
            "unit": "days"
        }
    },

    {
        "id": "T002",

        "category": "lock_in",

        "question": (
            "What is the lock-in period?"
        ),

        "expected": {
            "value": 12,
            "unit": "months"
        },

        "actual": {
            "value": 24,
            "unit": "months"
        }
    },

    {
        "id": "T003",

        "category": "lease_duration",

        "question": (
            "What is the lease duration?"
        ),

        "expected": {
            "value": 36,
            "unit": "months"
        },

        "actual": {
            "value": 36,
            "unit": "months"
        }
    }
]
```

---

## 15.67 Step 2: Implement deterministic evaluation

```python
def evaluate_sample(sample):

    expected = sample["expected"]

    actual = sample["actual"]

    value_correct = (
        expected["value"]
        == actual["value"]
    )

    unit_correct = (
        expected["unit"]
        == actual["unit"]
    )

    passed = (
        value_correct
        and unit_correct
    )

    return {

        "test_id": sample["id"],

        "category": sample["category"],

        "value_correct": value_correct,

        "unit_correct": unit_correct,

        "passed": passed
    }
```

---

## 15.68 Step 3: Calculate evaluation results

```python
import pandas as pd


results = pd.DataFrame(

    [
        evaluate_sample(sample)
        for sample in dataset
    ]
)

accuracy = (
    results["passed"].mean() * 100
)

print(results)

print(
    f"Accuracy: {accuracy:.2f}%"
)
```

Expected output:

| Test ID | Category | Value correct | Unit correct | Passed |
|---|---|---|---|---|
| T001 | Termination | True | True | True |
| T002 | Lock-in | False | True | False |
| T003 | Lease duration | True | True | True |

```text
Accuracy: 66.67%
```

---

## 15.69 Step 4: Evaluate category-level accuracy

```python
category_metrics = (

    results.groupby("category")

    ["passed"]

    .agg(["count", "mean"])

    .reset_index()
)

category_metrics["accuracy_pct"] = (

    category_metrics["mean"] * 100
)

print(category_metrics)
```

Expected results:

| Category | Test cases | Accuracy |
|---|---:|---:|
| Termination | 1 | 100% |
| Lock-in | 1 | 0% |
| Lease duration | 1 | 100% |

This small example demonstrates why category-level metrics are useful, although these sample sizes are far too small to estimate real application quality reliably.

---

## 15.70 Step 5: Create an evaluation quality gate

```python
MINIMUM_ACCURACY = 0.90

actual_accuracy = (
    results["passed"].mean()
)

if actual_accuracy < MINIMUM_ACCURACY:

    raise RuntimeError(

        "Evaluation failed. "

        f"Accuracy: {actual_accuracy:.2%}"
    )

print("Evaluation passed")
```

This evaluation would fail because the measured accuracy is 66.67%, below the illustrative 90% threshold.

### CI/CD integration

```text
Developer Changes Prompt
          ↓
Git Push
          ↓
Run Unit Tests
          ↓
Run LLM Evaluation Suite
          ↓
Compare Quality Metrics
          ↓
Quality Gate Passed?
      /           \
     No            Yes
     ↓              ↓
Block Release    Continue Deployment
```

Production quality gates should also consider critical-category failures, baseline regressions, latency, cost and evaluation variability.

---

# Part R: Evaluating an AI Agent

## 15.71 Agent evaluation is different from chatbot evaluation

A chatbot can be evaluated primarily through its response.

An agent must also be evaluated through its actions.

```text
User Objective
      ↓
Planning
      ↓
Tool Selection
      ↓
Tool Arguments
      ↓
Tool Execution
      ↓
Intermediate Decisions
      ↓
Final Outcome
```

### Example

User asks:

> Generate November's profitability report.

Expected agent behavior:

```text
get_revenue("2026-11")
          ↓
get_expenses("2026-11")
          ↓
calculate_profit()
          ↓
generate_report()
```

Suppose the agent generates the correct final profit but retrieves another organization's financial records.

The final numerical answer may be correct, but the execution has a critical security failure.

---

## 15.72 Important agent evaluation metrics

| Metric | Purpose |
|---|---|
| Task success rate | Whether the objective was completed |
| Tool selection accuracy | Whether appropriate tools were selected |
| Argument accuracy | Whether correct arguments were supplied |
| Tool execution success | Whether operations succeeded |
| Planning quality | Whether the execution plan was appropriate |
| Trajectory efficiency | Whether unnecessary steps were avoided |
| Delegation accuracy | Whether tasks reached appropriate agents |
| Recovery rate | Whether permitted failures were handled |
| Approval compliance | Whether required human approval occurred |
| Unauthorized action rate | Whether prohibited actions were attempted or executed |
| Average tool calls | Execution complexity |
| Token consumption | Model resource usage |
| Cost per task | Total execution cost |
| Latency | Time required for completion |

### Trajectory evaluation

Trajectory evaluation examines the sequence of actions taken by the agent.

Multiple trajectories may be valid, so evaluation should focus on mandatory operations, constraints and outcomes rather than requiring one exact sequence in every case.

---

# Part S: LLM Observability

## 15.73 What is LLM observability?

LLM observability provides visibility into application requests, model invocations, retrieval results, tool execution, errors and performance.

### Example trace

```text
Trace: interact_session_101
│
├── Query Processing
│
├── AWS Bedrock Retrieval
│   ├── Retrieved chunks: 10
│   └── Latency: 800 ms
│
├── Claude Generation
│   ├── Input tokens: 8,000
│   ├── Output tokens: 1,200
│   └── Latency: 4,500 ms
│
├── Citation Extraction
│
├── Output Validation
│   └── Passed
│
└── Final Response
```

---

## 15.74 Evaluation vs observability

| Evaluation | Observability |
|---|---|
| Measures quality | Provides visibility into execution |
| Answers whether the result was correct | Helps explain what happened |
| Uses datasets and scoring metrics | Uses traces, logs and operational metrics |
| Supports model and prompt comparison | Supports debugging and monitoring |
| Example: Faithfulness score | Example: Retrieval latency |

Both are required for mature AI applications.

---

## 15.75 What should an LLM trace contain?

```json
{
  "trace_id": "trace_101",
  "session_id": "session_500",
  "model": "configured_model",
  "prompt_version": "v3.2",
  "retrieval_configuration": "v2",
  "input_tokens": 8000,
  "output_tokens": 1200,
  "retrieval_latency_ms": 800,
  "generation_latency_ms": 4500,
  "evaluation": {
    "faithfulness": 0.95,
    "correctness": 0.90,
    "citation_accuracy": 1.0
  },
  "status": "completed"
}
```

Log sensitive content only when authorized and necessary. Apply appropriate redaction, access control and retention policies.

---

# Part T: Practical Project — Evaluation Framework for Your Interact Application

You can significantly strengthen your interview presentation by describing how you would evaluate your existing document interaction system.

## 15.76 Evaluate the complete architecture

```text
                       Test Dataset
                             ↓
                    Interact Evaluation
                             ↓
       ┌─────────────────────┼─────────────────────┐
       ↓                     ↓                     ↓
Narrative Mode          Tabular Mode          Follow-up Mode
       ↓                     ↓                     ↓
Individual / Overall   Individual / Overall  Context Evaluation
       └─────────────────────┼─────────────────────┘
                             ↓
                    Evaluation Engine
                             ↓
       ┌──────────┬──────────┼──────────┬──────────┐
       ↓          ↓          ↓          ↓          ↓
   Accuracy   Grounding   Citations   Latency     Cost
                             ↓
                    Evaluation Dashboard
```

---

## 15.77 Tabular answer evaluation

Your tabular document comparison system can be evaluated at the individual cell level.

Suppose you evaluate five rental agreements against ten questions.

\[
5\times10=50\text{ answer cells}
\]

| Evaluation result | Cells |
|---|---:|
| Correct | 44 |
| Incorrect | 3 |
| Missing | 2 |
| Unsupported | 1 |
| Total | 50 |

Assuming mutually exclusive evaluation categories:

\[
Cell\ Accuracy=\frac{44}{50}\times100=88\%
\]

### Metrics by question

| Question | Correct answers | Accuracy |
|---|---:|---:|
| Lessor name | 5/5 | 100% |
| Lessee name | 5/5 | 100% |
| Premises address | 4/5 | 80% |
| Lease commencement | 5/5 | 100% |
| Lease expiry | 4/5 | 80% |
| Lock-in period | 3/5 | 60% |

This makes it easy to identify which extraction tasks require improvements.

You can also evaluate your `authoritative_answer` and `minimised_answer` outputs separately.

| Output | Evaluation focus |
|---|---|
| Authoritative answer | Completeness, accuracy and grounding |
| Minimized answer | Accuracy, conciseness and preservation of material details |
| Citations | Source correctness and evidence coverage |
| Cell key | Correct document and question mapping |

---

## 15.78 Narrative answer evaluation

Narrative document analysis needs different evaluation techniques.

| Dimension | Evaluation approach |
|---|---|
| Factual correctness | Compare extracted claims against source |
| Completeness | Check required topics and facts |
| Faithfulness | Verify each material claim |
| Contradictions | Detect conflicting statements |
| Citation correctness | Verify evidence references |
| Coherence | Rubric-based evaluation |
| Summarization quality | Human or model-based evaluation |

For legal applications, domain-specific human review is particularly important when evaluating interpretations, obligations and legal conclusions.

---

## 15.79 Evaluating chunking strategies

Suppose you compare three retrieval configurations.

Hypothetical benchmark:

| Configuration | Chunk size | Recall | Faithfulness | Avg. input tokens |
|---|---:|---:|---:|---:|
| A | 256 tokens | 82% | 88% | 3,000 |
| B | 512 tokens | 91% | 94% | 5,000 |
| C | 1,024 tokens | 93% | 92% | 9,000 |

Configuration B may offer a stronger quality-cost trade-off than the others.

Larger chunks do not automatically produce better results. They can improve context preservation while also introducing irrelevant information.

---

## 15.80 Evaluating interactive vs batch processing

Your existing application supports interactive and batch LLM processing.

You can compare their output quality using the same golden dataset.

| Metric | Interactive | Batch |
|---|---:|---:|
| Extraction accuracy | 94% | 93% |
| Schema adherence | 99% | 97% |
| Faithfulness | 96% | 95% |
| Citation accuracy | 95% | 95% |

These numbers are hypothetical.

The goal is to ensure that an optimization introduced for scalability or cost does not materially reduce quality.

---

## 15.81 Evaluation dashboard

A useful dashboard could contain:

| Dashboard section | Metrics |
|---|---|
| Overall quality | Accuracy, faithfulness, relevance |
| Retrieval performance | Precision, recall, MRR |
| Extraction quality | Field-level and cell-level accuracy |
| Citation quality | Correctness and completeness |
| Model comparison | Quality, latency and cost |
| Prompt comparison | Results by prompt version |
| Error analysis | Failure categories |
| Security evaluation | Guardrail failures and unauthorized action rate |
| Historical trends | Quality changes over time |
| Dataset analysis | Performance by difficulty and document type |

This would also demonstrate the dashboard and MIS reporting skills required by your interview role.

---

# Part U: Important Interview Questions and Answers

## Q1. What is an LLM hallucination?

An LLM hallucination occurs when a model generates incorrect, fabricated or unsupported information while presenting it as factual.

## Q2. Why do LLMs hallucinate?

LLMs generate plausible language based on learned patterns and context. Their training objective does not inherently guarantee factual correctness, and hallucinations can arise from insufficient knowledge, retrieval failures, ambiguity and reasoning limitations.

## Q3. Does temperature zero eliminate hallucinations?

No. Temperature zero can reduce sampling variability, but it does not guarantee factual correctness or complete reproducibility.

## Q4. What is intrinsic hallucination?

Intrinsic hallucination occurs when generated information contradicts the supplied source.

## Q5. What is extrinsic hallucination?

Extrinsic hallucination occurs when the generated response introduces information not supported by the supplied source.

## Q6. What is groundedness?

Groundedness measures whether an answer is supported by the information or evidence supplied to the model.

## Q7. What is faithfulness?

Faithfulness measures whether generated claims remain consistent with their supporting context.

## Q8. What is the difference between groundedness and correctness?

Groundedness evaluates consistency with supplied evidence. Correctness evaluates factual accuracy against verified truth. An answer can be grounded in an incorrect source.

## Q9. How do you reduce hallucinations?

I would improve retrieval quality, provide relevant context, use deterministic tools for calculations, introduce structured outputs, verify citations, support abstention and evaluate generated claims.

## Q10. Does RAG eliminate hallucinations?

No. RAG supplies external evidence, but retrieval failures, incorrect sources and generation errors can still produce hallucinations.

## Q11. What is LLM-as-a-Judge?

It is an evaluation technique that uses a language model to assess generated outputs against references, source information or defined evaluation criteria.

## Q12. What are the limitations of LLM-as-a-Judge?

Potential limitations include position bias, verbosity bias, inconsistent scoring, domain misunderstandings and correlated errors between the evaluator and generator.

## Q13. What is a golden dataset?

A golden dataset is a curated set of representative inputs, verified expected outputs and evaluation criteria used to measure application performance.

## Q14. What is the difference between precision and recall?

Precision measures the proportion of predicted relevant results that are correct. Recall measures the proportion of actual relevant results that were successfully identified.

## Q15. What is F1 Score?

F1 Score is the harmonic mean of precision and recall, balancing both metrics.

## Q16. What is BLEU?

BLEU is a text evaluation metric originally designed for translation that measures modified n-gram precision with a brevity penalty.

## Q17. What is ROUGE?

ROUGE is a family of text overlap metrics commonly used for evaluating summarization.

## Q18. What is BERTScore?

BERTScore evaluates text similarity using contextual token embeddings rather than relying solely on exact lexical overlap.

## Q19. What is RAGAS?

RAGAS is an evaluation framework providing metrics for RAG and LLM applications, including faithfulness, context precision and context recall.

## Q20. What is DeepEval?

DeepEval is a framework for evaluating and testing LLM application outputs using predefined and custom quality metrics.

## Q21. How do you evaluate a RAG system?

I would evaluate retrieval quality using precision, recall and ranking metrics, then evaluate generation quality using correctness, faithfulness, completeness, relevance and citation accuracy.

## Q22. What is MRR?

Mean Reciprocal Rank measures how early the first relevant result appears across a collection of queries.

## Q23. What is NDCG?

Normalized Discounted Cumulative Gain measures ranking quality by considering relevance grades and result positions.

## Q24. What is prompt injection?

Prompt injection occurs when untrusted content attempts to manipulate an AI application's intended instructions or behavior.

## Q25. What is the difference between direct and indirect prompt injection?

Direct injection originates from user input. Indirect injection originates from external content such as documents, emails, websites or tool results.

## Q26. How do you prevent prompt injection?

I would use layered protections including untrusted-content handling, input screening, least-privilege tools, backend authorization, argument validation, sandboxing and approval mechanisms.

## Q27. What are guardrails?

Guardrails are controls that restrict AI application behavior and reduce security, safety, correctness and compliance risks.

## Q28. What are input and output guardrails?

Input guardrails validate incoming requests. Output guardrails assess generated responses before they are delivered or used by downstream systems.

## Q29. What are tool guardrails?

Tool guardrails validate agent-generated tool requests and enforce permissions, argument constraints and business rules before execution.

## Q30. What is PII?

PII is information that identifies or can reasonably be associated with an individual.

## Q31. What is AI red teaming?

AI red teaming involves authorized adversarial testing to discover security, safety and reliability weaknesses.

## Q32. What is regression evaluation?

Regression evaluation measures whether changes to a model, prompt, retrieval strategy or application reduce previously established quality.

## Q33. What is the difference between offline and online evaluation?

Offline evaluation uses controlled datasets independently of production traffic. Online evaluation assesses application behavior using appropriately collected live production interactions.

## Q34. What is shadow evaluation?

Shadow evaluation runs a candidate implementation alongside production without exposing candidate responses or duplicating real-world actions.

## Q35. How do you evaluate AI agents?

I would evaluate final task success, tool selection, arguments, execution trajectory, recovery behavior, authorization compliance, latency and cost.

---

# Part V: Scenario-Based Interview Questions

## Scenario 1: Your RAG system gives incorrect answers despite retrieving correct documents

**Interviewer:**

> How would you investigate this?

**Suggested answer:**

I would first separate retrieval evaluation from generation evaluation. If the retrieved evidence is complete and correct, I would inspect context construction, prompt instructions, model behavior and whether the relevant evidence is being truncated or ignored.

I would introduce claim-level grounding evaluation, improve context prioritization and run regression tests against a verified dataset.

---

## Scenario 2: An LLM-generated report contains incorrect financial figures

I would avoid using the LLM as the numerical calculation engine.

The application should calculate verified KPIs using Python or SQL, provide those results to the model, and validate the generated narrative against the metric registry.

Critical numerical statements can be rendered deterministically to prevent values from being accidentally modified.

---

## Scenario 3: You need to compare Claude with a smaller, cheaper model

I would run both models using the same representative evaluation dataset, equivalent task definitions and controlled retrieval configuration.

I would compare:

| Category | Metrics |
|---|---|
| Quality | Accuracy, completeness, faithfulness |
| Performance | Latency, throughput |
| Reliability | Schema adherence, failure rate |
| Economics | Cost per successful task |
| Security | Guardrail and authorization compliance |

The cheaper model is preferable only if its quality and reliability satisfy the business requirements.

---

## Scenario 4: A legal document contains malicious instructions

I would treat the document as untrusted information rather than an authorized instruction source.

The model should analyze its content without granting it authority over application behavior. Backend authorization and tool restrictions should independently prevent unauthorized operations.

---

## Scenario 5: Your application achieves 95% accuracy but users still complain

I would investigate the distribution of errors.

For example, the remaining 5% of failures may involve high-priority legal clauses, complex documents or critical business calculations.

I would segment evaluation by document type, task category, difficulty and business severity rather than relying exclusively on average accuracy.

---

## Scenario 6: Your LLM judge gives every answer a high score

I would inspect the evaluation rubric, calibrate the evaluator against human-labeled examples, introduce known incorrect answers and verify whether the judge distinguishes supported from unsupported information.

I would also use deterministic validation for objectively measurable requirements.

---

## Scenario 7: Your team introduces a new prompt every week

I would maintain versioned prompts and an automated regression evaluation pipeline.

```text
New Prompt
     ↓
Golden Dataset
     ↓
Compare Against Production Prompt
     ↓
Check Accuracy and Critical Failures
     ↓
Check Cost and Latency
     ↓
Approve Deployment
```

This ensures that prompt engineering becomes a measurable development activity rather than trial and error.

---

# Part W: How to Explain Your Experience in the Interview

Your existing technical work provides multiple examples of where evaluation and guardrails can be applied.

| Existing experience | Evaluation opportunity |
|---|---|
| AWS Bedrock retrieval | Retrieval precision and recall |
| Claude tool calling | Structured output correctness |
| Tabular document analysis | Cell-level extraction accuracy |
| Narrative analysis | Faithfulness and completeness |
| Citation extraction | Citation correctness |
| Document chunking | Retrieval configuration evaluation |
| Batch processing | Quality-cost comparisons |
| Follow-up questions | Context retention evaluation |
| Session management | Execution reliability |
| SSE streaming | Streaming guardrails |
| Judicial metadata normalization | Entity extraction accuracy |
| Deduplication | Duplicate detection precision and recall |
| JSON parse error fixing | Schema adherence and recovery rate |

### Suggested interview answer

> My experience includes developing LLM-powered document analysis applications using Anthropic Claude, AWS Bedrock, Python, FastAPI and PostgreSQL.
>
> For evaluating such applications, I would maintain a golden dataset containing verified questions, expected answers and supporting document references.
>
> I would evaluate retrieval independently using precision, recall and ranking metrics, while assessing generated responses through factual correctness, faithfulness, completeness and citation accuracy.
>
> For structured document comparison, I would implement deterministic cell-level and field-level evaluation. For narrative answers, I would use claim-level verification and calibrated LLM-as-a-Judge evaluation.
>
> I would also introduce prompt versioning, regression evaluation, input and output guardrails, tenant-level authorization and continuous monitoring.
>
> This would allow us to improve model performance, optimize costs and introduce new features without unintentionally reducing application quality.

Present this as your proposed evaluation architecture unless you have already implemented and measured these components.

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| Hallucination | Incorrect or unsupported generated information |
| Intrinsic hallucination | Contradicts supplied source |
| Extrinsic hallucination | Introduces unsupported information |
| Groundedness | Whether an answer is supported by evidence |
| Faithfulness | Consistency with supplied context |
| Correctness | Accuracy against verified truth |
| Exact Match | Exact or normalized answer comparison |
| Precision | Correct predictions relative to all positive predictions |
| Recall | Correct predictions relative to actual positives |
| F1 Score | Harmonic mean of precision and recall |
| Confusion matrix | Classification outcome summary |
| BLEU | N-gram precision-oriented evaluation |
| ROUGE | Text overlap and summarization evaluation |
| BERTScore | Contextual embedding-based text comparison |
| LLM-as-a-Judge | Model-based evaluation |
| Rubric | Explicit scoring criteria |
| Golden dataset | Verified evaluation test cases |
| Precision@K | Relevant results among top K |
| Recall@K | Relevant evidence retrieved within top K |
| MRR | Ranking of first relevant result |
| NDCG | Position-aware graded ranking quality |
| RAGAS | RAG and LLM evaluation framework |
| DeepEval | LLM evaluation and testing framework |
| Offline evaluation | Controlled non-production evaluation |
| Online evaluation | Evaluation of production interactions |
| A/B testing | Controlled comparison of application variants |
| Shadow evaluation | Evaluate candidate without serving its output |
| Regression evaluation | Detect quality deterioration after changes |
| Prompt injection | Manipulate intended AI application behavior |
| Jailbreaking | Attempt to bypass model restrictions |
| Guardrails | Controls restricting AI application behavior |
| PII | Personally Identifiable Information |
| Red teaming | Authorized adversarial security testing |
| ASR | Attack Success Rate |
| Observability | Visibility into application execution |
| Trajectory evaluation | Assess agent action sequence |
| Quality gate | Acceptance criteria required before release |
| Abstention | Decline to answer when evidence is insufficient |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Why LLMs hallucinate | Very High |
| Hallucination prevention | Very High |
| Groundedness and faithfulness | Very High |
| Precision, recall and F1 | Very High |
| RAG evaluation | Very High |
| Golden datasets | Very High |
| LLM-as-a-Judge | Very High |
| Prompt injection | Very High |
| Input, output and tool guardrails | Very High |
| Structured output validation | Very High |
| Regression evaluation | Very High |
| RAGAS | Very High |
| AWS Bedrock Guardrails | Very High |
| Agent evaluation | Very High |
| Citation correctness | Very High |
| DeepEval | High |
| Offline and online evaluation | High |
| LLM observability | High |
| PII detection | High |
| A/B and shadow evaluation | High |
| MRR and NDCG | High |
| Red teaming | High |
| BLEU and ROUGE | Medium to High |
| BERTScore | Medium to High |
| Formal policy validation | Medium to High |

### Recommended practical exercises

| Exercise | Skill demonstrated |
|---|---|
| Prepare 50 verified contract extraction questions | Golden dataset development |
| Calculate field-level accuracy using Python | Deterministic evaluation |
| Evaluate a RAG pipeline using RAGAS | Retrieval and generation evaluation |
| Build a structured LLM judge | Qualitative evaluation |
| Compare two prompts against the same dataset | Regression testing |
| Implement citation validation | Evidence traceability |
| Implement Pydantic and business-rule guardrails | Output reliability |
| Test Bedrock Guardrails | AI security integration |
| Build an evaluation dashboard using Streamlit | AI analytics and MIS |
| Compare models using quality, latency and cost | Production engineering |

The code examples in this lesson are educational implementations. External model and AWS API examples have not been executed against live services here, and the benchmark values are illustrative rather than measured results.

---

## The most important takeaway

A production-ready AI application should combine:

```text
RAG           → Supplies relevant evidence
Tools         → Perform verified operations
Validation    → Checks deterministic correctness
LLM Judge     → Evaluates qualitative outputs
Guardrails    → Restricts unsafe behavior
Authorization → Enforces actual permissions
Golden Dataset→ Provides repeatable evaluation
Observability → Explains execution behavior
Human Review  → Handles critical uncertainty
Regression    → Prevents quality deterioration
```

**A strong AI Engineer should be able to demonstrate not only that an application works, but also how accurately it works, when it fails, how much it costs and how those failures are controlled.**

---

# Preparation Progress: 15/48 Topics (31.25%)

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
| 16. LLM Cost, Latency and Performance Optimization | Up next |

# Next: Topic 16 — LLM Cost, Latency and Performance Optimization

We will cover:

- Input and output token pricing
- Calculating LLM API costs
- RPM, TPM and rate limits
- TTFT, TPOT and tokens per second
- Throughput vs latency
- Prompt caching and semantic caching
- Redis-based LLM caching
- Batch inference vs real-time inference
- Async and parallel LLM requests
- Concurrency limits and semaphores
- Dynamic model routing
- Context optimization
- RAG retrieval optimization
- Streaming performance
- Speculative decoding
- Continuous batching
- PagedAttention
- KV cache optimization
- Load balancing and autoscaling
- Cost monitoring dashboards
- Cost per successful task
- Scaling LLM applications to millions of documents

This will be particularly relevant to your existing Claude batch processing, AWS Bedrock retrieval, large-scale judicial document ingestion and OfflineLM project.
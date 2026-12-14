# Topic 24: Data Cleaning, Preprocessing and Data Quality

This is one of the most practically important topics for your AI Engineer interview because almost every AI, automation, analytics and MIS reporting application depends on the quality of its input data.

It is particularly relevant to your judicial data ingestion pipeline, where you are working with metadata normalization, court and judge master data, Soundex matching, document deduplication, OCR and structured LLM extraction.

The fundamental principle is:

**Even the most powerful AI model cannot consistently produce reliable results from incorrect or incomplete data.**

# Part A: Data Fundamentals

## 24.1 What is data preprocessing?

Data preprocessing is the process of converting raw data into a clean, consistent and usable format before performing analysis or supplying it to a machine learning model.

```text
Raw Data
    ↓
Data Profiling
    ↓
Data Cleaning
    ↓
Data Normalization
    ↓
Data Transformation
    ↓
Data Validation
    ↓
Clean Dataset
    ↓
Analytics / Machine Learning / LLM
```

### Layman's example

Suppose a company maintains employee records in multiple Excel files.

| Employee | Department | Salary | Joining date |
|---|---|---|---|
| Amit | IT | 50,000 | 12/01/2025 |
| amit | Information Technology | ₹50000 | 2025-01-12 |
| Neha | hr | Missing | 15-02-2025 |
| Priya | Finance | 70000 | Invalid |
| Rahul | IT | -20000 | 2025-03-10 |

Before generating a management report, you need to determine whether Amit's records are duplicates, standardize department names, convert salaries into numerical values, normalize date formats and investigate missing or invalid information.

This entire preparation process is called data preprocessing.

---

## 24.2 Types of data

| Data type | Meaning | Examples |
|---|---|---|
| Structured | Data organized according to a defined schema | SQL tables, Excel, CSV |
| Semi-structured | Data with flexible but recognizable structure | JSON, XML, HTML, application logs |
| Unstructured | Data without a predefined tabular structure | PDFs, emails, images, audio, judgments |

### Application to your judicial pipeline

```text
Unstructured Judgment PDF
          ↓
Text Extraction / OCR
          ↓
Unstructured Text
          ↓
LLM Metadata Extraction
          ↓
Semi-structured JSON
          ↓
Schema Validation
          ↓
Structured PostgreSQL Records
          ↓
Search and Analytics
```

Preprocessing is required at multiple stages of this pipeline, not just before the initial extraction.

---

## 24.3 Data cleaning vs preprocessing vs transformation

| Concept | Meaning | Example |
|---|---|---|
| Data cleaning | Correct or identify data quality problems | Remove confirmed duplicates |
| Data preprocessing | Prepare data for downstream usage | Clean, encode and scale features |
| Data transformation | Change the structure or representation | Convert JSON into a table |
| Data validation | Verify that data satisfies defined rules | Ensure a case number is present |
| Data enrichment | Add information from other sources | Map court names to master court IDs |
| Data normalization | Convert values into consistent representations | Map `SC` to `Supreme Court` |
| Feature engineering | Create useful variables from existing information | Calculate case pendency in days |

Data normalization can also mean numerical scaling in machine learning or database normalization in relational database design. These are related terms with different meanings.

---

# Part B: Data Profiling and Data Quality

## 24.4 What is data profiling?

Data profiling means examining a dataset to understand its structure, distributions, inconsistencies and potential quality problems.

It should generally happen before defining cleaning rules.

```python
import pandas as pd

df = pd.read_csv("data.csv")

print(df.shape)
print(df.dtypes)
print(df.describe(include="all"))
print(df.isna().sum())
print(df.nunique())
print(df.duplicated().sum())
```

### What should you investigate?

| Check | Purpose |
|---|---|
| Row and column counts | Understand dataset size |
| Data types | Detect incorrect representations |
| Missing values | Identify incomplete records |
| Unique values | Understand cardinality |
| Duplicate records | Detect redundant information |
| Minimum and maximum | Identify suspicious values |
| Frequency distribution | Detect unusual categories |
| Relationships | Identify inconsistent business information |
| Data freshness | Determine whether information is outdated |

---

## 24.5 Six important dimensions of data quality

| Dimension | Meaning | Example |
|---|---|---|
| Accuracy | Information represents reality correctly | Correct judgment date |
| Completeness | Required information is available | Every judgment has a court identifier |
| Consistency | Related information agrees across systems | Same case status in two databases |
| Validity | Information satisfies defined rules | Date follows an accepted format |
| Uniqueness | Logical entities are not duplicated unnecessarily | One canonical record per judgment |
| Timeliness | Information is sufficiently current | Case status updated after a hearing |

Other useful dimensions include integrity, traceability and reliability.

### Accuracy vs validity

Suppose a judgment has this date:

```text
2025-06-15
```

The date is valid because it follows a recognized format.

However, if the actual judgment was delivered on June 16, the information is inaccurate.

**A value can be valid without being accurate.**

Schema validation alone cannot establish factual correctness.

---

## 24.6 Measuring data quality

Suppose your judicial dataset contains:

| Metric | Count |
|---|---:|
| Total records | 100,000 |
| Records with required metadata | 97,000 |
| Records satisfying schema rules | 98,000 |
| Redundant duplicate rows | 2,000 |
| Records updated within the required period | 95,000 |

Completeness rate:

\[
\frac{97,000}{100,000}\times100=97\%
\]

Validity rate:

\[
\frac{98,000}{100,000}\times100=98\%
\]

Nonredundant record rate:

\[
\frac{98,000}{100,000}\times100=98\%
\]

Timeliness rate:

\[
\frac{95,000}{100,000}\times100=95\%
\]

These metrics can be monitored through a data quality dashboard.

A combined quality score should use explicitly defined weights and should not hide critical failures behind a high overall average.

---

# Part C: Missing Data

## 24.7 What are missing values?

Missing values represent information that is unavailable, unrecorded or unknown.

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "name": ["Amit", "Neha", "Priya"],
    "salary": [50000, np.nan, 70000],
    "department": ["IT", None, "Finance"]
})

print(df.isna().sum())
```

Output:

```text
name          0
salary        1
department    1
```

However, missing information may also be represented through strings such as:

```text
""
"N/A"
"NULL"
"Unknown"
"-"
"Not Available"
```

These representations may need to be standardized before performing missing-value analysis.

Be careful: a string such as `"NA"` may be a legitimate identifier in some datasets.

---

## 24.8 Types of missing data: MCAR, MAR and MNAR

This is an important machine learning and data preprocessing interview question.

### MCAR — Missing Completely At Random

The probability of a value being missing is unrelated to observed or unobserved data.

**Example:** A random technical failure prevents some employee records from being saved, independently of their characteristics.

### MAR — Missing At Random

The missingness can be explained by other observed information.

**Example:** Salary information is more frequently missing for employees from a particular department because that department uses a different reporting system.

The missingness is associated with the observed department variable.

### MNAR — Missing Not At Random

The probability of missingness depends on the missing value itself or other unobserved information, even after accounting for observed variables.

**Example:** Employees earning particularly high salaries are less likely to disclose their salaries.

| MCAR | MAR | MNAR |
|---|---|---|
| Missingness is unrelated to the data | Missingness depends on observed information | Missingness depends on unobserved information |
| Random technical loss | Department-specific reporting problem | High earners conceal salaries |
| Often easier to handle | Can use observed features | More difficult to correct reliably |

The missing-data mechanism generally cannot be established with certainty from the observed dataset alone.

---

## 24.9 Missing-value handling strategies

| Strategy | When it may be appropriate |
|---|---|
| Deletion | Invalid records with no reasonable recovery method |
| Mean imputation | Suitable numerical data without major skew |
| Median imputation | Numerical data containing extreme values |
| Mode imputation | Categorical data |
| Constant imputation | A meaningful predefined replacement |
| Forward fill | Previous observation remains applicable |
| Interpolation | Appropriate continuous time-series data |
| KNN imputation | Similar observations provide useful information |
| Model-based imputation | Missing values can be estimated using other variables |
| Preserve missingness | Unknown information must remain unknown |

The correct method depends on the downstream purpose.

For machine learning, imputation may be useful. For financial audits or legal records, inventing replacement values can be unacceptable.

---

## 24.10 Mean vs median imputation

Consider:

```python
salary = pd.Series([
    30000,
    35000,
    40000,
    45000,
    500000,
    np.nan
])
```

Mean imputation:

```python
salary.fillna(salary.mean())
```

Replacement value:

```text
130000
```

Median imputation:

```python
salary.fillna(salary.median())
```

Replacement value:

```text
40000
```

The unusually high salary of ₹5 lakh significantly affects the mean.

The median is more resistant to extreme observations.

However, both replacement values are estimates, not the employee's verified salary.

---

## 24.11 Group-based imputation

Instead of using the overall salary median, you might estimate a missing value using employees from the same department.

```python
department_median = (
    df.groupby("department")["salary"]
      .transform("median")
)

df["salary_imputed"] = (
    df["salary"].fillna(department_median)
)
```

Preserve an indicator identifying imputed values:

```python
df["salary_was_missing"] = (
    df["salary"].isna()
)
```

This is useful when missingness itself contains information.

For machine learning, group statistics should be learned from training data and applied consistently to future observations.

---

## 24.12 Forward fill vs backward fill

```python
values = pd.Series([
    100,
    np.nan,
    np.nan,
    200
])
```

Forward fill:

```python
values.ffill()
```

Output:

```text
100, 100, 100, 200
```

Backward fill:

```python
values.bfill()
```

Output:

```text
100, 200, 200, 200
```

### Practical example

Suppose a configuration value remains unchanged until a new configuration is recorded. Forward fill may be appropriate.

However, automatically forward-filling missing daily revenue would usually be inappropriate because each day's revenue represents a new observation.

Backward filling can also introduce future information into historical machine learning features, causing data leakage.

---

## 24.13 Interpolation

Interpolation estimates missing values between known observations.

```python
values = pd.Series([
    100,
    np.nan,
    np.nan,
    400
])

print(values.interpolate())
```

Output:

```text
100
200
300
400
```

Linear interpolation assumes a gradual progression between the known values.

It can be useful for certain sensor readings or continuous measurements.

It should not be used to fabricate missing legal judgments, transaction amounts or actual business revenue.

---

## 24.14 KNN imputation

KNN stands for **K-Nearest Neighbours**.

KNN imputation estimates missing numerical values using similar observations.

Suppose an employee's salary is missing.

| Employee | Experience | Age | Salary |
|---|---:|---:|---:|
| A | 2 | 25 | 40000 |
| B | 3 | 26 | 50000 |
| C | 10 | 35 | 120000 |
| D | 3 | 25 | Missing |

Employees A and B may be more useful for estimating D's salary than employee C.

```python
from sklearn.impute import KNNImputer

data = np.array([
    [2, 25, 40],
    [3, 26, 50],
    [10, 35, 120],
    [3, 25, np.nan]
])

imputer = KNNImputer(
    n_neighbors=2
)

result = imputer.fit_transform(data)

print(result)
```

With this illustrative dataset, the missing salary is estimated as 45 thousand.

### Limitations

KNN imputation can be computationally expensive, sensitive to feature scaling and unreliable when most relevant information is missing.

For production machine learning, fit the imputer only on training data.

---

# Part D: Duplicate Detection and Deduplication

## 24.15 What is data deduplication?

Deduplication is the process of identifying records that represent the same logical information or entity and resolving unnecessary duplication.

This is not always as simple as removing identical rows.

### Types of duplicates

| Duplicate type | Example |
|---|---|
| Exact duplicate | Two identical JSON records |
| Key-based duplicate | Same transaction ID appearing twice |
| Near duplicate | Same judgment with minor formatting differences |
| Semantic duplicate | Same underlying document represented using different wording |
| Cross-format duplicate | Same judgment available as HTML and PDF |
| Entity duplicate | Different spellings referring to the same judge |

Your judicial preprocessing pipeline primarily needs exact, metadata-based and cross-format deduplication, together with entity resolution.

---

## 24.16 Exact duplicate detection using hashing

A cryptographic hash converts input bytes into a fixed-length fingerprint.

```python
import hashlib


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(
            lambda: file.read(1024 * 1024),
            b""
        ):

            sha256.update(chunk)

    return sha256.hexdigest()
```

This reads the file incrementally rather than loading the entire PDF into memory.

### Working

```text
PDF A → SHA-256 → Hash A

PDF B → SHA-256 → Hash B
```

If the hashes match, the files are overwhelmingly likely to contain identical bytes.

However, two PDFs containing the same judgment may have different hashes because of differences in metadata, scanning, compression or formatting.

Therefore, file hashing alone cannot identify every logical duplicate.

---

## 24.17 Normalized text hashing

Suppose two extracted documents contain:

```text
The appeal is dismissed.
```

and:

```text
THE APPEAL IS DISMISSED.
```

You can normalize selected formatting differences before calculating a hash.

```python
import re
import unicodedata
import hashlib


def normalize_text(text):

    text = unicodedata.normalize(
        "NFC",
        text
    )

    text = text.casefold()

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


def calculate_text_hash(text):

    normalized = normalize_text(text)

    return hashlib.sha256(
        normalized.encode("utf-8")
    ).hexdigest()
```

This identifies duplicates under the chosen normalization rules.

For legal documents, aggressive normalization can remove meaningful distinctions. Keep original content and treat normalized hashes as matching evidence rather than automatically assuming legal equivalence.

---

## 24.18 Metadata-based deduplication

Suppose the same judgment is available from three sources.

| Source | Court | Case number | Judgment date | Format |
|---|---|---|---|---|
| Source A | Supreme Court | CA 123/2020 | 2025-01-10 | PDF |
| Source B | SC | Civil Appeal 123/2020 | 10/01/2025 | HTML |
| Source C | Supreme Court of India | CA/123/2020 | 2025-01-10 | PDF |

After normalization:

| Court ID | Case type | Case number | Case year | Judgment date |
|---|---|---:|---:|---|
| SC001 | Civil Appeal | 123 | 2020 | 2025-01-10 |
| SC001 | Civil Appeal | 123 | 2020 | 2025-01-10 |
| SC001 | Civil Appeal | 123 | 2020 | 2025-01-10 |

These records become strong duplicate candidates.

However, courts may issue multiple orders in the same case, including on the same date. Additional metadata, document type, document identifiers and text similarity may be required before merging them.

---

## 24.19 Canonical document selection

Once you establish that multiple records represent the same judgment, you need to decide which one to retain as the canonical document.

For your pipeline, a suitable selection policy could be:

| Priority | Criterion |
|---|---|
| 1 | Verified official source |
| 2 | Complete and readable document |
| 3 | PDF preferred over equivalent HTML |
| 4 | Higher-quality extracted text |
| 5 | More complete metadata |
| 6 | Deterministic tie-breaking using source identifiers |

```text
Source A: PDF ────────┐
Source B: HTML ───────┼── Confirmed Duplicate Cluster
Source C: PDF ────────┘
                              ↓
                     Canonical Selection
                              ↓
                       Canonical UUID
                              │
                ┌─────────────┴─────────────┐
                ↓                           ↓
          Clean S3 Bucket           Source Mapping Table
```

This allows the clean dataset to contain unique canonical documents while preserving information about their original sources.

### Why preserve source mappings?

Because you may need to trace document provenance, audit duplicate decisions, recover alternative document versions or explain where a particular judgment originated.

Never discard the original source mapping merely because two records have been consolidated.

---

# Part E: Fuzzy Matching and String Similarity

## 24.20 What is fuzzy matching?

Fuzzy matching identifies strings that are similar but not necessarily identical.

Consider:

```text
Supreme Court of India
Supreme Court India
Supreme Ct. of India
SUPREME COURT
```

Exact matching may treat all four as different strings.

Fuzzy matching calculates similarity and helps identify possible matches.

### Common algorithms

| Algorithm | Best suited for |
|---|---|
| Levenshtein distance | Typographical errors |
| Damerau-Levenshtein | Typographical errors including adjacent transpositions |
| Jaro-Winkler | Short names and similar prefixes |
| Soundex | Similar pronunciation |
| Jaccard similarity | Shared tokens or sets |
| Token-sort similarity | Different word ordering |
| MinHash | Large-scale approximate set similarity |
| SimHash | Near-duplicate text fingerprints |
| Embedding similarity | Semantic similarity |

---

## 24.21 Levenshtein distance

Levenshtein distance measures the minimum number of single-character insertions, deletions and substitutions required to transform one string into another.

### Example

```text
kitten → sitting
```

Transformation:

```text
kitten
  ↓ Replace k with s
sitten
  ↓ Replace e with i
sittin
  ↓ Insert g
sitting
```

Levenshtein distance:

```text
3
```

### Python implementation

```bash
pip install rapidfuzz
```

```python
from rapidfuzz.distance import Levenshtein

distance = Levenshtein.distance(
    "kitten",
    "sitting"
)

print(distance)
```

Output:

```text
3
```

A smaller distance indicates fewer required edits.

However, raw edit distances are not always directly comparable across strings of different lengths.

---

## 24.22 Implement Levenshtein distance from scratch

This is a useful dynamic programming interview exercise.

```python
def levenshtein(a, b):

    previous = list(range(len(b) + 1))

    for i, char_a in enumerate(a, start=1):

        current = [i]

        for j, char_b in enumerate(b, start=1):

            insertion = current[j - 1] + 1

            deletion = previous[j] + 1

            substitution = (
                previous[j - 1]
                + (char_a != char_b)
            )

            current.append(
                min(
                    insertion,
                    deletion,
                    substitution
                )
            )

        previous = current

    return previous[-1]


print(levenshtein("kitten", "sitting"))
```

Output:

```text
3
```

| Resource | Complexity |
|---|---|
| Time | O(m × n) |
| Additional space | O(n) |

Here, `m` and `n` represent the lengths of the two strings.

For large-scale production matching, optimized libraries are generally preferable.

---

## 24.23 Jaro-Winkler similarity

Jaro-Winkler is a string similarity measure that considers matching characters, their ordering and common prefixes.

It is frequently used for personal names and short entity names.

```python
from rapidfuzz.distance import JaroWinkler

score = JaroWinkler.similarity(
    "MARTHA",
    "MARHTA"
)

print(score)
```

Approximate result:

```text
0.9611
```

These names are highly similar despite the adjacent character transposition.

### Limitation

Two different individuals can have very similar names. Therefore, a high Jaro-Winkler score does not establish that they represent the same person.

For judges or advocates, additional identifiers such as court, tenure, jurisdiction and authoritative records may be needed.

---

## 24.24 What is Soundex?

Soundex is a phonetic matching algorithm that converts words into codes based on approximate pronunciation.

Its traditional implementation is primarily designed around English names.

### Example

| Name | Traditional Soundex code |
|---|---|
| Robert | R163 |
| Rupert | R163 |
| Smith | S530 |
| Smyth | S530 |

Although the spellings differ, the names receive identical phonetic codes.

### Basic working

Soundex generally preserves the first letter, maps consonants to numerical groups, removes certain repeated codes and produces a four-character representation.

### Soundex character groups

| Characters | Code |
|---|---:|
| B, F, P, V | 1 |
| C, G, J, K, Q, S, X, Z | 2 |
| D, T | 3 |
| L | 4 |
| M, N | 5 |
| R | 6 |

Vowels and certain other characters receive special handling.

### Implementation using Jellyfish

```bash
pip install jellyfish
```

```python
import jellyfish

print(jellyfish.soundex("Robert"))

print(jellyfish.soundex("Rupert"))
```

Output:

```text
R163
R163
```

### Application to your judicial data

Soundex can help generate candidate matches for judge names, advocate names and party names containing spelling variations.

However, traditional Soundex is not specifically optimized for Indian names, multilingual information or transliteration differences.

Use it as one matching signal, not as the sole basis for merging entities.

---

## 24.25 Token-sort similarity

Suppose your dataset contains:

```text
Sharma Rajesh Kumar
Rajesh Kumar Sharma
```

The same words appear in a different order.

```python
from rapidfuzz import fuzz

score = fuzz.token_sort_ratio(
    "Sharma Rajesh Kumar",
    "Rajesh Kumar Sharma"
)

print(score)
```

Output:

```text
100.0
```

This is useful when names appear in different word orders across systems.

### Token-sort vs token-set matching

| Token-sort | Token-set |
|---|---|
| Sorts tokens before comparing | Focuses on shared and distinct tokens |
| Useful for different word ordering | Useful for certain extra or repeated words |
| Preserves more information about token multiplicity | Can give high scores when one token set is contained in another |

A perfect token-sort or token-set score does not necessarily establish identical entity identity.

---

## 24.26 Jaccard similarity

Jaccard similarity measures the overlap between two sets.

\[
J(A,B)=\frac{|A\cap B|}{|A\cup B|}
\]

Example:

```python
a = {"supreme", "court", "india"}

b = {"supreme", "court"}

similarity = len(a & b) / len(a | b)

print(similarity)
```

Output:

```text
0.6666666666666666
```

Two common tokens divided by three unique tokens.

Jaccard similarity is useful for comparing keywords, document shingles and candidate records.

---

## 24.27 RapidFuzz — Finding the closest master record

```python
from rapidfuzz import process, fuzz

master_courts = [
    "Supreme Court of India",
    "Bombay High Court",
    "Delhi High Court",
    "Allahabad High Court"
]

query = "Bombay High Ct"

matches = process.extract(
    query,
    master_courts,
    scorer=fuzz.WRatio,
    limit=3
)

for name, score, index in matches:
    print(name, score)
```

The function returns candidate names and their similarity scores.

The highest-scoring candidate is not automatically guaranteed to be correct.

### Example decision policy

| Similarity score | Proposed decision |
|---:|---|
| 95–100 | Consider automatic matching after additional checks |
| 80–94.99 | Manual review or additional matching evidence |
| Below 80 | Leave unresolved or generate alternative candidates |

These thresholds are illustrative. Actual thresholds should be calibrated using labeled examples from your own dataset.

---

# Part F: Entity Resolution and Master Data Management

## 24.28 What is entity resolution?

Entity resolution determines whether different records refer to the same real-world entity.

Consider these judge name records:

```text
Justice R. Sharma
Hon'ble Justice Rajesh Sharma
Rajesh Sharma
R Sharma
```

They might represent the same person, but the strings alone cannot prove it.

Entity resolution combines multiple signals.

```text
Raw Entity
    ↓
Text Normalization
    ↓
Exact Alias Matching
    ↓
Candidate Generation
    ↓
Fuzzy / Phonetic Matching
    ↓
Additional Metadata Comparison
    ↓
Decision
    │
    ├── Confirmed Match
    ├── Manual Review
    └── Unresolved Entity
```

---

## 24.29 What is Master Data Management (MDM)?

Master Data Management creates and maintains authoritative representations of important business entities.

Examples include customers, employees, vendors, courts, judges, case types and products.

### Court master table

| Court ID | Canonical name |
|---|---|
| COURT001 | Supreme Court of India |
| COURT002 | Bombay High Court |
| COURT003 | Delhi High Court |

### Court alias table

| Alias | Master court ID |
|---|---|
| SC | COURT001 |
| Supreme Court | COURT001 |
| Apex Court | COURT001 |
| Bombay HC | COURT002 |
| High Court of Bombay | COURT002 |

The raw records retain their original court names while referencing the appropriate master identifier.

```text
Original Court Name
        ↓
Alias Resolution
        ↓
Master Court ID
        ↓
Canonical Name
```

### Advantages

It enables consistent filtering, accurate aggregation, reliable search and stable relationships between datasets.

For example, your search system should not treat `Bombay HC` and `Bombay High Court` as separate courts merely because their names differ.

---

## 24.30 Blocking — How to avoid comparing millions of records against one another

Suppose you have one million names and need to identify duplicate entities.

A pairwise comparison requires:

\[
\frac{N(N-1)}{2}
\]

For one million records:

\[
499,999,500,000
\]

That is approximately **500 billion comparisons**.

This is generally impractical.

### What is blocking?

Blocking divides records into smaller groups of plausible matches before calculating detailed similarity scores.

For example:

```text
All Judge Records
        ↓
Block by Court
        ↓
Block by Phonetic Key or Name Prefix
        ↓
Compare Candidates Within Blocks
```

Possible blocking keys include court ID, case year, jurisdiction, Soundex code and normalized name prefixes.

### Important limitation

Blocking can miss true matches if their blocking keys differ.

Production entity-resolution systems often use multiple candidate-generation strategies and combine their results.

---

## 24.31 Deterministic vs probabilistic entity resolution

| Deterministic | Probabilistic |
|---|---|
| Uses explicit matching rules | Estimates whether records match using multiple signals |
| Highly explainable | Handles uncertainty more flexibly |
| Example: Same verified court ID | Example: Similar name, court and tenure |
| Suitable for reliable identifiers | Suitable for inconsistent metadata |
| Can miss variations | Requires calibration and evaluation |

A hybrid approach is often useful:

```text
Verified Identifier Match
          ↓
      Accept Match

If No Match
          ↓
Exact Alias Lookup
          ↓
Fuzzy Candidate Matching
          ↓
Additional Evidence
          ↓
Confidence-Based Decision
```

---

## 24.32 Precision and recall in entity resolution

Suppose your duplicate-detection system produces the following results:

| Metric | Count |
|---|---:|
| Correctly identified duplicate pairs | 90 |
| Incorrectly identified duplicate pairs | 10 |
| Actual duplicate pairs missed | 20 |

Precision:

\[
Precision=\frac{90}{90+10}=90\%
\]

Recall:

\[
Recall=\frac{90}{90+20}=81.82\%
\]

F1-score:

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

\[
F1\approx85.71\%
\]

### Which is more important for judicial data?

Both matter, but false positive matches can be especially damaging because they may merge two distinct judgments or people.

I would prioritize high precision for automatic canonical merging and route uncertain candidates for review.

A missed duplicate can potentially be resolved later; an incorrect merge can contaminate search results, citations and downstream analytics.

---

# Part G: Outlier Detection

## 24.33 What is an outlier?

An outlier is an observation that differs substantially from other observations.

```python
values = [
    10, 12, 11, 13,
    14, 12, 1000
]
```

The value `1000` is unusual relative to the others.

However, an outlier may represent a genuine event rather than a data error.

| Scenario | Possible interpretation |
|---|---|
| Salary of ₹500 crore | Potential data-entry error |
| Extremely large sales transaction | Genuine enterprise purchase |
| Judgment containing 1,000 pages | Genuine large judgment |
| API response time of 120 seconds | Service performance incident |
| Sudden increase in token usage | Bulk document-processing activity |

---

## 24.34 Z-score outlier detection

The Z-score measures how many standard deviations an observation is from the mean.

\[
z=\frac{x-\mu}{\sigma}
\]

### Example

Suppose average API latency is 200 milliseconds and the standard deviation is 50 milliseconds.

An API request takes 400 milliseconds.

\[
z=\frac{400-200}{50}=4
\]

This observation is four standard deviations above the mean.

### Python implementation

```python
import numpy as np

values = np.array(
    [10, 12, 11, 13, 14, 12, 100]
)

std = values.std()

if std > 0:

    z_scores = (
        values - values.mean()
    ) / std

    outliers = values[
        np.abs(z_scores) > 2
    ]

    print(outliers)
```

Output:

```text
[100]
```

A threshold of three is commonly used in suitable distributions, but this example uses two.

Z-score methods can perform poorly on small datasets and heavily skewed distributions because extreme observations also affect the mean and standard deviation.

---

## 24.35 IQR outlier detection

IQR stands for Interquartile Range.

\[
IQR=Q3-Q1
\]

Typical outlier boundaries:

\[
Lower=Q1-1.5\times IQR
\]

\[
Upper=Q3+1.5\times IQR
\]

```python
df = pd.DataFrame({
    "latency": [
        100, 110, 120,
        130, 140, 150, 1000
    ]
})

q1 = df["latency"].quantile(0.25)

q3 = df["latency"].quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr

upper = q3 + 1.5 * iqr

outliers = df[
    (df["latency"] < lower)
    | (df["latency"] > upper)
]

print(outliers)
```

Output:

```text
   latency
6     1000
```

IQR is generally more resistant to extreme observations than mean-based methods.

---

## 24.36 Median Absolute Deviation (MAD)

MAD measures dispersion around the median.

\[
MAD=median(|x_i-median(x)|)
\]

A modified Z-score can be calculated as:

\[
Modified\ Z=
\frac{0.6745(x-median(x))}{MAD}
\]

```python
values = np.array([
    10, 11, 12, 13,
    14, 15, 100
])

median = np.median(values)

mad = np.median(
    np.abs(values - median)
)

if mad > 0:

    scores = (
        0.6745 * (values - median)
    ) / mad

    outliers = values[
        np.abs(scores) > 3.5
    ]

    print(outliers)
```

Output:

```text
[100]
```

This method is useful when ordinary mean and standard deviation are distorted by extreme values.

A zero MAD requires a separate handling policy.

---

## 24.37 Isolation Forest

Isolation Forest is an unsupervised machine learning algorithm used for anomaly detection.

### Layman's explanation

Imagine randomly dividing a dataset into smaller groups.

Ordinary observations often remain grouped together for multiple divisions.

An unusual observation may be isolated after relatively few divisions.

```text
All Observations
       ↓
Random Split
       │
       ├── Large Group of Normal Records
       └── Unusual Record
```

Isolation Forest uses randomized trees to estimate how easily observations can be isolated.

### Python implementation

```python
from sklearn.ensemble import IsolationForest
import pandas as pd

df = pd.DataFrame({
    "revenue": [
        100, 110, 105,
        115, 108, 500
    ],
    "expenses": [
        70, 75, 72,
        80, 76, 450
    ]
})

model = IsolationForest(
    contamination=0.15,
    random_state=42
)

df["prediction"] = model.fit_predict(
    df[["revenue", "expenses"]]
)

df["is_anomaly"] = (
    df["prediction"] == -1
)
```

| Prediction | Meaning |
|---|---|
| `1` | Inlier |
| `-1` | Anomaly |

The contamination parameter influences the threshold used to label anomalies.

This tiny dataset demonstrates the interface, not a reliable production anomaly-detection model.

---

## 24.38 Comparing outlier detection methods

| Method | Strength | Limitation |
|---|---|---|
| Z-score | Simple statistical interpretation | Sensitive to extreme observations |
| IQR | Robust and explainable | Primarily univariate |
| MAD | Robust against extreme values | Requires special handling when MAD is zero |
| Isolation Forest | Supports multidimensional anomaly detection | Requires evaluation and threshold selection |
| Local Outlier Factor | Detects unusual local density | Sensitive to neighborhood configuration |
| DBSCAN | Can identify sparse noise points | Sensitive to distance parameters |
| Business rules | Highly explainable | Requires explicitly defined conditions |

### How should you handle detected outliers?

Depending on the purpose, you may investigate them, correct confirmed errors, quarantine invalid records, apply suitable clipping for model features or retain legitimate unusual observations.

Do not automatically remove every outlier.

---

# Part H: Categorical Data Encoding

Machine learning models often require numerical inputs. Categorical encoding converts categories into suitable numerical representations.

## 24.39 Label encoding

```python
from sklearn.preprocessing import LabelEncoder

labels = [
    "Pending",
    "Completed",
    "Failed"
]

encoder = LabelEncoder()

encoded = encoder.fit_transform(labels)

print(encoded)
```

Output:

```text
[2 0 1]
```

The categories are encoded according to the encoder's learned class ordering.

### Important distinction

`LabelEncoder` is primarily intended for target labels, commonly represented by `y`.

For categorical input features, `OrdinalEncoder` or `OneHotEncoder` is generally more appropriate.

---

## 24.40 Ordinal encoding

Ordinal encoding is particularly appropriate when categories have a meaningful order.

Example:

```text
Low → Medium → High → Critical
```

```python
from sklearn.preprocessing import OrdinalEncoder

encoder = OrdinalEncoder(
    categories=[
        ["Low", "Medium", "High", "Critical"]
    ]
)

values = [
    ["Low"],
    ["High"],
    ["Critical"],
    ["Medium"]
]

result = encoder.fit_transform(values)

print(result)
```

Output:

```text
[[0.]
 [2.]
 [3.]
 [1.]]
```

This may be useful for ordered risk-severity features.

However, numerical encoding may imply equal distances between categories to certain models, which is not always appropriate.

---

## 24.41 One-hot encoding

One-hot encoding creates separate indicator columns for categories.

Suppose:

| Employee | Department |
|---|---|
| Amit | IT |
| Neha | HR |
| Priya | Finance |

```python
df = pd.DataFrame({
    "department": [
        "IT", "HR", "Finance"
    ]
})

encoded = pd.get_dummies(
    df,
    columns=["department"],
    dtype=int
)

print(encoded)
```

Output:

| Department_Finance | Department_HR | Department_IT |
|---:|---:|---:|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |

No arbitrary numerical ranking is introduced between departments.

### Production machine learning implementation

```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(
    handle_unknown="ignore"
)

encoder.fit([
    ["IT"],
    ["HR"],
    ["Finance"]
])

result = encoder.transform([
    ["IT"],
    ["Marketing"]
])
```

An unknown category such as Marketing produces an all-zero representation for that feature under this configuration.

This avoids a transformation failure, although the application must still decide whether unknown categories are acceptable.

---

## 24.42 What is the dummy variable trap?

Suppose there are three categories:

```text
IT + HR + Finance = 1
```

If every category has an indicator column and a linear regression includes an intercept, those columns become linearly dependent.

This is commonly called the dummy variable trap.

One possible solution is:

```python
pd.get_dummies(
    df,
    drop_first=True
)
```

However, dropping a category is not universally required. Tree-based models and many regularized approaches can handle full one-hot representations.

The appropriate decision depends on the model and interpretation requirements.

---

## 24.43 What is high cardinality?

Cardinality represents the number of distinct values in a feature.

| Feature | Possible cardinality |
|---|---:|
| Contract risk severity | 4 |
| Department | 10 |
| Country | Hundreds |
| Customer ID | Millions |
| Case number | Millions |

One-hot encoding a feature with one million distinct values could create an enormous feature space.

Alternatives include frequency encoding, hashing, target encoding and learned embeddings.

In many cases, identifiers should not be used as predictive features at all unless there is a justified reason.

---

## 24.44 Frequency encoding

Frequency encoding replaces categories with their occurrence counts or proportions.

```python
df = pd.DataFrame({
    "region": [
        "West", "West",
        "South", "North",
        "West"
    ]
})

frequency = df["region"].value_counts()

df["region_frequency"] = (
    df["region"].map(frequency)
)
```

Output:

| Region | Frequency |
|---|---:|
| West | 3 |
| West | 3 |
| South | 1 |
| North | 1 |
| West | 3 |

This avoids creating a separate column for every category, although different categories can receive identical representations.

---

## 24.45 Target encoding

Target encoding represents a category using statistics calculated from the target variable.

For example, suppose you are predicting customer churn.

| Region | Historical churn rate |
|---|---:|
| West | 0.20 |
| South | 0.10 |
| North | 0.30 |

A region can be encoded using its estimated churn rate.

### Major risk: Data leakage

If target encoding is calculated using the entire dataset before splitting into training and testing sets, information from the test targets can leak into the training process.

Even encoding the training rows using their own target values can produce misleading performance, especially for rare categories.

Use suitable smoothing, out-of-fold encoding and training-only statistics.

---

# Part I: Feature Scaling and Feature Engineering

## 24.46 What is feature scaling?

Feature scaling transforms numerical variables to comparable numerical ranges.

Consider:

| Employee | Age | Salary |
|---|---:|---:|
| Amit | 25 | 50000 |
| Neha | 30 | 70000 |
| Priya | 35 | 90000 |

Age ranges from 25 to 35, while salary ranges from 50,000 to 90,000.

Distance-based algorithms may be dominated by the salary feature unless appropriate scaling is applied.

---

## 24.47 StandardScaler

StandardScaler applies standardization:

\[
z=\frac{x-\mu}{\sigma}
\]

```python
from sklearn.preprocessing import StandardScaler

data = [
    [25, 50000],
    [30, 70000],
    [35, 90000]
]

scaler = StandardScaler()

scaled = scaler.fit_transform(data)

print(scaled)
```

Approximate output:

```text
[[-1.2247 -1.2247]
 [ 0.0000  0.0000]
 [ 1.2247  1.2247]]
```

Each feature is centered and scaled according to its training statistics.

---

## 24.48 MinMaxScaler

Min-max scaling transforms values to a specified range, commonly zero to one.

\[
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
\]

```python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

result = scaler.fit_transform([
    [10],
    [20],
    [30]
])

print(result)
```

Output:

```text
[[0. ]
 [0.5]
 [1. ]]
```

Future values outside the training range may produce transformed values outside zero and one unless clipping is explicitly configured.

---

## 24.49 RobustScaler

RobustScaler uses the median and a quantile range, usually the interquartile range.

\[
x'=\frac{x-median(x)}{IQR}
\]

```python
from sklearn.preprocessing import RobustScaler

scaler = RobustScaler()

result = scaler.fit_transform([
    [10],
    [20],
    [30],
    [40],
    [1000]
])
```

This is useful when the dataset contains extreme values.

### Scaling comparison

| StandardScaler | MinMaxScaler | RobustScaler |
|---|---|---|
| Mean and standard deviation | Minimum and maximum | Median and quantiles |
| Centers around zero | Commonly scales fitted values to 0–1 | Robust centering and scaling |
| Sensitive to outliers | Sensitive to outliers | More resistant to outliers |
| Common general-purpose scaling | Useful for bounded feature representations | Useful for skewed data with extreme observations |

---

## 24.50 Which algorithms need feature scaling?

| Algorithm | Scaling importance |
|---|---|
| KNN | Very High |
| K-Means | Very High |
| SVM | High |
| PCA | High when feature scales differ |
| Neural networks | Often High |
| Logistic regression | Often beneficial |
| Linear regression | Helpful for optimization and regularization |
| Decision trees | Generally unnecessary |
| Random forest | Generally unnecessary |
| Tree-based gradient boosting | Generally unnecessary |

Tree-based algorithms generally make decisions using feature thresholds rather than distance calculations, making them less sensitive to numerical feature scaling.

---

## 24.51 What is feature engineering?

Feature engineering creates useful input variables from existing data.

### Legal technology example

Original case information:

```text
Filing date
Disposal date
Case type
Court
Number of hearings
```

Derived features:

```text
Case age in days
Time between hearings
Total case duration
Number of adjournments
Case category
```

### Business analytics example

```python
df["profit"] = (
    df["revenue"] - df["expenses"]
)

df["profit_margin"] = (
    df["profit"]
    / df["revenue"].replace(0, np.nan)
    * 100
)
```

Other examples:

| Original data | Engineered feature |
|---|---|
| Transaction timestamp | Hour of day |
| Contract expiry date | Days until expiry |
| API logs | Average requests per minute |
| Customer purchases | Average order value |
| Historical monthly sales | Month-over-month growth |
| Document content | Embedding vector |
| Token consumption logs | Average tokens per request |
| Case history | Number of hearings to date |

Engineered features should be meaningful, reproducible and available at the time they will be used.

---

## 24.52 Log transformation

Financial data, response times and document sizes often have right-skewed distributions.

```python
values = np.array([
    10, 100, 1000, 10000
])

transformed = np.log1p(values)

print(transformed)
```

`log1p(x)` calculates:

\[
\log(1+x)
\]

It is commonly used because it can handle zero-valued observations.

It is not appropriate for arbitrary negative values; its real-valued domain requires \(x>-1\).

Log transformation may reduce the influence of extreme numerical magnitudes, but it does not correct invalid data.

---

# Part J: Text Preprocessing

## 24.53 Common text preprocessing operations

Text preprocessing transforms raw text into a representation suitable for matching, searching, analysis or machine learning.

| Operation | Example |
|---|---|
| Lowercasing | `SUPREME COURT` → `supreme court` |
| Whitespace normalization | Multiple spaces → single space |
| Unicode normalization | Consistent character representation |
| HTML parsing | Extract text from markup |
| Tokenization | Split text into tokens |
| Stop-word removal | Remove selected common words |
| Stemming | `running` → `run` |
| Lemmatization | Convert words into dictionary forms |
| Punctuation normalization | Standardize selected punctuation |
| OCR cleanup | Correct confirmed extraction artifacts |

Not every operation should be applied to every NLP application.

---

## 24.54 Stemming vs lemmatization

### Stemming

Stemming reduces a word to an approximate root through heuristic rules.

```python
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

print(stemmer.stem("studies"))
```

Output:

```text
studi
```

The resulting root may not be an actual dictionary word.

### Lemmatization

Lemmatization converts a word to an appropriate dictionary form using linguistic information.

```python
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

print(
    lemmatizer.lemmatize(
        "studies",
        pos="v"
    )
)
```

Output:

```text
study
```

The WordNet lexical data must be installed for this example.

| Stemming | Lemmatization |
|---|---|
| Heuristic suffix processing | Linguistic normalization |
| Usually simpler | Often requires lexical information |
| May produce nonwords | Aims to produce dictionary forms |
| Useful for certain traditional search systems | Useful for linguistically informed processing |

---

## 24.55 Should you remove stop words before supplying text to an LLM?

Generally, no.

Traditional NLP systems sometimes remove common words to simplify feature representations.

However, LLMs use contextual relationships between words.

Consider:

```text
The tenant shall not terminate the agreement.
```

If preprocessing removes important words such as `not`, it may change the legal meaning.

```text
The tenant shall terminate the agreement.
```

For legal RAG and document analysis, preserve the original semantic content.

Aggressive stemming, stop-word removal and punctuation removal should not be applied indiscriminately to documents supplied to an LLM.

---

## 24.56 Unicode normalization

Visually similar strings can have different underlying Unicode representations.

```python
import unicodedata

text = "Cafe\u0301"

normalized = unicodedata.normalize(
    "NFC",
    text
)

print(normalized)
```

Output:

```text
Café
```

### NFC vs NFKC

| NFC | NFKC |
|---|---|
| Canonical normalization | Compatibility normalization |
| Preserves more character distinctions | Collapses certain compatibility characters |
| Conservative for text preservation | Useful for selected matching tasks |

For multilingual legal records, retain original text and use a separately normalized representation for search and entity matching.

---

## 24.57 OCR preprocessing and postprocessing

Scanned judicial documents may contain OCR errors such as:

| Original text | OCR output |
|---|---|
| 2025 | 2O25 |
| Civil Appeal | Civi1 Appeal |
| Section 10 | Section l0 |
| Bombay | Bornbay |

### Proposed OCR workflow

```text
Scanned PDF
     ↓
Image Quality Assessment
     ↓
Deskew / Rotation Correction
     ↓
Noise Reduction
     ↓
OCR
     ↓
Confidence Assessment
     ↓
Field-Specific Validation
     ↓
Flag Uncertain Information
     ↓
Preserve Original PDF and Extracted Text
```

AI can help identify probable OCR errors, but automatic corrections should not silently modify legally significant text.

A correction to a case number, party name, judgment date or statutory provision should have appropriate supporting evidence or be marked as uncertain.

---

# Part K: Date, Currency and Schema Normalization

## 24.58 Date normalization

Different data sources frequently represent dates differently.

```text
2025-01-12
12/01/2025
12 January 2025
12-01-25
```

A standardized representation might be:

```text
2025-01-12
```

### Python implementation

```python
from datetime import datetime


def normalize_date(value):

    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d-%m-%Y",
        "%d %B %Y",
        "%d-%m-%y"
    ]

    for date_format in formats:

        try:

            return datetime.strptime(
                value.strip(),
                date_format
            ).date().isoformat()

        except ValueError:
            continue

    raise ValueError(
        f"Unsupported date format: {value}"
    )
```

```python
print(normalize_date("12/01/2025"))
```

Output:

```text
2025-01-12
```

### Important issue: Ambiguous dates

The value `03/04/2025` could mean March 4 or April 3.

This function assumes a day-first convention for slash-separated dates. That assumption must be verified for each data source.

Do not guess date formats when the interpretation can affect contractual deadlines, case history or financial reporting.

---

## 24.59 Currency normalization

Suppose financial data contains:

```text
₹50,000
INR 50000
50,000.00
Rs. 50000
```

These can be normalized to a common numerical representation.

```python
import re
from decimal import Decimal


def normalize_inr(value):

    value = str(value).strip()

    pattern = (
        r"(?:₹|INR|Rs\.?)?\s*"
        r"(-?(?:\d+|\d{1,3}(?:,\d{3})+|"
        r"\d{1,2}(?:,\d{2})*,\d{3})"
        r"(?:\.\d{1,2})?)"
    )

    match = re.fullmatch(
        pattern,
        value,
        flags=re.IGNORECASE
    )

    if not match:
        raise ValueError("Invalid INR amount")

    amount = match.group(1).replace(",", "")

    return Decimal(amount)
```

```python
print(normalize_inr("₹1,25,000.50"))
```

Output:

```text
125000.50
```

The function assumes that unmarked amounts are denominated in INR.

For international datasets, maintain separate fields for amount, currency, exchange rate, exchange-rate date and converted amount.

Never add INR, USD and SGD values together without converting them according to a defined reporting policy.

---

## 24.60 Schema normalization

Suppose multiple sources provide equivalent information using different field names.

### Source A

```json
{
  "court_name": "Supreme Court",
  "case_no": "123/2025",
  "date_of_judgment": "2025-01-10"
}
```

### Source B

```json
{
  "authority": "Supreme Court of India",
  "case_number": "123/2025",
  "judgment_date": "10/01/2025"
}
```

### Canonical schema

```json
{
  "court_id": "COURT001",
  "court_name": "Supreme Court of India",
  "case_number": "123/2025",
  "judgment_date": "2025-01-10"
}
```

You can implement a separate source adapter for every source.

```python
FIELD_MAPPING = {
    "source_a": {
        "court_name": "court_name",
        "case_no": "case_number",
        "date_of_judgment": "judgment_date"
    },
    "source_b": {
        "authority": "court_name",
        "case_number": "case_number",
        "judgment_date": "judgment_date"
    }
}


def normalize_schema(record, source):

    mapping = FIELD_MAPPING[source]

    return {
        target_field: record.get(source_field)

        for source_field, target_field
        in mapping.items()
    }
```

This combines the Adapter design pattern from Topic 19 with data preprocessing.

For complex sources, dedicated adapters are preferable to an increasingly complicated global mapping dictionary.

---

# Part L: Data Validation Using Pydantic and Pandera

## 24.61 Why is schema validation important?

Suppose your LLM generates this JSON:

```json
{
  "case_number": "123/2025",
  "judgment_year": "Twenty Twenty Five",
  "judges": "Justice Sharma",
  "court_id": null
}
```

This may be syntactically valid JSON, but it does not satisfy the application's expected schema.

There are several validation layers.

| Validation layer | Purpose |
|---|---|
| Syntax validation | Is the JSON syntactically correct? |
| Schema validation | Are required fields and data types correct? |
| Business validation | Are application-specific rules satisfied? |
| Referential validation | Do referenced master entities exist? |
| Factual validation | Does the extracted information match the source? |

**Valid JSON does not necessarily mean valid information.**

---

## 24.62 Pydantic validation

Pydantic is particularly useful for validating individual API requests, records and structured LLM outputs.

```python
from datetime import date
from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    field_validator
)


class JudgmentMetadata(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    document_id: str = Field(min_length=1)

    court_id: str = Field(min_length=1)

    case_number: str = Field(min_length=1)

    judgment_date: date

    judges: list[str]

    page_count: int = Field(gt=0)

    @field_validator("case_number")
    @classmethod
    def validate_case_number(cls, value):

        value = value.strip()

        if not value:
            raise ValueError(
                "Case number cannot be blank"
            )

        return value
```

Validate a record:

```python
data = {
    "document_id": "DOC101",
    "court_id": "COURT001",
    "case_number": "123/2025",
    "judgment_date": "2025-01-10",
    "judges": ["Justice Sharma"],
    "page_count": 25
}

metadata = JudgmentMetadata.model_validate(data)

print(metadata.model_dump(mode="json"))
```

Pydantic validates the fields and converts supported representations into the declared data types.

If coercion is undesirable, configure strict validation where appropriate.

---

## 24.63 Cross-field validation

Sometimes each field is valid individually, but their relationship is invalid.

Consider:

```text
Filing date: 2025-06-01

Disposal date: 2025-05-01
```

Both dates are valid, but disposal before filing would normally violate the case record's expected chronology.

```python
from pydantic import BaseModel, model_validator
from datetime import date


class CaseMetadata(BaseModel):

    filing_date: date

    disposal_date: date | None = None

    @model_validator(mode="after")
    def validate_dates(self):

        if (
            self.disposal_date is not None
            and self.disposal_date < self.filing_date
        ):

            raise ValueError(
                "Disposal date cannot precede filing date"
            )

        return self
```

This is an example of business validation.

Real judicial data may require additional rules for transferred, restored, remanded or historically migrated cases.

---

## 24.64 What is Pandera?

Pandera is a library designed for validating tabular datasets such as Pandas DataFrames.

```bash
pip install "pandera[pandas]"
```

Example:

```python
import pandera.pandas as pa

from pandera.pandas import (
    Column,
    Check,
    DataFrameSchema
)

schema = DataFrameSchema({

    "transaction_id": Column(
        str,
        nullable=False,
        unique=True
    ),

    "revenue": Column(
        float,
        Check.ge(0),
        nullable=False
    ),

    "expenses": Column(
        float,
        Check.ge(0),
        nullable=False
    ),

    "region": Column(
        str,
        Check.isin([
            "West",
            "South",
            "North"
        ])
    )

}, strict=True, coerce=True)
```

Validate:

```python
validated_df = schema.validate(
    df,
    lazy=True
)
```

With lazy validation, supported validation failures can be collected together instead of stopping at the first failure.

The nonnegative revenue and expense rules are illustrative. Financial datasets containing refunds, credit notes or accounting adjustments may legitimately contain negative values.

---

## 24.65 Pydantic vs Pandera

| Pydantic | Pandera |
|---|---|
| Individual structured objects | Tabular datasets |
| API requests and responses | DataFrame validation |
| Structured LLM outputs | ETL validation |
| Field and model validators | Column and dataset checks |
| JSON schema generation | Statistical and tabular constraints |
| Useful at service boundaries | Useful inside analytical pipelines |

### Other data quality tools

| Tool | Typical use |
|---|---|
| Pydantic | API and record validation |
| Pandera | DataFrame schema validation |
| Great Expectations | Dataset quality checks and reporting |
| Soda | Data quality monitoring |
| dbt tests | Data warehouse transformation testing |
| PostgreSQL constraints | Database-level integrity |
| Pytest | Automated transformation and validation tests |

A production system may combine several layers rather than relying on one library.

---

# Part M: Data Leakage

## 24.66 What is data leakage?

Data leakage occurs when information that would not legitimately be available during prediction is used to train or evaluate a model.

This can make a model appear highly accurate during testing but perform poorly in production.

### Layman's example

Suppose you are building a model to predict whether a court case will be disposed of within six months.

Your training dataset includes:

```text
Filing date
Case type
Court
Number of previous hearings
Final disposal date
```

The final disposal date effectively reveals the answer.

It would not be available when making the original prediction.

Using it as an input feature creates data leakage.

---

## 24.67 Common types of data leakage

| Leakage type | Example |
|---|---|
| Target leakage | Using the final outcome as an input feature |
| Train-test contamination | Same judgment appears in training and testing datasets |
| Preprocessing leakage | Calculating scaling statistics from the full dataset |
| Temporal leakage | Using future sales to predict historical sales |
| Entity leakage | Records from the same customer appear across inappropriate splits |
| Retrieval leakage | Evaluation answers or future information appear in the retrieval corpus |

Your document-processing projects are particularly susceptible to duplicate-related evaluation leakage.

If the same judgment is available as both HTML and PDF, randomly splitting those representations into separate datasets may produce misleading evaluation results.

---

## 24.68 Incorrect preprocessing workflow

```python
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = (
    train_test_split(
        X_scaled,
        y,
        test_size=0.2
    )
)
```

### Why is this incorrect?

The scaler has already learned the mean and standard deviation of the complete dataset, including the test observations.

The test dataset has influenced the preprocessing process.

---

## 24.69 Correct preprocessing workflow

```python
X_train, X_test, y_train, y_test = (
    train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )
)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(
    X_train
)

X_test_scaled = scaler.transform(
    X_test
)
```

### Remember

```text
TRAINING DATA
    ↓
fit_transform()
    ↓
Learn Preprocessing Parameters


TEST DATA
    ↓
transform()
    ↓
Apply Previously Learned Parameters
```

The same principle applies to imputation, feature selection, categorical encoding, PCA and other learned preprocessing operations.

---

## 24.70 Prevent leakage using Scikit-learn pipelines

A pipeline combines preprocessing and model execution into one reusable workflow.

```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipeline = Pipeline([

    (
        "imputer",
        SimpleImputer(strategy="median")
    ),

    (
        "scaler",
        StandardScaler()
    ),

    (
        "model",
        LogisticRegression(max_iter=1000)
    )
])
```

Training:

```python
pipeline.fit(X_train, y_train)
```

Evaluation:

```python
predictions = pipeline.predict(X_test)
```

The preprocessing stages learn their parameters from training data.

When the entire pipeline is supplied to cross-validation, preprocessing is fitted independently within the appropriate training folds.

---

## 24.71 ColumnTransformer

Real-world datasets often contain both numerical and categorical features.

| Feature | Required preprocessing |
|---|---|
| Salary | Numerical imputation and scaling |
| Experience | Numerical imputation and scaling |
| Department | Categorical imputation and encoding |
| Region | Categorical imputation and encoding |

Use `ColumnTransformer` to apply different pipelines to different columns.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

numerical_features = [
    "salary",
    "experience"
]

categorical_features = [
    "department",
    "region"
]

numerical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),
    (
        "scaler",
        StandardScaler()
    )
])

categorical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(
            strategy="most_frequent"
        )
    ),
    (
        "encoder",
        OneHotEncoder(
            handle_unknown="ignore"
        )
    )
])

preprocessor = ColumnTransformer([

    (
        "numerical",
        numerical_pipeline,
        numerical_features
    ),

    (
        "categorical",
        categorical_pipeline,
        categorical_features
    )
])
```

Combine with a model:

```python
model_pipeline = Pipeline([

    ("preprocessing", preprocessor),

    ("model", LogisticRegression(
        max_iter=1000
    ))
])
```

This is an important production machine learning architecture to understand for interviews.

---

# Part N: AI-Assisted Data Cleaning

## 24.72 Where can AI help in data cleaning?

Traditional methods work well when the cleaning rules are known.

AI can help when data is ambiguous, unstructured or difficult to classify using deterministic rules alone.

| Task | Traditional approach | AI-assisted approach |
|---|---|---|
| Column mapping | Manually defined mappings | Suggest semantically equivalent columns |
| Name normalization | Regex and alias dictionary | Identify probable entity candidates |
| OCR correction | Character replacement rules | Suggest context-aware corrections |
| Document classification | Keyword rules | LLM or ML classification |
| Metadata extraction | Fixed parsers | Structured LLM extraction |
| Anomaly detection | Statistical thresholds | ML-based anomaly detection |
| JSON correction | Parser and syntax rules | Constrained repair of malformed outputs |
| Data quality analysis | Predefined checks | Explain detected quality problems |

### Recommended principle

Use deterministic methods wherever the operation has an exact rule.

Use AI when semantic interpretation or uncertain classification is necessary.

---

## 24.73 AI-assisted schema mapping

Suppose two datasets contain these columns:

```text
Dataset A:
    petitioner_name
    respondent_name
    judgment_date

Dataset B:
    appellant
    opposite_party
    decision_date
```

An LLM can suggest mappings into a common schema.

However, `petitioner` and `appellant` do not necessarily represent legally equivalent roles in every proceeding.

The proposed mapping must be validated against case type, jurisdiction and the source's documented schema.

### Suggested structured output

```json
{
  "source_field": "decision_date",
  "target_field": "judgment_date",
  "confidence": "high",
  "reason": "Both fields appear to represent the decision date",
  "requires_review": false
}
```

This is a proposed mapping, not proof that the fields are equivalent.

---

## 24.74 AI-assisted JSON error fixing

This is particularly relevant to your planned Nemotron judicial extraction pipeline.

Suppose an LLM returns:

```text
{
  "court": "Supreme Court",
  "case_number": "123/2025",
}
```

The trailing comma makes this invalid JSON.

A suitable recovery workflow would be:

```text
LLM Output
     ↓
JSON Parsing
     │
     ├── Valid → Schema Validation
     │
     └── Invalid
             ↓
       Deterministic Repair Where Safe
             ↓
          Parse Again
             │
             ├── Valid → Schema Validation
             │
             └── Invalid
                     ↓
              Constrained AI Repair
                     ↓
              Parse + Validate Again
                     │
                     ├── Valid → Evidence Checks
                     │
                     └── Invalid → Re-extraction / Review
```

### What should a JSON repair model do?

It should preserve existing extracted facts, correct structural issues and avoid inventing missing information.

If a field cannot be recovered from the original output, return an appropriate missing value or re-extract that field using the original document.

A structurally repaired JSON object should never automatically be considered factually correct.

---

## 24.75 Structured repair prompt

```python
REPAIR_PROMPT = """
You are a structured JSON repair assistant.

Repair the supplied JSON output according
to the provided schema.

Rules:

1. Preserve all recoverable factual values.
2. Do not invent missing information.
3. Correct only structural or formatting errors.
4. Use null for unknown nullable fields.
5. Do not alter party names, case numbers
   or dates without evidence.
6. Return only the corrected JSON object.

Schema:
{schema}

Invalid output:
{invalid_output}
"""
```

For production use, pass the malformed output as untrusted data, constrain the output schema when supported, validate the response and record the repair history.

---

# Part O: Practical Project — Automated Judicial Metadata Cleaning Pipeline

This is the most relevant practical exercise for your existing judicial data project.

## 24.76 Problem statement

You receive metadata from different judicial data sources.

```python
records = [

    {
        "source_id": "SRC101",
        "court": " Supreme Court ",
        "case_number": "CA/123/2020",
        "date": "10/01/2025",
        "format": "PDF"
    },

    {
        "source_id": "SRC102",
        "court": "SC",
        "case_number": "CA 123/2020",
        "date": "2025-01-10",
        "format": "HTML"
    },

    {
        "source_id": "SRC103",
        "court": "Bombay HC",
        "case_number": "WP/456/2022",
        "date": "2025-02-15",
        "format": "PDF"
    },

    {
        "source_id": "SRC104",
        "court": None,
        "case_number": "WP/789/2023",
        "date": "Invalid",
        "format": "PDF"
    }
]
```

The objective is to normalize the records, resolve known entities, validate metadata, identify duplicate candidates and preserve source provenance.

---

## 24.77 Step 1: Create master data

```python
COURT_MASTER = {

    "COURT001": {
        "name": "Supreme Court of India",
        "aliases": [
            "Supreme Court",
            "Supreme Court of India",
            "SC"
        ]
    },

    "COURT002": {
        "name": "Bombay High Court",
        "aliases": [
            "Bombay High Court",
            "Bombay HC",
            "High Court of Bombay"
        ]
    }
}
```

---

## 24.78 Step 2: Build an alias lookup

```python
def normalize_name(value):

    if not isinstance(value, str):
        raise ValueError("Invalid entity name")

    value = unicodedata.normalize(
        "NFC",
        value
    )

    return " ".join(
        value.casefold().split()
    )


alias_lookup = {}

for court_id, details in COURT_MASTER.items():

    for alias in details["aliases"]:

        key = normalize_name(alias)

        existing = alias_lookup.get(key)

        if existing and existing != court_id:

            raise ValueError(
                "Conflicting court aliases"
            )

        alias_lookup[key] = court_id
```

Resolve known aliases:

```python
def resolve_court(value):

    key = normalize_name(value)

    court_id = alias_lookup.get(key)

    if court_id is None:

        raise ValueError(
            "Unresolved court"
        )

    return court_id
```

Unknown court names are not arbitrarily assigned to existing master records.

They can be processed through a separate candidate matching and review workflow.

---

## 24.79 Step 3: Normalize case numbers

For this example, assume the sources use a known pattern containing a case type, registration number and year.

```python
import re


def normalize_case_number(value):

    match = re.fullmatch(

        r"([A-Z]+)[/\s-]*(\d+)[/\s-]+(\d{4})",

        value.strip().upper()
    )

    if not match:
        raise ValueError(
            "Unsupported case number format"
        )

    case_type, number, year = match.groups()

    return {
        "case_type": case_type,
        "case_number": str(int(number)),
        "case_year": int(year)
    }
```

```python
print(
    normalize_case_number(
        "CA/123/2020"
    )
)
```

Output:

```json
{
  "case_type": "CA",
  "case_number": "123",
  "case_year": 2020
}
```

Real judicial case-number formats vary significantly. Production parsing should use source-specific rules and preserve the original identifier, including meaningful leading zeros.

---

## 24.80 Step 4: Create a normalized schema

```python
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class NormalizedJudgment(BaseModel):

    source_id: str = Field(min_length=1)

    court_id: str

    court_name: str

    case_type: str

    case_number: str

    case_year: int = Field(
        ge=1800,
        le=2100
    )

    judgment_date: date

    document_format: Literal[
        "PDF",
        "HTML"
    ]
```

The permitted year range is an illustrative application rule, not a universal judicial data restriction.

---

## 24.81 Step 5: Normalize and validate every record

```python
def normalize_record(record):

    court_id = resolve_court(
        record["court"]
    )

    case_details = normalize_case_number(
        record["case_number"]
    )

    judgment_date = normalize_date(
        record["date"]
    )

    normalized = {

        "source_id": record["source_id"],

        "court_id": court_id,

        "court_name": (
            COURT_MASTER[court_id]["name"]
        ),

        **case_details,

        "judgment_date": judgment_date,

        "document_format": (
            record["format"].upper()
        )
    }

    return NormalizedJudgment.model_validate(
        normalized
    )
```

---

## 24.82 Step 6: Separate valid and rejected records

```python
valid_records = []

rejected_records = []

for record in records:

    try:

        normalized = normalize_record(
            record
        )

        valid_records.append(
            normalized.model_dump(
                mode="json"
            )
        )

    except (ValueError, TypeError, KeyError) as exc:

        rejected_records.append({

            "source_id": record.get("source_id"),

            "reason": str(exc),

            "original_record": record
        })
```

Convert valid records into a DataFrame:

```python
df = pd.DataFrame(valid_records)
```

Expected results:

| Metric | Count |
|---|---:|
| Input records | 4 |
| Successfully normalized | 3 |
| Rejected | 1 |
| Validation success rate | 75% |

The rejected record remains available for investigation rather than being silently discarded.

---

## 24.83 Step 7: Identify duplicate candidates

```python
candidate_keys = [

    "court_id",

    "case_type",

    "case_number",

    "case_year",

    "judgment_date"
]

candidates = df[

    df.duplicated(

        subset=candidate_keys,

        keep=False
    )
]
```

Expected candidate records:

| Source ID | Court | Case number | Format |
|---|---|---|---|
| SRC101 | Supreme Court of India | CA 123/2020 | PDF |
| SRC102 | Supreme Court of India | CA 123/2020 | HTML |

These records share the same normalized metadata.

They should now undergo appropriate document identity verification before canonical consolidation.

---

## 24.84 Step 8: Select canonical documents

For demonstration, assume that independent verification has confirmed that SRC101 and SRC102 contain the same judgment.

```python
df["format_priority"] = (

    df["document_format"].map({

        "PDF": 2,

        "HTML": 1
    })
)

canonical = (

    df.sort_values(

        ["format_priority", "source_id"],

        ascending=[False, True]
    )

    .drop_duplicates(

        subset=candidate_keys,

        keep="first"
    )

    .copy()
)
```

Expected canonical records:

| Source ID | Court | Case number | Format |
|---|---|---|---|
| SRC101 | Supreme Court of India | CA 123/2020 | PDF |
| SRC103 | Bombay High Court | WP 456/2022 | PDF |

This grouping-based implementation is only appropriate for the toy dataset under the stated duplicate-confirmation assumption.

In production, use a verified duplicate-cluster identifier rather than grouping every record solely by these metadata fields.

---

## 24.85 Step 9: Preserve source-to-canonical mapping

```python
from uuid import uuid4

canonical["canonical_id"] = [

    str(uuid4())

    for _ in range(len(canonical))
]

mapping = df.merge(

    canonical[
        candidate_keys + ["canonical_id"]
    ],

    on=candidate_keys,

    how="left",

    validate="many_to_one"
)
```

Illustrative mapping:

| Source ID | Canonical ID |
|---|---|
| SRC101 | UUID-A |
| SRC102 | UUID-A |
| SRC103 | UUID-B |

In a production system, canonical UUIDs should be persisted and reused on subsequent pipeline executions instead of being regenerated every time.

---

## 24.86 Step 10: Generate a data quality report

```python
quality_report = {

    "total_input_records": len(records),

    "valid_records": len(valid_records),

    "rejected_records": len(rejected_records),

    "canonical_records": len(canonical),

    "redundant_records": (
        len(valid_records) - len(canonical)
    ),

    "validation_success_rate": round(

        len(valid_records)
        / len(records)
        * 100,

        2
    )
}
```

Expected output:

```json
{
  "total_input_records": 4,
  "valid_records": 3,
  "rejected_records": 1,
  "canonical_records": 2,
  "redundant_records": 1,
  "validation_success_rate": 75.0
}
```

This report can be used as the basis for a data ingestion monitoring dashboard.

---

# Part P: Production-Ready Data Quality Architecture

## 24.87 Proposed judicial preprocessing architecture

Considering your existing judicial ingestion requirements:

```text
PUBLIC DATA SOURCES
 HTML + JSON / PDF + JSON
             │
             ▼
         RAW S3 BUCKET
             │
             ▼
 Assign Source UUID + Preserve Source URL
             │
             ▼
      Source-Specific Adapters
             │
             ▼
       Metadata Normalization
             │
             ├── Court Master
             ├── Judge Master
             ├── Party Master
             └── Case Type Master
             │
             ▼
       Entity Resolution
             │
             ▼
       Metadata Validation
             │
       ┌─────┴─────┐
       ▼           ▼
     Valid       Invalid
       │           │
       │      Quarantine / Review
       ▼
 Preprocessing Duplicate Detection
       │
       ▼
   Verify Duplicate Candidates
       │
       ▼
    Canonical Selection
       │
       ├── Source-to-Canonical Mapping
       │
       ▼
       CLEAN S3
 Unique Canonical Documents + Metadata
       │
       ▼
 Text Extraction / OCR Where Required
       │
       ▼
    Nemotron Analysis
       │
       ▼
     JSON Parsing
       │
       ├── Failure → Repair / Re-extraction
       │                    │
       │◄───────────────────┘
       ▼
    Schema Validation
       │
       ▼
 Evidence and Business Rule Validation
       │
       ▼
 PostgreSQL / OpenSearch
       │
       ▼
 Data Quality Monitoring
```

This proposed architecture follows your preference for canonical deduplication before Nemotron processing rather than introducing a separate post-Nemotron deduplication stage.

---

## 24.88 What is a quarantine dataset?

A quarantine dataset stores records that cannot safely proceed through the normal processing pipeline.

Example:

```json
{
  "document_id": "DOC101",
  "source": "source_a",
  "processing_stage": "metadata_validation",
  "error_type": "INVALID_JUDGMENT_DATE",
  "raw_value": "32/15/2025",
  "retryable": false,
  "status": "requires_review"
}
```

### Quarantine vs Dead Letter Queue

| Quarantine | Dead Letter Queue |
|---|---|
| Stores questionable or invalid data | Stores messages that failed processing |
| Usually related to data quality | Usually related to job execution |
| May require manual correction | May require replay or infrastructure recovery |
| Example: Invalid case metadata | Example: Repeated LLM API timeout |

An invalid case number and an unavailable LLM provider are different problems and should have different recovery policies.

---

## 24.89 What is data lineage?

Data lineage describes where information originated and how it was transformed throughout a system.

```text
Source Website
      ↓
Raw Document
      ↓
Source UUID
      ↓
Normalized Metadata
      ↓
Canonical Judgment
      ↓
OCR Text
      ↓
LLM Extraction
      ↓
Database Record
      ↓
Search Result / Dashboard
```

A reliable lineage record might contain:

```json
{
  "source_uuid": "SRC101",
  "canonical_uuid": "DOC501",
  "source_url": "<original-source-url>",
  "normalization_version": "v1",
  "schema_version": "v2",
  "extraction_model": "configured-model",
  "processing_status": "completed"
}
```

Lineage is particularly important in legal technology because a user may need to verify the original authority supporting an extracted claim.

---

## 24.90 Data cleaning pipeline versioning

Suppose you improve your court normalization rules.

Previously:

```text
Bombay HC → Bombay High Court
```

Later, you introduce separate authority identifiers for specific benches and jurisdictions.

Without versioning, it becomes difficult to determine which transformation rules were applied to older records.

Maintain versions for:

| Component | Example |
|---|---|
| Source adapter | `source_adapter_v2` |
| Metadata schema | `judgment_schema_v3` |
| Normalization rules | `normalization_v4` |
| Master data | `court_master_v2` |
| Duplicate policy | `deduplication_v1` |
| Extraction prompt | `judgment_extraction_v5` |
| AI model configuration | `model_config_v2` |

Versioning improves reproducibility, auditing and selective reprocessing.

---

## 24.91 Automated data quality monitoring

A suitable dashboard could display the following metrics.

| KPI | Meaning |
|---|---|
| Total source records | Number of discovered records |
| Valid records | Records passing validation |
| Rejected records | Records requiring investigation |
| Duplicate candidates | Potential duplicate records |
| Confirmed duplicates | Verified redundant records |
| Canonical documents | Unique retained documents |
| Unresolved entities | Records requiring master-data resolution |
| OCR failure rate | Failed OCR operations |
| JSON parsing failure rate | Invalid extraction outputs |
| Schema validation failure rate | Outputs violating the schema |
| AI extraction success rate | Successfully extracted records |
| Data freshness | Time since the latest source update |
| Processing throughput | Documents processed per hour |
| Average cost per document | Processing expenditure per record |

This is also an excellent example of how your legal data pipeline connects to the dashboard and MIS responsibilities of your target job role.

---

# Part Q: Data Drift and Quality Monitoring

## 24.92 What is data drift?

Data drift occurs when the statistical characteristics of incoming data change over time.

### Example

Previously, your judicial pipeline received:

| Format | Proportion |
|---|---:|
| Text PDF | 80% |
| Scanned PDF | 15% |
| HTML | 5% |

Later, the proportions change:

| Format | Proportion |
|---|---:|
| Text PDF | 30% |
| Scanned PDF | 65% |
| HTML | 5% |

The OCR workload may increase dramatically even if the total document count remains unchanged.

This change in the incoming data distribution is data drift.

---

## 24.93 Data drift vs concept drift vs schema drift

| Drift type | Meaning | Example |
|---|---|---|
| Data drift | Distribution of input features changes | More scanned documents arrive |
| Concept drift | Relationship between inputs and expected outcomes changes | Customer behavior changes after a market shift |
| Schema drift | Structure or data types change | Website changes `case_no` to `case_number` |
| Data quality degradation | Validity or completeness deteriorates | Missing judge names increase |

Concept drift is primarily relevant to predictive models. Schema drift and data quality degradation are particularly important for scraping and ingestion pipelines.

---

## 24.94 Detecting schema drift

```python
EXPECTED_COLUMNS = {

    "case_number",

    "court",

    "judgment_date",

    "document_url"
}

actual_columns = set(df.columns)

missing_columns = (
    EXPECTED_COLUMNS - actual_columns
)

unexpected_columns = (
    actual_columns - EXPECTED_COLUMNS
)

if missing_columns:

    print(
        "Missing columns:",
        missing_columns
    )

if unexpected_columns:

    print(
        "Unexpected columns:",
        unexpected_columns
    )
```

In a scraping application, this can help detect when a source website has changed its response structure.

You should also monitor null percentages, record counts, value distributions and extraction errors because a parser can become incorrect without changing its output column names.

---

# Part R: Practical Coding Interview Questions

## Question 1: Calculate missing-value percentages

```python
missing_percentage = (

    df.isna()

    .mean()

    .mul(100)

    .sort_values(ascending=False)
)
```

This helps identify which columns have the largest completeness problems.

---

## Question 2: Replace empty strings with missing values

```python
df = df.replace(

    r"^\s*$",

    pd.NA,

    regex=True
)
```

This converts empty or whitespace-only strings into missing values.

---

## Question 3: Normalize column names

```python
df.columns = (

    df.columns

    .str.strip()

    .str.lower()

    .str.replace(r"\s+", "_", regex=True)
)
```

Example:

```text
" Employee Name " → employee_name

"Joining Date" → joining_date
```

After normalization, check whether different original names have accidentally become identical.

---

## Question 4: Identify invalid numerical values

```python
raw = df["salary"]

converted = pd.to_numeric(
    raw,
    errors="coerce"
)

invalid = df[
    raw.notna()
    & converted.isna()
]
```

This distinguishes invalid numerical representations from values that were already missing.

---

## Question 5: Find duplicate records using multiple columns

```python
duplicates = df[

    df.duplicated(

        subset=[

            "court_id",

            "case_number",

            "judgment_date"
        ],

        keep=False
    )
]
```

The selected fields define duplicate candidates. Confirm that the combination actually identifies the intended entity before removing records.

---

## Question 6: Retain the most recently updated record

```python
latest = (

    df.sort_values(

        ["updated_at", "record_id"],

        ascending=[False, True]
    )

    .drop_duplicates(

        subset=["case_id"],

        keep="first"
    )
)
```

The secondary sorting key makes tie-breaking deterministic.

This is appropriate when maintaining the latest state of a case, but not when historical case updates must also be retained.

---

## Question 7: Normalize categorical values using a dictionary

```python
mapping = {

    "it": "Information Technology",

    "information technology":
        "Information Technology",

    "hr": "Human Resources",

    "human resources":
        "Human Resources"
}

normalized = (

    df["department"]

    .str.strip()

    .str.casefold()
)

df["department_normalized"] = (
    normalized.map(mapping)
)
```

Unknown categories become missing values in the mapped column and can be reviewed separately.

---

## Question 8: Detect referential integrity violations

Suppose transaction records reference customer IDs that should exist in a customer master table.

```python
invalid_transactions = transactions[

    transactions["customer_id"].isna()

    | ~transactions["customer_id"].isin(

        customers["customer_id"]
    )
]
```

This identifies records with missing or unknown customer references.

The same technique can be applied to court IDs, judge IDs and case-type master IDs.

---

## Question 9: Clip extreme numerical values

```python
lower = df["amount"].quantile(0.01)

upper = df["amount"].quantile(0.99)

df["amount_clipped"] = (

    df["amount"].clip(

        lower=lower,

        upper=upper
    )
)
```

This is a form of winsorization.

It may be useful for selected predictive model features, but you should not replace actual financial transaction amounts with clipped values in accounting reports.

---

## Question 10: Build a basic data quality summary

```python
def profile_dataframe(df):

    return pd.DataFrame({

        "dtype": df.dtypes.astype(str),

        "missing_count": df.isna().sum(),

        "missing_pct": (
            df.isna().mean() * 100
        ),

        "unique_count": df.nunique()
    })
```

Usage:

```python
quality_summary = profile_dataframe(df)

print(quality_summary)
```

This can serve as the foundation of an automated data profiling utility.

---

# Part S: Important Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is data preprocessing?** | Preparing raw data into a consistent and usable representation for analysis or model execution. |
| **2. What is data cleaning?** | Identifying and resolving incomplete, inconsistent, invalid or duplicate information. |
| **3. What is data profiling?** | Examining the structure, distributions and quality characteristics of a dataset. |
| **4. What are the main data quality dimensions?** | Accuracy, completeness, consistency, validity, uniqueness and timeliness. |
| **5. What is MCAR?** | Missing Completely At Random: missingness is unrelated to observed or unobserved data. |
| **6. What is MAR?** | Missing At Random: missingness can depend on observed information. |
| **7. What is MNAR?** | Missing Not At Random: missingness depends on missing or other unobserved information. |
| **8. What is imputation?** | Estimating or replacing missing values using an explicitly defined method. |
| **9. When should median imputation be used?** | When numerical observations contain extreme values or suitable skewed distributions. |
| **10. What is KNN imputation?** | Estimating missing numerical values using similar observations. |
| **11. What is interpolation?** | Estimating missing values between known observations. |
| **12. What is data deduplication?** | Identifying and resolving records representing redundant logical information. |
| **13. What is exact matching?** | Matching records according to identical specified values. |
| **14. What is fuzzy matching?** | Identifying probable matches despite differences in representation. |
| **15. What is Levenshtein distance?** | Minimum number of insertions, deletions and substitutions required to transform one string into another. |
| **16. What is Jaro-Winkler similarity?** | A string similarity measure that incorporates character matching, ordering and common prefixes. |
| **17. What is Soundex?** | A phonetic encoding algorithm used to generate pronunciation-based matching candidates. |
| **18. What is Jaccard similarity?** | Intersection size divided by union size for two sets. |
| **19. What is entity resolution?** | Determining whether different records refer to the same real-world entity. |
| **20. What is master data management?** | Maintaining authoritative representations of important business entities. |
| **21. What is blocking?** | Restricting comparisons to plausible candidate groups to reduce matching complexity. |
| **22. What is an outlier?** | An observation substantially different from other observations. |
| **23. What is a Z-score?** | The number of standard deviations a value lies from the mean. |
| **24. What is IQR?** | The difference between the 75th and 25th percentiles. |
| **25. What is Isolation Forest?** | An anomaly-detection algorithm based on how easily observations can be isolated by randomized trees. |
| **26. Should outliers always be removed?** | No. Outliers may represent legitimate unusual events. |
| **27. What is one-hot encoding?** | Representing categorical values using separate indicator features. |
| **28. What is ordinal encoding?** | Mapping categories to numerical representations, especially when a meaningful order exists. |
| **29. What is target encoding?** | Representing categorical values using estimated target statistics. |
| **30. What is high cardinality?** | A feature containing many distinct values. |
| **31. What is feature scaling?** | Transforming numerical features to suitable comparable scales. |
| **32. What is standardization?** | Centering values using the mean and scaling using standard deviation. |
| **33. What is min-max normalization?** | Rescaling values according to their minimum and maximum. |
| **34. What is RobustScaler?** | A scaler using the median and quantile range. |
| **35. Do decision trees require scaling?** | Generally no, because their splits rely on feature thresholds. |
| **36. What is feature engineering?** | Creating useful input features from existing information. |
| **37. What is stemming?** | Heuristically reducing words to approximate roots. |
| **38. What is lemmatization?** | Converting words into appropriate dictionary forms. |
| **39. What is Unicode normalization?** | Converting selected equivalent Unicode representations into consistent forms. |
| **40. What is Pydantic?** | A Python library for structured object validation and serialization. |
| **41. What is Pandera?** | A library for validating tabular data structures. |
| **42. What is data leakage?** | Using information that would not legitimately be available during prediction. |
| **43. Why split data before preprocessing?** | To prevent test information from influencing learned preprocessing parameters. |
| **44. What is a Scikit-learn Pipeline?** | A sequence of preprocessing and estimation steps managed as one workflow. |
| **45. What is ColumnTransformer?** | A mechanism for applying different transformations to different feature subsets. |
| **46. What is data lineage?** | Tracking data origins, transformations and downstream usage. |
| **47. What is schema drift?** | Changes in the expected structure or types of incoming data. |
| **48. What is data drift?** | Changes in input data distributions over time. |
| **49. What is a quarantine dataset?** | Storage for records that cannot safely proceed through normal processing. |
| **50. How can AI help with data cleaning?** | By assisting ambiguous schema mapping, entity resolution, extraction, classification and data quality interpretation. |

---

# Part T: Scenario-Based Interview Questions

## Scenario 1: You have five million documents from multiple sources. How would you identify duplicates?

**Suggested answer:**

I would first identify exact binary duplicates using cryptographic file hashes.

I would then normalize the source metadata into a common schema, including court identifiers, case numbers, dates and document types.

For near-duplicate detection, I would generate candidate records using blocking techniques rather than performing exhaustive pairwise comparisons.

Candidate matches would be verified using additional metadata and document similarity before canonical consolidation.

Finally, I would retain the preferred canonical document and maintain source-to-canonical mappings for traceability.

---

## Scenario 2: How would you normalize court and judge names?

I would create authoritative master datasets with stable identifiers and maintain alias mappings for known variations.

I would first apply deterministic text normalization and exact alias matching.

For unresolved records, I would use phonetic and fuzzy matching algorithms such as Soundex, Levenshtein and Jaro-Winkler to generate candidates.

I would validate candidates using contextual information such as court, jurisdiction and authoritative identifiers, while routing uncertain matches for review.

---

## Scenario 3: Your LLM produces malformed JSON for 5% of documents

I would separate syntactic parsing failures from schema and factual validation failures.

For recoverable formatting errors, I would apply safe deterministic repair. For more complex failures, I would use constrained AI repair or re-extraction from the original document.

Every repaired result would pass schema and business validation again.

I would also analyze whether specific document types, input sizes or prompts contribute disproportionately to the failure rate.

---

## Scenario 4: Your manager provides a dataset with 30% missing revenue

I would determine whether the missing values represent unsubmitted reports, technical failures or another business condition.

I would attempt recovery from authoritative source systems before considering any estimation.

For official MIS reporting, I would normally preserve unrecoverable revenue as unavailable and communicate the reporting coverage.

I would not automatically replace unknown revenue with zero or an average.

---

## Scenario 5: Your model has 99% test accuracy but performs poorly in production

I would investigate data leakage, duplicate records across datasets, temporal splitting errors and preprocessing leakage.

I would also compare production and training data distributions to identify drift.

For document-based models, I would ensure that different versions of the same document do not appear across training and evaluation datasets.

I would use more realistic validation splits and evaluate the complete preprocessing and prediction pipeline.

---

## Scenario 6: A court website changes its HTML structure

I would implement schema and extraction-quality checks to detect structural changes.

Unexpected records would be quarantined instead of being silently inserted into the clean dataset.

I would update and version the relevant source adapter, test it against representative pages and selectively reprocess affected records.

This prevents a scraper change from contaminating the entire data warehouse.

---

## Scenario 7: Would you use an LLM for every data cleaning operation?

No.

For well-defined transformations such as date parsing, duplicate hashing, type conversion and numerical validation, deterministic code is generally faster, cheaper and more reliable.

I would use LLMs selectively for operations requiring semantic understanding, such as ambiguous column mapping, document classification or context-aware extraction.

AI-generated transformations would still be validated against explicit rules and source evidence.

---

## Scenario 8: How would you process a 100 GB dataset with limited RAM?

I would use incremental reading, column pruning, partitioned processing and bounded memory usage.

For exact duplicates, I would consider hash-based partitioning or database uniqueness constraints.

For fuzzy matching, I would use blocking and candidate-generation techniques to avoid exhaustive comparisons.

I would use suitable storage and analytical engines such as Parquet, DuckDB or Polars depending on the workload.

---

## Scenario 9: How would you prevent incorrect automatic merging of judges?

I would not rely exclusively on name similarity.

I would combine normalized names, phonetic keys, authoritative identifiers, court information and other reliable contextual metadata.

The matching system would use calibrated thresholds and a review workflow for ambiguous records.

I would prioritize precision for automatic merging because incorrectly combining two individuals can create substantial downstream data integrity problems.

---

# Part U: How to Explain Your Professional Experience

Your judicial data ingestion project provides relevant examples for a substantial portion of this topic.

| Your project | Applicable concept |
|---|---|
| Supreme Court and High Court datasets | Large-scale data profiling |
| Multiple judicial data sources | Schema normalization |
| HTML and PDF judgments | Cross-format duplicate detection |
| Court master creation | Master data management |
| Judge name normalization | Entity resolution |
| Soundex matching | Phonetic candidate generation |
| String matching | Fuzzy matching |
| Canonical document selection | Deduplication |
| Source URL preservation | Data provenance |
| Source-to-canonical mapping | Data lineage |
| Scanned judgment processing | OCR preprocessing |
| Nemotron extraction | AI-assisted structured transformation |
| JSON repair workflow | Structured output recovery |
| PostgreSQL | Referential integrity and constraints |
| Clean S3 storage | Validated canonical dataset |
| OpenSearch indexing | Downstream data consumption |
| Case tracking scrapers | Schema drift detection |
| Administrative dashboard | Data quality monitoring |

### Interview-ready explanation

> In my current role, I have worked on AI-powered legal technology applications and large-scale judicial data ingestion requirements involving structured, semi-structured and unstructured information.
>
> My approach to data preprocessing involves normalizing metadata from different sources into a common schema, resolving entities through master data and matching techniques, identifying duplicate documents and maintaining source-to-canonical mappings.
>
> For unstructured judicial documents, the processing architecture includes text extraction or OCR followed by LLM-based structured metadata extraction. The extracted results require JSON parsing, schema validation and business-rule verification.
>
> I understand the importance of preserving original source information, avoiding incorrect entity merges, maintaining data lineage and monitoring data quality throughout the pipeline.
>
> I prefer deterministic preprocessing wherever exact rules are available and use AI selectively for tasks requiring semantic understanding.

Keep the distinction between features you have implemented and components that are still part of your proposed pipeline when discussing your experience.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| Data profiling | Understand the dataset before transforming it |
| Data cleaning | Resolve data quality problems |
| Preprocessing | Prepare data for downstream usage |
| MCAR | Missingness unrelated to data |
| MAR | Missingness explained by observed data |
| MNAR | Missingness depends on unobserved data |
| Imputation | Estimate missing values |
| Interpolation | Estimate between known values |
| Exact matching | Identical specified values |
| Fuzzy matching | Similar but nonidentical values |
| Levenshtein | Character edit distance |
| Jaro-Winkler | Name-oriented string similarity |
| Soundex | Phonetic encoding |
| Jaccard | Set intersection divided by union |
| Blocking | Reduce candidate comparisons |
| Entity resolution | Determine real-world identity |
| MDM | Authoritative master records |
| Canonical document | Selected representative document |
| SHA-256 | Cryptographic content fingerprint |
| Z-score | Distance from mean in standard deviations |
| IQR | Q3 minus Q1 |
| MAD | Median absolute deviation |
| Isolation Forest | Randomized isolation-based anomaly detection |
| One-hot encoding | Separate indicator columns |
| Ordinal encoding | Numerically represented categories |
| Target encoding | Target-statistic-based features |
| StandardScaler | Mean and standard deviation |
| MinMaxScaler | Minimum and maximum |
| RobustScaler | Median and quantile range |
| Feature engineering | Create useful derived variables |
| Pydantic | Individual record validation |
| Pandera | Tabular data validation |
| Data leakage | Unavailable information influencing models |
| Data lineage | Trace data transformations and origins |
| Schema drift | Changes in data structure |
| Data drift | Changes in input distribution |
| Quarantine | Isolate problematic records |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| Data cleaning fundamentals | Very High |
| Missing-value handling | Very High |
| Duplicate detection | Very High |
| Data normalization | Very High |
| Data quality dimensions | Very High |
| Exact vs fuzzy matching | Very High |
| Entity resolution | Very High |
| Master data management | Very High |
| Levenshtein distance | Very High |
| Soundex | Very High |
| Schema validation | Very High |
| Pydantic | Very High |
| AI-assisted data cleaning | Very High |
| Data leakage | Very High |
| Automated preprocessing pipelines | Very High |
| Feature scaling | High |
| Categorical encoding | High |
| Outlier detection | High |
| Isolation Forest | High |
| Scikit-learn Pipeline | High |
| ColumnTransformer | High |
| Data lineage | High |
| Schema drift | High |
| Pandera | High |
| KNN imputation | Medium to High |
| MinHash and SimHash | Medium to High |
| Target encoding | Medium |
| Advanced imputation methods | Medium |

The code examples are educational and have not been independently executed here. Matching thresholds, canonical selection policies, schema restrictions and data quality rules are illustrative and require validation against actual source data.

---

# The Most Important Takeaway

A reliable AI application should follow this principle:

```text
DETERMINISTIC CODE
    → Perform exact transformations

FUZZY MATCHING
    → Identify probable equivalent records

MACHINE LEARNING
    → Detect patterns and anomalies

LLM
    → Interpret ambiguous or unstructured information

VALIDATION
    → Verify outputs against schemas and evidence

HUMAN REVIEW
    → Resolve consequential uncertain decisions

DATA LINEAGE
    → Preserve traceability throughout the process
```

**A strong AI Engineer should know how to improve data quality before AI processing, validate information after AI processing and prevent incorrect data from reaching production systems.**

---

# Preparation Progress: 24/48 Topics (50%)

We have now completed half of the entire interview preparation roadmap.

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 7/17 | 41.18% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **24/48** | **50%** |

`██████████░░░░░░░░░░` **50%**

---

# Next: Topic 25 — ETL, ELT and Data Engineering Pipelines

The next topic is particularly important for both your existing judicial datahouse project and your target AI Engineer role.

| Upcoming concept | What you will learn |
|---|---|
| ETL | Extract, Transform, Load |
| ELT | Extract, Load, Transform |
| Data pipelines | End-to-end data movement |
| Batch processing | Process grouped workloads |
| Stream processing | Process continuously arriving events |
| Full vs incremental loading | Efficient dataset updates |
| CDC | Change Data Capture |
| Watermarks | Track incremental processing progress |
| Checkpointing | Resume interrupted processing |
| Idempotency | Prevent duplicate processing effects |
| Data warehouse | Centralized analytical storage |
| Data lake | Raw and flexible data storage |
| Data lakehouse | Combined lake and warehouse capabilities |
| Medallion architecture | Bronze, Silver and Gold layers |
| Data partitioning | Efficient storage and processing |
| Airflow | Workflow orchestration |
| DAG | Task dependencies and execution ordering |
| Backfilling | Process historical or missed data |
| Slowly Changing Dimensions | Track historical entity changes |
| Pipeline monitoring | Track failures, throughput and freshness |
| AI-powered ETL | Integrate LLM extraction into data pipelines |
| AWS architecture | S3, SQS, ECS and RDS |
| Practical project | Build an automated end-to-end data pipeline |

This topic will help you explain how to build systems that automatically **collect, clean, transform, validate, store and continuously update millions of records**.
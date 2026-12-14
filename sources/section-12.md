# Topic 12: AI-Powered Data Analysis

This is one of the core topics for your AI Engineer interview because your job description specifically requires:

- Developing AI-powered solutions for data analysis and reporting.
- Writing Python scripts for data extraction, transformation and analysis.
- Generating meaningful business insights and visualizations.
- Tracking business performance, productivity and operational metrics.

As an AI Engineer, you should understand not only how to develop LLM applications but also **how to convert raw business data into meaningful information that management can use to make decisions.**

# Part A: Data Analytics Fundamentals

## 12.1 What is data analysis?

Data analysis is the process of inspecting, cleaning, transforming and interpreting data to discover useful information and support decision-making.

### Layman's example

Suppose you own a clothing store.

You have the following data:

| Month | Revenue | Expenses | Customers |
|---|---:|---:|---:|
| August | ₹5 lakh | ₹3 lakh | 500 |
| September | ₹6 lakh | ₹4 lakh | 600 |
| October | ₹8 lakh | ₹5 lakh | 800 |
| November | ₹4 lakh | ₹3.5 lakh | 400 |

Looking at the raw data is not enough.

As a business owner, you want to know:

- Which month performed best?
- Why did November sales decline?
- Is the business profitable?
- How much does each customer spend?
- Are expenses increasing faster than revenue?
- What could happen next month?
- What actions should management take?

Data analysis helps answer these questions.

---

## 12.2 Four types of data analytics

This is a **very important interview question**.

| Type | Question answered | Example |
|---|---|---|
| Descriptive analytics | What happened? | November revenue declined by 50% |
| Diagnostic analytics | Why did it happen? | Customer visits declined significantly |
| Predictive analytics | What might happen next? | December revenue may decline further |
| Prescriptive analytics | What should we do? | Improve customer acquisition or inventory availability |

### 1. Descriptive Analytics

Descriptive analytics summarizes historical information.

```text
Historical Data
      ↓
Calculate Metrics
      ↓
Identify What Happened
```

Examples:

- Total monthly revenue.
- Average employee productivity.
- Number of customer complaints.
- Highest-performing region.
- Monthly profit margin.

Technologies commonly used include SQL, Pandas, Excel and dashboards.

### 2. Diagnostic Analytics

Diagnostic analytics investigates the reasons behind a business outcome.

Suppose November revenue declined by 50%.

You investigate:

```text
Revenue Declined
       ↓
Analyze Regional Sales
       ↓
Analyze Product Categories
       ↓
Analyze Customer Visits
       ↓
Analyze Inventory Availability
       ↓
Identify Potential Contributing Factors
```

An AI agent is particularly useful here because the investigation path may change depending on intermediate findings.

### 3. Predictive Analytics

Predictive analytics uses historical data and statistical or machine learning models to estimate future outcomes.

Examples:

| Business problem | Prediction |
|---|---|
| Retail | Next month's product demand |
| Finance | Future cash flow |
| HR | Employee attrition probability |
| Customer support | Expected ticket volume |
| Inventory | Upcoming stock requirements |
| Sales | Expected quarterly revenue |

Common techniques include linear regression, time-series forecasting, random forests, gradient boosting and neural networks.

An LLM is not inherently a reliable forecasting model. For numerical forecasts, use validated statistical or machine learning models and let the LLM explain the results.

### 4. Prescriptive Analytics

Prescriptive analytics recommends actions based on available data, predictions and business constraints.

For example:

```text
Prediction:
Product A may run out of stock next week.

Recommendation:
Reorder additional inventory before the expected stockout.
```

More sophisticated prescriptive systems use optimization algorithms, simulation and constraint-based decision-making.

### Complete analytics example

| Analytics type | Business insight |
|---|---|
| Descriptive | Revenue declined by 30% |
| Diagnostic | Electronics accounted for most of the decline |
| Predictive | Demand may remain below target next month |
| Prescriptive | Investigate stock availability and review product pricing |

---

# Part B: Understanding Business Metrics

Before building an AI data analyst, you need to understand the terminology used in business reporting.

## 12.3 What is a KPI?

KPI stands for **Key Performance Indicator**.

A KPI is a measurable indicator used to assess progress toward an important business objective.

### Metric vs KPI

Every KPI is a metric, but not every metric is a KPI.

| Metric | KPI? |
|---|---|
| Number of website visitors | Depends on business objective |
| Number of employees | Generally contextual information |
| Monthly revenue compared with target | Yes, if revenue growth is an objective |
| Customer retention rate | Yes, if retention is an objective |
| Number of database records | Usually not a business KPI |
| Percentage of orders delivered on time | Yes, if delivery performance is important |

A metric measures something. A KPI measures something important to achieving a defined objective.

---

## 12.4 Important financial KPIs

| KPI | Formula | Meaning |
|---|---|---|
| Revenue | Sum of recognized sales revenue | Income generated from business activities |
| Expenses | Sum of relevant expenses | Cost of operating the business |
| Profit | Revenue − Expenses | Amount remaining after applicable expenses |
| Profit margin | Profit ÷ Revenue × 100 | Profit earned per ₹100 of revenue |
| Revenue growth | Change in revenue ÷ Previous revenue × 100 | How quickly revenue changes |
| Target achievement | Actual revenue ÷ Target revenue × 100 | Percentage of target achieved |
| Average order value | Sales revenue ÷ Number of orders | Average revenue per order |
| Cost per transaction | Total processing cost ÷ Transactions | Cost of processing one transaction |

### Example

Suppose a company generates:

```text
Revenue: ₹10,00,000
Expenses: ₹7,00,000
Revenue target: ₹12,00,000
Total orders: 500
```

**Profit:**

\[
10,00,000-7,00,000=₹3,00,000
\]

**Profit margin:**

\[
\frac{3,00,000}{10,00,000}\times100=30\%
\]

**Target achievement:**

\[
\frac{10,00,000}{12,00,000}\times100=83.33\%
\]

**Average order value:**

\[
\frac{10,00,000}{500}=₹2,000
\]

---

## 12.5 Gross profit vs operating profit vs net profit

These terms should not be used interchangeably.

Suppose a company sells laptops.

| Component | Amount |
|---|---:|
| Revenue | ₹10 lakh |
| Cost of goods sold (COGS) | ₹6 lakh |
| Operating expenses | ₹2 lakh |
| Interest and taxes | ₹50,000 |

### Gross profit

Revenue minus the direct cost of producing or purchasing the goods sold.

\[
Gross\ Profit=10-6=₹4\text{ lakh}
\]

### Operating profit

Gross profit minus operating expenses.

\[
Operating\ Profit=4-2=₹2\text{ lakh}
\]

### Net profit

In this simplified example, operating profit minus interest and taxes.

\[
Net\ Profit=2-0.5=₹1.5\text{ lakh}
\]

| Metric | Result |
|---|---:|
| Gross profit margin | 40% |
| Operating profit margin | 20% |
| Net profit margin | 15% |

In production reporting, always retrieve the organization's approved accounting definitions instead of allowing an LLM to decide which expenses should be included.

---

## 12.6 Sales and customer KPIs

| KPI | Meaning |
|---|---|
| Conversion rate | Percentage of potential customers who complete a purchase or another defined action |
| Customer acquisition cost (CAC) | Average cost of acquiring a new customer |
| Customer lifetime value (CLV) | Estimated economic value of a customer over the relationship |
| Customer retention rate | Percentage of existing customers retained during a period |
| Churn rate | Percentage of existing customers lost during a period |
| Average order value (AOV) | Average revenue per order |
| Sales growth | Percentage increase or decrease in sales |
| Repeat purchase rate | Percentage of customers making repeat purchases |

### Conversion rate example

```text
Website visitors: 10,000
Customers who purchased: 500
```

\[
Conversion\ Rate=\frac{500}{10000}\times100=5\%
\]

### Customer acquisition cost example

```text
Customer acquisition expenditure: ₹2,00,000
New customers acquired: 400
```

\[
CAC=\frac{200000}{400}=₹500
\]

The company spends an average of ₹500 to acquire each new customer under the selected attribution method.

---

## 12.7 Operational and productivity KPIs

| KPI | Meaning |
|---|---|
| Throughput | Units of work completed per time period |
| Productivity | Output relative to input or effort |
| Utilization rate | Percentage of available capacity being used |
| Turnaround time (TAT) | Time required to complete a task |
| SLA compliance | Percentage of tasks completed within agreed service targets |
| Error rate | Percentage of operations containing errors |
| Order fulfilment rate | Percentage of orders successfully fulfilled |
| Inventory turnover | How frequently inventory is sold or consumed relative to average inventory |
| Automation rate | Percentage of eligible tasks automated |

### Example

A document processing team has five employees.

During an eight-hour working day, the team processes 400 documents.

\[
Productivity=\frac{400}{5\times8}
\]

\[
=10\text{ documents per employee-hour}
\]

After automation, the same team processes 1,200 documents in eight hours.

\[
New\ Productivity=\frac{1200}{40}=30
\]

Productivity has increased threefold, equivalent to a 200% increase.

Quality and error rates should also be measured to ensure that higher throughput does not come at the cost of accuracy.

---

# Part C: Exploratory Data Analysis (EDA)

## 12.8 What is EDA?

EDA stands for **Exploratory Data Analysis**.

It is the process of understanding a dataset before performing detailed analysis, building models or generating reports.

Imagine someone gives you an Excel file containing one million transactions.

Before analyzing it, you need to understand:

```text
What columns exist?
How many records are available?
Are values missing?
Are there duplicates?
Are the data types correct?
Are there unusual values?
What relationships exist between variables?
```

### EDA workflow

```text
Load Dataset
      ↓
Understand Structure
      ↓
Inspect Data Types
      ↓
Identify Missing Values
      ↓
Detect Duplicates
      ↓
Analyze Distributions
      ↓
Identify Outliers
      ↓
Analyze Relationships
      ↓
Generate Initial Findings
```

---

## 12.9 Practical EDA using Pandas

```python
import pandas as pd

df = pd.read_csv("sales.csv")
```

### Inspect the dataset

```python
df.head()

df.tail()

df.shape

df.columns

df.info()

df.dtypes
```

| Method | Purpose |
|---|---|
| `head()` | Inspect initial records |
| `tail()` | Inspect final records |
| `shape` | Number of rows and columns |
| `columns` | Column names |
| `info()` | Data types and non-null information |
| `dtypes` | Column data types |
| `describe()` | Summary statistics |

### Statistical summary

```python
df.describe(include="all")
```

For numerical columns, this can provide count, mean, standard deviation, minimum, quartiles and maximum.

### Missing values

```python
df.isna().sum()
```

Percentage of missing values:

```python
missing_pct = (
    df.isna().mean() * 100
)

print(missing_pct)
```

### Duplicate records

```python
df.duplicated().sum()
```

Check duplicate transaction IDs:

```python
df["transaction_id"].duplicated().sum()
```

### Unique values

```python
df["region"].unique()

df["region"].nunique()

df["region"].value_counts()
```

### Group-based analysis

```python
df.groupby("region")["revenue"].sum()
```

### Correlation analysis

```python
df.select_dtypes(
    include="number"
).corr()
```

EDA helps you determine whether the data is suitable for the intended analysis.

---

## 12.10 Univariate, bivariate and multivariate analysis

| Analysis type | Meaning | Example |
|---|---|---|
| Univariate | Analyze one variable | Distribution of revenue |
| Bivariate | Analyze two variables | Marketing expenditure vs revenue |
| Multivariate | Analyze multiple variables | Revenue, pricing, marketing and inventory |

### Univariate analysis

```python
df["revenue"].describe()
```

You examine one variable's distribution, average and variability.

### Bivariate analysis

```python
df.groupby("region")["revenue"].mean()
```

You examine the relationship between region and revenue.

### Multivariate analysis

```python
df.groupby(
    ["region", "product_category"]
)["revenue"].sum()
```

You examine how multiple variables relate to business performance.

---

# Part D: Statistical Analysis Fundamentals

## 12.11 Mean, median and mode

Suppose five employees earn the following monthly salaries:

```python
salaries = [
    30000,
    35000,
    40000,
    45000,
    500000
]
```

### Mean

The arithmetic average.

\[
Mean=\frac{650000}{5}=₹130000
\]

### Median

The middle value after sorting.

\[
Median=₹40000
\]

### Mode

The most frequently occurring value.

In this example, every salary occurs once, so there is no unique most frequent value.

### Why is median sometimes better?

One extremely high salary increases the average significantly.

The median may provide a more representative picture of a typical employee's salary in this dataset.

| Statistic | Suitable for |
|---|---|
| Mean | Relatively balanced numerical data |
| Median | Skewed data or data containing outliers |
| Mode | Most frequently occurring categories or values |

### Python implementation

```python
import statistics

print(statistics.mean(salaries))

print(statistics.median(salaries))

print(statistics.multimode(salaries))
```

---

## 12.12 Variance and standard deviation

These measure how spread out values are.

Consider two stores.

```text
Store A daily revenue:
₹49,000, ₹50,000, ₹51,000

Store B daily revenue:
₹10,000, ₹50,000, ₹90,000
```

Both stores have the same average daily revenue of ₹50,000.

However, Store B's revenue is much more volatile.

Standard deviation helps quantify this difference.

```python
import numpy as np

store_a = [49000, 50000, 51000]

store_b = [10000, 50000, 90000]

print(np.std(store_a))

print(np.std(store_b))
```

These calculations use population standard deviation by default. Use `ddof=1` when the sample standard deviation is appropriate.

### Business applications

Standard deviation is useful for monitoring revenue volatility, delivery time variation, manufacturing quality, employee output variation and unusual operational changes.

---

## 12.13 Percentiles and quartiles

A percentile indicates a position within a distribution.

For example, if an API has a P95 response latency of two seconds, approximately 95% of measured requests completed within two seconds.

| Percentile | Meaning |
|---|---|
| P25 | First quartile |
| P50 | Median |
| P75 | Third quartile |
| P90 | 90th percentile |
| P95 | 95th percentile |
| P99 | 99th percentile |

### Python implementation

```python
import numpy as np

latencies = [
    100, 120, 150, 180,
    200, 300, 500, 1000
]

print(np.percentile(latencies, 50))

print(np.percentile(latencies, 95))
```

Percentiles are particularly relevant when monitoring AI API latency, document processing times and application performance.

An average latency can hide a small proportion of extremely slow requests.

---

# Part E: Correlation and Causation

## 12.14 What is correlation?

Correlation measures the association between variables.

### Example

| Marketing expenditure | Revenue |
|---:|---:|
| ₹10,000 | ₹1 lakh |
| ₹20,000 | ₹2 lakh |
| ₹30,000 | ₹3 lakh |
| ₹40,000 | ₹4 lakh |

Marketing expenditure and revenue increase together.

This suggests a positive association.

### Pearson correlation coefficient

Pearson correlation ranges from -1 to +1.

| Correlation | Interpretation |
|---:|---|
| +1 | Perfect positive linear relationship |
| +0.8 | Strong positive linear relationship |
| 0 | No linear correlation |
| -0.8 | Strong negative linear relationship |
| -1 | Perfect negative linear relationship |

A correlation of zero does not necessarily mean that no nonlinear relationship exists.

### Python implementation

```python
import pandas as pd

df = pd.DataFrame({
    "marketing_spend": [
        10000, 20000, 30000, 40000
    ],
    "revenue": [
        100000, 200000, 300000, 400000
    ]
})

correlation = df[
    "marketing_spend"
].corr(df["revenue"])

print(correlation)
```

Expected result:

```text
1.0
```

---

## 12.15 Correlation vs causation

This is extremely important for AI-generated business reports.

Suppose the data shows:

```text
Ice cream sales increased.
Electricity consumption increased.
```

Does buying ice cream cause higher electricity consumption?

Not necessarily.

A third factor, hot weather, may influence both.

```text
             Hot Weather
              /       \
             ↓         ↓
Higher Ice Cream    Increased AC
     Sales          Consumption
```

The third factor is an example of a **confounding variable**.

### Business example

Suppose revenue declines during a month when employee attendance also declines.

An LLM may incorrectly conclude:

> Revenue declined because employee attendance decreased.

The available information establishes a relationship, not necessarily a causal explanation.

A better output would be:

> Revenue and employee attendance both declined during the reporting period. Further analysis is required to determine whether attendance contributed to the revenue decline.

### Interview answer

Correlation indicates an association between variables, whereas causation establishes that changes in one variable produce changes in another. I would ensure that AI-generated reports distinguish observed relationships from verified causal conclusions.

---

## 12.16 Pearson vs Spearman correlation

| Pearson | Spearman |
|---|---|
| Measures linear association | Measures monotonic association using ranks |
| Sensitive to extreme values | Generally less sensitive to extreme magnitudes |
| Suitable for linear relationships | Suitable for ordered or nonlinear monotonic relationships |
| Uses original numerical values | Uses ranked values |

```python
pearson = df.corr(
    method="pearson"
)

spearman = df.corr(
    method="spearman"
)
```

Choose the appropriate method according to the data distribution and the type of relationship being investigated.

---

# Part F: Outliers and Anomaly Detection

## 12.17 What is an outlier?

An outlier is an observation that differs substantially from most other observations in a dataset.

Suppose daily sales are:

```python
sales = [
    48000,
    51000,
    49000,
    52000,
    50000,
    500000
]
```

The ₹5 lakh transaction-day stands out from the other values.

However, an outlier is not necessarily an error.

It could represent a bulk customer order, a promotional event, duplicate transactions or an incorrect data entry.

**Detecting an outlier and determining its cause are separate tasks.**

---

## 12.18 Z-score method

A Z-score indicates how many standard deviations an observation is from the mean.

\[
Z=\frac{x-\mu}{\sigma}
\]

Where:

| Symbol | Meaning |
|---|---|
| \(x\) | Observed value |
| \(\mu\) | Mean |
| \(\sigma\) | Standard deviation |

Suppose historical daily revenue has:

```text
Mean revenue: ₹50,000
Standard deviation: ₹5,000
Today's revenue: ₹70,000
```

\[
Z=\frac{70000-50000}{5000}=4
\]

Today's revenue is four standard deviations above the historical mean.

A common heuristic is to investigate observations with an absolute Z-score greater than three.

### Python implementation

```python
def detect_zscore_outliers(df, column):

    mean = df[column].mean()
    std = df[column].std()

    if pd.isna(std) or std == 0:
        return df.iloc[0:0].copy()

    z_scores = (
        df[column] - mean
    ) / std

    return df[z_scores.abs() > 3]
```

### Limitations

Z-score detection can perform poorly on highly skewed datasets, small samples and distributions containing substantial extreme values.

For operational monitoring, calculate the baseline from an appropriate historical period rather than including future information.

---

## 12.19 IQR method

IQR stands for **Interquartile Range**.

\[
IQR=Q3-Q1
\]

Common outlier boundaries:

\[
Lower\ Bound=Q1-1.5\times IQR
\]

\[
Upper\ Bound=Q3+1.5\times IQR
\]

### Python implementation

```python
def detect_iqr_outliers(df, column):

    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return df[
        (df[column] < lower)
        | (df[column] > upper)
    ]
```

### Z-score vs IQR

| Z-score | IQR |
|---|---|
| Uses mean and standard deviation | Uses quartiles |
| More sensitive to extreme values | Generally more robust to extremes |
| Useful for approximately symmetric distributions | Useful for many skewed datasets |
| Measures standardized distance | Identifies observations outside quartile boundaries |

---

## 12.20 Machine learning-based anomaly detection

More complex applications may require machine learning algorithms.

| Algorithm | Purpose |
|---|---|
| Isolation Forest | Isolate unusual observations |
| Local Outlier Factor | Detect observations with unusual local density |
| One-Class SVM | Identify observations outside learned normal patterns |
| Autoencoder | Detect unusually high reconstruction errors |
| Time-series residual detection | Identify deviations from expected temporal behavior |

### Isolation Forest

Isolation Forest randomly partitions data. Unusual observations often require fewer partitions to isolate than typical observations.

```python
from sklearn.ensemble import IsolationForest

features = df[
    ["revenue", "expenses"]
]

model = IsolationForest(
    contamination=0.02,
    random_state=42
)

df["anomaly"] = model.fit_predict(
    features
)

anomalies = df[
    df["anomaly"] == -1
]
```

Output labels:

| Value | Meaning |
|---|---|
| `1` | Normal observation according to the model |
| `-1` | Potential anomaly |

The contamination parameter is an assumed anomaly proportion used for threshold selection. It is not proof that 2% of the records contain errors.

---

## 12.21 Combining anomaly detection with LLMs

An effective AI system separates detection from investigation.

```text
Historical Business Data
          ↓
Python / Statistical Model
          ↓
Detect Unusual Performance
          ↓
AI Investigation Agent
          ↓
Retrieve Related Information
          ↓
Generate Evidence-Based Findings
          ↓
Management Notification
```

For example, Isolation Forest may flag unusually low revenue alongside high expenses.

The AI agent can then investigate regional sales, customer churn, supplier expenses and inventory shortages using authorized tools.

The LLM should not replace the anomaly detection model when measurable detection criteria are available.

---

# Part G: AI-Assisted Data Cleaning

## 12.22 Where does AI help with data cleaning?

Traditional data cleaning works well when the expected rules are known.

```python
df["city"] = (
    df["city"]
    .str.strip()
    .str.title()
)
```

But consider the following values:

```text
Mumbai
Bombay
MUMBAI
Mumbai City
Mumbi
Mumbai, Maharashtra
```

Some values are spelling variations, some are historical names and others may contain additional geographic information.

An AI-assisted system can suggest normalized values, while application logic validates them against an approved master dataset.

### Common AI data cleaning applications

| Problem | Possible technique |
|---|---|
| Inconsistent company names | Fuzzy matching and embeddings |
| Misspelled values | Edit distance and reference dictionaries |
| Unstructured address fields | LLM structured extraction |
| Inconsistent product descriptions | Semantic classification |
| Duplicate business entities | Entity resolution |
| Unclear column names | LLM-assisted schema mapping |
| Missing categorical labels | Classification with validation |
| Inconsistent document metadata | Normalization rules and AI extraction |

## 12.23 Fuzzy matching

Fuzzy matching identifies approximately similar strings.

For example:

```text
Tata Consultancy Services Ltd
Tata Consultancy Services Limited
TCS Ltd
Tata Consultncy Services
```

Exact string matching would treat these as different values.

Fuzzy matching can identify some of these as possible matches.

```bash
pip install rapidfuzz
```

```python
from rapidfuzz import process, fuzz

master_names = [
    "Tata Consultancy Services",
    "Infosys",
    "Wipro"
]

result = process.extractOne(
    "Tata Consultncy Services",
    master_names,
    scorer=fuzz.WRatio
)

print(result)
```

The result contains the matched string, similarity score and its index in the candidate collection.

Abbreviations such as TCS may require additional alias dictionaries rather than string similarity alone.

### Combining fuzzy matching and AI

```text
Raw Entity Name
       ↓
Exact Match
       ↓
Alias Dictionary
       ↓
Fuzzy Matching
       ↓
Semantic Matching
       ↓
Human Review for Ambiguous Matches
       ↓
Canonical Entity ID
```

This directly relates to your judicial metadata normalization work involving court names, judges, parties, case types, Soundex and string matching.

---

## 12.24 AI-assisted schema mapping

Suppose four departments maintain different spreadsheets.

| Sales department | Finance department | ERP system |
|---|---|---|
| Customer Name | Client | customer_name |
| Sale Amount | Invoice Value | gross_amount |
| Date | Transaction Date | created_on |

An LLM can suggest mappings into a common schema.

```json
{
  "Customer Name": "customer_name",
  "Client": "customer_name",
  "Sale Amount": "gross_amount",
  "Transaction Date": "transaction_date"
}
```

However, apparently similar fields may have different meanings. Invoice value might include tax, while recognized revenue may exclude tax.

### Recommended architecture

```text
Source Schema
       ↓
LLM Suggests Field Mapping
       ↓
Validate Against Target Schema
       ↓
Verify Business Definitions
       ↓
Approve Mapping
       ↓
Execute Deterministic Transformation
```

Use the LLM to propose the mapping, not to silently define financial semantics.

---

# Part H: Natural Language to SQL

## 12.25 What is Text-to-SQL?

Text-to-SQL converts natural-language questions into SQL queries that retrieve information from a database.

Instead of requiring business users to understand SQL, you allow them to ask questions conversationally.

### Example

User:

> Which region generated the highest revenue in November?

Generated SQL:

```sql
SELECT
    region,
    SUM(revenue) AS total_revenue
FROM sales
WHERE sale_date >= '2026-11-01'
  AND sale_date < '2026-12-01'
GROUP BY region
ORDER BY total_revenue DESC
LIMIT 1;
```

Database response:

```json
{
  "region": "West",
  "total_revenue": 2500000
}
```

Final AI response:

> The West region recorded the highest November revenue at ₹25 lakh.

---

## 12.26 Text-to-SQL architecture

```text
                  User Question
                        ↓
                Understand Intent
                        ↓
             Retrieve Relevant Schema
                        ↓
              Retrieve Business Rules
                        ↓
                 LLM Generates SQL
                        ↓
                 SQL Validation
                        ↓
               Authorization Checks
                        ↓
               Execute Read-Only Query
                        ↓
                  Verified Results
                        ↓
                LLM Explains Results
                        ↓
              Answer / Chart / Report
```

The LLM generates the query, but the database performs the actual calculation.

---

## 12.27 Why is schema context important?

Suppose an LLM receives:

```text
Calculate monthly profit.
```

It cannot reliably generate the correct SQL without knowing:

- Table names.
- Column names.
- Data types.
- Relationships between tables.
- Business definitions.
- Reporting period rules.
- Available permissions.

A schema context might contain:

```sql
CREATE TABLE sales (
    transaction_id BIGINT PRIMARY KEY,
    sale_date DATE,
    region VARCHAR(50),
    revenue NUMERIC(15, 2)
);

CREATE TABLE expenses (
    expense_id BIGINT PRIMARY KEY,
    expense_date DATE,
    region VARCHAR(50),
    amount NUMERIC(15, 2)
);
```

You should also provide business definitions, such as whether cancelled transactions are excluded from revenue and whether tax is included.

For databases containing hundreds of tables, use schema retrieval to select only relevant tables and relationships before generating SQL.

---

## 12.28 Common Text-to-SQL failure: Incorrect joins

Suppose the database has two tables.

**Sales table:**

| Region | Revenue |
|---|---:|
| West | ₹50,000 |
| West | ₹60,000 |

**Expenses table:**

| Region | Expense |
|---|---:|
| West | ₹10,000 |
| West | ₹20,000 |

A careless query joins both tables using region:

```sql
SELECT
    SUM(s.revenue),
    SUM(e.amount)
FROM sales s
JOIN expenses e
    ON s.region = e.region;
```

Each sales record matches both expense records.

The result incorrectly contains:

| Metric | Correct value | Incorrect joined value |
|---|---:|---:|
| Revenue | ₹1,10,000 | ₹2,20,000 |
| Expenses | ₹30,000 | ₹60,000 |

### Correct approach

Aggregate each table before joining.

```sql
WITH sales_summary AS (
    SELECT
        region,
        SUM(revenue) AS revenue
    FROM sales
    GROUP BY region
),
expense_summary AS (
    SELECT
        region,
        SUM(amount) AS expenses
    FROM expenses
    GROUP BY region
)
SELECT
    s.region,
    s.revenue,
    e.expenses,
    s.revenue - e.expenses AS profit
FROM sales_summary s
JOIN expense_summary e
    ON s.region = e.region;
```

This example assumes both tables contain matching regions and the same reporting scope.

This is why syntactically valid SQL does not guarantee correct business results.

---

## 12.29 Text-to-SQL security

| Risk | Protection |
|---|---|
| Destructive SQL | Read-only database role |
| Unauthorized tables | Table and column allowlists |
| Cross-tenant data access | Row-level security |
| Expensive queries | Statement timeouts and resource limits |
| Large result sets | Result-size limits |
| Incorrect SQL | SQL parsing and validation |
| SQL injection | Parameterized inputs where applicable |
| Confidential information disclosure | Data masking and access control |
| Incorrect joins | Approved relationships and semantic definitions |

Do not rely on a condition such as:

```python
if query.startswith("SELECT"):
    execute(query)
```

A SELECT statement can still access unauthorized information, invoke functions or consume excessive database resources.

Use multiple independent security controls.

---

## 12.30 Text-to-SQL vs semantic layer

A semantic layer defines approved business metrics, dimensions and relationships independently of the underlying database structure.

Instead of allowing an LLM to generate arbitrary SQL, you can expose controlled analytical operations.

```json
{
  "metric": "revenue",
  "aggregation": "sum",
  "group_by": ["region"],
  "filters": {
    "month": "2026-11"
  }
}
```

Your application translates the structured request into approved SQL.

### Comparison

| Text-to-SQL | Semantic layer |
|---|---|
| Generates SQL directly | Generates controlled analytical requests |
| Highly flexible | Restricted to defined business capabilities |
| Higher validation complexity | More predictable execution |
| Can invent incorrect joins | Uses approved relationships |
| Useful for exploratory analytics | Useful for consistent enterprise reporting |

### Interview answer

For critical MIS reporting, I would prefer a controlled semantic layer or predefined KPI tools. For exploratory analytics, I would consider Text-to-SQL with read-only permissions, query validation, tenant isolation and execution limits.

---

# Part I: Natural Language to Pandas

## 12.31 What is Text-to-Pandas?

Text-to-Pandas converts a natural-language question into a Pandas operation.

User:

> Calculate total revenue by region.

Generated Pandas code:

```python
df.groupby(
    "region"
)["revenue"].sum()
```

User:

> Show the five highest-revenue transactions.

Generated code:

```python
df.nlargest(
    5,
    "revenue"
)
```

User:

> Find orders where revenue is greater than ₹50,000.

Generated code:

```python
df[
    df["revenue"] > 50000
]
```

This approach is useful for applications that allow users to upload Excel or CSV files and ask natural-language questions.

---

## 12.32 Text-to-SQL vs Text-to-Pandas

| Feature | Text-to-SQL | Text-to-Pandas |
|---|---|---|
| Data source | Database | DataFrame |
| Execution language | SQL | Python |
| Large dataset handling | Database-dependent | Generally memory-dependent |
| Suitable for Excel uploads | Requires ingestion or query engine | Yes |
| Complex transformations | Supported | Highly flexible |
| Security | Database permissions and query validation | Restricted execution or sandboxing |
| Production use | Enterprise analytics | File-based and Python analytics |

DuckDB is another useful option for analyzing CSV and Parquet files with SQL without first importing everything into a traditional database.

---

## 12.33 Why is executing LLM-generated Python dangerous?

An LLM might generate code that performs unrelated filesystem operations, accesses credentials, makes external network requests or consumes excessive resources.

Avoid directly executing unrestricted model output:

```python
# Unsafe for untrusted model-generated code.
exec(llm_generated_code)
```

### Better approach: Controlled analytical operations

Define a structured analysis request.

```python
from typing import Literal

from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):

    operation: Literal[
        "sum",
        "mean",
        "count",
        "min",
        "max"
    ]

    column: Literal[
        "revenue",
        "expenses"
    ]

    group_by: Literal[
        "region",
        "category"
    ] | None = None

    limit: int = Field(
        default=100,
        ge=1,
        le=1000
    )
```

The LLM returns:

```json
{
  "operation": "sum",
  "column": "revenue",
  "group_by": "region",
  "limit": 10
}
```

The backend performs the operation.

```python
def execute_analysis(df, request):

    if request.group_by:

        result = (
            df.groupby(request.group_by)[
                request.column
            ]
            .agg(request.operation)
            .reset_index()
        )

        return result.head(
            request.limit
        )

    return df[
        request.column
    ].agg(request.operation)
```

The model does not generate arbitrary executable Python.

It produces a validated analytical instruction.

**This is an excellent implementation to discuss during an AI Engineer interview because it combines structured output, data analysis and security.**

---

## 12.34 Sandboxed code execution

For advanced exploratory analysis, you may want the model to generate and execute Python code.

A production architecture should isolate that execution.

```text
User Question
      ↓
LLM Generates Analysis Code
      ↓
Code Validation
      ↓
Isolated Execution Environment
      ↓
Resource and Time Limits
      ↓
Capture Results
      ↓
Validate Output
      ↓
Return Answer
```

### Sandbox controls

| Control | Purpose |
|---|---|
| Restricted filesystem | Limit accessible files |
| Disabled network access | Prevent unauthorized communication |
| No production credentials | Protect sensitive systems |
| Memory limits | Prevent resource exhaustion |
| CPU limits | Control processing resources |
| Execution timeout | Stop excessive execution |
| Restricted dependencies | Limit available capabilities |
| Isolated process or VM | Separate execution from main application |
| Output validation | Control returned information |
| Audit logs | Track executed operations |

Python AST validation can help identify unwanted syntax or operations, but AST filtering alone is not a complete security sandbox.

---

# Part J: AI-Powered Root Cause Analysis

## 12.35 What is Root Cause Analysis (RCA)?

Root Cause Analysis is the process of investigating the underlying reasons behind a problem rather than addressing only its visible symptoms.

### Example

Management observes that monthly profit declined by 80%.

That is the **symptom**.

Possible contributing factors include declining sales, increasing supplier costs, inventory shortages, pricing changes or customer churn.

```text
                  Profit Declined
                        ↓
        ┌───────────────┴───────────────┐
        ↓                               ↓
   Revenue Declined              Expenses Increased
        ↓                               ↓
 Regional Performance             Expense Categories
        ↓                               ↓
 Product Performance               Supplier Costs
        ↓                               ↓
 Inventory Availability           Procurement Changes
```

The investigation attempts to establish which factors contributed to the outcome.

---

## 12.36 The 5 Whys technique

The 5 Whys is an investigative technique that repeatedly asks why a problem occurred.

### Example

| Question | Possible finding |
|---|---|
| Why did revenue decline? | Fewer electronics products were sold |
| Why were fewer products sold? | Popular products were unavailable |
| Why were products unavailable? | Inventory replenishment was delayed |
| Why was replenishment delayed? | Suppliers missed delivery schedules |
| Why were deliveries delayed? | Procurement planning did not account for increased lead times |

Each step requires supporting evidence.

An LLM can guide the investigation, but it should not invent answers to complete the chain.

---

## 12.37 Contribution analysis

Contribution analysis determines how individual components contribute to an overall change.

Suppose regional revenue changed as follows:

| Region | October | November | Change |
|---|---:|---:|---:|
| West | ₹20 lakh | ₹10 lakh | -₹10 lakh |
| South | ₹15 lakh | ₹12 lakh | -₹3 lakh |
| North | ₹10 lakh | ₹9 lakh | -₹1 lakh |
| East | ₹5 lakh | ₹4 lakh | -₹1 lakh |
| **Total** | **₹50 lakh** | **₹35 lakh** | **-₹15 lakh** |

The West region contributed:

\[
\frac{10}{15}\times100=66.67\%
\]

Approximately 66.67% of the total revenue decline came from the West region.

This does not establish why revenue declined in West. It identifies where management should focus its investigation.

### Python implementation

```python
import pandas as pd

regional = pd.DataFrame({

    "region": [
        "West", "South", "North", "East"
    ],

    "october": [
        2000000, 1500000, 1000000, 500000
    ],

    "november": [
        1000000, 1200000, 900000, 400000
    ]
})

regional["change"] = (
    regional["november"]
    - regional["october"]
)

total_change = regional["change"].sum()

regional["contribution_pct"] = (
    regional["change"] / total_change * 100
    if total_change != 0
    else None
)

print(regional)
```

When some regions grow while others decline, contribution percentages may become negative or exceed 100%. Interpret them in relation to the net change.

---

## 12.38 Root cause investigation agent

The agent can have access to tools such as:

| Tool | Purpose |
|---|---|
| `get_monthly_revenue()` | Retrieve overall performance |
| `get_regional_sales()` | Identify affected regions |
| `get_product_sales()` | Identify affected products |
| `get_inventory_history()` | Investigate stock availability |
| `get_customer_metrics()` | Analyze customer behavior |
| `get_marketing_spend()` | Investigate marketing activity |
| `get_supplier_delays()` | Investigate procurement |
| `get_expense_breakdown()` | Identify increasing expenses |

### Example agent execution

```text
User: Why did November revenue decline?
                  ↓
Agent calls get_monthly_revenue()
                  ↓
Revenue declined by 30%
                  ↓
Agent calls get_regional_sales()
                  ↓
West accounts for 66.67% of decline
                  ↓
Agent calls get_product_sales()
                  ↓
Electronics accounts for most of West's decline
                  ↓
Agent calls get_inventory_history()
                  ↓
Several electronics products were unavailable
                  ↓
Agent generates evidence-based findings
```

The agent should describe inventory shortages as a potential contributing factor unless the evidence supports a stronger conclusion.

---

# Part K: AI-Generated Charts and Visualizations

## 12.39 How do you choose the correct chart?

Selecting the wrong chart can make accurate data misleading.

| Chart | Best use | Business example |
|---|---|---|
| Bar chart | Compare categories | Revenue by region |
| Line chart | Trends over time | Monthly revenue |
| Pie chart | Simple part-to-whole composition | Market share |
| Donut chart | Composition | Expense distribution |
| Histogram | Numerical distribution | Order value distribution |
| Box plot | Spread and outliers | Transaction amount anomalies |
| Scatter plot | Relationship between variables | Marketing spend vs sales |
| Heatmap | Matrix or correlation patterns | Regional monthly performance |
| Waterfall chart | Components contributing to a change | Profit decline breakdown |
| Funnel chart | Sequential conversion stages | Sales conversion |
| Treemap | Hierarchical composition | Revenue by category and product |
| KPI card | Single important metric | Total monthly revenue |

### Example chart selection

| User question | Appropriate visualization |
|---|---|
| How has revenue changed over 12 months? | Line chart |
| Which region performs best? | Bar chart |
| Which expenses contribute most to total cost? | Bar chart or composition chart |
| Are large orders unusual? | Box plot |
| Is marketing expenditure associated with revenue? | Scatter plot |
| Why did operating profit decrease? | Waterfall chart |

We will study visualization libraries and interactive dashboards in detail during the Python and MIS phases.

---

## 12.40 Letting AI select charts

Instead of asking an LLM to generate unrestricted plotting code, request a structured chart specification.

```python
from typing import Literal
from pydantic import BaseModel


class ChartSpec(BaseModel):

    chart_type: Literal[
        "bar",
        "line",
        "scatter",
        "histogram"
    ]

    x: str

    y: str | None = None

    title: str

    color: str | None = None
```

User:

> Show monthly revenue for each region.

The model returns:

```json
{
  "chart_type": "line",
  "x": "month",
  "y": "revenue",
  "title": "Monthly Revenue by Region",
  "color": "region"
}
```

Python then generates the chart.

```python
import plotly.express as px


def generate_chart(df, spec):

    columns = [
        spec.x,
        spec.y,
        spec.color
    ]

    for column in columns:

        if column is not None:

            if column not in df.columns:
                raise ValueError(
                    f"Invalid column: {column}"
                )

    chart_functions = {
        "bar": px.bar,
        "line": px.line,
        "scatter": px.scatter,
        "histogram": px.histogram
    }

    chart_function = chart_functions[
        spec.chart_type
    ]

    return chart_function(
        df,
        x=spec.x,
        y=spec.y,
        color=spec.color,
        title=spec.title
    )
```

Production implementations should also validate chart-specific requirements, aggregation rules and compatible data types.

This approach separates AI-based visualization selection from deterministic visualization generation.

---

# Part L: Time-Series Analysis and Forecasting

## 12.41 What is time-series data?

Time-series data consists of observations recorded over time.

Examples include daily revenue, hourly API requests, monthly profit, weekly customer complaints and daily inventory quantities.

| Month | Revenue |
|---|---:|
| January | ₹10 lakh |
| February | ₹12 lakh |
| March | ₹13 lakh |
| April | ₹11 lakh |
| May | ₹15 lakh |

Unlike ordinary datasets, the chronological ordering of observations is important.

---

## 12.42 Components of time-series data

| Component | Meaning | Example |
|---|---|---|
| Trend | Long-term direction | Revenue increases over several years |
| Seasonality | Repeating pattern at regular intervals | Higher festival-season sales |
| Cyclic variation | Longer fluctuations without fixed periods | Economic business cycles |
| Noise | Irregular unexplained variation | Random daily sales changes |

### Seasonality example

Suppose a clothing company experiences high revenue during festivals every year.

Comparing Diwali-period sales with an ordinary month may produce misleading conclusions unless seasonality is considered.

---

## 12.43 Month-over-Month vs Year-over-Year

### Month-over-Month (MoM)

Compares a month with the immediately preceding month.

\[
MoM=\frac{Current-Previous}{Previous}\times100
\]

### Year-over-Year (YoY)

Compares a period with the corresponding period in the previous year.

\[
YoY=\frac{Current-YearAgo}{YearAgo}\times100
\]

Suppose:

| Period | Revenue |
|---|---:|
| November 2025 | ₹40 lakh |
| October 2026 | ₹60 lakh |
| November 2026 | ₹50 lakh |

November 2026 MoM growth:

\[
\frac{50-60}{60}\times100=-16.67\%
\]

November 2026 YoY growth:

\[
\frac{50-40}{40}\times100=25\%
\]

Revenue declined compared with the previous month but increased compared with the previous year.

Both statements are correct.

This demonstrates why AI-generated reports must explicitly mention the comparison period.

---

## 12.44 Moving averages

A moving average smooths short-term fluctuations.

```python
df["revenue_7day_avg"] = (
    df["revenue"]
    .rolling(window=7)
    .mean()
)
```

This calculates the average revenue across the last seven observations.

For irregularly spaced observations, a time-based rolling window may be more appropriate.

### Business applications

Moving averages help identify underlying trends in sales, customer complaints, inventory consumption and operational workloads.

---

## 12.45 Forecasting models

| Model | Suitable use |
|---|---|
| Moving average | Simple stable baselines |
| Exponential smoothing | Time series with evolving levels or seasonal patterns |
| ARIMA | Statistical time-series forecasting |
| SARIMA | Time series with seasonal structure |
| Prophet | Trend and seasonal forecasting |
| XGBoost | Forecasting using engineered features |
| LSTM | Learning temporal patterns with sufficient data |
| Transformer-based forecasting | More complex sequence modeling |

### Forecasting architecture

```text
Historical Data
       ↓
Data Cleaning
       ↓
Feature Engineering
       ↓
Chronological Train/Test Split
       ↓
Train Forecasting Model
       ↓
Evaluate Forecast
       ↓
Generate Future Estimates
       ↓
LLM Explains Results and Uncertainty
```

---

## 12.46 Forecast evaluation metrics

| Metric | Meaning |
|---|---|
| MAE | Mean Absolute Error |
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |
| MAPE | Mean Absolute Percentage Error |
| WAPE | Weighted Absolute Percentage Error |

### MAE example

Actual values:

```text
100, 200, 300
```

Predicted values:

```text
110, 180, 330
```

Absolute errors:

```text
10, 20, 30
```

\[
MAE=\frac{10+20+30}{3}=20
\]

### Python implementation

```python
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)

actual = [100, 200, 300]

predicted = [110, 180, 330]

mae = mean_absolute_error(
    actual,
    predicted
)

rmse = mean_squared_error(
    actual,
    predicted
) ** 0.5

print(mae)
print(rmse)
```

MAPE can be undefined or misleading when actual values are zero or close to zero.

For time-series forecasting, use chronological evaluation or walk-forward validation rather than randomly mixing future observations into the training data.

We will study forecasting more thoroughly in Topic 47.

---

# Part M: Automated AI Insight Generation

## 12.47 What is AI-powered insight generation?

AI-powered insight generation converts verified analytical results into meaningful explanations, observations and recommended investigation areas.

### Raw analytical data

```json
{
  "current_revenue": 3500000,
  "previous_revenue": 5000000,
  "revenue_growth_pct": -30,
  "current_profit": 400000,
  "previous_profit": 2000000,
  "profit_growth_pct": -80
}
```

### AI-generated insight

> November revenue declined by 30%, while profit decreased by 80%. Profitability deteriorated substantially faster than revenue, indicating that the company's cost structure should be investigated.

This is more useful to management than a collection of disconnected numbers.

---

## 12.48 What makes an insight actionable?

A useful insight should describe the observation, its significance, supporting evidence and a possible next action.

| Component | Example |
|---|---|
| Observation | Revenue declined by 30% |
| Evidence | October revenue was ₹50 lakh; November revenue was ₹35 lakh |
| Significance | Profitability also deteriorated significantly |
| Investigation | Examine regional and product-level performance |
| Limitation | The available data does not establish the underlying cause |

### Poor insight

> Sales performance is bad. The company should improve sales.

### Better insight

> November revenue fell by ₹15 lakh compared with October. The West region contributed approximately 66.67% of the total decline. Management should prioritize an investigation into the region's product availability, customer demand and sales conversion metrics.

The second insight is specific, evidence-based and actionable.

---

## 12.49 Structured business insights

Use Pydantic to define a predictable insight format.

```python
from typing import Literal

from pydantic import BaseModel


class BusinessInsight(BaseModel):

    title: str

    observation: str

    supporting_metric_ids: list[str]

    severity: Literal[
        "low",
        "medium",
        "high"
    ]

    possible_explanations: list[str]

    recommended_actions: list[str]

    missing_information: list[str]


class AnalysisReport(BaseModel):

    executive_summary: str

    insights: list[BusinessInsight]
```

Example output:

```json
{
  "title": "Significant Revenue Decline",
  "observation": "Revenue declined by 30% in November.",
  "supporting_metric_ids": [
    "revenue_october",
    "revenue_november",
    "revenue_growth"
  ],
  "severity": "high",
  "possible_explanations": [],
  "recommended_actions": [
    "Investigate regional sales performance.",
    "Analyze product-level demand."
  ],
  "missing_information": [
    "Regional sales history",
    "Inventory records"
  ]
}
```

Severity should ideally be determined by approved business thresholds rather than an unconstrained model opinion.

---

# Part N: Practical Project — AI Conversational Data Analyst

This is a particularly strong project for your interview because it combines almost every requirement of the job description.

## 12.50 Project objective

Build an AI assistant that allows users to upload CSV or Excel datasets and ask business questions in natural language.

Example queries:

```text
Which region generated the highest revenue?

Compare October and November profitability.

Identify unusual transactions.

Show me the monthly revenue trend.

Which products contribute most to overall profit?

Generate an executive summary.

Create a chart of regional performance.

Predict next month's sales using historical data.
```

### Suggested architecture

```text
                  User Interface
               Streamlit / Next.js
                         ↓
                    FastAPI API
                         ↓
                  Dataset Manager
                         ↓
                  Analysis Agent
                         ↓
       ┌─────────────────┼─────────────────┐
       ↓                 ↓                 ↓
   Pandas Tools      SQL Tools      Statistical Tools
       ↓                 ↓                 ↓
 CSV / Excel          PostgreSQL     Forecasting Models
       └─────────────────┼─────────────────┘
                         ↓
                 Verified Results
                         ↓
                  LLM Insight Engine
                         ↓
            Answer / Chart / MIS Report
```

---

## 12.51 Step 1: Create a sample business dataset

```python
import pandas as pd

df = pd.DataFrame({

    "month": [
        "2026-10", "2026-10",
        "2026-10", "2026-11",
        "2026-11", "2026-11"
    ],

    "region": [
        "West", "South", "North",
        "West", "South", "North"
    ],

    "revenue": [
        2000000, 1800000, 1200000,
        1000000, 1500000, 1000000
    ],

    "expenses": [
        1100000, 1000000, 900000,
        1000000, 1200000, 900000
    ],

    "orders": [
        1000, 900, 600,
        500, 750, 500
    ]
})
```

Calculate profit:

```python
df["profit"] = (
    df["revenue"]
    - df["expenses"]
)
```

---

## 12.52 Step 2: Build dataset inspection tools

```python
def get_dataset_summary():

    return {

        "rows": len(df),

        "columns": df.columns.tolist(),

        "data_types": {
            column: str(dtype)
            for column, dtype
            in df.dtypes.items()
        },

        "missing_values": (
            df.isna().sum().to_dict()
        ),

        "duplicate_rows": int(
            df.duplicated().sum()
        )
    }
```

The agent can use this tool to understand which analytical operations are supported by the uploaded dataset.

---

## 12.53 Step 3: Build monthly KPI calculation tools

```python
def get_monthly_kpis(month: str):

    records = df[
        df["month"] == month
    ]

    if records.empty:

        return {
            "error": "Month not available"
        }

    revenue = int(
        records["revenue"].sum()
    )

    expenses = int(
        records["expenses"].sum()
    )

    orders = int(
        records["orders"].sum()
    )

    profit = revenue - expenses

    return {

        "month": month,

        "revenue": revenue,

        "expenses": expenses,

        "profit": profit,

        "profit_margin_pct": (
            round(profit / revenue * 100, 2)
            if revenue else None
        ),

        "orders": orders,

        "average_order_value": (
            round(revenue / orders, 2)
            if orders else None
        )
    }
```

Expected results:

| Metric | October | November |
|---|---:|---:|
| Revenue | ₹50 lakh | ₹35 lakh |
| Expenses | ₹30 lakh | ₹31 lakh |
| Profit | ₹20 lakh | ₹4 lakh |
| Profit margin | 40% | 11.43% |
| Orders | 2,500 | 1,750 |
| Average order value | ₹2,000 | ₹2,000 |

Notice an important insight: Revenue declined, but average order value remained unchanged.

This suggests that reduced order volume accounts for the revenue decline at the aggregate arithmetic level. The underlying reason for fewer orders remains unknown.

---

## 12.54 Step 4: Build comparison tools

```python
def compare_months(
    previous_month: str,
    current_month: str
):

    previous = get_monthly_kpis(
        previous_month
    )

    current = get_monthly_kpis(
        current_month
    )

    if (
        "error" in previous
        or "error" in current
    ):

        return {
            "error": "Required data unavailable"
        }

    changes = {}

    for metric in [
        "revenue",
        "expenses",
        "profit",
        "orders"
    ]:

        old_value = previous[metric]
        new_value = current[metric]

        changes[metric] = {

            "previous": old_value,

            "current": new_value,

            "absolute_change": (
                new_value - old_value
            ),

            "percentage_change": (

                round(
                    (new_value - old_value)
                    / old_value * 100,
                    2
                )

                if old_value > 0
                else None
            )
        }

    return changes
```

Negative or zero baselines require special handling because conventional percentage growth can become undefined or misleading.

---

## 12.55 Step 5: Build regional analysis tools

```python
import json


def get_regional_performance(month: str):

    records = df[
        df["month"] == month
    ]

    if records.empty:

        return {
            "error": "Month not available"
        }

    regional = (
        records.groupby(
            "region",
            as_index=False
        )
        .agg(
            revenue=("revenue", "sum"),
            expenses=("expenses", "sum"),
            orders=("orders", "sum")
        )
    )

    regional["profit"] = (
        regional["revenue"]
        - regional["expenses"]
    )

    regional["profit_margin_pct"] = (
        regional["profit"]
        / regional["revenue"].where(
            regional["revenue"] != 0
        )
        * 100
    ).round(2)

    return json.loads(
        regional.to_json(
            orient="records"
        )
    )
```

November regional performance:

| Region | Revenue | Expenses | Profit |
|---|---:|---:|---:|
| West | ₹10 lakh | ₹10 lakh | ₹0 |
| South | ₹15 lakh | ₹12 lakh | ₹3 lakh |
| North | ₹10 lakh | ₹9 lakh | ₹1 lakh |

---

## 12.56 Step 6: Connect the analytical tools to an agent

The following uses the LangChain 1.x-style agent interface discussed previously.

```python
from langchain.tools import tool


@tool
def monthly_kpis(month: str) -> dict:
    """Retrieve verified monthly KPIs."""

    return get_monthly_kpis(month)


@tool
def monthly_comparison(
    previous_month: str,
    current_month: str
) -> dict:
    """Compare two YYYY-MM reporting periods."""

    return compare_months(
        previous_month,
        current_month
    )


@tool
def regional_performance(month: str) -> dict:
    """Retrieve regional financial performance."""

    return get_regional_performance(month)


@tool
def inspect_dataset() -> dict:
    """Retrieve the available dataset structure."""

    return get_dataset_summary()
```

Configure the model:

```python
import os

from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic


model = ChatAnthropic(
    model=os.environ["ANTHROPIC_MODEL"]
)

agent = create_agent(

    model=model,

    tools=[
        inspect_dataset,
        monthly_kpis,
        monthly_comparison,
        regional_performance
    ],

    system_prompt="""
    You are an enterprise business data analyst.

    Use available analytical tools to retrieve
    verified numerical results.

    Rules:

    - Never invent business metrics.
    - Use Python tools for calculations.
    - Specify reporting periods.
    - Distinguish percentages from percentage points.
    - Do not claim causation without evidence.
    - Identify missing data.
    - Recommend practical investigation areas.
    """
)
```

Execute:

```python
result = agent.invoke(

    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Investigate November profitability "
                    "compared with October 2026."
                )
            }
        ]
    },

    config={
        "recursion_limit": 20
    }
)

print(result["messages"][-1].text)
```

The examples use simulated data and are educational implementations; they have not been executed against a live model API here.

---

## 12.57 Expected analytical findings

### Overall performance

| Metric | October | November | Change |
|---|---:|---:|---:|
| Revenue | ₹50 lakh | ₹35 lakh | -30% |
| Expenses | ₹30 lakh | ₹31 lakh | +3.33% |
| Profit | ₹20 lakh | ₹4 lakh | -80% |
| Profit margin | 40% | 11.43% | -28.57 percentage points |
| Orders | 2,500 | 1,750 | -30% |
| Average order value | ₹2,000 | ₹2,000 | 0% |

### Business insights

**Revenue decline:** Revenue decreased by ₹15 lakh.

**Order volume:** Orders decreased by 30%, while average order value remained unchanged.

**Regional performance:** West contributed ₹10 lakh, or 66.67%, of the total revenue decline.

**Profitability:** West reached break-even under the supplied revenue and expense definitions.

**Cost pressure:** Overall expenses increased by ₹1 lakh despite declining revenue.

**Recommended investigation:** Examine customer acquisition, regional demand, product availability, inventory shortages and operating expense categories.

**Missing information:** The dataset does not establish why customers placed fewer orders.

This is a reliable analytical approach because the numerical results come from Python rather than being invented by the LLM.

---

# Part O: Preventing Hallucinations in AI Data Analysis

## 12.58 Why do LLMs make numerical mistakes?

LLMs primarily generate language based on learned patterns and supplied context. Without appropriate computational tools, they can generate plausible but incorrect numerical results.

Common mistakes include incorrect arithmetic, incorrect percentage calculations, invented trends, incorrect aggregation, confusion between units, incorrect reporting periods and unsupported explanations.

### Recommended architecture

```text
User Question
      ↓
LLM Understands Analytical Intent
      ↓
Python / SQL Calculates Results
      ↓
Application Validates Results
      ↓
LLM Explains Verified Results
      ↓
Final Claim Verification
      ↓
Publish Answer
```

---

## 12.59 Percentage change vs percentage-point change

This is a common business reporting mistake.

Suppose conversion rate increases from 10% to 15%.

### Percentage-point change

\[
15\%-10\%=5\text{ percentage points}
\]

### Relative percentage change

\[
\frac{15-10}{10}\times100=50\%
\]

Both are correct, but they mean different things.

| Statement | Meaning |
|---|---|
| Increased by 5 percentage points | Absolute difference between rates |
| Increased by 50% | Relative increase from the original rate |

Your report should identify which calculation is being used.

---

## 12.60 Common data analysis pitfalls

| Problem | Example | Solution |
|---|---|---|
| Double counting | Duplicate transactions | Deduplicate using verified identifiers |
| Incorrect joins | Multiplying sales records | Validate join cardinality |
| Missing values | Treating unavailable revenue as zero | Preserve missing-data semantics |
| Unit mismatch | Mixing rupees and lakhs | Normalize units |
| Currency mismatch | Summing INR and USD | Apply approved currency conversion |
| Wrong aggregation | Averaging regional profit margins | Calculate weighted or overall margins correctly |
| Data leakage | Future data used for forecasting | Chronological validation |
| Causal hallucination | Assuming marketing caused revenue decline | Require supporting evidence |
| Division by zero | Growth from zero revenue | Return undefined or appropriate alternative |
| Stale data | Using an outdated report | Track source freshness |
| Incorrect comparison | Partial month vs complete month | Compare equivalent periods |
| Selection bias | Analyzing only successful transactions | Verify dataset population |

---

## 12.61 Why averaging percentages can be misleading

Suppose two departments have different revenue and profitability.

| Department | Revenue | Profit | Margin |
|---|---:|---:|---:|
| A | ₹10 lakh | ₹1 lakh | 10% |
| B | ₹1 lakh | ₹50,000 | 50% |

Incorrect overall margin:

\[
\frac{10+50}{2}=30\%
\]

Correct overall profit margin:

\[
\frac{100000+50000}{1000000+100000}
\times100
\]

\[
=13.64\%
\]

The correct company-wide margin is 13.64%, not 30%.

This is an excellent example of why LLM-generated calculations should be verified against business definitions.

---

# Part P: Evaluating an AI Data Analysis System

## 12.62 What should you evaluate?

| Metric | Purpose |
|---|---|
| Intent accuracy | Whether the system understands the user's analytical request |
| SQL execution accuracy | Whether generated SQL produces the correct result |
| Numerical correctness | Whether calculated and reported metrics are correct |
| Data coverage | Whether all required information is processed |
| Insight groundedness | Whether insights are supported by data |
| Chart appropriateness | Whether the selected visualization is suitable |
| Causal accuracy | Whether conclusions avoid unsupported causation |
| Response latency | Time required to produce results |
| Cost per analysis | Model and infrastructure cost |
| Security compliance | Whether unauthorized operations are prevented |
| Task success rate | Whether the requested analysis is completed correctly |

### Example evaluation dataset

```json
{
  "question": "Which region had the highest November revenue?",
  "expected_result": {
    "region": "South",
    "revenue": 1500000
  },
  "expected_operation": "regional_revenue_comparison"
}
```

Evaluate the result against the actual dataset, not just against whether the generated explanation sounds reasonable.

### Text-to-SQL evaluation

Two different SQL queries may produce the same correct result.

Therefore, exact SQL string matching is not sufficient by itself. Evaluate semantic correctness, execution results and query safety.

---

# Part Q: Important Interview Questions and Answers

## Q1. What are the four types of data analytics?

Descriptive analytics explains what happened. Diagnostic analytics investigates why it happened. Predictive analytics estimates what might happen in the future. Prescriptive analytics recommends actions based on the available information and constraints.

## Q2. What is EDA?

Exploratory Data Analysis is the process of understanding a dataset's structure, quality, distributions, relationships, missing values and unusual observations before performing further analysis.

## Q3. What is a KPI?

A Key Performance Indicator is a measurable indicator used to assess progress toward an important business objective.

## Q4. What is the difference between a metric and a KPI?

A metric measures a particular quantity or behavior. A KPI is a metric specifically associated with a significant business objective.

## Q5. What is the difference between mean and median?

Mean is the arithmetic average. Median is the middle value of sorted observations and is generally more robust to extreme values.

## Q6. What is standard deviation?

Standard deviation measures the dispersion of observations around their mean.

## Q7. What is correlation?

Correlation measures association between variables. Pearson correlation specifically measures linear association.

## Q8. What is the difference between correlation and causation?

Correlation describes an association. Causation establishes that a change in one variable produces a change in another.

## Q9. What is an outlier?

An outlier is an observation that differs substantially from typical observations. It may represent an error, unusual event or legitimate business activity.

## Q10. How do you detect anomalies?

I would choose a method based on the dataset and business requirements, such as business thresholds, Z-score, IQR, Isolation Forest or time-series residual analysis.

## Q11. What is Text-to-SQL?

Text-to-SQL converts natural-language questions into SQL queries that retrieve or calculate information from a database.

## Q12. How would you secure a Text-to-SQL system?

I would enforce read-only database permissions, table and column allowlists, tenant isolation, SQL parsing, query timeouts, result-size limits and audit logging.

## Q13. What is Text-to-Pandas?

Text-to-Pandas translates natural-language analytical requests into Pandas operations for processing and analyzing structured datasets.

## Q14. Would you execute arbitrary Python code generated by an LLM?

No. I would prefer predefined analytical tools or structured operation requests. For advanced code execution, I would use an isolated sandbox with strict resource and security restrictions.

## Q15. How would you build an AI data analysis agent?

I would expose authorized data retrieval, aggregation, statistical analysis and visualization functions as tools. The LLM would interpret the request, select appropriate tools and explain verified analytical results.

## Q16. How do you prevent hallucinations in numerical analysis?

I would perform calculations using Python or SQL, supply verified results to the LLM, require source traceability and validate important numerical claims before publishing.

## Q17. What is root cause analysis?

Root cause analysis is the process of investigating the underlying factors responsible for an observed business or operational problem.

## Q18. What is the difference between MoM and YoY?

Month-over-Month compares a month with the immediately preceding month. Year-over-Year compares a reporting period with the corresponding period from the previous year.

## Q19. What is forecasting?

Forecasting uses historical information and statistical or machine learning methods to estimate future values.

## Q20. Can an LLM be used directly for forecasting?

An LLM can help interpret forecasts and generate explanations, but I would use appropriately evaluated forecasting models for numerical predictions.

## Q21. What is a semantic layer?

A semantic layer defines approved business metrics, dimensions and relationships, allowing different applications to retrieve consistent analytical results.

## Q22. What is a moving average?

A moving average calculates the average across a moving window of observations to smooth short-term fluctuations.

## Q23. What is the difference between a percentage and a percentage point?

A percentage change measures relative change from a baseline. A percentage-point change measures the absolute difference between two percentages.

## Q24. How would you analyze a 10 GB CSV file?

I would avoid blindly loading the entire dataset into memory. Depending on the operations, I would use chunked Pandas processing, DuckDB, Polars, Parquet conversion or a suitable distributed processing system.

## Q25. How would you generate charts automatically using AI?

I would let the model select a structured chart specification, validate the requested columns and chart type, and generate the visualization deterministically using Plotly or another charting library.

## Q26. What is feature engineering?

Feature engineering transforms raw information into meaningful variables that can improve analytical or machine learning performance.

For example, creating month, weekday, previous-month sales and rolling-average features from transaction history.

## Q27. What is data leakage?

Data leakage occurs when information unavailable at prediction time is improperly used during model training or evaluation, resulting in misleading performance estimates.

## Q28. What is the difference between data analysis and business intelligence?

Data analysis focuses on examining and interpreting information. Business intelligence focuses more broadly on delivering organized business information through dashboards, reports, analytical systems and decision-support processes.

## Q29. How do you handle conflicting data from two business systems?

I would compare metric definitions, reporting periods, data freshness, filters and source authority. I would reconcile the difference rather than arbitrarily selecting one value.

## Q30. What makes an AI-generated business insight useful?

It should be specific, supported by verified data, relevant to a business objective, clear about uncertainty and accompanied by actionable recommendations.

---

# Part R: Scenario-Based Interview Questions

## Scenario 1: Management uploads an Excel file and wants to ask questions conversationally

**Interviewer:**

> How would you develop this application?

**Suggested answer:**

I would develop a dataset ingestion and validation service using Python and Pandas. The system would inspect the schema, identify available columns and expose controlled analytical operations as tools.

An LLM would interpret the user's natural-language request and select the appropriate operation. Python or SQL would perform calculations, and the model would explain the verified results.

For visualizations, the LLM could generate a structured chart specification that the application renders using Plotly. I would include validation, execution limits, dataset isolation and conversation history.

---

## Scenario 2: The CEO asks why revenue declined

I would not immediately ask an LLM to invent a business explanation.

```text
Verify Revenue Decline
         ↓
Compare Equivalent Periods
         ↓
Break Down by Region
         ↓
Break Down by Product
         ↓
Analyze Order Volume and Pricing
         ↓
Investigate Customer and Inventory Metrics
         ↓
Identify Supported Contributing Factors
         ↓
Generate Management Summary
```

The agent can dynamically decide which additional information is required.

---

## Scenario 3: The system reports an incorrect profit margin

Investigate whether the error came from incorrect source data, aggregation, expense definitions, duplicate records, joins or LLM-generated calculations.

I would centralize the approved KPI formulas and calculate them deterministically using validated financial data.

---

## Scenario 4: The company has 100 million transaction records

I would perform filtering and aggregation close to the data source using an appropriate database or analytical engine.

Instead of sending millions of raw transactions to the LLM, I would retrieve relevant aggregates, samples or evidence required for the question.

The LLM would receive a compact analytical representation of the results.

---

## Scenario 5: A user wants to predict next month's sales using only two months of data

I would explain that two months provide insufficient information for reliably estimating trends, seasonality and forecast uncertainty.

I could provide a simple illustrative baseline if appropriate, but I would clearly communicate its limitations and request more historical information before developing a reliable forecasting model.

---

## Scenario 6: The LLM generates a destructive SQL statement

The database execution layer should reject unauthorized operations independently of the model.

I would enforce read-only credentials, restricted tables, tenant isolation, SQL validation and execution limits.

---

## Scenario 7: The AI system detects 500 unusual transactions

I would not automatically delete them.

I would classify the anomalies, verify them against source records, prioritize high-impact exceptions and route ambiguous cases for review.

An unusual transaction may be legitimate.

---

# Part S: Relating This Topic to Your Professional Experience

Your existing experience includes several components that are transferable to AI-powered data analysis.

| Existing experience | Relevant data analysis concept |
|---|---|
| Judicial metadata normalization | Data cleaning |
| Soundex and string matching | Entity resolution |
| Document deduplication | Data quality management |
| Large-scale document ingestion | ETL processing |
| Structured LLM extraction | Information transformation |
| Tabular document comparison | Comparative analytics |
| Individual and overall document analysis | Group-level and consolidated analysis |
| PostgreSQL | Structured data retrieval |
| FastAPI | Analytics APIs |
| Asynchronous LLM processing | Scalable AI analysis |
| Batch processing | Large-volume data processing |
| Citation extraction | Evidence-based insights |

### How to explain your experience in the interview

> In my current role, I have worked with large volumes of structured and unstructured legal data using Python, PostgreSQL, FastAPI and LLM integrations.
>
> My experience includes data extraction, normalization, deduplication, document retrieval, structured information extraction and comparative analysis.
>
> For business analytics applications, I would apply similar principles by creating validated ETL pipelines, calculating KPIs using Pandas or SQL and using LLMs to interpret results and generate actionable insights.
>
> I would maintain a clear separation between deterministic numerical calculations and AI-generated explanations to improve accuracy and reliability.

Only claim the implementations you have personally completed.

---

# Part T: Recommended Practical Project Features

For your second interview project alongside OfflineLM, the **AI Business Intelligence and Conversational Data Analyst** application would cover the following:

| Feature | Priority |
|---|---|
| CSV and Excel upload | Very High |
| Automatic dataset profiling | Very High |
| Data cleaning and validation | Very High |
| Natural-language data analysis | Very High |
| Pandas analytical tools | Very High |
| Text-to-SQL | Very High |
| Automatic KPI calculations | Very High |
| Interactive dashboards | Very High |
| AI-generated insights | Very High |
| Regional and departmental comparison | High |
| Anomaly detection | High |
| Root cause investigation agent | High |
| Excel and PDF report generation | High |
| Scheduled reporting | High |
| Multi-source data integration | High |
| Forecasting | High |
| Conversation memory | Medium |
| Multi-agent analysis | Medium |
| MCP-based integrations | Medium to High |

Together, your two projects could demonstrate complementary technical strengths.

| OfflineLM | AI Business Intelligence |
|---|---|
| Local model inference | Business automation |
| Quantization | Python analytics |
| Hardware resource management | Data processing |
| Local RAG | Text-to-SQL |
| Memory management | MIS reporting |
| Model management | Interactive dashboards |
| MCP and skills | AI data analysis agents |
| Privacy-focused architecture | Automated business insights |

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| Descriptive analytics | What happened |
| Diagnostic analytics | Why it happened |
| Predictive analytics | What might happen next |
| Prescriptive analytics | What action should be taken |
| KPI | Metric associated with a business objective |
| Revenue | Income from business activities |
| Profit | Revenue minus applicable costs |
| Profit margin | Profit relative to revenue |
| CAC | Customer acquisition cost |
| CLV | Customer lifetime value |
| Churn | Loss of existing customers |
| EDA | Exploratory Data Analysis |
| Mean | Arithmetic average |
| Median | Middle observation |
| Standard deviation | Measure of dispersion |
| Percentile | Position within a distribution |
| Correlation | Association between variables |
| Causation | Cause-and-effect relationship |
| Confounding variable | Factor influencing an observed relationship |
| Outlier | Unusual observation |
| Z-score | Standardized distance from mean |
| IQR | Difference between third and first quartiles |
| Isolation Forest | Machine learning anomaly detection algorithm |
| Fuzzy matching | Approximate string matching |
| Entity resolution | Identify records referring to the same entity |
| Text-to-SQL | Natural language to SQL |
| Text-to-Pandas | Natural language to DataFrame operations |
| Semantic layer | Approved business metric definitions |
| Sandbox | Isolated execution environment |
| RCA | Root Cause Analysis |
| Contribution analysis | Determine components of an overall change |
| MoM | Month-over-Month comparison |
| YoY | Year-over-Year comparison |
| Seasonality | Regularly recurring temporal patterns |
| Moving average | Average across a moving window |
| Forecasting | Estimate future values |
| MAE | Mean Absolute Error |
| RMSE | Root Mean Squared Error |
| Data leakage | Improper use of unavailable predictive information |
| Grounded insight | Analytical conclusion supported by evidence |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Four types of analytics | Very High |
| Business KPIs and formulas | Very High |
| Exploratory Data Analysis | Very High |
| Pandas-based analysis | Very High |
| Data cleaning and validation | Very High |
| Text-to-SQL | Very High |
| Text-to-Pandas | Very High |
| AI data analysis agents | Very High |
| Automated insight generation | Very High |
| Numerical hallucination prevention | Very High |
| Correlation vs causation | Very High |
| Root cause analysis | Very High |
| Chart selection | High |
| Anomaly detection | High |
| Statistical fundamentals | High |
| MoM and YoY analysis | High |
| Semantic layers | High |
| Sandboxed code execution | High |
| Time-series forecasting | High |
| Advanced statistical modeling | Medium |

**The most important takeaway:**

An AI data analyst should not use the LLM as a substitute for a database, calculator or statistical model.

The correct division of responsibilities is:

```text
LLM       → Understand the question and explain findings
Python    → Clean, transform and calculate
SQL       → Retrieve and aggregate structured data
ML Models → Predict and detect complex patterns
Plotly    → Visualize results
Agents    → Coordinate dynamic investigations
```

---

**Preparation progress: 12/48 topics (25%)**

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
| 13. AI-Powered Automated Reporting | Up next |

# Next: Topic 13 — AI-Powered Automated Reporting

We will cover MIS reporting, management reports, executive summaries, automated Excel and PDF generation, dynamic report templates, AI-generated narratives, scheduled reporting, report validation, email delivery, exception reports, departmental reports, drill-down reporting and building a complete automated reporting engine using Python and LLMs.

This is directly aligned with the dashboard and MIS development responsibilities in your job description.
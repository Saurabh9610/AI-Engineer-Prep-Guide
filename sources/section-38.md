# Topic 38: Exploratory Data Analysis (EDA)

Exploratory Data Analysis is one of the most important practical skills for an AI Engineer working with business data, dashboards, MIS reports and automated analytical agents.

Suppose your manager gives you an Excel file containing one million business transactions and asks:

"Analyze this data and tell me what is happening in our business."

Before building a dashboard, training a machine-learning model or sending information to an LLM, you need to understand the dataset.

That is where EDA comes in.

# Part A: EDA Fundamentals

## 38.1 What is Exploratory Data Analysis?

Exploratory Data Analysis is the process of examining, summarizing and visualizing a dataset to understand its characteristics, discover patterns, identify anomalies and investigate relationships.

EDA helps answer questions such as:

- What information does the dataset contain?
- Is the data complete and accurate?
- Are there duplicate or unusual records?
- Which variables are related?
- What trends exist over time?
- Which factors contribute to business performance?
- Is the data suitable for further analysis or machine learning?

## 38.2 Where does EDA fit in a data pipeline?

Data collection

Excel, CSV, APIs, databases and documents

Initial data profiling

Inspect structure, completeness and data types

Data cleaning

Handle duplicates, invalid values and inconsistencies

Exploratory data analysis

Discover patterns, distributions and relationships

Business analysis / Feature engineering

Calculate KPIs or prepare model inputs

Dashboard / Machine learning / AI

Present insights, predictions and recommendations

Business decisions

Take informed actions

In practice, EDA and data cleaning are iterative. Discovering an unexpected pattern may require returning to the cleaning stage.

## 38.3 Data cleaning vs EDA vs feature engineering

| Process | Purpose | Example |
| --- | --- | --- |
| Data profiling | Understand dataset characteristics | Identify missing columns |
| Data cleaning | Correct data-quality problems | Remove verified duplicate transactions |
| EDA | Discover patterns and relationships | Investigate declining regional revenue |
| Feature engineering | Create useful variables | Calculate customer purchase frequency |
| Statistical analysis | Evaluate hypotheses and uncertainty | Test whether conversion rates differ |
| Machine learning | Learn predictive patterns | Predict customer churn |
| Business Intelligence | Present actionable information | Build a management dashboard |

# Part B: Understanding Your Dataset

## 38.4 Types of variables

Before analyzing data, understand the types of variables available.

Data variables

Numerical

Quantitative measurements

Discrete

Order count, number of employees, token count

Continuous

Temperature, latency, weight, duration

Categorical

Groups or classifications

Nominal

Region, court name, department

Ordinal

Low, medium, high risk

Other important variable types include dates, timestamps, identifiers, free-form text and Boolean values.

A customer ID may contain numbers, but calculating its average would have no meaningful business interpretation.

## 38.5 Create a sample business dataset

We will use the following synthetic dataset throughout this lesson.

| Month | Region | Revenue | Expenses | Orders |
| --- | --- | --- | --- | --- |
| October | West | ₹25L | ₹15L | 1,250 |
| October | South | ₹15L | ₹9L | 750 |
| October | North | ₹10L | ₹6L | 500 |
| November | West | ₹14L | ₹16L | 700 |
| November | South | ₹12L | ₹9L | 600 |
| November | North | ₹9L | ₹6L | 450 |

Python implementation:

```python
import pandas as pdimport numpy as npdf = pd.DataFrame({    "month": [        "2026-10", "2026-10", "2026-10",        "2026-11", "2026-11", "2026-11"    ],    "region": [        "West", "South", "North",        "West", "South", "North"    ],    "revenue": [        2500000, 1500000, 1000000,        1400000, 1200000, 900000    ],    "expenses": [        1500000, 900000, 600000,        1600000, 900000, 600000    ],    "orders": [        1250, 750, 500,        700, 600, 450    ]})
```

## 38.6 Initial dataset inspection

```python
df.head()df.tail()df.shapedf.columnsdf.dtypesdf.info()df.describe()
```

| Function | Purpose |
| --- | --- |
| head() | Inspect initial records |
| tail() | Inspect final records |
| shape | Number of rows and columns |
| columns | Available column names |
| dtypes | Column data types |
| info() | Structure, types and non-null counts |
| describe() | Descriptive statistics |
| nunique() | Number of distinct values |
| sample() | Inspect randomly selected records |

For large datasets, combine random sampling with full-dataset aggregate checks. A sample alone may miss rare errors.

## 38.7 Data profiling

Data profiling automatically examines the characteristics of a dataset.

```python
profile = pd.DataFrame({    "data_type": df.dtypes.astype(str),    "missing_count": df.isna().sum(),    "missing_pct": df.isna().mean() * 100,    "unique_count": df.nunique()})print(profile)
```

Expected result:

| Column | Type | Missing | Unique values |
| --- | --- | --- | --- |
| month | String-like | 0 | 2 |
| region | String-like | 0 | 3 |
| revenue | Integer | 0 | 6 |
| expenses | Integer | 0 | 4 |
| orders | Integer | 0 | 6 |

This provides an initial understanding of the dataset before performing deeper analysis.

# Part C: Types of Exploratory Data Analysis

## 38.8 Univariate analysis

Univariate analysis examines one variable at a time.

Example questions:

- What is the average revenue?
- How are employee salaries distributed?
- What is the most common court?
- How many documents belong to each processing status?

Common techniques include mean, median, mode, variance, histograms, frequency tables and box plots.

## 38.9 Bivariate analysis

Bivariate analysis examines relationships between two variables.

Examples:

| Variable 1 | Variable 2 | Question |
| --- | --- | --- |
| Revenue | Expenses | Do expenses increase with revenue? |
| Advertising spend | Sales | Are they associated? |
| Document length | LLM latency | Do longer documents take more time? |
| Subscription plan | Customer churn | Does churn differ by plan? |

Common techniques include scatter plots, correlation, grouped statistics and contingency tables.

## 38.10 Multivariate analysis

Multivariate analysis examines several variables together.

For example, LLM response latency may depend on input tokens, output tokens, model, concurrent requests, retrieval latency and provider load.

Analyzing only document size may hide other important contributors.

Common techniques include multiple regression, dimensionality reduction, clustering, correlation matrices and segmented analysis.

| Analysis | Number of variables | Example |
| --- | --- | --- |
| Univariate | 1 | Revenue distribution |
| Bivariate | 2 | Revenue vs expenses |
| Multivariate | 3 or more | Revenue, region, orders and pricing |

# Part D: Descriptive Statistics

## 38.11 Mean, median and mode

These are measures of central tendency.

Suppose five employees have the following monthly salaries, in thousands of rupees:

```python
salaries = [20, 25, 30, 35, 200]
```

| Statistic | Result |
| --- | --- |
| Mean | ₹62,000 |
| Median | ₹30,000 |
| Minimum | ₹20,000 |
| Maximum | ₹2,00,000 |

Effect of an extreme value on the mean

The mean is substantially influenced by one high salary. The median better represents the middle employee in this example.

Python:

```python
series = pd.Series(salaries)print(series.mean())print(series.median())print(series.mode())
```

When should you use each?

| Measure | Suitable situation |
| --- | --- |
| Mean | Numerical data without problematic extreme values |
| Median | Salaries, property prices, skewed latency distributions |
| Mode | Most common category or value |

## 38.12 Range, variance and standard deviation

These measure how spread out observations are.

Range

\\[ Range=Maximum-Minimum \\]

Population variance

\\[ \sigma^2=\frac{\sum_{i=1}^{N}(x_i-\mu)^2}{N} \\]

Standard deviation

\\[ \sigma=\sqrt{\sigma^2} \\]

Consider two employees completing documents over five days.

| Day | Employee A | Employee B |
| --- | --- | --- |
| Monday | 98 | 50 |
| Tuesday | 100 | 150 |
| Wednesday | 102 | 80 |
| Thursday | 99 | 120 |
| Friday | 101 | 100 |
| Mean | 100 | 100 |

Employee AEmployee B

3570105140175MonTueWedThuFri

Both have the same average productivity, but Employee A has more consistent daily output.

```python
a = np.array([98, 100, 102, 99, 101])b = np.array([50, 150, 80, 120, 100])print(np.std(a))  # 1.41 approximatelyprint(np.std(b))  # 34.06 approximately
```

NumPy uses population standard deviation by default, while Pandas uses sample standard deviation by default.

```python
df["revenue"].std(ddof=0)  # Populationdf["revenue"].std(ddof=1)  # Sample
```

## 38.13 Percentiles and quartiles

Percentiles divide ordered data according to relative position.

| Measure | Meaning |
| --- | --- |
| P25 / Q1 | First quartile |
| P50 / Q2 | Median |
| P75 / Q3 | Third quartile |
| P95 | 95th percentile |
| P99 | 99th percentile |

Suppose your LLM request latency measurements are:

```python
latencies = [120, 150, 200, 250, 1000]print(np.percentile(latencies, 50))print(np.percentile(latencies, 95))print(np.percentile(latencies, 99))
```

Using the default linear interpolation:

| Metric | Result |
| --- | --- |
| P50 | 200 ms |
| P95 | 850 ms |
| P99 | 970 ms |
| Maximum | 1,000 ms |

With only five observations, high percentiles are not particularly robust. Production latency analysis requires larger representative samples.

# Part E: Data Distributions and Visualizations

## 38.14 What is a frequency distribution?

A frequency distribution shows how often values or categories occur.

Suppose your judicial processing dataset contains 10,000 documents.

02.5K5K7.5K10KCompletedFailedRunningQueued

```python
df["status"].value_counts()
```

For percentages:

```python
df["status"].value_counts(normalize=True) * 100
```

## 38.15 What is a histogram?

A histogram divides numerical values into intervals called bins and displays the frequency within each interval.

Illustrative LLM request latency distribution

Most requests finish quickly, while a smaller number take considerably longer.

Python:

```python
import matplotlib.pyplot as pltplt.hist(latencies, bins=10, edgecolor="black")plt.xlabel("Latency (ms)")plt.ylabel("Frequency")plt.show()
```

Histogram vs bar chart

| Histogram | Bar chart |
| --- | --- |
| Numerical intervals | Discrete categories |
| Bars generally touch | Bars generally separated |
| Shows distribution | Shows category comparison |
| Example: Salary distribution | Example: Revenue by region |

## 38.16 Normal distribution and skewness

Skewness measures distribution asymmetry.

Negative skew — left-skewed

Long tail toward smaller values

Symmetric distribution

Balanced tails around the center

Positive skew — right-skewed

Long tail toward larger values

| Distribution | Typical example |
| --- | --- |
| Positive skew | Salaries, house prices, API latency |
| Negative skew | Scores on a very easy examination |
| Approximately symmetric | Some physical measurements |

Calculate skewness:

```python
df["revenue"].skew()
```

A positive skew value generally indicates right-skewness, while a negative value indicates left-skewness.

## 38.17 Kurtosis

Kurtosis describes standardized fourth-moment behaviour and is particularly relevant to extreme observations and distribution tails.

```python
df["revenue"].kurt()
```

Pandas calculates excess kurtosis, where the normal distribution has a theoretical value of zero.

| Excess kurtosis | General interpretation |
| --- | --- |
| Positive | Greater extreme-value contribution than normal |
| Near zero | Similar fourth-moment behaviour to normal |
| Negative | Lower fourth-moment contribution than normal |

Kurtosis should not be interpreted simply as the height of a distribution's peak.

## 38.18 What is a box plot?

A box plot summarizes a numerical distribution using quartiles, the median, whiskers and potential outliers.

Under the common Tukey convention, whiskers extend to observed values within 1.5 IQR of the quartiles.

Python:

```python
plt.boxplot(df["revenue"])plt.ylabel("Revenue")plt.show()
```

Box plots are particularly useful for comparing latency, salaries, document sizes and transaction values across categories.

# Part F: Outlier Detection

## 38.19 What is an outlier?

An outlier is an observation that differs substantially from the expected pattern of a dataset.

Examples include a 5,000-page document among ordinary 20-page documents, an unusually expensive LLM request, an unexpected high-value transaction or an unusually long API response time.

An outlier is not necessarily an error. It may represent a genuine and important business event.

## 38.20 IQR method

IQR stands for Interquartile Range.

\\[ IQR=Q3-Q1 \\]

\\[ Lower\ Bound=Q1-1.5\times IQR \\]

\\[ Upper\ Bound=Q3+1.5\times IQR \\]

Consider the following latency observations:

```python
values = [    100, 110, 120, 130, 140,    150, 160, 170, 180, 1000]
```

Using linear interpolation:

| Statistic | Value |
| --- | --- |
| Q1 | 122.5 |
| Q3 | 167.5 |
| IQR | 45 |
| Lower bound | 55 |
| Upper bound | 235 |

The value 1,000 is outside the upper bound and is flagged as a potential outlier.

```python
s = pd.Series(values)q1 = s.quantile(0.25)q3 = s.quantile(0.75)iqr = q3 - q1lower = q1 - 1.5 * iqrupper = q3 + 1.5 * iqroutliers = s[(s < lower) | (s > upper)]print(outliers)
```

Expected output:

9    1000

## 38.21 Interactive IQR outlier detector

IQR outlier detection simulator

Final latency observation

1000 ms

IQR multiplier

1.5×

Lower bound55.0 ms

Upper bound235.0 ms

IQR45.0 ms

Flagged observations1

Potential outliers: 1000 ms

Flagged observations require investigation; they should not automatically be deleted.

## 38.22 Z-score method

A Z-score measures how many standard deviations an observation is from the mean.

\\[ Z=\frac{x-\mu}{\sigma} \\]

Suppose the average document-processing time is 10 seconds, with a standard deviation of 2 seconds.

A document taking 18 seconds has:

\\[ Z=\frac{18-10}{2}=4 \\]

A common heuristic flags observations with an absolute Z-score greater than 3.

```python
mean = df["revenue"].mean()std = df["revenue"].std(ddof=0)if std > 0:    df["z_score"] = (        df["revenue"] - mean    ) / std    outliers = df[        df["z_score"].abs() > 3    ]
```

Z-score detection can be unsuitable for highly skewed distributions because extreme values themselves influence the mean and standard deviation.

## 38.23 Modified Z-score

The modified Z-score uses the median and Median Absolute Deviation (MAD).

\\[ MAD=Median(|x_i-Median(x)|) \\]

\\[ ModifiedZ=\frac{0.6745(x-Median(x))}{MAD} \\]

It is generally more robust to extreme values than ordinary Z-score detection.

A zero MAD requires special handling.

## 38.24 Isolation Forest

Isolation Forest is an unsupervised machine-learning algorithm used for anomaly detection.

It works by repeatedly partitioning data using randomly selected features and split values.

Unusual observations generally require fewer partitions to isolate than ordinary observations.

```python
from sklearn.ensemble import IsolationForestfeatures = df[    ["revenue", "expenses", "orders"]]model = IsolationForest(    contamination=0.1,    random_state=42)df["anomaly"] = model.fit_predict(    features)anomalies = df[df["anomaly"] == -1]
```

Output labels:

| Value | Meaning |
| --- | --- |
| 1 | Inlier |
| '-1 | Potential anomaly |

The contamination parameter represents an assumed proportion of anomalies used to establish the classification threshold.

This six-row dataset is far too small for meaningful production anomaly modeling; the example demonstrates the interface only.

## 38.25 Outlier detection comparison

| Method | Best suited for | Limitation |
| --- | --- | --- |
| IQR | Robust univariate screening | Does not capture multivariate relationships |
| Z-score | Approximately symmetric data | Sensitive to extreme values |
| Modified Z-score | Robust numerical detection | Requires handling zero MAD |
| Isolation Forest | Multivariate anomalies | Requires representative data |
| LOF | Local density anomalies | Sensitive to neighborhood configuration |
| Business rules | Known domain constraints | May miss unexpected patterns |

For example, a negative processing duration should be detected using a deterministic validation rule rather than machine learning.

# Part G: Correlation and Relationship Analysis

## 38.26 What is correlation?

Correlation measures the strength and direction of an association between variables.

The Pearson correlation coefficient ranges from -1 to +1.

Positive

```text
r = +1

No linear pattern
r = Near 0

Negative
r = −1
```

| Correlation | Interpretation |
| --- | --- |
| '+1 | Perfect positive linear relationship |
| '+0.8 | Strong positive linear association |
| 0 | No linear association |
| '-0.8 | Strong negative linear association |
| '-1 | Perfect negative linear relationship |

Zero Pearson correlation does not necessarily mean two variables are independent.

## 38.27 Pearson vs Spearman vs Kendall

| Method | Measures | Suitable for |
| --- | --- | --- |
| Pearson | Linear association | Numerical variables with linear relationships |
| Spearman | Rank-based monotonic association | Ordinal data and monotonic relationships |
| Kendall | Rank concordance | Ordinal data and rank comparisons |

Python:

```python
numeric = df[    ["revenue", "expenses", "orders"]]pearson = numeric.corr(method="pearson")spearman = numeric.corr(method="spearman")kendall = numeric.corr(method="kendall")
```

## 38.28 Correlation matrix

A correlation matrix displays pairwise correlations between multiple numerical variables.

For our business dataset, revenue and order count have a perfect positive linear relationship because the synthetic data was constructed with a constant average order value of ₹2,000.

Correlation heatmap

|  | Revenue | Expenses | Orders |
| --- | --- | --- | --- |
| Revenue | 1.00 | 0.69 | 1.00 |
| Expenses | 0.69 | 1.00 | 0.69 |
| Orders | 1.00 | 0.69 | 1.00 |

Illustrative rounded correlations from the six-row sample dataset. Small datasets cannot establish reliable population relationships.

Using Seaborn:

```python
import seaborn as snssns.heatmap(    numeric.corr(),    annot=True,    cmap="coolwarm",    vmin=-1,    vmax=1)plt.show()
```

## 38.29 Correlation does not imply causation

Suppose your analysis finds that advertising expenditure and revenue have a strong positive correlation.

Possible explanations include advertising increasing sales, profitable companies spending more on advertising, seasonal demand increasing both, or another underlying factor affecting both variables.

Correlation alone cannot determine which explanation is correct.

This is particularly important when building AI-generated business insights. An LLM should not convert a statistical association into an unsupported causal claim.

## 38.30 Confounding variables

A confounding variable can influence both the potential explanatory variable and the outcome, producing misleading associations.

```text
Document complexity
       ├──→ More input tokens
       └──→ Longer processing latency
```

If longer documents take more time, document complexity may explain part of the observed association between token usage and latency.

To investigate properly, compare compatible workloads and account for model, document type, output length and concurrent load.

# Part H: Missing Data and Data Quality Analysis

## 38.31 Missing-value analysis

```python
missing_report = pd.DataFrame({    "missing_count": df.isna().sum(),    "missing_pct": df.isna().mean() * 100})missing_report = missing_report.sort_values(    "missing_pct",    ascending=False)
```

Suppose your judicial metadata dataset contains 100,000 documents.

Metadata completeness analysis

Court

2% missing

Bench

12% missing

Judges

8% missing

Parties

5% missing

Judgment date

3% missing

Source URL

15% missing

Available

Missing

Hypothetical metadata quality results.

Do not only calculate missingness across the entire dataset. Investigate whether missing values are concentrated in particular sources, years, courts or document types.

```python
missing_by_region = (    df.groupby("region")["revenue"]    .apply(lambda s: s.isna().mean() * 100))
```

## 38.32 Types of missingness

| Type | Full form | Meaning |
| --- | --- | --- |
| MCAR | Missing Completely At Random | Missingness is unrelated to observed and missing values |
| MAR | Missing At Random | Missingness depends on observed information |
| MNAR | Missing Not At Random | Missingness depends on unobserved information or the missing value itself |

For example, a particular court website might not consistently provide judge names in older judgments.

Filling every missing judge name with the most common judge would corrupt the dataset.

The missingness mechanism cannot always be determined from observed data alone.

## 38.33 Duplicate analysis

```python
exact_duplicates = df.duplicated().sum()print(exact_duplicates)
```

For a dataset with one row per region per month:

```python
duplicate_keys = df[    df.duplicated(        subset=["month", "region"],        keep=False    )]
```

A repeated key indicates a possible violation of the expected dataset grain.

It does not automatically prove that records should be deleted. They may represent separate valid observations if the expected grain was defined incorrectly.

## 38.34 Cardinality analysis

Cardinality is the number of distinct values in a column.

```python
df.nunique()
```

| Column | Expected cardinality |
| --- | --- |
| Court category | Low |
| Document status | Low |
| Judgment year | Moderate |
| Document UUID | High |
| Customer identifier | Potentially high |

Cardinality analysis helps identify potential identifiers, unexpected categories, normalization problems and suitable data representations.

# Part I: Business EDA and Root-Cause Investigation

## 38.35 Monthly business performance analysis

Using our sample dataset:

```python
monthly = (    df.groupby("month", as_index=False)    .agg(        revenue=("revenue", "sum"),        expenses=("expenses", "sum"),        orders=("orders", "sum")    )    .sort_values("month"))monthly["profit"] = (    monthly["revenue"] - monthly["expenses"])monthly["margin"] = (    monthly["profit"]    / monthly["revenue"].replace(0, np.nan)) * 100monthly["aov"] = (    monthly["revenue"]    / monthly["orders"].replace(0, np.nan))monthly["revenue_growth"] = (    monthly["revenue"]    .pct_change(fill_method=None) * 100)
```

Expected output:

| Metric | October | November | Change |
| --- | --- | --- | --- |
| Revenue | ₹50L | ₹35L | '-30% |
| Expenses | ₹30L | ₹31L | '+3.33% |
| Profit | ₹20L | ₹4L | '-80% |
| Profit margin | 40% | 11.43% | '-28.57 pp |
| Orders | 2,500 | 1,750 | '-30% |
| AOV | ₹2,000 | ₹2,000 | 0% |

Revenue (₹L)

Expenses (₹L)

Profit (₹L)

015304560OctoberNovember

## 38.36 Revenue driver analysis

Revenue can be expressed as:

\\[ Revenue=Number\ of\ Orders\times Average\ Order\ Value \\]

October:

\\[ 2500\times2000=₹50,00,000 \\]

November:

\\[ 1750\times2000=₹35,00,000 \\]

The average order value remained unchanged.

Therefore, the observed revenue decline is entirely attributable to lower order volume under this mathematical decomposition.

Revenue driver simulator

Compare hypothetical November performance against October's 2,500 orders and ₹2,000 average order value.November orders

1,750

Average order value

₹2,000

November revenue₹35.00L

Revenue growth-30.00%

Order volume effect₹-15.00L

AOV effect₹0.00L

Sequential decomposition: change order volume first, then average order value. The two effects add to the total revenue change.

We have identified the immediate numerical driver, but we still do not know why order volume declined.

That requires additional sales, customer and marketing data.

## 38.37 Regional contribution analysis

```python
regional = df.pivot_table(    index="region",    columns="month",    values="revenue",    aggfunc="sum")regional["decline"] = (    regional["2026-10"]    - regional["2026-11"])regional["contribution_pct"] = (    regional["decline"]    / regional["decline"].sum()) * 100regional = regional.sort_values(    "decline",    ascending=False)
```

Contribution to November's ₹15 lakh revenue decline

West

₹11L · 73.33%

South

₹3L · 20.00%

North

₹1L · 6.67%

West accounts for 73.33% of the decline and should be prioritized for further investigation.

In datasets where some regions grow while others decline, net contribution percentages can be negative or exceed 100%. Interpret the denominator carefully.

## 38.38 Pareto analysis — 80/20 principle

Pareto analysis identifies the relatively small number of categories that account for a large proportion of a problem.

Suppose 1,000 document-processing failures have the following causes.

Pareto analysis of processing failures

Failure count

Cumulative percentage

The first three categories—OCR, timeouts and JSON failures—account for 85% of all failures.

Fixing these categories could address a large portion of the observed problems.

The 80/20 rule is a heuristic, not a universal mathematical law.

Python:

```python
failures = pd.Series({    "OCR": 450,    "Timeout": 250,    "JSON": 150,    "Metadata": 100,    "Other": 50}).sort_values(ascending=False)pareto = failures.to_frame("count")pareto["cumulative_pct"] = (    pareto["count"].cumsum()    / pareto["count"].sum()) * 100
```

# Part J: Time-Series Exploratory Analysis

## 38.39 Components of time-series data

| Component | Meaning |
| --- | --- |
| Trend | Long-term increase or decrease |
| Seasonality | Repeating patterns at fixed intervals |
| Cyclic behaviour | Longer recurring fluctuations without necessarily fixed intervals |
| Noise | Irregular variation |
| Structural break | Significant change in underlying behaviour |

Trend

Long-term growth

Seasonality

Repeating periodic pattern

Noise

Irregular fluctuations

Examples of seasonality include increased retail sales during festivals, weekday patterns in application traffic and recurring month-end business reporting activity.

## 38.40 Moving averages

A moving average smooths short-term fluctuations to reveal broader patterns.

```python
daily_usage = pd.Series([    100, 120, 110, 140, 130,    160, 150, 170, 165, 190])rolling_average = daily_usage.rolling(    window=3).mean()
```

Daily usage3-day moving average

9012015018021012345678910

This is useful for analyzing your LLM token consumption, daily court scraping volumes and document-processing throughput.

## 38.41 Resampling time-series data

Suppose you have one record per LLM request.

You want hourly, daily and monthly usage reports.

usage["created_at"] = pd.to_datetime(    usage["created_at"],    utc=True)usage = usage.set_index("created_at")daily_tokens = usage["total_tokens"].resample(    "D").sum()monthly_tokens = usage["total_tokens"].resample(    "MS").sum()

For Indian business reporting, convert timestamps to the applicable reporting timezone before grouping into local calendar days.

## 38.42 Autocorrelation

Autocorrelation measures the association between a time series and its own past values.

```python
series.autocorr(lag=1)series.autocorr(lag=7)
```

A strong seven-day autocorrelation in daily data may suggest a weekly pattern.

However, trends and other effects can also produce autocorrelation. It should be interpreted together with other time-series diagnostics.

We will study forecasting and time-series models in Topic 47.

# Part K: Categorical Analysis and Segmentation

## 38.43 Cross-tabulation

Cross-tabulation examines relationships between categorical variables.

Suppose your application records document type and processing status.

```python
pd.crosstab(    documents["document_type"],    documents["status"])
```

Example output:

| Document type | Success | Failed | Success rate |
| --- | --- | --- | --- |
| Digital PDF | 950 | 50 | 95% |
| Scanned PDF | 700 | 300 | 70% |
| HTML | 980 | 20 | 98% |

Normalized cross-tabulation:

```python
pd.crosstab(    documents["document_type"],    documents["status"],    normalize="index") * 100
```

This identifies scanned documents as a group requiring additional investigation.

## 38.44 Segmentation

Segmentation divides a dataset into meaningful groups.

For your legal technology platform, useful segmentation dimensions could include:

| Dimension | Example |
| --- | --- |
| AI module | Ask, Interact, Draft |
| Model | Claude, Nemotron |
| Document type | Digital PDF, scanned PDF, HTML |
| Organization | Customer organization |
| Subscription plan | Free, paid, enterprise |
| Court | Supreme Court, High Court |
| Document size | Small, medium, large |
| Processing status | Completed, failed, cancelled |

Example:

```python
summary = usage.groupby(    ["module", "model"]).agg(    total_requests=("request_id", "count"),    total_tokens=("total_tokens", "sum"),    average_latency=("latency_ms", "mean"))
```

Segmentation is useful because overall averages can hide serious problems affecting specific groups.

# Part L: Automated EDA Using Python

## 38.45 Automated EDA tools

Instead of manually writing every profiling operation, you can use libraries that automatically generate data-exploration reports.

| Tool | Purpose |
| --- | --- |
| Pandas | Custom data exploration and aggregation |
| NumPy | Numerical and statistical operations |
| Matplotlib | General-purpose visualization |
| Seaborn | Statistical visualization |
| YData Profiling | Automated dataset profiling reports |
| Sweetviz | Visual exploratory analysis |
| SciPy | Statistical analysis |
| Scikit-learn | Anomaly detection and preprocessing |
| DuckDB | Large-file analytical SQL |
| Polars | Efficient DataFrame processing |

## 38.46 Generate an automated profiling report

A common YData Profiling usage pattern is:

```bash
pip install ydata-profiling
```

```python
from ydata_profiling import ProfileReportprofile = ProfileReport(    df,    title="Business Data Analysis",    explorative=True)profile.to_file("eda_report.html")
```

An automated report can include dataset statistics, missing values, distributions, correlations and potential data-quality warnings.

For large datasets, profiling every column and relationship can consume considerable CPU and RAM. Use appropriate sampling or reduced profiling configuration.

## 38.47 Build your own lightweight EDA engine

```python
import pandas as pdclass EDAEngine:    def __init__(self, dataframe):        self.df = dataframe    def overview(self):        return {            "rows": len(self.df),            "columns": len(self.df.columns),            "duplicate_rows": int(                self.df.duplicated().sum()            ),            "memory_mib": float(                self.df.memory_usage(                    deep=True                ).sum() / 1024**2            )        }    def missing_values(self):        return pd.DataFrame({            "missing_count": self.df.isna().sum(),            "missing_pct": (                self.df.isna().mean() * 100            )        })    def numerical_summary(self):        numeric = self.df.select_dtypes(            include="number"
```

Usage:

```python
engine = EDAEngine(df)print(engine.overview())print(engine.missing_values())print(engine.numerical_summary())print(engine.correlations())
```

This forms a useful foundation for an automated analytical application.

For production, add input validation, confidential-data handling, explicit identifier exclusions, configurable profiling limits and large-dataset support.

# Part M: AI-Powered Exploratory Data Analysis

## 38.48 What is an AI EDA agent?

An AI EDA agent is a system that can select and execute analytical operations to explore an unfamiliar dataset and generate useful findings.

Suppose a user uploads an Excel file and asks:

Analyze this dataset, identify important business problems and generate a management report.

Instead of sending the entire Excel file to the LLM, expose controlled analytical tools.

| Tool | Responsibility |
| --- | --- |
| inspect_dataset | Identify columns and data types |
| profile_missing_values | Analyze data completeness |
| find_duplicates | Identify potential duplicate records |
| describe_column | Calculate descriptive statistics |
| calculate_kpis | Compute approved business metrics |
| detect_outliers | Identify unusual observations |
| calculate_correlations | Measure relationships |
| analyze_trends | Explore historical changes |
| compare_segments | Compare departments or categories |
| generate_chart | Produce approved visualizations |
| generate_report | Produce final analytical report |

## 38.49 AI EDA agent architecture

User uploads dataset

Excel, CSV or Parquet

Dataset profiling

Schema, sample rows, types and quality checks

AI analysis planner

Select relevant analytical operations

Approved analytical tools

Pandas, SQL, statistics and visualization

Result evaluation

Verify findings, calculations and evidence

Additional investigation

Explore important segments or anomalies

AI insight generator

Summarize verified analytical findings

Final MIS report

Dashboard, charts, recommendations and limitations

The planner can repeat selected analytical operations when an interesting finding requires deeper investigation.

The agent should have execution limits, approved tools, tenant-aware permissions and clear termination conditions.

## 38.50 Structured AI analysis requests

Rather than allowing unrestricted Python execution, define approved operation types.

```python
from typing import Literalfrom pydantic import BaseModelclass AnalysisRequest(BaseModel):    operation: Literal[        "summary",        "missing_values",        "correlation",        "outliers",        "group_by"    ]    column: str | None = None    group_by: str | None = None    metric: str | None = None
```

Example LLM-generated tool arguments:

```json
{
  "operation": "group_by",
  "group_by": "region",
  "metric": "revenue"
}
```

The application validates column names, user permissions and the requested operation before execution.

The LLM decides what to investigate. Python or SQL determines the actual numerical result.

## 38.51 Generate structured analytical insights

A useful AI-generated insight should contain supporting evidence and limitations.

```python
class Insight(BaseModel):    title: str    finding: str    evidence: dict[str, int | float | str]    severity: Literal[        "low",        "medium",        "high"    ]    possible_explanations: list[str]    recommended_investigations: list[str]    limitations: list[str]
```

Example output:

```json
{
  "title": "Significant revenue decline",
  "finding": "November revenue declined by 30%.",
  "evidence": {
    "october_revenue": 5000000,
    "november_revenue": 3500000,
    "growth_pct": -30,
    "west_decline_contribution_pct": 73.33
  },
  "severity": "high",
  "possible_explanations": [
    "Reduced order volume"
  ],
  "recommended_investigations": [
    "Examine West region sales activity",
    "Compare customer conversion rates",
    "Investigate customer acquisition and retention"
  ],
  "limitations": [
    "The dataset does not contain marketing or customer-level records.",
    "The underlying cause of the order decline is unknown."
  ]
}
```

This is considerably more reliable than asking an LLM to freely generate business conclusions from raw spreadsheet content.

# Part N: Practical Project — Interactive Business EDA Dashboard

The following demonstration combines descriptive analysis, segmentation, profitability analysis and root-cause investigation.

Automated Business EDA

Exploratory analysis · Synthetic October–November dataAnalyze regionAll regions

November revenue₹35L

-30.0% MoM

November profit₹4L

-80.0% MoM

November orders1,750

Average order value₹2,000

Period comparison

RevenueExpensesProfitOrders

Investigated metrics

| Metric | October | November |
| --- | --- | --- |
| Revenue | ₹50L | ₹35L |
| Expenses | ₹30L | ₹31L |
| Profit | ₹20L | ₹4L |
| Profit margin | 40.00% | 11.43% |

Analytical findings

Revenue declined by 30.0%, alongside a 30.0% reduction in order volume. Average order value remained unchanged at ₹2,000.

West contributed ₹11 lakh of the ₹15 lakh overall revenue decline. It is the highest-priority region for further investigation.

Deterministically calculated insights from sample data, not live LLM-generated analysis.

This is the kind of feature you could include in your AI Business Analyst portfolio project alongside OfflineLM.

# Part O: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
| --- | --- |
| What is EDA? | Exploring data through statistics and visualization to understand patterns, relationships and anomalies. |
| Why perform EDA before machine learning? | To understand data quality, distributions, potential leakage and relevant variables. |
| What is univariate analysis? | Analysis of a single variable. |
| What is bivariate analysis? | Analysis of relationships between two variables. |
| What is multivariate analysis? | Analysis involving multiple variables. |
| What is data profiling? | Systematic examination of dataset structure and quality. |
| Mean vs median? | Mean uses all numerical values; median represents the middle value and is more robust to extreme observations. |
| What is standard deviation? | A measure of dispersion around the mean. |
| What is a percentile? | A value corresponding to a relative position in an ordered distribution. |
| What is a histogram? | A chart displaying frequencies within numerical intervals. |
| What is a box plot? | A visualization summarizing quartiles, median, whiskers and potential outliers. |
| What is skewness? | A measure of distribution asymmetry. |
| What is kurtosis? | A fourth-moment statistic associated with extreme-value behaviour. |
| What is IQR? | Difference between the third and first quartiles. |
| What is a Z-score? | Distance from the mean expressed in standard deviations. |
| What is an outlier? | An observation that differs substantially from expected patterns. |
| Should you remove every outlier? | No. Investigate whether it represents an error or a genuine event. |
| What is Isolation Forest? | An unsupervised anomaly-detection algorithm based on isolation through random partitions. |
| What is Pearson correlation? | A measure of linear association between two numerical variables. |
| What is Spearman correlation? | A rank-based measure of monotonic association. |
| Does correlation imply causation? | No. Additional evidence is required to establish causal relationships. |
| What is a confounding variable? | A variable that can influence both explanatory and outcome variables. |
| What is a correlation matrix? | A matrix containing pairwise correlations between variables. |
| What is cardinality? | The number of distinct values in a variable. |
| What is cross-tabulation? | Summarizing combinations of categorical variables. |
| What is segmentation? | Dividing data into meaningful analytical groups. |
| What is Pareto analysis? | Ranking contributors to identify the categories responsible for a large proportion of an outcome. |
| What is seasonality? | A repeating time-series pattern at a defined interval. |
| What is a moving average? | An average calculated over successive observation windows. |
| What is autocorrelation? | Association between a time series and its lagged values. |
| What is automated EDA? | Programmatically generating dataset profiles, statistics and visualizations. |
| How can LLMs perform EDA? | By selecting approved analytical tools and interpreting verified results. |
| Can EDA establish causation? | Generally not by itself; causal conclusions require additional assumptions and evidence. |

# Part P: Scenario-Based Interview Questions

## Scenario 1: You receive an unfamiliar 5 GB CSV file. How would you analyze it?

Suggested answer:

I would first inspect the file structure, schema and a representative sample without loading the entire dataset into memory.

I would then use chunk-based processing or an analytical engine such as DuckDB to calculate full-dataset statistics, missing values, duplicates and category distributions.

After identifying the important business variables, I would perform targeted EDA and create appropriate visualizations.

## Scenario 2: Your dataset contains unusually large transaction values

I would use statistical methods such as IQR or modified Z-scores to identify potential outliers.

I would investigate whether these observations represent data-entry errors, duplicates, unusual but legitimate transactions or important business events.

I would not automatically remove them.

## Scenario 3: Your model reports higher overall accuracy but performs poorly on scanned PDFs

I would segment evaluation results by document type, source, size and OCR quality.

Overall accuracy can hide poor performance in difficult categories. I would compare matched datasets and investigate whether differences in dataset composition are causing misleading aggregated results.

## Scenario 4: Revenue declined despite unchanged product pricing

I would decompose revenue into order volume and average order value.

I would investigate regional sales, customer retention, conversion rates and product availability to identify the contributing factors.

The LLM would summarize verified findings rather than inventing explanations.

## Scenario 5: How would you automate analysis for hundreds of Excel reports?

I would develop a reusable profiling and analytical engine that detects dataset structure, validates data, calculates approved KPIs and generates standard visualizations.

An LLM-powered agent could select appropriate analyses and generate management summaries.

The entire workflow could be executed through scheduled background jobs with appropriate monitoring and error handling.

## Scenario 6: Two variables have a correlation of 0.95. Can you remove one?

Not automatically. I would consider the business meaning of both variables, the modeling objective, potential multicollinearity and whether one variable provides additional predictive information.

Highly correlated variables may still serve different business purposes.

# Part Q: Relating EDA to Your Professional Experience

| Your project | EDA application |
| --- | --- |
| Judicial Parquet datasets | Schema profiling and distribution analysis |
| Court metadata normalization | Cardinality and category analysis |
| Missing metadata records | Completeness analysis by court and source |
| Judicial deduplication | Duplicate rates and source overlap |
| OCR benchmarking | Accuracy and processing-time distributions |
| Nemotron extraction | Error-category Pareto analysis |
| JSON repair | Failure-pattern investigation |
| LLM usage dashboard | Token distribution and usage trends |
| Interact narrative and tabular modes | Comparative performance analysis |
| Claude batch processing | Completion-time and failure analysis |
| Billing system | Subscription and consumption segmentation |
| OfflineLM | RAM, model size and inference-speed analysis |
| Contract lifecycle management | Approval-time and contract-risk analysis |

Interview-ready explanation

My experience with AI document-processing and judicial data workflows involves analyzing large datasets, identifying missing metadata, normalizing inconsistent values, understanding duplicate patterns and measuring processing performance.

I understand how to perform exploratory data analysis using Python, Pandas, NumPy, SQL and statistical visualization techniques.

I can investigate distributions, correlations, outliers, time-series trends and segmented business performance.

I can also build automated EDA workflows where LLMs select analytical tools and generate business insights from deterministic, validated results.

Use your actual implemented work to support this answer, distinguishing completed features from proposed analytical improvements.

# Revision Cheat Sheet

| Requirement | Technique |
| --- | --- |
| Understand dataset structure | df.info() |
| Inspect descriptive statistics | df.describe() |
| Identify missing information | df.isna().sum() |
| Detect duplicate records | df.duplicated() |
| Count unique values | df.nunique() |
| Understand categories | value_counts() |
| Compare central values | Mean and median |
| Measure spread | Variance and standard deviation |
| Visualize distributions | Histogram |
| Visualize quartiles and outliers | Box plot |
| Detect unusual observations | IQR, Z-score, Isolation Forest |
| Analyze numerical relationships | Scatter plot and correlation |
| Compare categories | Cross-tabulation |
| Investigate major contributors | Pareto analysis |
| Explore historical patterns | Time-series analysis |
| Smooth fluctuations | Moving average |
| Analyze subgroups | Segmentation |
| Generate profiling reports | YData Profiling |
| Automate analytical investigation | AI EDA agent |

The datasets, visualizations and performance figures in this lesson are educational examples. The code has not been independently executed here, and the six-row business dataset is intended for explaining analytical techniques rather than drawing statistically reliable conclusions.

# Preparation Progress

Overall interview preparation79.17%

38 of 48 topics completed

Phase 1: AI and Automation

17/17

Phase 2: Python Development

17/17

Phase 3: Dashboard and MIS

4/14

# Next: Topic 39 — Statistics for Business Analytics

| Upcoming concept | What you will learn |
| --- | --- |
| Descriptive statistics | Summarizing observed data |
| Inferential statistics | Drawing conclusions about populations |
| Population and sample | Understanding statistical datasets |
| Sampling techniques | Random, stratified and systematic sampling |
| Sampling bias | Identify unrepresentative data |
| Probability | Measure uncertainty |
| Conditional probability | Probability given known information |
| Bayes' theorem | Update probabilities using evidence |
| Probability distributions | Normal, binomial, Poisson and others |
| Central Limit Theorem | Understand sampling distributions |
| Standard error | Quantify estimation uncertainty |
| Confidence intervals | Estimate plausible parameter ranges |
| Hypothesis testing | Evaluate statistical claims |
| Null and alternative hypotheses | Define statistical questions |
| P-value | Interpret evidence against a null hypothesis |
| Type I and Type II errors | Understand incorrect statistical decisions |
| Statistical power | Probability of detecting an effect |
| Z-test and t-test | Compare population parameters |
| Chi-square test | Analyze categorical associations |
| ANOVA | Compare multiple group means |
| Regression | Model relationships between variables |
| A/B testing | Evaluate business and AI experiments |
| Effect size | Measure practical significance |
| Practical project | Statistical analysis of business and AI performance |

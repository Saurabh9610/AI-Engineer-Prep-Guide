# Topic 23: Pandas and Data Analysis

Pandas is one of the **highest-priority Python topics for your AI Engineer interview** because the job description specifically mentions data extraction, transformation, analysis, automated MIS reporting, dashboard development and business performance monitoring.

While NumPy is primarily designed for numerical arrays, Pandas helps you work with real-world structured data, such as Excel sheets, CSV files, database records, financial transactions and business reports.

We will study Pandas from fundamentals to advanced data analysis, including practical business examples and interview questions.

# Part A: Pandas Fundamentals

## 23.1 What is Pandas?

Pandas is an open-source Python library used for structured data manipulation and analysis.

It allows you to perform operations such as:

- Reading data from CSV, Excel, JSON, SQL and Parquet.
- Cleaning missing and inconsistent records.
- Filtering and transforming data.
- Combining multiple datasets.
- Calculating business KPIs.
- Analyzing historical trends.
- Preparing data for machine learning.
- Generating report-ready datasets.

### Installation

```bash
pip install pandas
```

### Import

```python
import pandas as pd
```

### Basic example

```python
import pandas as pd

data = {
    "employee": ["Amit", "Neha", "Priya"],
    "department": ["IT", "HR", "Finance"],
    "salary": [50000, 60000, 70000]
}

df = pd.DataFrame(data)

print(df)
```

Output:

```text
  employee department  salary
0     Amit         IT   50000
1     Neha         HR   60000
2    Priya    Finance   70000
```

This tabular structure is called a **DataFrame**.

---

## 23.2 NumPy vs Pandas

| Feature | NumPy | Pandas |
|---|---|---|
| Primary purpose | Numerical computing | Structured data analysis |
| Main data structure | ndarray | Series and DataFrame |
| Data types | Typically homogeneous | Different dtypes across columns |
| Row labels | Positional indexing | Supports custom labels |
| Column labels | Positional indexing | Named columns |
| Missing data | NaN and other representations | Rich missing-data handling |
| Grouping | Requires additional operations | Built-in GroupBy |
| Database-style joins | Limited direct support | Built-in merge and join |
| Time-series analysis | Basic functionality | Extensive functionality |
| Typical use | Embeddings, matrices, numerical operations | Business reporting, ETL, analytics |

### When should you use each?

For calculating cosine similarity between document embeddings, NumPy is appropriate.

For analyzing monthly sales, employee productivity, contract renewals or LLM token consumption by organization, Pandas is generally more convenient.

---

## 23.3 How does Pandas work internally?

A DataFrame is not simply a list of dictionaries.

Conceptually, it manages column-oriented data together with row and column labels, dtype information and indexing metadata.

```text
DataFrame
│
├── Row Index
├── Column Labels
│
├── Employee Column
│      └── String Data
│
├── Department Column
│      └── String Data
│
└── Salary Column
       └── Integer Data
```

Pandas uses NumPy arrays, extension arrays and, where configured and supported, Apache Arrow-backed representations.

This allows individual columns to use different data types efficiently.

Many Pandas operations execute using optimized native implementations, although custom Python functions and object-dtype operations can introduce significant overhead.

---

# Part B: Series and DataFrames

## 23.4 What is a Series?

A Series is a one-dimensional labeled collection.

```python
salary = pd.Series([
    50000,
    60000,
    70000
])

print(salary)
```

Output:

```text
0    50000
1    60000
2    70000
dtype: int64
```

You can provide custom labels:

```python
salary = pd.Series(

    [50000, 60000, 70000],

    index=["Amit", "Neha", "Priya"]
)

print(salary)
```

Output:

```text
Amit     50000
Neha     60000
Priya    70000
dtype: int64
```

Access a value by its label:

```python
print(salary.loc["Neha"])
```

Output:

```text
60000
```

---

## 23.5 What is a DataFrame?

A DataFrame is a two-dimensional labeled tabular data structure containing rows and columns.

```python
df = pd.DataFrame({

    "name": ["Amit", "Neha", "Priya"],

    "salary": [50000, 60000, 70000],

    "experience": [2, 3, 4]
})
```

A DataFrame can be thought of as a collection of aligned columns.

| Series | DataFrame |
|---|---|
| One-dimensional | Two-dimensional |
| Has an index | Has row and column labels |
| Represents one collection of values | Represents an entire table |
| Generally has one dtype | Can have different column dtypes |
| Example: Revenue column | Example: Monthly financial report |

### Important interview question

```python
print(type(df["salary"]))
print(type(df[["salary"]]))
```

Output:

```text
<class 'pandas.core.series.Series'>
<class 'pandas.core.frame.DataFrame'>
```

Single brackets with a column label normally return a Series. A list of column labels returns a DataFrame.

---

## 23.6 What is an index?

An index provides labels for DataFrame rows.

```python
df = pd.DataFrame({

    "employee_id": [101, 102, 103],

    "salary": [50000, 60000, 70000]
})
```

By default:

```text
   employee_id  salary
0          101   50000
1          102   60000
2          103   70000
```

Set the employee ID as the index:

```python
df = df.set_index("employee_id")

print(df)
```

Output:

```text
             salary
employee_id
101           50000
102           60000
103           70000
```

Now:

```python
df.loc[102]
```

Retrieves the row labeled `102`.

An index is not necessarily unique. It should not automatically be treated as equivalent to a database primary key.

---

## 23.7 What is index alignment?

Pandas automatically aligns labeled data during many operations.

```python
a = pd.Series(
    [100, 200],
    index=["A", "B"]
)

b = pd.Series(
    [10, 20],
    index=["B", "A"]
)

print(a + b)
```

Output:

```text
A    120
B    210
dtype: int64
```

Pandas matches labels rather than simply adding elements at corresponding positions.

```text
A: 100 + 20 = 120

B: 200 + 10 = 210
```

This differs from ordinary NumPy positional array operations.

Index alignment is powerful but can also introduce subtle bugs when combining datasets whose labels do not match.

---

# Part C: Reading and Writing Data

## 23.8 Read CSV files

```python
df = pd.read_csv("sales.csv")
```

Useful parameters:

| Parameter | Purpose |
|---|---|
| `usecols` | Read only selected columns |
| `dtype` | Specify column data types |
| `parse_dates` | Parse date columns |
| `nrows` | Read a limited number of rows |
| `skiprows` | Skip selected rows |
| `na_values` | Define missing-value representations |
| `encoding` | Specify text encoding |
| `chunksize` | Read data incrementally |
| `sep` | Specify column separator |

Example:

```python
df = pd.read_csv(

    "transactions.csv",

    usecols=[
        "transaction_id",
        "date",
        "revenue"
    ],

    dtype={
        "transaction_id": "string",
        "revenue": "float64"
    },

    parse_dates=["date"]
)
```

Specifying identifier columns as strings helps preserve leading zeros.

This matters for invoice numbers, case registration numbers, CNR numbers and other identifiers that should not be treated as mathematical quantities.

---

## 23.9 Read Excel files

```python
df = pd.read_excel(
    "monthly_report.xlsx"
)
```

Read a particular sheet:

```python
df = pd.read_excel(

    "monthly_report.xlsx",

    sheet_name="Sales"
)
```

Read all sheets:

```python
sheets = pd.read_excel(

    "monthly_report.xlsx",

    sheet_name=None
)
```

The result is a dictionary mapping sheet names to DataFrames.

```python
for sheet_name, data in sheets.items():

    print(sheet_name, data.shape)
```

Excel file support may require an appropriate engine such as `openpyxl`.

---

## 23.10 Read JSON and JSONL

### JSON

```python
df = pd.read_json(
    "documents.json"
)
```

### JSONL

```python
df = pd.read_json(

    "documents.jsonl",

    lines=True
)
```

JSONL is particularly convenient for large document-processing pipelines because each line contains a separate JSON record.

```json
{"id": "DOC1", "court": "Supreme Court"}
{"id": "DOC2", "court": "High Court"}
```

You can process JSONL incrementally using the `chunksize` parameter together with `lines=True`.

---

## 23.11 Flatten nested JSON

Suppose an LLM returns structured document metadata.

```python
data = [

    {
        "document_id": "DOC101",

        "court": {
            "name": "Supreme Court",
            "country": "India"
        },

        "metadata": {
            "year": 2025,
            "document_type": "Judgment"
        }
    }
]
```

Use:

```python
df = pd.json_normalize(data)

print(df.columns.tolist())
```

Output:

```text
[
    'document_id',
    'court.name',
    'court.country',
    'metadata.year',
    'metadata.document_type'
]
```

This is useful when converting structured LLM extraction results or nested API responses into report-ready tables.

---

## 23.12 Read data from SQL

```python
from sqlalchemy import create_engine

engine = create_engine(DATABASE_URL)
```

```python
df = pd.read_sql_query(

    """
    SELECT
        document_id,
        court,
        judgment_date
    FROM documents
    """,

    engine
)
```

For user-supplied filters, use parameterized queries rather than constructing SQL through string interpolation.

### Important performance consideration

Do not automatically load an entire production database table into Pandas.

Perform suitable filtering, joins and aggregation directly in PostgreSQL before transferring the required dataset.

```text
PostgreSQL
    ↓
Filter and Aggregate
    ↓
Smaller Result Set
    ↓
Pandas
    ↓
Report / Dashboard
```

---

## 23.13 What is Parquet?

Parquet is a column-oriented data file format designed for efficient analytical storage and retrieval.

```python
df = pd.read_parquet(
    "judgments.parquet"
)
```

Read selected columns:

```python
df = pd.read_parquet(

    "judgments.parquet",

    columns=[
        "document_id",
        "court",
        "year"
    ]
)
```

### CSV vs Parquet

| CSV | Parquet |
|---|---|
| Text-based | Binary column-oriented format |
| Human-readable | Requires compatible software |
| Limited schema information | Preserves richer type information |
| Often larger | Often smaller through compression and encoding |
| Typically parses text values | Optimized for analytical access |
| No native column pruning | Supports reading selected columns |

For your judicial datasets containing millions of records, Parquet is often more suitable than repeatedly reading large CSV files for analytical workloads.

---

## 23.14 Export DataFrames

```python
df.to_csv(
    "output.csv",
    index=False
)
```

```python
df.to_excel(
    "output.xlsx",
    index=False
)
```

```python
df.to_json(
    "output.json",
    orient="records"
)
```

```python
df.to_parquet(
    "output.parquet",
    index=False
)
```

Using `index=False` prevents unnecessary row index values from becoming part of the exported dataset when they are not required.

---

# Part D: Understanding and Exploring Data

## 23.15 Important DataFrame inspection methods

```python
df.head()
df.tail()
df.info()
df.describe()
```

| Method or attribute | Purpose |
|---|---|
| `df.head(5)` | First five rows |
| `df.tail(5)` | Last five rows |
| `df.shape` | Number of rows and columns |
| `df.columns` | Column labels |
| `df.index` | Row labels |
| `df.dtypes` | Column data types |
| `df.info()` | Dataset structure and non-null counts |
| `df.describe()` | Summary statistics |
| `df.sample()` | Random sample of rows |
| `df.nunique()` | Unique-value count |
| `df.memory_usage(deep=True)` | Estimated memory consumption |
| `df.isna().sum()` | Missing-value counts |

### Recommended workflow when receiving a new dataset

```text
Read Dataset
     ↓
Inspect Shape and Columns
     ↓
Check Data Types
     ↓
Check Missing Values
     ↓
Check Duplicate Records
     ↓
Analyze Distributions
     ↓
Validate Business Rules
     ↓
Transform and Analyze
```

This initial investigation is part of **Exploratory Data Analysis (EDA)**.

---

# Part E: Data Selection — loc, iloc, at and iat

## 23.16 Difference between `loc` and `iloc`

This is one of the most frequently asked Pandas interview questions.

Consider the following DataFrame:

```python
df = pd.DataFrame(

    {
        "name": ["Amit", "Neha", "Priya"],
        "salary": [50000, 60000, 70000]
    },

    index=[101, 102, 103]
)
```

```text
      name  salary
101   Amit   50000
102   Neha   60000
103  Priya   70000
```

### `loc` — Label-based indexing

```python
df.loc[102]
```

Retrieves the row whose index label is `102`.

```python
df.loc[102, "salary"]
```

Output:

```text
60000
```

### `iloc` — Position-based indexing

```python
df.iloc[1]
```

Retrieves the second row.

```python
df.iloc[1, 1]
```

Output:

```text
60000
```

### Comparison

| `loc` | `iloc` |
|---|---|
| Label-based | Position-based |
| Uses index and column labels | Uses integer positions |
| Label slicing generally includes the endpoint | Positional slicing excludes the endpoint |
| Supports Boolean selection | Supports positional Boolean selection |

---

## 23.17 Tricky interview question: Slicing

```python
df.loc[101:102]
```

Returns rows labeled 101 and 102.

However:

```python
df.iloc[0:2]
```

Returns rows at positions zero and one.

Both return two rows in this example, but their slicing rules are different.

---

## 23.18 What are `at` and `iat`?

These are specialized accessors for individual scalar values.

```python
df.at[102, "salary"]
```

```python
df.iat[1, 1]
```

Both return:

```text
60000
```

| Accessor | Selection type | Typical use |
|---|---|---|
| `loc` | Labels | Rows, columns and subsets |
| `iloc` | Positions | Rows, columns and subsets |
| `at` | Labels | Individual scalar |
| `iat` | Positions | Individual scalar |

---

## 23.19 Select multiple columns

```python
df[["name", "salary"]]
```

Select multiple rows and columns:

```python
df.loc[
    [101, 103],
    ["name", "salary"]
]
```

Select all rows and the first two columns:

```python
df.iloc[:, :2]
```

---

## 23.20 Filter data using conditions

```python
df[df["salary"] > 50000]
```

Output:

```text
      name  salary
102   Neha   60000
103  Priya   70000
```

Multiple conditions:

```python
df[
    (df["salary"] >= 50000)
    & (df["salary"] <= 65000)
]
```

Use `&`, `|` and `~` for element-wise Boolean conditions rather than ordinary Python `and`, `or` and `not`.

### Other filtering methods

```python
df[df["name"].isin(["Amit", "Priya"])]
```

```python
df[df["salary"].between(50000, 65000)]
```

```python
df.query("salary > 50000")
```

Do not pass untrusted user-generated expressions directly into `query()` or `eval()`.

---

# Part F: Data Cleaning

## 23.21 What is data cleaning?

Data cleaning is the process of identifying and correcting incomplete, inconsistent, invalid or duplicate information.

Suppose an organization receives employee information from multiple systems.

| Employee ID | Name | Department | Salary |
|---|---|---|---:|
| 101 | Amit | IT | 50000 |
| 102 | Neha | hr | 60000 |
| 103 | Priya | Finance | Missing |
| 101 | Amit | IT | 50000 |
| 104 | Rahul | IT | -20000 |

Problems include duplicate employees, inconsistent department capitalization, missing salary and potentially invalid negative salary.

An AI-generated report based on this dataset could produce misleading results unless these issues are identified first.

---

## 23.22 Handling missing values

Pandas supports several missing-value representations.

| Representation | Typical meaning |
|---|---|
| `np.nan` | Missing or undefined floating-point value |
| `None` | Python null-like object |
| `pd.NA` | Missing value used by nullable Pandas dtypes |
| `pd.NaT` | Missing datetime or timedelta value |

Example:

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({

    "name": ["Amit", "Neha", "Priya"],

    "salary": [50000, np.nan, 70000]
})
```

### Detect missing values

```python
df.isna()
```

### Count missing values

```python
df.isna().sum()
```

Output:

```text
name      0
salary    1
```

### Calculate missing-value percentage

```python
df.isna().mean() * 100
```

Salary is missing for approximately 33.33% of the records.

---

## 23.23 `dropna()` vs `fillna()`

### Remove rows containing missing values

```python
df.dropna()
```

Remove only rows whose salary is missing:

```python
df.dropna(
    subset=["salary"]
)
```

### Replace missing values

```python
df["salary"] = df["salary"].fillna(
    df["salary"].median()
)
```

The missing salary is replaced with 60,000.

### Missing-value strategies

| Strategy | Appropriate example |
|---|---|
| Drop missing rows | Invalid records that cannot be recovered |
| Fill with zero | Missing values explicitly defined as zero by the business |
| Fill with mean | Suitable numerical imputation |
| Fill with median | Numerical data containing extreme values |
| Fill with mode | Suitable categorical imputation |
| Forward fill | Time-series values where the previous value remains applicable |
| Backward fill | Certain retrospective datasets |
| Preserve missing values | Unknown information that should remain unknown |

### Important business rule

Missing revenue does not necessarily mean zero revenue.

If a branch has not submitted its financial report, treating its missing revenue as zero may misrepresent business performance.

Imputed values should be distinguishable from actual observed values when that distinction matters.

---

## 23.24 Handling duplicate records

```python
df = pd.DataFrame({

    "document_id": [
        "DOC1",
        "DOC2",
        "DOC1",
        "DOC3"
    ],

    "court": [
        "Supreme Court",
        "High Court",
        "Supreme Court",
        "High Court"
    ]
})
```

Detect duplicates:

```python
df.duplicated()
```

Output:

```text
0    False
1    False
2     True
3    False
```

Remove duplicates:

```python
df = df.drop_duplicates()
```

Detect duplicates using selected business identifiers:

```python
df.duplicated(
    subset=["document_id"]
)
```

Find every record involved in a duplication:

```python
df[
    df.duplicated(
        subset=["document_id"],
        keep=False
    )
]
```

### Practical application to judicial metadata

Your judicial ingestion pipeline may contain multiple versions of the same judgment from different sources.

Instead of removing duplicates arbitrarily, you could first apply your source-preference and canonical-document selection rules.

```python
df = df.sort_values(

    "source_priority",

    ascending=False
)

canonical = df.drop_duplicates(

    subset=["normalized_case_key"],

    keep="first"
)
```

This is a simplified example assuming a reliable normalized case key and a defined source priority.

In your actual pipeline, duplicate source mappings should be preserved separately rather than simply discarded.

---

## 23.25 Data type conversion

```python
df = pd.DataFrame({

    "revenue": [
        "100000",
        "200000",
        "invalid"
    ]
})
```

Convert to numerical values:

```python
df["revenue"] = pd.to_numeric(

    df["revenue"],

    errors="coerce"
)
```

Output:

```text
0    100000.0
1    200000.0
2         NaN
```

Invalid values become missing values.

### Common conversion functions

| Function | Purpose |
|---|---|
| `astype()` | Convert to a specified dtype |
| `pd.to_numeric()` | Parse numerical values |
| `pd.to_datetime()` | Parse dates and timestamps |
| `pd.to_timedelta()` | Parse time durations |
| `convert_dtypes()` | Convert columns to suitable supported nullable dtypes |

Do not silently discard conversion failures. Count and investigate invalid values.

---

## 23.26 Nullable integer data types

Ordinary NumPy integer dtypes cannot represent NaN directly.

Pandas provides nullable integer types.

```python
salary = pd.Series(

    [50000, None, 70000],

    dtype="Int64"
)

print(salary)
```

Output:

```text
0    50000
1     <NA>
2    70000
dtype: Int64
```

Notice the uppercase `I` in `Int64`.

| `int64` | `Int64` |
|---|---|
| Ordinary NumPy integer dtype | Pandas nullable integer dtype |
| Does not directly represent missing values | Supports `pd.NA` |
| Often more compact | Includes missing-value tracking |

This is useful for integer business fields such as transaction counts, employee counts and case counts.

---

## 23.27 Cleaning string columns

```python
df = pd.DataFrame({

    "court": [

        " Supreme Court ",

        "supreme court",

        "SUPREME COURT"
    ]
})
```

Normalize:

```python
df["court_normalized"] = (

    df["court"]

    .str.strip()

    .str.casefold()
)
```

Output:

```text
supreme court
supreme court
supreme court
```

Other useful operations:

| Method | Purpose |
|---|---|
| `.str.strip()` | Remove surrounding whitespace |
| `.str.lower()` | Convert to lowercase |
| `.str.casefold()` | Unicode-aware case normalization |
| `.str.replace()` | Replace matching text |
| `.str.contains()` | Detect matching text |
| `.str.extract()` | Extract patterns using regular expressions |
| `.str.split()` | Split strings |
| `.str.len()` | Calculate string lengths |

For court names, judge names and party names, basic normalization can be followed by your master-data mapping and carefully evaluated fuzzy-matching rules.

---

# Part G: Transforming Data

## 23.28 Create calculated columns

```python
df = pd.DataFrame({

    "revenue": [100000, 200000, 150000],

    "expenses": [70000, 120000, 90000]
})
```

Calculate profit:

```python
df["profit"] = (

    df["revenue"]

    - df["expenses"]
)
```

Calculate margin:

```python
df["profit_margin"] = (

    df["profit"]

    / df["revenue"].replace(0, np.nan)

    * 100
)
```

Result:

| Revenue | Expenses | Profit | Profit margin |
|---:|---:|---:|---:|
| 100000 | 70000 | 30000 | 30% |
| 200000 | 120000 | 80000 | 40% |
| 150000 | 90000 | 60000 | 40% |

---

## 23.29 `apply()` vs `map()` vs vectorization

This is an extremely important Pandas interview topic.

### Using `map()`

Transform individual values in a Series.

```python
df = pd.DataFrame({

    "status": [1, 0, 1, 2]
})
```

```python
df["status_name"] = df["status"].map({

    0: "Pending",

    1: "Completed",

    2: "Failed"
})
```

Output:

```text
   status status_name
0       1   Completed
1       0     Pending
2       1   Completed
3       2      Failed
```

### Using `apply()`

Apply a custom function.

```python
def classify_salary(salary):

    if salary >= 60000:
        return "High"

    return "Regular"
```

```python
df["category"] = df["salary"].apply(
    classify_salary
)
```

This example assumes the DataFrame contains a salary column.

### Using row-wise `apply()`

```python
df["profit"] = df.apply(

    lambda row: (
        row["revenue"]
        - row["expenses"]
    ),

    axis=1
)
```

### Vectorized alternative

```python
df["profit"] = (
    df["revenue"] - df["expenses"]
)
```

The vectorized version is simpler and generally faster for this operation.

### Comparison

| Method | Best use |
|---|---|
| `Series.map()` | Value mapping or individual value transformation |
| `Series.apply()` | Custom Series operations |
| `DataFrame.apply(axis=0)` | Apply functions across columns |
| `DataFrame.apply(axis=1)` | Apply functions across rows |
| Vectorized arithmetic | Efficient numerical transformations |
| `np.where()` | Vectorized conditional selection |
| `np.select()` | Multiple conditional categories |

### Important version distinction

Modern Pandas supports `DataFrame.map()` for element-wise DataFrame operations. Older code commonly uses `DataFrame.applymap()`.

For interviews, distinguish the scope of each operation rather than assuming that `apply()` automatically provides vectorized performance.

---

## 23.30 Conditional transformation

```python
df["status"] = np.where(

    df["profit"] < 0,

    "Loss",

    "Non-negative"
)
```

For multiple conditions:

```python
conditions = [

    df["profit_margin"] >= 40,

    df["profit_margin"] >= 20,

    df["profit_margin"] >= 0
]

choices = [

    "Excellent",

    "Healthy",

    "Low Margin"
]

df["performance"] = np.select(

    conditions,

    choices,

    default="Loss"
)
```

In production, handle missing margins explicitly so an unknown value is not accidentally classified as a loss.

---

## 23.31 Sorting data

```python
df.sort_values(

    "salary",

    ascending=False
)
```

Sort by multiple columns:

```python
df.sort_values(

    by=["department", "salary"],

    ascending=[True, False]
)
```

Find the five largest revenue records:

```python
df.nlargest(5, "revenue")
```

Find the five smallest:

```python
df.nsmallest(5, "revenue")
```

These are convenient for business leaderboards, high-risk contracts, most expensive transactions and lowest-performing branches.

---

## 23.32 Renaming and dropping columns

```python
df = df.rename(

    columns={

        "rev": "revenue",

        "exp": "expenses"
    }
)
```

Drop unnecessary columns:

```python
df = df.drop(

    columns=["temporary_column"]
)
```

Reset row labels:

```python
df = df.reset_index(drop=True)
```

These operations are commonly used when standardizing schemas across multiple business data sources.

---

# Part H: GroupBy and Aggregation

## 23.33 What is GroupBy?

GroupBy allows you to divide data into categories and calculate metrics for each category.

### Layman's example

Suppose a company has 10,000 sales transactions across four regions.

Management does not want to examine each transaction individually. Instead, it wants to know the total revenue generated by each region.

GroupBy solves this problem.

```text
All Transactions
       ↓
Split by Region
       │
       ├── West
       ├── North
       └── South
       ↓
Calculate Revenue for Each Region
       ↓
Combined Summary
```

This is called the **Split-Apply-Combine** approach.

---

## 23.34 Basic GroupBy example

```python
df = pd.DataFrame({

    "region": [
        "West", "South", "West",
        "North", "South"
    ],

    "revenue": [
        100000, 200000, 150000,
        80000, 120000
    ],

    "expenses": [
        70000, 120000, 90000,
        50000, 80000
    ]
})
```

Calculate revenue by region:

```python
result = df.groupby(
    "region"
)["revenue"].sum()

print(result)
```

Output:

```text
region
North      80000
South     320000
West      250000
```

Equivalent SQL:

```sql
SELECT
    region,
    SUM(revenue)
FROM sales
GROUP BY region;
```

---

## 23.35 Aggregate multiple columns

```python
result = df.groupby("region")[

    ["revenue", "expenses"]

].sum()
```

Output:

| Region | Revenue | Expenses |
|---|---:|---:|
| North | 80000 | 50000 |
| South | 320000 | 200000 |
| West | 250000 | 160000 |

Calculate regional profit:

```python
result["profit"] = (

    result["revenue"]

    - result["expenses"]
)
```

---

## 23.36 Multiple aggregation functions

```python
result = df.groupby("region").agg(

    total_revenue=("revenue", "sum"),

    average_revenue=("revenue", "mean"),

    maximum_revenue=("revenue", "max"),

    transaction_count=("revenue", "size")
)
```

Output:

| Region | Total revenue | Average revenue | Maximum revenue | Transactions |
|---|---:|---:|---:|---:|
| North | 80000 | 80000 | 80000 | 1 |
| South | 320000 | 160000 | 200000 | 2 |
| West | 250000 | 125000 | 150000 | 2 |

This syntax is known as **named aggregation**.

It is particularly useful when preparing data for dashboards because output column names can directly represent business KPIs.

---

## 23.37 Group by multiple columns

Suppose your dataset contains monthly regional revenue.

```python
result = df.groupby(

    ["region", "month"],

    as_index=False

).agg(

    total_revenue=("revenue", "sum"),

    total_expenses=("expenses", "sum")
)
```

This produces one row per region-month combination.

Equivalent SQL:

```sql
SELECT
    region,
    month,
    SUM(revenue),
    SUM(expenses)
FROM sales
GROUP BY region, month;
```

Using `as_index=False` keeps grouping keys as ordinary columns, which is often convenient for dashboard visualization.

---

## 23.38 `agg()` vs `transform()` vs `apply()`

This is one of the most important advanced Pandas interview questions.

Consider:

```python
df = pd.DataFrame({

    "department": [
        "IT", "IT", "HR", "HR"
    ],

    "salary": [
        50000, 70000,
        40000, 60000
    ]
})
```

### `agg()` — Summarize each group

```python
df.groupby(
    "department"
)["salary"].agg("mean")
```

Output:

```text
HR    50000.0
IT    60000.0
```

Four input rows become two summarized results.

### `transform()` — Return results aligned with the original rows

```python
df["department_avg"] = (

    df.groupby("department")

    ["salary"]

    .transform("mean")
)
```

Output:

| Department | Salary | Department average |
|---|---:|---:|
| IT | 50000 | 60000 |
| IT | 70000 | 60000 |
| HR | 40000 | 50000 |
| HR | 60000 | 50000 |

The original number of rows is preserved.

You can now calculate:

```python
df["salary_difference"] = (

    df["salary"]

    - df["department_avg"]
)
```

### `apply()` — Flexible group-specific logic

```python
df.groupby("department")["salary"].apply(

    lambda salaries: (
        salaries.max() - salaries.min()
    )
)
```

Output:

```text
HR    20000
IT    20000
```

For this specific calculation, built-in aggregations may be preferable.

### Comparison

| `agg()` | `transform()` | `apply()` |
|---|---|---|
| Group-level summaries | Row-aligned transformations | Flexible custom operations |
| Commonly reduces rows | Preserves row alignment | Output shape can vary |
| Ideal for KPI aggregation | Ideal for group-relative metrics | Useful for complex logic |
| Built-in operations often efficient | Built-in operations often efficient | Custom Python functions may be slower |

### Interview answer

I use `agg()` when I need summarized business metrics, `transform()` when I need group statistics associated with each original observation, and `apply()` when the required operation cannot be conveniently expressed using built-in aggregation or transformation methods.

---

## 23.39 Difference between `count()` and `size()`

```python
df = pd.DataFrame({

    "department": ["IT", "IT", "HR"],

    "salary": [50000, np.nan, 60000]
})
```

```python
df.groupby("department")["salary"].count()
```

Output:

```text
HR    1
IT    1
```

Using size:

```python
df.groupby("department")["salary"].size()
```

Output:

```text
HR    1
IT    2
```

| `count()` | `size()` |
|---|---|
| Counts non-missing values | Counts rows |
| Excludes missing values in selected columns | Includes rows containing missing values |

This difference can significantly affect automated productivity reports.

---

## 23.40 GroupBy and missing grouping keys

By default, missing grouping keys are generally excluded from GroupBy results.

```python
df.groupby(

    "department",

    dropna=False

)["salary"].sum()
```

Using `dropna=False` includes a missing-key group.

For MIS reporting, verify that aggregated totals reconcile with the source dataset. Otherwise, missing categories may silently cause incomplete totals.

---

# Part I: Merge, Join and Concatenate

## 23.41 Why do we combine datasets?

Real-world business information is rarely stored in one table.

For example:

```text
HRMS
 └── Employee Information

ERP
 └── Revenue and Expenses

CRM
 └── Customer Information

Application Logs
 └── Productivity Metrics
```

To generate a consolidated management report, these datasets may need to be combined using shared identifiers.

---

## 23.42 What is `merge()`?

`merge()` combines DataFrames using matching key values, similar to SQL joins.

Consider:

### Employee DataFrame

```python
employees = pd.DataFrame({

    "employee_id": [101, 102, 103],

    "name": ["Amit", "Neha", "Priya"]
})
```

### Salary DataFrame

```python
salaries = pd.DataFrame({

    "employee_id": [101, 102, 104],

    "salary": [50000, 60000, 80000]
})
```

---

## 23.43 Inner join

```python
result = pd.merge(

    employees,

    salaries,

    on="employee_id",

    how="inner"
)
```

Output:

| Employee ID | Name | Salary |
|---|---|---:|
| 101 | Amit | 50000 |
| 102 | Neha | 60000 |

Only matching records are retained.

---

## 23.44 Left join

```python
result = employees.merge(

    salaries,

    on="employee_id",

    how="left"
)
```

Output:

| Employee ID | Name | Salary |
|---|---|---:|
| 101 | Amit | 50000 |
| 102 | Neha | 60000 |
| 103 | Priya | NaN |

Every employee from the left DataFrame is retained.

This is useful when enriching a master employee dataset with optional additional information.

---

## 23.45 Right join

```python
result = employees.merge(

    salaries,

    on="employee_id",

    how="right"
)
```

Output:

| Employee ID | Name | Salary |
|---|---|---:|
| 101 | Amit | 50000 |
| 102 | Neha | 60000 |
| 104 | NaN | 80000 |

Every record from the right DataFrame is retained.

---

## 23.46 Outer join

```python
result = employees.merge(

    salaries,

    on="employee_id",

    how="outer"
)
```

Output:

| Employee ID | Name | Salary |
|---|---|---:|
| 101 | Amit | 50000 |
| 102 | Neha | 60000 |
| 103 | Priya | NaN |
| 104 | NaN | 80000 |

All identifiers from both datasets are retained.

### Join comparison

| Join | Records retained |
|---|---|
| Inner | Matching records only |
| Left | All left records |
| Right | All right records |
| Outer | All records from both sides |
| Cross | Every possible combination |

---

## 23.47 What is a cross join?

A cross join generates the Cartesian product of two datasets.

```python
regions = pd.DataFrame({

    "region": ["West", "South"]
})

months = pd.DataFrame({

    "month": ["January", "February", "March"]
})
```

```python
result = regions.merge(

    months,

    how="cross"
)
```

Output:

| Region | Month |
|---|---|
| West | January |
| West | February |
| West | March |
| South | January |
| South | February |
| South | March |

This can be useful for constructing complete reporting calendars.

However, joining one million rows with another million rows creates one trillion potential combinations. Always estimate the resulting dataset size.

---

## 23.48 Merge validation — Preventing duplicate business totals

This is a particularly important production-level concept.

Suppose your employee table contains one row per employee, but the department mapping table accidentally contains duplicate employee IDs.

A merge could multiply employee records and inflate salary totals.

```python
result = employees.merge(

    salaries,

    on="employee_id",

    how="left",

    validate="one_to_one"
)
```

Pandas raises a merge validation error if the keys do not satisfy the specified relationship.

| Validation | Expected relationship |
|---|---|
| `one_to_one` | Unique keys on both sides |
| `one_to_many` | Unique keys on the left |
| `many_to_one` | Unique keys on the right |
| `many_to_many` | Duplicate keys allowed on both sides |

### Business example

One customer may have hundreds of transactions.

```python
transactions.merge(

    customers,

    on="customer_id",

    how="left",

    validate="many_to_one"
)
```

Every transaction belongs to one customer record.

This helps prevent accidental duplication in financial reporting.

---

## 23.49 Use `indicator=True` to audit merges

```python
result = employees.merge(

    salaries,

    on="employee_id",

    how="outer",

    indicator=True
)
```

Output:

| Employee ID | Name | Salary | `_merge` |
|---|---|---:|---|
| 101 | Amit | 50000 | both |
| 102 | Neha | 60000 | both |
| 103 | Priya | NaN | left_only |
| 104 | NaN | 80000 | right_only |

Find unmatched records:

```python
result[
    result["_merge"] != "both"
]
```

This is useful for reconciling datasets from multiple judicial sources, identifying missing master records and auditing ETL pipelines.

### Important difference from SQL

Pandas may match missing join keys with other missing join keys, unlike ordinary SQL equality joins involving `NULL`.

Validate or remove missing identifiers according to the intended business rules before merging.

---

## 23.50 `merge()` vs `join()` vs `concat()`

### Merge

Combine records using matching keys.

```python
pd.merge(
    employees,
    salaries,
    on="employee_id"
)
```

### Join

Often used to combine DataFrames based on their indexes.

```python
employees.set_index(
    "employee_id"
).join(

    salaries.set_index("employee_id")
)
```

### Concatenate

Combine datasets along an axis.

```python
combined = pd.concat(

    [january_sales, february_sales],

    ignore_index=True
)
```

| Merge | Join | Concat |
|---|---|---|
| Key-based combination | Commonly index-based combination | Axis-based combination |
| Similar to SQL joins | Convenient index alignment | Useful for stacking datasets |
| Supports various join types | Supports various join types | Combines along rows or columns |

### SQL analogy

Concatenating compatible DataFrames vertically is similar to SQL `UNION ALL`, although column alignment and type behaviour can differ.

---

# Part J: Pivot Tables and Reshaping

## 23.51 What is a pivot table?

A pivot table summarizes data across categories and presents the result in a matrix format.

Consider:

```python
df = pd.DataFrame({

    "region": [

        "West", "West",

        "South", "South"
    ],

    "month": [

        "January", "February",

        "January", "February"
    ],

    "revenue": [

        100000, 150000,

        80000, 120000
    ]
})
```

Create a pivot table:

```python
result = pd.pivot_table(

    df,

    index="region",

    columns="month",

    values="revenue",

    aggfunc="sum"
)
```

Result, presented in calendar order:

| Region | January | February |
|---|---:|---:|
| South | 80000 | 120000 |
| West | 100000 | 150000 |

This format is useful for management reports and dashboard tables.

---

## 23.52 `pivot()` vs `pivot_table()`

```python
df.pivot(

    index="region",

    columns="month",

    values="revenue"
)
```

`pivot()` reshapes data but does not aggregate duplicate region-month combinations.

If duplicate combinations exist, it raises an error.

`pivot_table()` supports aggregation.

| `pivot()` | `pivot_table()` |
|---|---|
| Reshapes data | Reshapes and aggregates |
| Requires unique index-column combinations | Can handle duplicate combinations |
| No aggregation function | Supports sum, mean, count and others |
| Suitable for already summarized datasets | Suitable for transaction-level data |

---

## 23.53 What is `crosstab()`?

`crosstab()` produces frequency tables and can also calculate other cross-tabulated summaries.

```python
df = pd.DataFrame({

    "department": [

        "IT", "IT", "HR", "HR", "IT"
    ],

    "status": [

        "Completed", "Pending",

        "Completed", "Completed", "Pending"
    ]
})
```

```python
pd.crosstab(

    df["department"],

    df["status"]
)
```

Output:

| Department | Completed | Pending |
|---|---:|---:|
| HR | 2 | 0 |
| IT | 1 | 2 |

This is useful for monitoring employee productivity, task statuses, document-processing failures and compliance completion.

---

## 23.54 What is `melt()`?

`melt()` converts wide-format data into long-format data.

### Wide format

```python
df = pd.DataFrame({

    "region": ["West", "South"],

    "January": [100000, 80000],

    "February": [150000, 120000]
})
```

| Region | January | February |
|---|---:|---:|
| West | 100000 | 150000 |
| South | 80000 | 120000 |

Convert:

```python
long_df = df.melt(

    id_vars=["region"],

    var_name="month",

    value_name="revenue"
)
```

Output:

| Region | Month | Revenue |
|---|---|---:|
| West | January | 100000 |
| South | January | 80000 |
| West | February | 150000 |
| South | February | 120000 |

### Why is this important?

Long-format data is particularly convenient for Plotly, statistical analysis, grouping and interactive dashboard filters.

---

## 23.55 Stack and unstack

`stack()` moves a column level into the row index.

`unstack()` moves a row index level into the columns.

```python
grouped = df.groupby(

    ["region", "month"]

)["revenue"].sum()
```

Assuming `df` is a long-format dataset:

```python
wide = grouped.unstack()
```

The month index level becomes separate columns.

| Operation | Purpose |
|---|---|
| `melt()` | Wide to long |
| `pivot()` | Long to wide without aggregation |
| `pivot_table()` | Long to summarized wide |
| `stack()` | Move column level into row index |
| `unstack()` | Move row index level into columns |

---

# Part K: Date and Time Processing

## 23.56 Convert strings into dates

```python
df = pd.DataFrame({

    "date": [

        "2026-01-10",

        "2026-02-15",

        "2026-03-20"
    ]
})
```

Convert:

```python
df["date"] = pd.to_datetime(

    df["date"],

    errors="coerce"
)
```

Now Pandas recognizes the values as datetime information.

### Why conversion matters

Without proper datetime conversion, you may encounter incorrect sorting, filtering and date-based calculations.

---

## 23.57 Extract date components

```python
df["year"] = df["date"].dt.year

df["month"] = df["date"].dt.month

df["day"] = df["date"].dt.day

df["weekday"] = df["date"].dt.day_name()

df["quarter"] = df["date"].dt.quarter
```

These fields allow you to generate monthly, quarterly and annual reports.

### Application to your legal technology projects

For a contract management application, dates can be transformed into metrics such as days remaining until expiry.

```python
today = pd.Timestamp.today().normalize()

df["days_until_expiry"] = (

    df["expiry_date"] - today

).dt.days
```

This example assumes date-only values using a consistent timezone convention.

Identify contracts expiring within 30 days:

```python
upcoming = df[

    df["days_until_expiry"].between(0, 30)
]
```

Identify expired contracts:

```python
expired = df[
    df["days_until_expiry"] < 0
]
```

The same approach can support case-hearing calendars, compliance deadlines, renewal dashboards and scheduled notifications.

---

## 23.58 Filtering date ranges

```python
df[

    (df["date"] >= "2026-01-01")

    & (df["date"] < "2026-04-01")
]
```

This selects records from January through March.

Using an exclusive upper boundary is especially useful for timestamp data because it avoids accidentally excluding records occurring later on the final day.

---

## 23.59 Timezones in Pandas

Timezones are important when an application receives timestamps from multiple systems.

```python
timestamps = pd.to_datetime(

    [
        "2026-12-12 04:00:00"
    ],

    utc=True
)
```

Convert to Indian Standard Time:

```python
timestamps.tz_convert(
    "Asia/Kolkata"
)
```

Result:

```text
2026-12-12 09:30:00+05:30
```

### `tz_localize()` vs `tz_convert()`

| `tz_localize()` | `tz_convert()` |
|---|---|
| Assign timezone information to naive timestamps | Convert timezone-aware timestamps |
| Interprets existing clock values in a timezone | Preserves the represented instant |
| Used when the original timezone is known | Used when changing display or reporting timezone |

For enterprise applications, storing timestamps consistently and converting to the appropriate business timezone before reporting helps prevent incorrect daily usage totals.

---

# Part L: Time-Series Analysis

## 23.60 What is resampling?

Resampling changes the time frequency of data.

For example:

```text
Hourly Transactions
        ↓
Daily Revenue
        ↓
Monthly Revenue
        ↓
Yearly Revenue
```

Suppose you maintain daily sales records.

```python
df["date"] = pd.to_datetime(df["date"])
```

Monthly aggregation:

```python
monthly = df.resample(

    "MS",

    on="date"

)["revenue"].sum()
```

`MS` represents month-start frequency.

### Common time frequencies

| Frequency | Meaning |
|---|---|
| `h` | Hourly |
| `D` | Daily |
| `W` | Weekly |
| `MS` | Month start |
| `QS` | Quarter start |
| `YS` | Year start |

The selected frequency and boundary conventions should match business reporting requirements.

---

## 23.61 What is a rolling window?

A rolling window calculates statistics using a moving subset of observations.

```python
revenue = pd.Series([

    100, 120, 140,

    160, 180
])
```

Calculate a three-period moving average:

```python
print(
    revenue.rolling(window=3).mean()
)
```

Output:

```text
0      NaN
1      NaN
2    120.0
3    140.0
4    160.0
```

Calculation:

```text
(100 + 120 + 140) / 3 = 120

(120 + 140 + 160) / 3 = 140

(140 + 160 + 180) / 3 = 160
```

### Business use cases

| Metric | Rolling calculation |
|---|---|
| Daily revenue | Seven-day moving average |
| LLM API usage | Rolling hourly token consumption |
| Employee productivity | Rolling 30-day average |
| API response times | Rolling latency percentiles |
| Sales demand | Moving average trends |

For irregular timestamps, distinguish a window of seven observations from a time-based window covering seven calendar days.

---

## 23.62 Rolling vs expanding vs exponentially weighted windows

| Window | Behaviour |
|---|---|
| Rolling | Uses a moving subset |
| Expanding | Uses all observations up to the current point |
| Exponentially weighted | Gives greater weight to recent observations |

Examples:

```python
df["rolling_avg"] = (

    df["revenue"]

    .rolling(7)

    .mean()
)
```

```python
df["expanding_avg"] = (

    df["revenue"]

    .expanding()

    .mean()
)
```

```python
df["ewm_avg"] = (

    df["revenue"]

    .ewm(span=7, adjust=False)

    .mean()
)
```

These methods help reveal trends in noisy business data.

---

## 23.63 What is `shift()`?

`shift()` moves values by a specified number of periods.

```python
revenue = pd.Series([

    100000,

    120000,

    150000
])
```

```python
print(revenue.shift(1))
```

Output:

```text
0         NaN
1    100000.0
2    120000.0
```

This allows each observation to be compared with its preceding observation.

---

## 23.64 Calculate month-over-month growth

```python
df = pd.DataFrame({

    "month": [

        "January",

        "February",

        "March"
    ],

    "revenue": [

        100000,

        120000,

        150000
    ]
})
```

```python
df["growth_pct"] = (

    df["revenue"]

    .pct_change(fill_method=None)

    * 100
)
```

Output:

| Month | Revenue | Growth |
|---|---:|---:|
| January | 100000 | NaN |
| February | 120000 | 20% |
| March | 150000 | 25% |

Alternatively:

```python
previous = df["revenue"].shift(1)

df["growth_pct"] = (

    (df["revenue"] - previous)

    / previous.replace(0, np.nan)

    * 100
)
```

Always sort the records chronologically before calculating period-over-period changes.

For multiple companies or regions, calculate changes separately within each group.

---

## 23.65 Cumulative calculations

```python
df["cumulative_revenue"] = (

    df["revenue"].cumsum()
)
```

Output:

| Month | Revenue | Cumulative revenue |
|---|---:|---:|
| January | 100000 | 100000 |
| February | 120000 | 220000 |
| March | 150000 | 370000 |

Other cumulative functions include:

```python
df["revenue"].cummax()

df["revenue"].cummin()

df["revenue"].cumprod()
```

These are useful for year-to-date reporting, cumulative target achievement and usage monitoring.

---

# Part M: Advanced Pandas Concepts

## 23.66 What is MultiIndex?

MultiIndex allows a DataFrame or Series to have multiple levels of index labels.

```python
df = pd.DataFrame({

    "region": ["West", "West", "South"],

    "month": ["January", "February", "January"],

    "revenue": [100000, 150000, 80000]
})
```

```python
df = df.set_index(

    ["region", "month"]
)
```

Output:

```text
                 revenue
region month
West   January    100000
       February   150000
South  January     80000
```

Access a particular combination:

```python
df.loc[("West", "January")]
```

MultiIndex is useful for hierarchical business data such as:

```text
Organization
    ↓
Department
    ↓
Employee
    ↓
Month
```

However, ordinary columns are often simpler when preparing data for API responses, dashboard frameworks or database exports.

---

## 23.67 What is `explode()`?

`explode()` converts list-like values inside a column into separate rows.

```python
df = pd.DataFrame({

    "document_id": ["DOC1", "DOC2"],

    "judges": [

        ["Judge A", "Judge B"],

        ["Judge C"]
    ]
})
```

```python
result = df.explode(

    "judges",

    ignore_index=True
)
```

Output:

| Document ID | Judges |
|---|---|
| DOC1 | Judge A |
| DOC1 | Judge B |
| DOC2 | Judge C |

This is directly applicable to judicial metadata containing multiple judges, parties, advocates or cited judgments.

Be careful when aggregating after `explode()`: a document appearing in multiple rows must not automatically be counted as multiple distinct judgments.

---

## 23.68 What is chaining?

Method chaining combines several transformations in a readable sequence.

```python
result = (

    df

    .drop_duplicates()

    .dropna(subset=["revenue"])

    .assign(
        profit=lambda data: (
            data["revenue"]
            - data["expenses"]
        )
    )

    .sort_values(
        "profit",
        ascending=False
    )
)
```

Instead of creating numerous intermediate variables, you define a sequence of transformations.

### `pipe()`

You can introduce custom functions into a processing chain.

```python
def calculate_profit(df):

    return df.assign(

        profit=(
            df["revenue"]
            - df["expenses"]
        )
    )
```

```python
result = (

    df

    .drop_duplicates()

    .pipe(calculate_profit)

    .sort_values("profit")
)
```

This is a useful way to construct modular ETL pipelines.

---

## 23.69 Chained assignment and Copy-on-Write

Consider:

```python
df[df["salary"] > 50000]["salary"] = 80000
```

This is called chained assignment.

It is unreliable as a way to modify the original DataFrame.

### Correct implementation

```python
df.loc[

    df["salary"] > 50000,

    "salary"

] = 80000
```

If you intentionally want an independent subset:

```python
subset = df.loc[
    df["salary"] > 50000
].copy()
```

Modern Pandas versions increasingly use Copy-on-Write semantics, while older versions may exhibit different view, copy and warning behaviour.

For interviews, the safest principle is to use a single explicit `.loc` assignment when modifying the original DataFrame.

---

## 23.70 Does `inplace=True` always save memory?

No.

```python
df.dropna(inplace=True)
```

This modifies the DataFrame according to the method's interface, but it does not guarantee that no intermediate allocations occur.

An alternative:

```python
df = df.dropna()
```

is often clearer.

Do not assume that every operation using `inplace=True` is faster or more memory-efficient.

---

# Part N: Pandas Performance Optimization

## 23.71 Avoid `iterrows()` for numerical calculations

### Inefficient approach

```python
profits = []

for index, row in df.iterrows():

    profits.append(

        row["revenue"]

        - row["expenses"]
    )
```

### Better approach

```python
df["profit"] = (

    df["revenue"]

    - df["expenses"]
)
```

### Iteration options

| Method | Typical performance |
|---|---|
| `iterrows()` | Often slow; creates Series-like row objects |
| `itertuples()` | Generally faster row iteration |
| `apply(axis=1)` | Convenient but may retain Python-level overhead |
| Vectorized operations | Usually preferable for numerical calculations |

If iteration is genuinely necessary:

```python
for row in df.itertuples(index=False):

    print(row.revenue)
```

Use row iteration when appropriate, such as invoking an external operation for each record, but do not use it unnecessarily for arithmetic.

---

## 23.72 Optimize data types

Suppose a DataFrame contains one million rows.

```python
df.info(memory_usage="deep")
```

Or:

```python
print(

    df.memory_usage(deep=True)

    .sum()

    / (1024 ** 2)
)
```

This estimates DataFrame memory usage in MiB.

Possible optimizations:

```python
df["year"] = df["year"].astype("int16")
```

```python
df["region"] = df["region"].astype("category")
```

```python
df["revenue"] = pd.to_numeric(

    df["revenue"],

    downcast="integer"
)
```

Always verify that the selected dtype preserves the required numerical range and precision.

---

## 23.73 What is a categorical dtype?

Suppose one million records contain only five department names.

Storing each value as a separate ordinary string representation can be inefficient.

Categorical data stores categories together with integer codes referencing those categories.

```text
Categories:

0 → IT
1 → HR
2 → Finance

Stored codes:

[0, 1, 0, 2, 0, 1]
```

Convert:

```python
df["department"] = (

    df["department"]

    .astype("category")
)
```

Inspect categories:

```python
df["department"].cat.categories
```

Inspect category codes:

```python
df["department"].cat.codes
```

Categorical dtypes are especially useful for low-cardinality columns such as document type, court category, region, processing status and subscription plan.

They may offer little benefit or even increase memory usage for columns containing mostly unique values.

---

## 23.74 Read only required columns

Instead of:

```python
df = pd.read_csv("large_dataset.csv")
```

Use:

```python
df = pd.read_csv(

    "large_dataset.csv",

    usecols=[

        "document_id",

        "court",

        "year"
    ]
)
```

This reduces unnecessary data loading.

For Parquet, selecting columns can also reduce physical data read from storage.

---

## 23.75 Process large files in chunks

Suppose you need to process a 20 GB CSV file on a machine with 16 GB RAM.

```python
reader = pd.read_csv(

    "transactions.csv",

    chunksize=100000
)
```

Process one chunk at a time:

```python
for chunk in reader:

    chunk["profit"] = (

        chunk["revenue"]

        - chunk["expenses"]
    )

    process_chunk(chunk)
```

### Calculate overall revenue without loading everything

```python
total_revenue = 0

for chunk in pd.read_csv(

    "transactions.csv",

    usecols=["revenue"],

    chunksize=100000
):

    total_revenue += chunk["revenue"].sum()
```

Only the current chunk and running total need to be retained by the calculation.

---

## 23.76 Calculate GroupBy totals across chunks

```python
total = pd.Series(dtype="float64")

for chunk in pd.read_csv(

    "transactions.csv",

    usecols=["region", "revenue"],

    chunksize=100000
):

    partial = chunk.groupby(

        "region",

        dropna=False

    )["revenue"].sum()

    total = total.add(

        partial,

        fill_value=0
    )
```

This combines partial regional totals.

### Important interview question

Can you calculate an overall mean by averaging the means of every chunk?

Not necessarily.

Suppose:

| Chunk | Number of records | Average revenue |
|---|---:|---:|
| Chunk 1 | 100 | 50 |
| Chunk 2 | 10 | 100 |

Incorrect:

\[
\frac{50+100}{2}=75
\]

Correct:

\[
\frac{100\times50+10\times100}{110}
=54.55
\]

Maintain the total sum and valid observation count across chunks.

Operations such as exact median, global sorting, cross-chunk deduplication and complex joins require additional processing strategies.

---

# Part O: Pandas vs Other Data Analysis Technologies

## 23.77 What is Polars?

Polars is a DataFrame library designed for efficient analytical data processing.

Its architecture supports optimized columnar execution, parallel processing and lazy query evaluation.

Illustrative comparison:

```python
# Pandas
result = df.groupby(

    "region"

)["revenue"].sum()
```

```python
# Polars
result = df.group_by(

    "region"

).agg(

    pl.col("revenue").sum()
)
```

Polars can be particularly useful for suitable large analytical workloads.

---

## 23.78 What is DuckDB?

DuckDB is an analytical database engine that can execute SQL directly over supported structured datasets, including Parquet files.

```python
import duckdb

result = duckdb.sql("""

    SELECT

        court,

        COUNT(*) AS document_count

    FROM read_parquet('judgments.parquet')

    GROUP BY court

""").df()
```

This avoids loading the entire dataset into Pandas before executing the aggregation.

DuckDB is especially relevant to the large Parquet judicial datasets you have worked with.

---

## 23.79 Pandas vs Polars vs DuckDB vs Spark

| Feature | Pandas | Polars | DuckDB | Apache Spark |
|---|---|---|---|---|
| Primary interface | Python DataFrame | DataFrame and expressions | SQL | Distributed DataFrame and SQL |
| Execution | Primarily single machine | Primarily single machine | Primarily single machine | Local or distributed |
| Lazy execution | Limited in conventional workflows | Supported | Query optimized | Supported |
| Parallel processing | Operation-dependent | Extensive support | Analytical query parallelism | Distributed parallelism |
| Out-of-core processing | Manual chunks and other strategies | Supported for suitable streaming queries | Supported for suitable operations | Distributed processing |
| Best use | General business analytics | High-performance transformations | Local analytical SQL | Large distributed workloads |
| Development complexity | Low | Moderate | Low to moderate | Higher |

### Which should you choose?

| Requirement | Suggested starting point |
|---|---|
| Generate daily Excel MIS reports | Pandas |
| Analyze millions of Parquet metadata records | DuckDB or Polars |
| Transform large numerical datasets | NumPy or Polars |
| Query relational production data | PostgreSQL |
| Distributed terabyte-scale processing | Spark or another distributed engine |
| Build an interactive business dashboard | Pandas with a suitable visualization framework |

The optimal choice should be based on profiling, dataset characteristics and deployment requirements rather than assuming one technology is always faster.

---

# Part P: Practical Project — Automated Business Performance Analysis

This project combines the main concepts of this lesson and directly addresses the data analysis and MIS responsibilities of your target job role.

## 23.80 Problem statement

A company maintains monthly revenue, expenses and revenue targets across three regions.

Management wants a system that automatically calculates:

| KPI | Business question |
|---|---|
| Total revenue | How much did the company earn? |
| Total expenses | How much did it spend? |
| Net profit | How much money remains after expenses? |
| Profit margin | How profitable is the business? |
| Revenue growth | Is revenue increasing or decreasing? |
| Target achievement | Are sales targets being met? |
| Regional performance | Which region performs best? |
| Underperformance | Which areas require investigation? |

---

## 23.81 Step 1: Create the dataset

All financial amounts below are expressed in lakhs of rupees.

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({

    "month": [

        "2026-10", "2026-10", "2026-10",

        "2026-11", "2026-11", "2026-11"
    ],

    "region": [

        "West", "South", "North",

        "West", "South", "North"
    ],

    "revenue": [

        25, 15, 10,

        14, 12, 9
    ],

    "expenses": [

        15, 9, 6,

        16, 9, 6
    ],

    "target": [

        26, 16, 10,

        28, 17, 10
    ]
})
```

Input:

| Month | Region | Revenue | Expenses | Target |
|---|---|---:|---:|---:|
| October | West | 25 | 15 | 26 |
| October | South | 15 | 9 | 16 |
| October | North | 10 | 6 | 10 |
| November | West | 14 | 16 | 28 |
| November | South | 12 | 9 | 17 |
| November | North | 9 | 6 | 10 |

---

## 23.82 Step 2: Validate and clean the dataset

```python
required_columns = {

    "month",

    "region",

    "revenue",

    "expenses",

    "target"
}

if not required_columns.issubset(df.columns):

    raise ValueError(
        "Required columns are missing"
    )
```

Check missing values:

```python
if df[list(required_columns)].isna().any().any():

    raise ValueError(
        "Required fields contain missing values"
    )
```

Check uniqueness at the required data grain:

```python
if df.duplicated(

    subset=["month", "region"]

).any():

    raise ValueError(
        "Duplicate region-month records"
    )
```

Here, we assume that the dataset contains exactly one summarized record per region per month.

In a transaction-level dataset, this would not be the correct uniqueness rule.

---

## 23.83 Step 3: Calculate financial metrics

```python
df["profit"] = (

    df["revenue"]

    - df["expenses"]
)
```

```python
df["profit_margin"] = (

    df["profit"]

    / df["revenue"].replace(0, np.nan)

    * 100
)
```

```python
df["target_achievement"] = (

    df["revenue"]

    / df["target"].replace(0, np.nan)

    * 100
)
```

Results:

| Month | Region | Profit | Profit margin | Target achievement |
|---|---|---:|---:|---:|
| October | West | ₹10L | 40.00% | 96.15% |
| October | South | ₹6L | 40.00% | 93.75% |
| October | North | ₹4L | 40.00% | 100.00% |
| November | West | -₹2L | -14.29% | 50.00% |
| November | South | ₹3L | 25.00% | 70.59% |
| November | North | ₹3L | 33.33% | 90.00% |

---

## 23.84 Step 4: Generate the monthly MIS summary

```python
monthly = (

    df.groupby(

        "month",

        as_index=False

    ).agg(

        revenue=("revenue", "sum"),

        expenses=("expenses", "sum"),

        target=("target", "sum"),

        profit=("profit", "sum")
    )

    .sort_values("month")
)
```

Calculate aggregate metrics:

```python
monthly["profit_margin"] = (

    monthly["profit"]

    / monthly["revenue"]

    * 100
)
```

```python
monthly["target_achievement"] = (

    monthly["revenue"]

    / monthly["target"]

    * 100
)
```

```python
monthly["revenue_growth"] = (

    monthly["revenue"]

    .pct_change(fill_method=None)

    * 100
)
```

Output:

| Metric | October | November |
|---|---:|---:|
| Revenue | ₹50 lakh | ₹35 lakh |
| Expenses | ₹30 lakh | ₹31 lakh |
| Profit | ₹20 lakh | ₹4 lakh |
| Revenue target | ₹52 lakh | ₹55 lakh |
| Profit margin | 40.00% | 11.43% |
| Target achievement | 96.15% | 63.64% |
| Month-over-month revenue growth | N/A | -30.00% |

This is now suitable for monthly dashboard KPI cards.

---

## 23.85 Step 5: Analyze regional revenue decline

Create a pivot table:

```python
regional = df.pivot(

    index="region",

    columns="month",

    values="revenue"
)
```

Calculate revenue changes:

```python
regional["change"] = (

    regional["2026-11"]

    - regional["2026-10"]
)
```

Calculate the percentage change:

```python
regional["growth_pct"] = (

    regional["change"]

    / regional["2026-10"]

    * 100
)
```

Results:

| Region | October revenue | November revenue | Change | Growth |
|---|---:|---:|---:|---:|
| North | ₹10L | ₹9L | -₹1L | -10% |
| South | ₹15L | ₹12L | -₹3L | -20% |
| West | ₹25L | ₹14L | -₹11L | -44% |

### Calculate contribution to total revenue decline

The company lost ₹15 lakh in revenue.

The West region contributed ₹11 lakh to this decline.

\[
Contribution=\frac{11}{15}\times100
\]

\[
=73.33\%
\]

```python
total_decline = regional["change"].sum()

regional["decline_contribution_pct"] = (

    regional["change"]

    / total_decline

    * 100
)
```

| Region | Contribution to net revenue decline |
|---|---:|
| West | 73.33% |
| South | 20.00% |
| North | 6.67% |

The West region accounts for most of the observed decline.

This identifies where the decline occurred, but it does not establish its underlying cause.

---

## 23.86 Step 6: Generate business alerts

Suppose management establishes these business rules:

| Condition | Alert |
|---|---|
| Profit below zero | Critical |
| Target achievement below 75% | High |
| Profit margin below 20% | Medium |
| Otherwise | Normal |

```python
conditions = [

    df["profit"] < 0,

    df["target_achievement"] < 75,

    df["profit_margin"] < 20
]

choices = [

    "Critical",

    "High",

    "Medium"
]

df["alert_level"] = np.select(

    conditions,

    choices,

    default="Normal"
)
```

November alerts:

| Region | Alert | Reason |
|---|---|---|
| West | Critical | Loss of ₹2 lakh |
| South | High | Target achievement of 70.59% |
| North | Normal | No defined alert threshold triggered |

Notice that this alert classification is deterministic. AI is not necessary to evaluate fixed business thresholds.

AI becomes useful when interpreting the results, investigating possible causes and communicating findings.

---

## 23.87 Step 7: Generate an Excel MIS report

```python
with pd.ExcelWriter(

    "monthly_mis_report.xlsx",

    engine="openpyxl"

) as writer:

    df.to_excel(

        writer,

        sheet_name="Detailed Data",

        index=False
    )

    monthly.to_excel(

        writer,

        sheet_name="Monthly Summary",

        index=False
    )

    regional.to_excel(

        writer,

        sheet_name="Regional Analysis"
    )

    df[df["alert_level"] != "Normal"].to_excel(

        writer,

        sheet_name="Alerts",

        index=False
    )
```

The resulting Excel report would contain four sheets.

| Sheet | Contents |
|---|---|
| Detailed Data | Original and calculated metrics |
| Monthly Summary | Company-wide KPIs |
| Regional Analysis | Region-level comparisons |
| Alerts | Underperforming records |

---

## 23.88 Step 8: Prepare structured data for AI analysis

```python
import json

metrics = {

    "monthly_summary": json.loads(

        monthly.to_json(
            orient="records"
        )
    ),

    "regional_analysis": json.loads(

        regional.reset_index().to_json(
            orient="records"
        )
    ),

    "alerts": json.loads(

        df[df["alert_level"] != "Normal"]

        .to_json(orient="records")
    )
}
```

Using `to_json()` also handles ordinary missing numeric values as JSON null values.

These structured metrics can be supplied to an LLM.

---

## 23.89 Step 9: Create an AI insight-generation prompt

```python
prompt = f"""

You are a business performance analyst.

Analyze the verified financial metrics.

Instructions:

1. Use only the supplied data.
2. Do not invent business facts.
3. Preserve numerical accuracy.
4. Distinguish observations from hypotheses.
5. Identify critical performance issues.
6. Recommend further investigation.
7. Treat null values as unavailable.

Business metrics:

{json.dumps(metrics, indent=2)}

Generate:

- Executive summary
- Key performance findings
- Regional performance analysis
- Risks and alerts
- Recommended next actions
"""
```

### Example AI-generated report

> November revenue declined by 30% compared with October, while profit decreased from ₹20 lakh to ₹4 lakh, representing an 80% reduction.
>
> The West region accounted for 73.33% of the company's net revenue decline and recorded a loss of ₹2 lakh. This region should receive immediate management attention.
>
> Overall target achievement decreased from 96.15% to 63.64%. Further investigation into regional sales volumes, customer retention, pricing and expense categories is recommended before determining the underlying causes.

This is an illustrative insight based on the calculated metrics, not an actual external LLM response.

---

## 23.90 Complete AI-powered MIS architecture

```text
                BUSINESS DATA SOURCES
                         │
       ┌─────────┬───────┼──────────┐
       ↓         ↓       ↓          ↓
      CSV       Excel   SQL        APIs
       └─────────┴───────┼──────────┘
                         ↓
                  Data Extraction
                         ↓
                  Pandas Cleaning
                         ↓
                  Data Validation
                         ↓
                Data Transformation
                         ↓
                GroupBy / Aggregation
                         ↓
                 Verified Business KPIs
                         ↓
              Deterministic Alert Rules
                         ↓
                  AI Insight Generation
                         ↓
                  Report Generation
                         ↓
               ┌─────────┼─────────┐
               ↓         ↓         ↓
             Excel      PDF     Dashboard
```

This project would demonstrate a combination of Python development, automation, business analytics and AI integration.

---

# Part Q: Practical Application — LLM Usage Dashboard

Another particularly relevant example for your professional experience is analyzing LLM consumption across modules such as Ask, Interact and Draft.

## 23.91 Example dataset

```python
usage = pd.DataFrame({

    "module": [

        "Ask",

        "Interact",

        "Draft",

        "Ask",

        "Interact"
    ],

    "input_tokens": [

        10000,

        50000,

        20000,

        15000,

        80000
    ],

    "output_tokens": [

        2000,

        5000,

        4000,

        3000,

        8000
    ]
})
```

Calculate total tokens:

```python
usage["total_tokens"] = (

    usage["input_tokens"]

    + usage["output_tokens"]
)
```

Aggregate:

```python
summary = usage.groupby("module").agg(

    input_tokens=("input_tokens", "sum"),

    output_tokens=("output_tokens", "sum"),

    total_tokens=("total_tokens", "sum"),

    request_count=("module", "size")
)
```

Result:

| Module | Input tokens | Output tokens | Total tokens | Requests |
|---|---:|---:|---:|---:|
| Ask | 25000 | 5000 | 30000 | 2 |
| Draft | 20000 | 4000 | 24000 | 1 |
| Interact | 130000 | 13000 | 143000 | 2 |

Calculate contribution:

```python
summary["usage_share_pct"] = (

    summary["total_tokens"]

    / summary["total_tokens"].sum()

    * 100
)
```

| Module | Token consumption share |
|---|---:|
| Ask | 15.23% |
| Draft | 12.18% |
| Interact | 72.59% |

This demonstrates how your existing token usage data could be transformed into administrative dashboard metrics.

---

## 23.92 Calculate latency percentiles

```python
latency = pd.Series([

    120,

    150,

    200,

    250,

    1000
])
```

```python
latency.quantile([

    0.50,

    0.95,

    0.99
])
```

Output:

| Metric | Latency |
|---|---:|
| P50 | 200 ms |
| P95 | 850 ms |
| P99 | 970 ms |

These results use the usual linear interpolation method. Five observations are only an illustrative dataset and are insufficient for reliable production tail-latency estimation.

For LLM monitoring, tracking latency percentiles is often more informative than looking only at average response time.

---

# Part R: Practical Coding Interview Questions

## Question 1: Find the second-highest distinct salary

```python
salary = pd.Series([

    50000,

    80000,

    70000,

    80000,

    60000
])
```

Solution:

```python
result = (

    salary

    .dropna()

    .drop_duplicates()

    .nlargest(2)
)

second_highest = (

    result.iloc[1]

    if len(result) >= 2

    else None
)
```

Output:

```text
70000
```

---

## Question 2: Find the highest-paid employee in each department

```python
df = pd.DataFrame({

    "name": [

        "Amit", "Neha",

        "Priya", "Rahul"
    ],

    "department": [

        "IT", "IT", "HR", "HR"
    ],

    "salary": [

        50000, 80000,

        60000, 40000
    ]
})
```

Solution:

```python
result = df.loc[

    df.groupby(
        "department"
    )["salary"].idxmax()
]
```

Output:

| Employee | Department | Salary |
|---|---|---:|
| Priya | HR | 60000 |
| Neha | IT | 80000 |

`idxmax()` returns the label of the first maximum. If you need all tied employees:

```python
maximum = df.groupby(

    "department"

)["salary"].transform("max")

result = df[
    df["salary"] == maximum
]
```

---

## Question 3: Find employees earning more than their department average

```python
average = df.groupby(

    "department"

)["salary"].transform("mean")

result = df[
    df["salary"] > average
]
```

This is a classic use case for `transform()`.

---

## Question 4: Find customers without transactions

```python
result = customers.merge(

    transactions[["customer_id"]]

    .drop_duplicates(),

    on="customer_id",

    how="left",

    indicator=True
)
```

```python
inactive_customers = result[

    result["_merge"] == "left_only"
]
```

This is conceptually similar to a SQL anti-join.

---

## Question 5: Find the top three salespeople within each region

```python
result = (

    df.sort_values(

        ["region", "revenue"],

        ascending=[True, False]
    )

    .groupby("region")

    .head(3)
)
```

This assumes the DataFrame already contains one record per salesperson per region.

If the input contains transactions, aggregate revenue by salesperson first.

---

## Question 6: Rank employees by salary

```python
df["rank"] = df["salary"].rank(

    method="dense",

    ascending=False
)
```

For salaries:

```text
80000, 80000, 60000, 50000
```

Dense ranking produces:

```text
1, 1, 2, 3
```

Whereas minimum ranking produces:

```text
1, 1, 3, 4
```

This distinction is useful for dashboard leaderboards.

---

## Question 7: Calculate percentage of total revenue

```python
df["revenue_share"] = (

    df["revenue"]

    / df["revenue"].sum()

    * 100
)
```

For contribution within each region:

```python
region_total = df.groupby(

    "region"

)["revenue"].transform("sum")

df["regional_share"] = (

    df["revenue"]

    / region_total.replace(0, np.nan)

    * 100
)
```

---

## Question 8: Identify duplicate invoice numbers

```python
duplicates = df[

    df.duplicated(

        subset=["invoice_number"],

        keep=False
    )
]
```

This is useful in financial audits.

However, if invoice numbers are only unique within each vendor, the correct key may be:

```python
subset=[
    "vendor_id",
    "invoice_number"
]
```

Business identifiers must be defined correctly before deduplication.

---

## Question 9: Calculate a seven-day moving average of revenue

```python
df = df.sort_values("date")

df["moving_average"] = (

    df["revenue"]

    .rolling(window=7)

    .mean()
)
```

This calculates the average of the latest seven observations.

For a calendar-based seven-day window:

```python
df = df.set_index("date").sort_index()

df["moving_average"] = (

    df["revenue"]

    .rolling("7D")

    .mean()
)
```

---

## Question 10: Identify the latest record for every case

```python
latest_cases = (

    df.sort_values(

        "updated_at",

        ascending=False
    )

    .drop_duplicates(

        subset=["case_id"],

        keep="first"
    )
)
```

This is useful for case-tracking systems that maintain multiple historical updates for the same case.

Production implementations should also define deterministic tie-breaking when timestamps are identical.

---

# Part S: Tricky Output-Based Interview Questions

## Question 1: Index alignment

```python
a = pd.Series(

    [10, 20],

    index=["A", "B"]
)

b = pd.Series(

    [100, 200],

    index=["B", "C"]
)

print(a + b)
```

Output:

```text
A      NaN
B    120.0
C      NaN
```

Pandas aligns matching labels. Unmatched labels produce missing results.

---

## Question 2: GroupBy count

```python
df = pd.DataFrame({

    "group": ["A", "A", "B"],

    "value": [10, None, 30]
})

print(

    df.groupby("group")["value"].count()
)
```

Output:

```text
A    1
B    1
```

`count()` excludes missing values.

---

## Question 3: Does `drop_duplicates()` modify the original DataFrame automatically?

```python
df = pd.DataFrame({

    "value": [1, 1, 2]
})

df.drop_duplicates()

print(len(df))
```

Output:

```text
3
```

You must use the returned DataFrame or explicitly request supported in-place modification.

```python
df = df.drop_duplicates()
```

---

## Question 4: Series vs DataFrame

```python
print(df["value"].ndim)

print(df[["value"]].ndim)
```

Output:

```text
1
2
```

---

## Question 5: NaN equality

```python
print(np.nan == np.nan)
```

Output:

```text
False
```

Use:

```python
pd.isna(np.nan)
```

Output:

```text
True
```

---

## Question 6: Merge multiplication

Suppose the left DataFrame contains two rows with key `101` and the right DataFrame contains three rows with the same key.

How many matching rows will an inner join produce?

\[
2\times3=6
\]

This is why many-to-many joins can unexpectedly inflate transaction totals.

---

## Question 7: Is `apply()` always faster than a Python loop?

No.

Custom Python functions passed to `apply()` may still execute through repeated Python-level calls.

Built-in vectorized operations are generally preferable when the operation can be expressed using them.

---

## Question 8: What happens to missing values during `sum()`?

```python
s = pd.Series([

    np.nan,

    np.nan
])

print(s.sum())
```

Output:

```text
0.0
```

By default, Pandas can return zero for an all-missing Series.

To require at least one valid observation:

```python
print(s.sum(min_count=1))
```

Output:

```text
nan
```

This distinction is extremely important in MIS reports because unavailable data should not necessarily be represented as zero.

---

# Part T: Important Pandas Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is Pandas?** | A Python library for structured data manipulation and analysis. |
| **2. What is a Series?** | A one-dimensional labeled collection. |
| **3. What is a DataFrame?** | A two-dimensional labeled tabular data structure. |
| **4. What is an index?** | Labels identifying or organizing rows. |
| **5. Is a DataFrame index necessarily unique?** | No. Duplicate index labels are possible. |
| **6. What is index alignment?** | Automatically matching labels during supported operations. |
| **7. What is the difference between NumPy and Pandas?** | NumPy focuses on numerical arrays; Pandas focuses on labeled structured datasets. |
| **8. What is loc?** | Label-based selection. |
| **9. What is iloc?** | Integer position-based selection. |
| **10. What is at?** | Label-based scalar access. |
| **11. What is iat?** | Position-based scalar access. |
| **12. What is Boolean masking?** | Selecting records using Boolean conditions. |
| **13. How do you detect missing values?** | Use `isna()` or related missing-data functions. |
| **14. What is dropna()?** | Remove records or columns according to missing-value conditions. |
| **15. What is fillna()?** | Replace missing values using a specified rule. |
| **16. What is the difference between int64 and Int64?** | Pandas `Int64` supports nullable integer values. |
| **17. How do you detect duplicates?** | Use `duplicated()` with appropriate business keys. |
| **18. What is GroupBy?** | Split data into groups, apply operations and combine results. |
| **19. What is agg()?** | Calculate group-level or other aggregate summaries. |
| **20. What is transform()?** | Perform transformations aligned with the original observations. |
| **21. What is apply()?** | Apply a callable to Series, rows, columns or groups according to the interface. |
| **22. What is map()?** | Map individual values through a callable or mapping. |
| **23. What is vectorization?** | Expressing operations over arrays or columns rather than explicit row loops. |
| **24. What is the difference between count() and size()?** | Count excludes missing values; size counts rows. |
| **25. What is merge()?** | Combine DataFrames using matching keys. |
| **26. What is concat()?** | Combine DataFrames along a selected axis. |
| **27. What is a many-to-many merge?** | A merge where duplicate matching keys may exist on both sides. |
| **28. What is merge validation?** | Verify expected key cardinality before or during a merge. |
| **29. What is a pivot table?** | An aggregated summary organized across row and column categories. |
| **30. What is melt()?** | Convert wide-format data into long-format data. |
| **31. What is crosstab()?** | Calculate cross-tabulated frequencies or summaries. |
| **32. What is resampling?** | Transform time-series data to a different time frequency. |
| **33. What is a rolling window?** | Calculate statistics over a moving subset of observations. |
| **34. What is shift()?** | Move values by a specified number of periods. |
| **35. What is pct_change()?** | Calculate fractional change between observations. |
| **36. What is MultiIndex?** | An index containing multiple hierarchical levels. |
| **37. What is explode()?** | Expand list-like column values into individual rows. |
| **38. What is categorical dtype?** | A representation using categories and associated codes. |
| **39. What is chained assignment?** | Attempting modification through multiple indexing operations, which may not update the intended original object. |
| **40. What is Copy-on-Write?** | A data-management approach that isolates modifications to objects sharing underlying data when necessary. |
| **41. Is inplace=True always faster?** | No. It does not guarantee fewer allocations or improved performance. |
| **42. What is Parquet?** | A binary column-oriented format designed for analytical storage and access. |
| **43. How do you process files larger than RAM?** | Use chunking, column pruning, suitable out-of-core engines or database-side processing. |
| **44. Why is iterrows() often slow?** | It creates row-oriented objects and introduces Python-level iteration overhead. |
| **45. How do you optimize Pandas memory usage?** | Use suitable dtypes, selective loading, vectorization and bounded processing. |
| **46. What is DuckDB?** | An analytical database engine suitable for SQL-based data analysis. |
| **47. What is Polars?** | A DataFrame library supporting optimized columnar and parallel data processing. |
| **48. How do you calculate accurate overall profit margin?** | Divide total profit by total revenue rather than automatically averaging individual margins. |
| **49. How do you prevent inflated totals after merging?** | Validate key cardinality, check duplicate keys and reconcile totals. |
| **50. How can Pandas be integrated with AI?** | Calculate and validate business metrics deterministically, then provide them to an LLM for interpretation. |

---

# Part U: Scenario-Based Interview Questions

## Scenario 1: Your manager provides 20 GB of transaction data

**Interviewer:**

> You have only 8 GB RAM. How would you analyze the data?

**Suggested answer:**

I would first inspect the required columns and data types rather than attempting to load the entire dataset.

For CSV or JSONL data, I would use chunk-based processing and incremental aggregation. For Parquet, I would use column pruning and appropriate filters.

If the analysis requires large joins, complex aggregation or sorting, I would consider DuckDB or Polars instead of relying entirely on in-memory Pandas processing.

---

## Scenario 2: Your dashboard shows incorrect total revenue after merging datasets

I would inspect the join keys and determine whether the relationship is one-to-one, one-to-many or many-to-many.

Duplicate keys may be multiplying transaction records.

I would use merge validation, examine unmatched records and reconcile row counts and revenue totals before and after the merge.

---

## Scenario 3: You receive employee data from multiple systems

I would define a common schema, normalize identifiers, standardize column names and validate data types.

I would establish appropriate uniqueness and missing-data rules, then combine the datasets using validated merges.

Finally, I would reconcile the resulting employee counts and other business metrics with the source systems.

---

## Scenario 4: Management wants a daily automated MIS report

I would create a scheduled ETL pipeline that extracts business information from databases, APIs or files.

Pandas would handle appropriate data transformation and aggregation, while SQL would handle suitable database-side filtering.

The application would calculate verified KPIs, generate structured insights using an LLM, export the report and deliver it through an approved notification mechanism.

I would also introduce logging, failure alerts, retry policies and data freshness validation.

---

## Scenario 5: Your Pandas script takes 30 minutes to execute

I would profile the script to identify the actual bottleneck.

Potential causes include repeated row-wise `apply()`, unnecessary copies, repeated concatenation, inefficient joins and loading unnecessary columns.

I would replace suitable operations with vectorized implementations, optimize dtypes and move large analytical operations into SQL, DuckDB or Polars where appropriate.

---

## Scenario 6: Your dataset contains missing sales information

I would investigate why the information is missing before deciding how to handle it.

If missing values indicate unsubmitted reports, I would preserve them as unavailable and identify incomplete reporting coverage.

If the business explicitly defines missing values as zero, I would apply that policy consistently.

I would avoid automatically imputing business-critical figures without appropriate justification.

---

## Scenario 7: An AI-generated business report contains incorrect financial figures

I would separate numerical computation from language generation.

Python or SQL would calculate the financial metrics, and the LLM would receive validated structured values.

I would additionally validate numerical claims in generated reports and use deterministic templates for critical financial figures where necessary.

---

## Scenario 8: You need to identify why revenue declined

I would compare revenue across time periods and decompose the changes by region, product, customer category or other relevant business dimensions.

Pandas GroupBy, pivot tables and period-over-period comparisons would help identify the largest contributors.

I would distinguish observed relationships from confirmed causes and recommend additional analysis where the available data is insufficient.

---

## Scenario 9: You need to analyze millions of judicial metadata records

I would define a normalized schema and use selective Parquet reads or an analytical engine to reduce unnecessary memory consumption.

I would validate unique identifiers, normalize court and party names, preserve source mappings and calculate grouped statistics.

For large processing workloads, I would use partitioned or bounded execution rather than loading all records into Pandas simultaneously.

---

# Part V: Relating Pandas to Your Existing Projects

| Project or feature | Applicable Pandas functionality |
|---|---|
| Judicial metadata ingestion | JSON normalization and schema transformation |
| Supreme Court and High Court datasets | Parquet analysis |
| Document deduplication | Duplicate detection and sorting |
| Court and judge master data | Mapping and validated merges |
| Source-to-canonical mapping | Data reconciliation |
| Multiple judges and parties | `explode()` |
| Interact tabular answers | DataFrame creation and pivoting |
| LLM token usage dashboard | GroupBy and aggregation |
| Hourly and daily API usage | Time-series resampling |
| API response monitoring | Percentiles and rolling windows |
| CLM risk dashboard | Conditional categorization |
| Contract renewal management | Datetime calculations |
| Case tracking | Latest-record selection |
| Billing analytics | Financial aggregation |
| OCR processing benchmarks | Grouped performance analysis |
| OfflineLM benchmarking | Model performance comparisons |
| AI-powered reporting project | Automated MIS generation |

### How to explain your knowledge of Pandas during the interview

> I understand Pandas as a Python library for transforming raw structured data into meaningful analytical datasets.
>
> In AI-powered applications, it can be used to process API responses, normalize structured LLM outputs, validate records, perform aggregations and calculate performance metrics.
>
> For large-scale document datasets, I would use suitable file formats such as Parquet, selective column loading and chunk-based or out-of-core processing.
>
> For automated MIS reporting, I would use Pandas and SQL to calculate reliable business KPIs, then integrate an LLM to interpret those results and generate management-friendly insights.
>
> I also understand the importance of validating joins, handling missing data correctly and optimizing numerical operations to ensure the resulting reports are accurate and efficient.

Use examples from your actual implementations where appropriate, and distinguish them from proposed uses of Pandas.

---

# Revision Cheat Sheet

## Essential Pandas operations

| Operation | Syntax |
|---|---|
| Create DataFrame | `pd.DataFrame(data)` |
| Read CSV | `pd.read_csv()` |
| Read Excel | `pd.read_excel()` |
| Read Parquet | `pd.read_parquet()` |
| Read SQL | `pd.read_sql_query()` |
| Flatten JSON | `pd.json_normalize()` |
| Inspect data | `df.info()` |
| Summary statistics | `df.describe()` |
| Check shape | `df.shape` |
| Select by label | `df.loc[]` |
| Select by position | `df.iloc[]` |
| Scalar label access | `df.at[]` |
| Scalar position access | `df.iat[]` |
| Filter records | `df[condition]` |
| Detect missing values | `df.isna()` |
| Remove missing values | `df.dropna()` |
| Fill missing values | `df.fillna()` |
| Detect duplicates | `df.duplicated()` |
| Remove duplicates | `df.drop_duplicates()` |
| Convert dtype | `df.astype()` |
| Convert dates | `pd.to_datetime()` |
| Value mapping | `Series.map()` |
| Custom operations | `df.apply()` |
| Group records | `df.groupby()` |
| Aggregate | `agg()` |
| Group-aligned calculation | `transform()` |
| Merge datasets | `pd.merge()` |
| Concatenate datasets | `pd.concat()` |
| Pivot table | `pd.pivot_table()` |
| Frequency table | `pd.crosstab()` |
| Wide to long | `df.melt()` |
| Expand nested lists | `df.explode()` |
| Time aggregation | `df.resample()` |
| Moving average | `rolling().mean()` |
| Previous-period value | `shift()` |
| Growth calculation | `pct_change()` |
| Cumulative sum | `cumsum()` |
| Ranking | `rank()` |
| Largest values | `nlargest()` |
| Memory inspection | `memory_usage()` |
| Export Excel | `df.to_excel()` |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Series vs DataFrame | Very High |
| Reading CSV, Excel, SQL and JSON | Very High |
| loc vs iloc | Very High |
| Filtering and Boolean conditions | Very High |
| Missing-value handling | Very High |
| Duplicate detection | Very High |
| Data type conversion | Very High |
| GroupBy and aggregation | Very High |
| agg vs transform vs apply | Very High |
| apply vs map vs vectorization | Very High |
| Merge, join and concatenate | Very High |
| SQL-style joins | Very High |
| Merge validation | Very High |
| Pivot tables | Very High |
| Business KPI calculations | Very High |
| Date and time processing | Very High |
| Time-series resampling | Very High |
| Growth and rolling calculations | Very High |
| Memory optimization | Very High |
| Chunk-based processing | Very High |
| Automated Excel reporting | Very High |
| Pandas and LLM integration | Very High |
| Parquet | High |
| Polars and DuckDB | High |
| MultiIndex | High |
| Melt, stack and unstack | High |
| Categorical data types | High |
| Copy-on-Write | High |
| Advanced indexing internals | Medium |

### Recommended practical exercises

| Exercise | Skill demonstrated |
|---|---|
| Clean a messy employee Excel file | Data preparation |
| Merge employee and productivity data | Data integration |
| Calculate department-wise productivity | GroupBy |
| Generate monthly revenue summaries | Business analytics |
| Create regional pivot tables | Reporting |
| Analyze month-over-month growth | Time-series analysis |
| Calculate rolling API usage | Monitoring |
| Process a large CSV in chunks | Memory optimization |
| Analyze a judicial Parquet dataset | Large-scale analytics |
| Build an automated Excel report | MIS automation |
| Generate AI insights from verified KPIs | AI integration |
| Prepare an interactive dashboard dataset | Business intelligence |

The code examples are educational and have not been independently executed here. The business datasets are illustrative, and the Excel-generation example is code for creating a report rather than an already generated file.

---

# The Most Important Takeaway

For your target AI Engineer role, remember this division of responsibilities:

```text
SQL
    → Retrieve and aggregate database information

NUMPY
    → Efficient numerical computations

PANDAS
    → Clean, transform and analyze structured data

LLM
    → Interpret verified findings and generate insights

PLOTLY
    → Visualize business performance

STREAMLIT
    → Build interactive analytical dashboards

SCHEDULER
    → Automate recurring reporting workflows
```

**A strong AI Engineer should be able to transform raw business data into accurate, actionable insights—not merely send an Excel file to an LLM and ask it to generate a report.**

---

# Preparation Progress: 23/48 Topics (47.92%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 6/17 | 35.29% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **23/48** | **47.92%** |

`██████████░░░░░░░░░░` **47.92%**

---

# Next: Topic 24 — Data Cleaning, Preprocessing and Data Quality

We will study:

- Structured, semi-structured and unstructured data.
- Data profiling and data quality dimensions.
- Missing data mechanisms: MCAR, MAR and MNAR.
- Mean, median, mode, KNN and interpolation-based imputation.
- Duplicate detection and record linkage.
- Exact matching vs fuzzy matching.
- Levenshtein distance, Jaro-Winkler and Soundex.
- Entity resolution and master data management.
- Data normalization and standardization.
- Outlier detection using IQR, Z-score and Isolation Forest.
- Categorical encoding.
- One-hot encoding, ordinal encoding and target encoding.
- Feature scaling and feature engineering.
- Text preprocessing.
- Date and currency normalization.
- Schema validation using Pydantic and Pandera.
- Data leakage prevention.
- Automated data quality checks.
- AI-assisted data cleaning.
- Building a production-ready data preprocessing pipeline.
- Practical judicial metadata normalization examples.
- Business data cleaning exercises and interview questions.

This will be particularly useful for explaining your **judicial data normalization, master data creation, document deduplication and large-scale AI extraction pipeline** during the interview.

We are also just one topic away from completing **50% of the entire interview preparation roadmap**.
# **Topic 36: Business Intelligence (BI) and Data Analytics**

In the previous topic, we learned how MIS helps management monitor business performance. Now we will understand **Business Intelligence**, which allows organizations to explore data, investigate problems, identify patterns and make better decisions.

This topic is particularly important for your AI Engineer interview because it connects Python, SQL, data engineering, dashboards, business analysis and AI agents.

# **Part A: Business Intelligence Fundamentals**

## **36.1 What is Business Intelligence?**

Business Intelligence (BI) refers to the technologies, processes and applications used to collect, integrate, analyze and visualize business data to support decision-making.

### **Layman's example**

Suppose a company sells products across 100 stores.

The company has information about millions of transactions, thousands of customers, employee performance, marketing expenditure and inventory.

Management wants to understand:

- Which stores generate the most profit?
- Which products are losing popularity?
- Which customers are likely to stop purchasing?
- Which marketing campaigns generate the highest returns?
- Which expenses should be investigated?
- How is the company performing compared with last year?

Business Intelligence helps management answer these questions.

ERP

CRM

Databases

Excel

APIs

Documents

**Data integration**

ETL, cleaning and normalization

**Analytical storage**

Data warehouse, lake or lakehouse

**Business Intelligence engine**

SQL, aggregation, analysis and semantic layer

**Presentation**

Dashboards, reports, charts and AI insights

**Business decision-making**

## **36.2 MIS vs BI vs Data Analytics vs Data Science**

| Concept          | Primary purpose                                                     | Example                                   |
| ---------------- | ------------------------------------------------------------------- | ----------------------------------------- |
| MIS              | Monitor management information                                      | Monthly revenue report                    |
| BI               | Explore and understand business performance                         | Interactive regional sales dashboard      |
| Data analytics   | Extract meaningful findings from data                               | Identify declining product categories     |
| Data science     | Use statistical and computational techniques to solve data problems | Predict customer churn                    |
| Machine learning | Learn patterns from data                                            | Forecast product demand                   |
| Generative AI    | Generate and interpret content                                      | Generate an executive summary             |
| Agentic AI       | Coordinate tools and analytical actions                             | Automatically investigate declining sales |

These areas overlap considerably.

A modern AI-powered BI application can incorporate all of them.

## **36.3 Traditional BI vs AI-powered BI**

| Traditional BI                         | AI-powered BI                           |
| -------------------------------------- | --------------------------------------- |
| Predefined dashboards                  | Conversational dashboards               |
| Manual filter selection                | Natural-language queries                |
| Fixed reports                          | Dynamically generated reports           |
| Manual interpretation                  | AI-assisted interpretation              |
| Manual anomaly investigation           | Automated anomaly detection             |
| Requires knowledge of analytical tools | Accessible through ordinary language    |
| User decides which query to run        | Agent selects approved analytical tools |

The objective of AI-powered BI is to make analytical capabilities more accessible without sacrificing numerical accuracy.

# **Part B: Four Types of Data Analytics**

## **36.4 Descriptive analytics — What happened?**

Descriptive analytics summarizes historical information.

For example, suppose a company has the following financial performance.

RevenueProfit

₹0L₹15L₹30L₹45L₹60LAugustSeptemberOctoberNovember

Descriptive findings:

Revenue declined from ₹50 lakh in October to ₹35 lakh in November. Profit declined from ₹20 lakh to ₹4 lakh.

Descriptive analytics tells management what happened, but not necessarily why.

Common techniques include aggregation, counting, averages, percentages, historical comparisons and visualization.

## **36.5 Diagnostic analytics — Why did it happen?**

Diagnostic analytics investigates the factors associated with a particular outcome.

Suppose November revenue declined by ₹15 lakh.

| Region | October | November | Decline |
| ------ | ------- | -------- | ------- |
| West   | ₹25L    | ₹14L     | ₹11L    |
| South  | ₹15L    | ₹12L     | ₹3L     |
| North  | ₹10L    | ₹9L      | ₹1L     |

#### **Contribution to the revenue decline**

**West**

₹11L · 73.33%

**South**

₹3L · 20.00%

**North**

₹1L · 6.67%

West contributed 73.33% of the total revenue decline.

Management can now investigate West's order volumes, pricing, customer activity and sales operations.

**Important:** Identifying where a decline occurred does not automatically establish its root cause.

Diagnostic analytics techniques include drill-down, segmentation, correlation analysis, variance analysis and root-cause investigation.

## **36.6 Predictive analytics — What might happen next?**

Predictive analytics uses historical data and statistical or machine-learning techniques to estimate future outcomes.

Examples:

| Business problem    | Prediction                           |
| ------------------- | ------------------------------------ |
| Sales               | Next month's revenue                 |
| Inventory           | Future product demand                |
| HR                  | Employee attrition risk              |
| Finance             | Expected cash flow                   |
| Customer support    | Expected ticket volume               |
| AI infrastructure   | Future token consumption             |
| Judicial processing | Expected document-processing backlog |

Common predictive techniques include linear regression, time-series forecasting, classification, random forests, gradient boosting and neural networks.

Predictions should include appropriate uncertainty and be validated against historical outcomes.

## **36.7 Prescriptive analytics — What should we do?**

Prescriptive analytics recommends actions based on data, predictions, objectives and constraints.

For example:

```
Descriptive:
Revenue declined by 30%.

Diagnostic:
West contributed 73.33% of the decline.

Predictive:
Revenue may remain below target if current trends continue.

Prescriptive:
Evaluate increasing regional sales activity,
reducing avoidable expenditure and reallocating resources.
```

Prescriptive analytics may use optimization algorithms, simulations, decision rules, scenario analysis and constrained AI workflows.

## **36.8 Comparison of all four types**

| Analytics    | Question           | Example                       | Technology              |
| ------------ | ------------------ | ----------------------------- | ----------------------- |
| Descriptive  | What happened?     | Revenue declined              | SQL, Pandas             |
| Diagnostic   | Why did it happen? | Identify contributing regions | EDA, segmentation       |
| Predictive   | What might happen? | Forecast future revenue       | ML, statistics          |
| Prescriptive | What should we do? | Recommend resource allocation | Optimization, rules, AI |

Conceptual progression from historical reporting to decision support. More complex analytics is not always necessary for every business problem.

# **Part C: OLTP and OLAP**

## **36.9 What is OLTP?**

OLTP stands for **Online Transaction Processing**.

OLTP systems manage day-to-day business transactions.

Examples include creating customer orders, registering users, deducting tokens, updating contract status and creating processing jobs.

A typical OLTP query:

```
UPDATE processing_jobs
SET status = 'completed'
WHERE id = 'JOB101';
```

OLTP databases are generally optimized for frequent short transactions, concurrent operations and data consistency.

## **36.10 What is OLAP?**

OLAP stands for **Online Analytical Processing**.

OLAP systems are designed for analyzing large quantities of historical or aggregated information.

A typical OLAP query:

```
SELECT
    module,
    DATE_TRUNC('month', created_at) AS month,
    SUM(input_tokens + output_tokens) AS total_tokens
FROM llm_usage
GROUP BY module, DATE_TRUNC('month', created_at);
```

Instead of updating one record, this query may aggregate millions of records to answer a management question.

## **36.11 OLTP vs OLAP**

| Feature      | OLTP                                | OLAP                                |
| ------------ | ----------------------------------- | ----------------------------------- |
| Purpose      | Business transactions               | Business analytics                  |
| Operations   | Insert, update, delete, lookup      | Aggregation, filtering and analysis |
| Queries      | Usually short and selective         | Often complex and large             |
| Data         | Current operational records         | Historical and integrated records   |
| Users        | Applications and employees          | Analysts and management             |
| Schema       | Frequently normalized               | Frequently dimensional              |
| Example      | Create a contract                   | Analyze annual contract renewals    |
| Optimization | Transaction consistency and latency | Analytical query performance        |

PostgreSQL can support both transactional and analytical workloads. The distinction is about the workload, not simply the database product.

## **36.12 Why separate OLTP and OLAP workloads?**

Suppose your legal technology platform has millions of LLM usage records.

Your production PostgreSQL database serves user requests, subscription management, document interactions and billing.

At the same time, a dashboard executes a complex query aggregating several years of usage data.

That query may consume considerable CPU, memory and storage I/O.

**Production OLTP database**

Users, sessions, billing and contracts

Incremental ETL / CDC

**Analytical database / warehouse**

Historical usage and business performance

Dashboards

Reports

AI analytics

For smaller systems, indexed PostgreSQL queries and materialized views may be sufficient. A separate analytical platform becomes useful when workload isolation, scale or specialized analytical performance justifies it.

# **Part D: Data Warehouse, Data Lake and Data Mart**

## **36.13 What is a data warehouse?**

A data warehouse is a centralized system designed to store integrated, historical information for analytical queries.

Suppose an organization uses Salesforce for sales, SAP for business operations, PostgreSQL for application data and Excel for departmental reports.

A data warehouse integrates the relevant information from these systems into a consistent analytical environment.

### **Important characteristics**

| Characteristic   | Meaning                                                                    |
| ---------------- | -------------------------------------------------------------------------- |
| Subject-oriented | Organized around business subjects                                         |
| Integrated       | Combines information from multiple sources                                 |
| Time-variant     | Maintains historical information                                           |
| Non-volatile     | Primarily designed for analysis rather than frequent transactional changes |

Common data warehouse technologies include Amazon Redshift, Snowflake, Google BigQuery and Azure Synapse.

## **36.14 What is a data mart?**

A data mart is an analytical dataset focused on a particular department, business function or subject.

**Enterprise data warehouse**

Integrated organizational information

**Sales data mart**

Revenue, leads and customers

**Finance data mart**

Profit, expenses and budgets

**HR data mart**

Attendance and workforce

**Operations data mart**

Processing and productivity

Instead of allowing every department to query the entire warehouse, data marts provide relevant, organized analytical datasets.

For your legal technology platform, potential data marts include LLM usage, billing, contract analytics and judicial ingestion analytics.

## **36.15 Data warehouse vs data lake vs lakehouse**

| Feature  | Data warehouse           | Data lake                                    | Data lakehouse                               |
| -------- | ------------------------ | -------------------------------------------- | -------------------------------------------- |
| Data     | Primarily structured     | Structured, semi-structured and unstructured | Multiple data types                          |
| Storage  | Analytical tables        | Files and objects                            | Lake storage with managed table capabilities |
| Schema   | Commonly schema-on-write | Often schema-on-read                         | Supports managed analytical schemas          |
| Use case | Business reporting       | Raw data and ML workloads                    | Combined analytics and ML                    |
| Example  | Redshift                 | S3-based data lake                           | Iceberg-based lakehouse                      |

S3 by itself is object storage. An organized data architecture built on S3 can form a data lake.

### **Application to your judicial datahouse**

| Layer                | Information                                                 |
| -------------------- | ----------------------------------------------------------- |
| Raw data lake        | Original PDFs, HTML and metadata                            |
| Clean data layer     | Canonical documents and normalized metadata                 |
| Processed layer      | OCR text and Nemotron extraction outputs                    |
| Analytical warehouse | Structured case, court and judgment information             |
| Data marts           | Court statistics, judge analytics and ingestion performance |
| BI layer             | Dashboards, reports and natural-language analytics          |

This is a possible analytical extension of your existing judicial ingestion architecture.

# **Part E: Fact Tables and Dimension Tables**

This is one of the most important BI database-design concepts for interviews.

## **36.16 What is a fact table?**

A fact table stores measurable business events or observations.

Suppose a retail company records sales transactions.

**Fact_Sales**

| Sale ID | Date ID | Product ID | Region ID | Quantity | Revenue |
| ------- | ------- | ---------- | --------- | -------- | ------- |
| 1       | D101    | P101       | R101      | 2        | ₹20,000 |
| 2       | D101    | P102       | R102      | 1        | ₹15,000 |
| 3       | D102    | P101       | R101      | 3        | ₹30,000 |

The numerical values represent measurable business activity.

Examples of facts include revenue, quantity, expenses, processing duration, token consumption and transaction counts.

## **36.17 What is a dimension table?**

A dimension table provides descriptive context for facts.

**Dim_Product**

| Product ID | Product name | Category    |
| ---------- | ------------ | ----------- |
| P101       | Laptop       | Electronics |
| P102       | Mobile       | Electronics |

**Dim_Region**

| Region ID | Region | Country |
| --------- | ------ | ------- |
| R101      | West   | India   |
| R102      | South  | India   |

**Dim_Date**

| Date ID | Date       | Month    | Year |
| ------- | ---------- | -------- | ---- |
| D101    | 1 Nov 2026 | November | 2026 |
| D102    | 2 Nov 2026 | November | 2026 |

Dimensions allow you to answer questions such as revenue by product, region, category or reporting period.

## **36.18 Facts vs dimensions**

| Fact                         | Dimension                    |
| ---------------------------- | ---------------------------- |
| Measurable business activity | Descriptive business context |
| Revenue                      | Region                       |
| Number of tokens             | AI module                    |
| Processing duration          | Document type                |
| Number of contracts          | Contract category            |
| Number of transactions       | Customer                     |
| Invoice amount               | Vendor                       |

A simple way to remember this:

**Facts tell you what to measure. Dimensions tell you how to group or filter it.**

## **36.19 What is a star schema?**

A star schema places a central fact table around related dimension tables.

PK = primary key. FK = foreign key. The central fact table references business dimensions.

### **Advantages of star schema**

It simplifies analytical queries, reduces the number of joins required in many workloads and provides a business-friendly structure for BI tools.

## **36.20 What is a snowflake schema?**

A snowflake schema further normalizes dimension tables into related sub-dimensions.

For example:

```
Fact_Sales
    ↓
Dim_Product
    ↓
Dim_Category
    ↓
Dim_Department
```

Instead of storing category and department information directly in the product dimension, those entities are maintained separately.

| Star schema                             | Snowflake schema               |
| --------------------------------------- | ------------------------------ |
| More denormalized dimensions            | More normalized dimensions     |
| Generally simpler analytical queries    | Additional joins may be needed |
| May contain repeated descriptive values | Reduces descriptive redundancy |
| Easier for many reporting users         | More structured relationships  |

Star schema is frequently a practical starting point for dimensional BI models.

## **36.21 What is granularity or grain?**

Grain defines what one row in a fact table represents.

For example:

| Fact table          | Grain                                            |
| ------------------- | ------------------------------------------------ |
| Sales transactions  | One row per transaction line                     |
| Daily sales summary | One row per date and region                      |
| LLM usage           | One row per provider request                     |
| Contract snapshot   | One row per contract per reporting date          |
| OCR processing      | One row per processed page or processing attempt |

This is an extremely important concept.

Suppose one Interact session executes 40 individual LLM requests.

If your usage table stores one row per provider request, then:

```
COUNT(*)
```

may return 40.

But:

```
COUNT(DISTINCT session_id)
```

returns one session.

Both are correct, but they measure different things.

**Always define the grain before designing fact tables or calculating KPIs.**

# **Part F: Different Types of Measures**

## **36.22 Additive, semi-additive and non-additive measures**

Not every business metric can be aggregated in the same way.

| Measure type  | Meaning                                             | Example                        |
| ------------- | --------------------------------------------------- | ------------------------------ |
| Additive      | Can be summed across applicable dimensions          | Revenue, token consumption     |
| Semi-additive | Can be summed across some dimensions but not others | Daily account balance          |
| Non-additive  | Cannot meaningfully be summed directly              | Profit margin, conversion rate |

### **Semi-additive example**

| Date      | Closing account balance |
| --------- | ----------------------- |
| Monday    | ₹50,000                 |
| Tuesday   | ₹60,000                 |
| Wednesday | ₹70,000                 |

Adding these balances gives ₹1,80,000, but that is not the account's closing balance.

The Wednesday closing balance is ₹70,000.

### **Non-additive example**

| Region | Successful jobs | Total jobs | Success rate |
| ------ | --------------- | ---------- | ------------ |
| A      | 9               | 10         | 90%          |
| B      | 500             | 1,000      | 50%          |

Incorrect overall success rate:

\\[ (90+50)/2=70\\% \\]

Correct success rate:

\\[ \frac{9+500}{10+1000}\times100=50.40\\% \\]

This applies directly to LLM success rates, OCR accuracy, contract approval percentages and customer conversion rates.

## **36.23 Calculated columns vs measures**

A calculated column stores or represents a value calculated for an individual row.

For example:

```
df["profit"] = df["revenue"] - df["expenses"]
```

A measure calculates a result for the applicable group or filter context.

```
profit_margin = (    df["profit"].sum()    / df["revenue"].sum())
```

| Calculated column                    | Measure                              |
| ------------------------------------ | ------------------------------------ |
| Evaluates individual rows            | Evaluates applicable aggregated data |
| Example: Transaction profit          | Example: Monthly profit margin       |
| Useful for categorization            | Useful for dashboard KPIs            |
| Often computed during transformation | Often computed at query time         |

This distinction is particularly important in BI tools such as Power BI.

# **Part G: OLAP Operations**

## **36.24 What is an OLAP cube?**

An OLAP cube is a conceptual or implemented multidimensional analytical structure.

Imagine business revenue organized by three dimensions: month, region and product.

A conceptual three-dimensional analytical cube. Each cell represents a measure such as revenue for one combination of dimensions.

A modern analytical system does not necessarily need to physically construct a traditional cube. Columnar databases and semantic layers can provide similar analytical operations.

## **36.25 Important OLAP operations**

| Operation     | Meaning                                    | Example                              |
| ------------- | ------------------------------------------ | ------------------------------------ |
| Slice         | Select one dimension value                 | November sales                       |
| Dice          | Select a subset across multiple dimensions | West and South sales for two months  |
| Drill-down    | Move to finer detail                       | Year → Month → Day                   |
| Roll-up       | Move to higher aggregation                 | Branch → Region → Company            |
| Pivot         | Change analytical orientation              | Switch months from rows to columns   |
| Drill-through | Access underlying records                  | Click revenue to view transactions   |
| Drill-across  | Compare compatible business facts          | Compare sales and expenses by region |

### **Pandas implementation**

Slice:

```
november = df[df["month"] == "November"]
```

Dice:

```
selected = df[    df["region"].isin(["West", "South"])    & df["month"].isin(["October", "November"])]
```

Roll-up:

```
company_summary = df.groupby("month")[    "revenue"].sum()
```

Pivot:

```
pivot = pd.pivot_table(    df,    index="region",    columns="month",    values="revenue",    aggfunc="sum")
```

# **Part H: Semantic Layer and Metrics Layer**

## **36.26 What is a semantic layer?**

A semantic layer translates technical database structures into understandable business concepts.

Suppose your database has columns such as:

```
txn_amt
txn_sts
is_cncl
org_ref
created_ts
```

A business manager should not need to understand these technical field names.

The semantic layer exposes understandable concepts:

```
Revenue
Completed Transactions
Cancelled Transactions
Organization
Transaction Date
```

It can also define joins, relationships, filters and approved analytical calculations.

Technical tables

Business definitions

**Semantic layer**

Metrics, relationships, dimensions and business rules

Dashboards

AI agents

Reports

## **36.27 Why is a semantic layer important for AI?**

Suppose a manager asks:

> How much revenue did we generate last month?

An LLM could generate:

```
SELECT SUM(amount)
FROM transactions;
```

But the business definition of revenue might exclude cancelled orders, refunds, taxes and incomplete transactions.

A semantic layer provides a standardized definition instead of requiring the LLM to invent one.

For an illustrative business policy:

```
SELECT SUM(net_amount)
FROM invoices
WHERE status = 'recognized'
  AND is_cancelled = FALSE;
```

The exact calculation must be agreed upon with finance stakeholders.

## **36.28 Create a Python metric registry**

A simple semantic layer can begin with a registry of approved calculations.

```
METRIC_REGISTRY = {    "revenue": {        "description": "Total recognized revenue",        "aggregation": "sum",        "column": "revenue",        "unit": "INR"    },    "profit": {        "description": "Revenue minus expenses",        "formula": "SUM(revenue) - SUM(expenses)",        "unit": "INR"    },    "profit_margin": {        "description": "Profit relative to revenue",        "formula": "profit / revenue * 100",        "unit": "percentage"    }}
```

Your AI agent can select an approved metric from this registry.

Do not directly execute arbitrary formula strings generated by the LLM using Python's `eval()`.

Use approved calculation functions or a validated expression system.

# **Part I: Business Intelligence Tools**

## **36.29 Popular BI platforms**

| Tool            | Primary purpose                                      |
| --------------- | ---------------------------------------------------- |
| Power BI        | Enterprise reports, dashboards and semantic modeling |
| Tableau         | Interactive visual analytics                         |
| Apache Superset | Open-source BI and SQL analytics                     |
| Metabase        | Accessible business dashboards and queries           |
| Looker          | Governed analytical modeling                         |
| Grafana         | Operational monitoring and visualization             |
| Streamlit       | Custom Python data applications                      |
| Plotly Dash     | Custom interactive analytical web applications       |

## **36.30 Power BI fundamentals**

Power BI enables organizations to connect data sources, transform information, define relationships, calculate measures and create business dashboards.

Its major concepts include:

| Component          | Purpose                             |
| ------------------ | ----------------------------------- |
| Power Query        | Data extraction and transformation  |
| Data model         | Tables and relationships            |
| DAX                | Analytical expressions and measures |
| Power BI Desktop   | Report development                  |
| Power BI Service   | Online publishing and collaboration |
| Row-level security | Restrict data visible to users      |

## **36.31 What is DAX?**

DAX stands for **Data Analysis Expressions**.

It is an expression language used for calculations in compatible Microsoft analytical models.

Examples:

```
Total Revenue =
SUM(Sales[Revenue])
```

```
Total Profit =
SUM(Sales[Revenue]) - SUM(Sales[Expenses])
```

```
Profit Margin =
DIVIDE([Total Profit], [Total Revenue])
```

The `DIVIDE` function supports handling zero denominators without ordinary division errors.

### **DAX vs SQL vs Pandas**

| DAX                           | SQL                      | Pandas                            |
| ----------------------------- | ------------------------ | --------------------------------- |
| Semantic-model calculations   | Database queries         | Python data transformations       |
| Filter-context-aware measures | Explicit query filtering | DataFrame filtering               |
| Common in Power BI            | Common in databases      | Common in analytical applications |

As an AI Engineer, understanding Power BI terminology is useful even if your main implementation uses Python and SQL.

## **36.32 When should you build a custom dashboard?**

| Requirement                                        | Suitable starting point             |
| -------------------------------------------------- | ----------------------------------- |
| Standard corporate business reporting              | Power BI or Tableau                 |
| Internal SQL-based dashboards                      | Metabase or Superset                |
| Infrastructure monitoring                          | Grafana                             |
| Rapid Python analytical prototype                  | Streamlit                           |
| Highly customized product dashboard                | Next.js with analytical APIs        |
| AI agent with custom tools and reporting workflows | Python backend with custom frontend |

For your proposed AI business analyst project, Streamlit could provide a rapid prototype, while Next.js and FastAPI could provide more control over a production product.

# **Part J: Practical BI Database Design**

## **36.33 Design an LLM usage analytics system**

Let's use a business problem directly related to your professional experience.

Management wants to monitor:

Total LLM requests, input and output tokens, module-wise consumption, model-wise cost, organization usage, latency, error rates and historical trends.

### **Proposed fact table**

```
CREATE TABLE fact_llm_usage (
    request_id UUID PRIMARY KEY,
    session_id UUID,
    organization_id UUID NOT NULL,
    module_id INTEGER NOT NULL,
    model_id INTEGER NOT NULL,
    created_at TIMESTAMPTZ NOT NULL,
    input_tokens BIGINT NOT NULL,
    output_tokens BIGINT NOT NULL,
    cost_usd NUMERIC(18, 8),
    latency_ms INTEGER,
    status TEXT NOT NULL
);
```

Grain: one row per recorded provider request.

### **Module dimension**

```
CREATE TABLE dim_module (
    module_id INTEGER PRIMARY KEY,
    module_name TEXT NOT NULL UNIQUE
);
```

### **Model dimension**

```
CREATE TABLE dim_model (
    model_id INTEGER PRIMARY KEY,
    model_name TEXT NOT NULL,
    provider TEXT NOT NULL
);
```

Historical request costs should be recorded using the applicable pricing and billing information rather than recalculating every historical request using today's prices.

## **36.34 Generate module-wise usage analytics**

```
SELECT
    m.module_name,
    COUNT(*) AS total_requests,
    COUNT(DISTINCT f.session_id) AS total_sessions,
    SUM(f.input_tokens) AS input_tokens,
    SUM(f.output_tokens) AS output_tokens,
    SUM(
        f.input_tokens + f.output_tokens
    ) AS total_tokens,
    SUM(f.cost_usd) AS total_cost_usd,
    AVG(f.latency_ms) AS average_latency_ms
FROM fact_llm_usage f
JOIN dim_module m
    ON f.module_id = m.module_id
GROUP BY m.module_name;
```

## **36.35 Calculate token consumption contribution**

```
WITH module_usage AS (
    SELECT
        module_id,
        SUM(
            input_tokens + output_tokens
        ) AS total_tokens
    FROM fact_llm_usage
    GROUP BY module_id
)
SELECT
    module_id,
    total_tokens,
    ROUND(
        100.0 * total_tokens /
        NULLIF(SUM(total_tokens) OVER (), 0),
        2
    ) AS contribution_pct
FROM module_usage;
```

`SUM(total_tokens) OVER ()` calculates the overall token total without collapsing the individual module rows.

This is a useful example of applying SQL window functions to BI.

## **36.36 Calculate P95 latency**

PostgreSQL supports percentile calculations:

```
SELECT
    module_id,
    PERCENTILE_CONT(0.95)
        WITHIN GROUP (
            ORDER BY latency_ms
        ) AS p95_latency_ms
FROM fact_llm_usage
WHERE status = 'completed'
GROUP BY module_id;
```

This produces a latency metric that helps management understand slower requests rather than relying only on averages.

# **Part K: Interactive Business Intelligence Demonstration**

The following dashboard demonstrates filtering, dimensional analysis, grouping, contribution analysis and comparative reporting using a synthetic LLM usage dataset.

## **AI Platform Business Intelligence**

Interactive demonstration · Synthetic usage records

Reporting periodNovember 2026

Application moduleAll modules

Total tokens

# **2,77,000**

Provider requests

# **160**

Avg. tokens/request

# **1,731**

Illustrative inference cost

# **$1.76**

**Token composition**

Input tokens

**2,23,000**

Output tokens

**54,000**

**Module comparison**

TokensRequestsCost

Ask

**39,000**

Interact

**1,98,000**

Draft

**40,000**

| Module   | Tokens   | Share  |
| -------- | -------- | ------ |
| Ask      | 39,000   | 14.08% |
| Interact | 1,98,000 | 71.48% |
| Draft    | 40,000   | 14.44% |

**Automated analytical insight**

Interact has the highest token consumption within the selected filters, accounting for 71.48% of that metric.

Total token consumption increased by 40.61% compared with October. Interact remains the largest contributor to token usage.

Insights are calculated from the sample data using deterministic logic. Costs are hypothetical and do not represent actual provider pricing.

Notice how the same underlying dataset supports multiple analytical views.

This is the central idea of Business Intelligence: users can explore information dynamically rather than requesting a separate manually generated report for every question.

# **Part L: BI Performance Optimization**

## **36.37 Row-oriented vs column-oriented storage**

Suppose a dataset contains:

| ID | Region | Revenue | Expenses |
| -- | ------ | ------- | -------- |
| 1  | West   | 100     | 70       |
| 2  | South  | 200     | 120      |
| 3  | North  | 300     | 180      |

#### **Row-oriented storage**

1

West

100

70

2

South

200

120

3

North

300

180

Values belonging to the same row are stored together.

#### **Column-oriented storage**

ID

1

2

3

Region

West

South

North

Revenue

100

200

300

Expenses

70

120

180

A revenue-only query can benefit from reading the revenue column without decoding every unrelated value.

| Row-oriented                           | Column-oriented                                  |
| -------------------------------------- | ------------------------------------------------ |
| Suitable for retrieving entire records | Suitable for selected-column analytics           |
| Common in transactional databases      | Common in analytical systems                     |
| Efficient individual record operations | Efficient scans and aggregation                  |
| Example: Ordinary PostgreSQL tables    | Example: Parquet and columnar analytical engines |

## **36.38 What is a materialized view?**

A materialized view stores the result of a query so that it does not need to be recalculated from raw records every time.

```
CREATE MATERIALIZED VIEW monthly_llm_usage AS
SELECT
    DATE_TRUNC('month', created_at) AS month,
    module_id,
    COUNT(*) AS total_requests,
    SUM(
        input_tokens + output_tokens
    ) AS total_tokens
FROM fact_llm_usage
GROUP BY
    DATE_TRUNC('month', created_at),
    module_id;
```

Dashboard query:

```
SELECT *
FROM monthly_llm_usage;
```

Refresh:

```
REFRESH MATERIALIZED VIEW monthly_llm_usage;
```

The trade-off is data freshness. A materialized view can contain outdated information until refreshed.

For business reporting, also define the reporting timezone explicitly.

## **36.39 Important BI optimization techniques**

| Problem                                  | Optimization                          |
| ---------------------------------------- | ------------------------------------- |
| Repeated expensive aggregation           | Materialized views                    |
| Querying unnecessary columns             | Column projection                     |
| Scanning irrelevant historical data      | Partition pruning                     |
| Frequently repeated dashboard requests   | Caching                               |
| Millions of raw records sent to frontend | Server-side aggregation               |
| High transactional database load         | Separate analytical workloads         |
| Slow joins                               | Appropriate indexes and data modeling |
| Excessive dashboard queries              | Combine compatible aggregations       |
| Large analytical exports                 | Parquet or incremental exports        |
| Frequently updated dashboards            | Incremental summary tables            |

# **Part M: Self-Service BI and Conversational BI**

## **36.40 What is self-service BI?**

Self-service BI allows business users to explore approved datasets, create reports and answer analytical questions without requesting a developer for every query.

For example, a regional manager could select a reporting month, choose product categories, compare branches and download a report independently.

This requires governed datasets, standardized metric definitions and appropriate permissions.

## **36.41 What is augmented analytics?**

Augmented analytics uses AI and machine learning to assist with analytical activities.

Examples include automated data profiling, anomaly detection, suggested visualizations, pattern discovery, natural-language explanations and forecasting.

## **36.42 What is conversational BI?**

Conversational BI allows users to interact with analytical systems through natural language.

Example conversation:

How much revenue did we generate in November?

AI analyst

November revenue was **₹35 lakh**, down 30% compared with October.

Which region contributed most to the decline?

AI analyst

West contributed ₹11 lakh, representing 73.33% of the total revenue decline.

West

₹11L

South

₹3L

North

₹1L

What should management investigate?

AI analyst

Prioritize West's sales volumes, conversion rates, pricing and operating expenses. The available data identifies the affected region, but does not establish the underlying cause.

This demonstration uses the earlier synthetic business dataset.

## **36.43 Conversational BI architecture**

```
Business User
      ↓
Natural-Language Question
      ↓
LLM Intent Recognition
      ↓
Semantic Layer / Metric Registry
      ↓
Approved SQL or Python Tool
      ↓
Authorization and Query Validation
      ↓
Analytical Execution
      ↓
Verified Results
      ↓
LLM Interpretation
      ↓
Chart / Table / Business Report
```

This combines concepts from RAG, function calling, AI agents, SQL, data engineering and business analytics.

We will study Natural Language to SQL in much greater detail in Topic 45.

# **Part N: Practical Project — Python-Based BI Engine**

## **36.44 Problem statement**

Build a reusable BI engine that allows users to upload business datasets and calculate approved metrics across selected periods and dimensions.

The engine should support filtering, grouping, aggregation, comparison, visualization and AI-generated explanations.

## **36.45 Create the business dataset**

```
import pandas as pddf = pd.DataFrame({    "month": [        "2026-10", "2026-10", "2026-10",        "2026-11", "2026-11", "2026-11"    ],    "region": [        "West", "South", "North",        "West", "South", "North"    ],    "revenue": [        2500000, 1500000, 1000000,        1400000, 1200000, 900000    ],    "expenses": [        1500000, 900000, 600000,        1600000, 900000, 600000    ],    "target": [        2600000, 1600000, 1000000,        2800000, 1700000, 1000000    ]})
```

## **36.46 Define a structured analytical request**

```
from typing import Literalfrom pydantic import BaseModel, Fieldclass AnalyticsRequest(BaseModel):    metric: Literal[        "revenue",        "expenses",        "profit",        "profit_margin",        "target_achievement"    ]    group_by: list[        Literal["month", "region"]    ] = Field(default_factory=list)    month: str | None = None    region: str | None = None
```

Instead of allowing the LLM to execute arbitrary Python code, it produces a validated analytical request.

## **36.47 Implement the BI engine**

```
import numpy as npclass BusinessIntelligenceEngine:    def __init__(self, dataframe):        self.df = dataframe.copy()    def analyze(self, request):        data = self.df        if request.month is not None:            data = data[                data["month"] == request.month            ]        if request.region is not None:            data = data[                data["region"] == request.region            ]        if data.empty:            return []        columns = [            "revenue",            "expenses",            "target"        ]        if request.group_by:
```

The important engineering decision is that ratios are calculated **after aggregation**, rather than averaging individual row percentages.

## **36.48 Execute a business query**

```
engine = BusinessIntelligenceEngine(df)request = AnalyticsRequest(    metric="profit",    group_by=["region"],    month="2026-11")result = engine.analyze(request)print(result)
```

Expected output:

```
[
  {
    "region": "North",
    "profit": 300000
  },
  {
    "region": "South",
    "profit": 300000
  },
  {
    "region": "West",
    "profit": -200000
  }
]
```

## **36.49 Integrate this engine with an AI agent**

Suppose the user asks:

> Show me the profit margin of every region in November.

The LLM produces:

```
{
  "metric": "profit_margin",
  "group_by": ["region"],
  "month": "2026-11",
  "region": null
}
```

The validated request is passed to the BI engine.

Expected results:

| Region | Profit margin |
| ------ | ------------- |
| North  | 33.33%        |
| South  | 25%           |
| West   | -14.29%       |

#### **Regional profit margin**

The LLM can then explain:

> North had the highest profit margin at 33.33%, followed by South at 25%. West recorded a negative margin of 14.29%, indicating that its expenses exceeded revenue.

The LLM did not calculate the financial figures. It selected the analytical operation and explained the verified output.

For production, the engine also requires validated input data, tenant-aware authorization, resource limits, exact financial representations where required and automated tests.

# **Part O: Important Interview Questions and Answers**

| Interview question                            | Interview-ready answer                                                                        |
| --------------------------------------------- | --------------------------------------------------------------------------------------------- |
| What is Business Intelligence?                | Technologies and processes that convert business data into meaningful analytical information. |
| BI vs MIS?                                    | MIS focuses on management reporting, while BI also supports broader analytical exploration.   |
| What is descriptive analytics?                | Analysis of historical outcomes.                                                              |
| What is diagnostic analytics?                 | Investigation of contributing factors and potential causes.                                   |
| What is predictive analytics?                 | Estimating future outcomes using data and models.                                             |
| What is prescriptive analytics?               | Recommending actions based on objectives, predictions and constraints.                        |
| What is OLTP?                                 | Systems optimized for ordinary transactional workloads.                                       |
| What is OLAP?                                 | Systems optimized for analytical queries.                                                     |
| What is a data warehouse?                     | Centralized integrated storage designed for business analytics.                               |
| What is a data mart?                          | A subject-specific or department-specific analytical dataset.                                 |
| What is a fact table?                         | A table storing measurable business events or observations.                                   |
| What is a dimension table?                    | A table providing descriptive context for analytical facts.                                   |
| What is a star schema?                        | A central fact table connected to dimension tables.                                           |
| What is a snowflake schema?                   | A dimensional schema with further normalized dimensions.                                      |
| What is grain?                                | The business meaning of one fact-table row.                                                   |
| What is an additive measure?                  | A measure that can be summed across applicable dimensions.                                    |
| What is a semi-additive measure?              | A measure that can be summed across some dimensions but not others.                           |
| What is a non-additive measure?               | A measure that cannot meaningfully be summed directly.                                        |
| What is a semantic layer?                     | A governed abstraction exposing business metrics, dimensions and relationships.               |
| What is DAX?                                  | An analytical expression language used in compatible Microsoft data models.                   |
| What is an OLAP cube?                         | A multidimensional representation of analytical measures.                                     |
| What is slicing?                              | Selecting a particular dimensional value.                                                     |
| What is dicing?                               | Selecting subsets across multiple dimensions.                                                 |
| What is drill-through?                        | Navigating from aggregated information to underlying records.                                 |
| What is a materialized view?                  | A stored query result that can be refreshed.                                                  |
| What is self-service BI?                      | Allowing users to independently explore governed analytical data.                             |
| What is conversational BI?                    | Natural-language interaction with analytical systems.                                         |
| How does AI improve BI?                       | Through analytical tool selection, anomaly detection, interpretation and automated reporting. |
| How do you prevent incorrect AI calculations? | Use approved deterministic calculations, structured requests and result validation.           |
| How do you secure BI applications?            | Enforce authorization, tenant isolation, row-level access and controlled analytical queries.  |

# **Part P: Scenario-Based Interview Questions**

## **Scenario 1: Your BI dashboard takes 30 seconds to load**

**Suggested answer:**

I would inspect the query execution plan, database load and API latency. I would investigate unnecessary scans, joins, repeated aggregations and oversized responses.

Depending on the bottleneck, I could introduce indexes, partitioning, materialized views, summary tables, caching or a dedicated analytical database.

## **Scenario 2: Management wants to compare revenue across five years**

I would ensure that historical information is available in an analytical database with consistent KPI definitions.

I would implement a date dimension and support year, quarter, month and region-level aggregation. I would also account for changes in business definitions and incomplete reporting periods.

## **Scenario 3: The finance dashboard reports a different profit margin than the sales dashboard**

I would investigate source records, reporting periods, expense definitions and aggregation logic.

I would introduce a shared semantic layer that defines profit margin as total applicable profit divided by total applicable revenue.

## **Scenario 4: How would you build an AI-powered alternative to a traditional BI dashboard?**

I would integrate approved business datasets through ETL pipelines, define a reusable semantic layer and implement deterministic analytical tools using Python or SQL.

The LLM would translate natural-language questions into structured analytical requests, select appropriate tools and explain verified results.

The frontend would provide interactive filters, visualizations, report exports and appropriate access controls.

## **Scenario 5: Your LLM generates a SQL query that double-counts revenue**

I would investigate table relationships, join cardinality and fact-table grain.

For example, joining an order to multiple product rows can duplicate the order-level total.

I would introduce validated join definitions, aggregation at the correct grain and tests comparing analytical results with authoritative business totals.

## **Scenario 6: Management asks why processing costs increased**

I would compare costs across modules, models, document types and reporting periods.

I would separate changes in request volumes, average tokens per request, model pricing and retry rates.

The LLM could summarize the verified contributors, while causal conclusions would require additional evidence.

# **Part Q: Relating BI to Your Existing Projects**

| Your project                | BI application                              |
| --------------------------- | ------------------------------------------- |
| LLM usage dashboard         | Model and module-wise dimensional analysis  |
| Ask, Interact and Draft     | Feature usage analytics                     |
| Judicial datahouse          | Analytical storage and historical reporting |
| Court and judge master data | Business dimensions                         |
| Judicial judgments          | Document and case-level facts               |
| OCR benchmarks              | Processing performance analytics            |
| Nemotron extraction         | Cost and throughput analysis                |
| Batch audit logs            | Job-level operational facts                 |
| Billing system              | Subscription and financial data mart        |
| Contract management         | Contract risk and lifecycle analytics       |
| Case tracking               | Court-wise and case-status analysis         |
| OpenSearch synchronization  | Data freshness and ingestion monitoring     |
| OfflineLM                   | Hardware and inference benchmark analytics  |

### **Interview-ready explanation**

> My background is in AI engineering and large-scale legal data processing, which involves many concepts relevant to Business Intelligence.
>
> I understand how to integrate data from different sources, design structured analytical datasets, define fact and dimension tables, calculate business KPIs and expose information through dashboards.
>
> I can also build conversational BI applications using LLM function calling, semantic layers and approved SQL or Python tools.
>
> My approach is to keep analytical calculations deterministic while using AI for interpretation, automated investigation and natural-language interaction.

Use your actual implementations as evidence and distinguish proposed analytical extensions from features you have already developed.

# **Revision Cheat Sheet**

| Concept             | Remember it as                    |
| ------------------- | --------------------------------- |
| BI                  | Data-driven business decisions    |
| Descriptive         | What happened?                    |
| Diagnostic          | What contributed to it?           |
| Predictive          | What might happen next?           |
| Prescriptive        | What should be done?              |
| OLTP                | Transactions                      |
| OLAP                | Analytics                         |
| Data warehouse      | Integrated analytical storage     |
| Data mart           | Subject-specific analytics        |
| Fact                | What to measure                   |
| Dimension           | How to group and filter           |
| Grain               | Meaning of one row                |
| Star schema         | Facts surrounded by dimensions    |
| Snowflake schema    | Further normalized dimensions     |
| Semantic layer      | Governed business definitions     |
| Measure             | Context-dependent calculation     |
| DAX                 | Analytical expression language    |
| Materialized view   | Stored query result               |
| Self-service BI     | Independent data exploration      |
| Conversational BI   | Natural-language analytics        |
| Augmented analytics | AI-assisted analytical activities |

The datasets, costs, dashboards and architecture choices in this lesson are illustrative. The Python and SQL snippets have not been independently executed here.

# **Preparation Progress**

Overall interview preparation

# **75%**

36 of 48 topics completed

Phase 1: AI and Automation

**17/17**

Phase 2: Python Development

**17/17**

Phase 3: Dashboard and MIS

**2/14**

# **Next: Topic 37 — Business KPIs and Performance Metrics**

This is particularly important because an AI Engineer developing business dashboards needs to understand what the numbers actually mean.

| Upcoming concept     | What you will learn                         |
| -------------------- | ------------------------------------------- |
| Revenue metrics      | Gross revenue, net revenue and growth       |
| Profitability        | Gross profit, operating profit, net profit  |
| Financial metrics    | EBITDA, EBIT, cash flow and working capital |
| SaaS metrics         | MRR, ARR and recurring revenue              |
| Customer metrics     | CAC, LTV, churn and retention               |
| Sales metrics        | Conversion rate, AOV and pipeline value     |
| Marketing metrics    | CTR, CPC, CPA and ROAS                      |
| HR metrics           | Attrition, utilization and productivity     |
| Operations metrics   | Throughput, turnaround time and efficiency  |
| Customer support     | CSAT, NPS and resolution rates              |
| Inventory metrics    | Stock turnover and stockout rates           |
| AI metrics           | RPM, TPM, TTFT and inference costs          |
| Business comparisons | MoM, YoY, QoQ and CAGR                      |
| Financial variance   | Actual vs budget and target                 |
| Automation metrics   | ROI, payback period and hours saved         |
| KPI engineering      | Metric definitions and calculation engines  |
| Practical project    | Comprehensive business KPI dashboard        |

We will understand every important business metric with its formula, a simple numerical example, Python implementation and business interpretation.

**Say Next to continue with Topic 37.**

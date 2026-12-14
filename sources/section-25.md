# Topic 25: ETL, ELT and Data Engineering Pipelines

This is one of the most important topics for your AI Engineer interview because it combines Python development, data extraction, automation, databases, cloud infrastructure, AI processing and business reporting.

It is also directly related to your existing projects involving judicial data ingestion, Singapore data scraping, centralized datahouse updates and case-tracking automation.

By the end of this topic, you should be able to design a system that automatically collects, processes, validates, stores and continuously updates millions of records.

# Part A: Data Engineering Fundamentals

## 25.1 What is data engineering?

Data engineering is the process of designing and maintaining systems that collect, transform, store and deliver reliable data for downstream applications.

### Layman's example

Imagine an e-commerce company that receives information from several systems.

| Source | Information |
|---|---|
| Website | Customer orders |
| Payment gateway | Payment transactions |
| CRM | Customer information |
| Inventory system | Product availability |
| HRMS | Employee information |
| Delivery partner | Shipment status |

Management wants a single dashboard displaying revenue, expenses, customer satisfaction and operational performance.

Someone must build a system that collects information from these sources, cleans it, combines it and makes it available for reporting.

That is data engineering.

```text
Multiple Data Sources
          ↓
    Data Collection
          ↓
     Data Cleaning
          ↓
   Data Transformation
          ↓
     Data Storage
          ↓
   Analytics / AI / BI
```

---

## 25.2 Data engineering vs data analysis vs data science vs AI engineering

| Role | Primary responsibility | Example |
|---|---|---|
| Data Engineer | Build reliable data infrastructure | Collect and process millions of transactions |
| Data Analyst | Understand existing data | Identify why monthly revenue declined |
| Data Scientist | Build statistical and predictive models | Predict next month's revenue |
| ML Engineer | Deploy and maintain ML systems | Deploy a customer churn model |
| AI Engineer | Build applications using AI models and tools | Create an automated business analysis agent |
| BI Developer | Build reporting systems and dashboards | Develop a management dashboard |

In your target job role, several of these responsibilities overlap.

An AI Engineer may need to build an entire pipeline, calculate business metrics, generate AI insights and deliver an interactive dashboard.

---

## 25.3 What is a data pipeline?

A data pipeline is a sequence of operations that moves information from one or more sources to a destination.

### Example: Judicial data pipeline

```text
Court Website
      ↓
Scraper
      ↓
Download PDF and Metadata
      ↓
Normalize Metadata
      ↓
Deduplicate Documents
      ↓
Extract Text / OCR
      ↓
LLM Analysis
      ↓
Validate JSON
      ↓
Store in Database
      ↓
Index in OpenSearch
```

Each stage has a specific responsibility.

The complete sequence is called a data pipeline.

### Characteristics of a good pipeline

| Characteristic | Meaning |
|---|---|
| Reliability | Processes data correctly |
| Scalability | Handles increasing data volume |
| Recoverability | Resumes after failures |
| Observability | Provides logs, metrics and execution status |
| Idempotency | Avoids duplicate effects during retries |
| Maintainability | Individual stages can be modified |
| Data quality | Prevents invalid data from entering downstream systems |
| Security | Protects credentials and sensitive information |
| Traceability | Preserves data origin and transformations |

---

# Part B: ETL and ELT

## 25.4 What is ETL?

ETL stands for:

| Letter | Meaning |
|---|---|
| E | Extract |
| T | Transform |
| L | Load |

```text
Data Sources
     ↓
EXTRACT
     ↓
TRANSFORM
     ↓
LOAD
     ↓
Target Database / Data Warehouse
```

The data is extracted from its original sources, transformed into the required representation and then loaded into the destination.

---

## 25.5 Extract

Extraction means collecting information from source systems.

Common sources include:

| Source | Extraction method |
|---|---|
| REST API | Requests or HTTPX |
| Website | BeautifulSoup, Scrapy or Playwright |
| PostgreSQL | SQL queries |
| CSV | Pandas or Python CSV module |
| Excel | Pandas or OpenPyXL |
| S3 | AWS SDK |
| PDF | PDF extraction or OCR |
| Application events | Redis Streams or Kafka |

### Example

```python
import pandas as pd


def extract():

    return pd.read_csv(
        "transactions.csv"
    )
```

This retrieves raw transaction data from a CSV file.

---

## 25.6 Transform

Transformation converts extracted data into the required structure.

Typical transformations include removing confirmed duplicates, standardizing dates, converting data types, resolving entities, joining datasets, calculating derived values and validating business rules.

```python
def transform(df):

    df = df.drop_duplicates().copy()

    df["revenue"] = pd.to_numeric(
        df["revenue"],
        errors="raise"
    )

    df["expenses"] = pd.to_numeric(
        df["expenses"],
        errors="raise"
    )

    df["profit"] = (
        df["revenue"] - df["expenses"]
    )

    return df
```

The transformation stage prepares the data for its intended use.

---

## 25.7 Load

Loading means writing the transformed information into the destination.

```python
def load(df):

    df.to_csv(
        "clean_transactions.csv",
        index=False
    )
```

The destination could also be PostgreSQL, Snowflake, Redshift, BigQuery, S3, OpenSearch or another appropriate storage system.

### Complete ETL workflow

```python
def run_etl():

    raw_data = extract()

    clean_data = transform(raw_data)

    load(clean_data)


run_etl()
```

This is a basic ETL pipeline.

A production implementation would additionally require logging, validation, retries, persistent execution state and recovery mechanisms.

---

## 25.8 What is ELT?

ELT stands for:

```text
Extract → Load → Transform
```

Unlike traditional ETL, the raw information is loaded into the target analytical environment before transformations are performed.

```text
Data Sources
     ↓
EXTRACT
     ↓
LOAD RAW DATA
     ↓
Data Warehouse / Lakehouse
     ↓
TRANSFORM INSIDE TARGET SYSTEM
     ↓
Analytics-Ready Tables
```

### Example

An organization extracts millions of transactions from its ERP system and loads them into a raw data warehouse table.

It then uses SQL to generate clean and summarized tables.

```sql
CREATE TABLE monthly_sales AS
SELECT
    DATE_TRUNC('month', transaction_date) AS month,
    SUM(revenue) AS total_revenue,
    SUM(expenses) AS total_expenses
FROM raw_transactions
GROUP BY 1;
```

The transformation happens inside the destination environment.

---

## 25.9 ETL vs ELT

| Feature | ETL | ELT |
|---|---|---|
| Execution order | Extract, Transform, Load | Extract, Load, Transform |
| Transformation location | Before loading into the target | Inside the target environment |
| Raw data in target | Not necessarily retained | Usually retained |
| Initial data availability | After transformation | After loading |
| Computing resources | Separate processing infrastructure | Target analytical infrastructure |
| Suitable for | Controlled ingestion and complex preprocessing | Flexible warehouse-based analytics |
| Example | Python cleans data before PostgreSQL insertion | Raw transactions loaded and transformed using warehouse SQL |

### Which approach should you use?

It depends on the transformation complexity, infrastructure, security requirements and downstream use cases.

Modern systems frequently use hybrid architectures rather than strictly following one approach.

---

## 25.10 Is your judicial pipeline ETL or ELT?

Your proposed judicial datahouse architecture contains elements of both.

```text
Source Website
      ↓
Extract PDF / HTML / JSON
      ↓
Load into Raw S3
      ↓
Normalize and Deduplicate
      ↓
Load into Clean S3
      ↓
OCR and Nemotron Analysis
      ↓
Validate Structured Output
      ↓
Load into PostgreSQL / OpenSearch
```

Loading raw information into S3 before transformation resembles an ELT-style raw ingestion strategy.

However, transforming and validating information before loading it into the final PostgreSQL and OpenSearch destinations resembles ETL.

Therefore, the overall architecture is best described as a **hybrid, multistage data engineering pipeline**.

### Interview-ready answer

> ETL transforms data before loading it into the target system, while ELT loads raw data first and performs transformations inside the target analytical environment. In a large-scale document-processing system, I would use a hybrid approach, preserving raw source documents in object storage and performing normalization, deduplication, OCR, AI extraction and validation before loading processed information into downstream systems.

---

# Part C: Data Pipeline Execution Models

## 25.11 What is batch processing?

Batch processing collects a group of records and processes them together.

### Example

Every night, an organization processes all transactions recorded during the day.

```text
Monday Transactions
        ↓
Midnight Batch Job
        ↓
Process All Transactions
        ↓
Generate Daily MIS Report
```

### Common use cases

| Application | Batch workload |
|---|---|
| Judicial ingestion | Historical judgment processing |
| Finance | Daily transaction reconciliation |
| HRMS | Monthly payroll |
| LLM applications | Bulk document analysis |
| MIS reporting | Daily or monthly reports |
| Data warehouse | Scheduled table refresh |

Batch processing is suitable when immediate processing is not necessary.

---

## 25.12 What is stream processing?

Stream processing processes continuously arriving events, often with relatively low latency.

Suppose a user makes an LLM request.

```text
LLM Request Completed
        ↓
Usage Event Published
        ↓
Stream Consumer
        ↓
Update Usage Metrics
        ↓
Dashboard Refresh
```

Technologies such as Kafka, Flink and Redis Streams can participate in streaming architectures, although they serve different responsibilities.

### Example usage event

```json
{
  "event_id": "EVT101",
  "module": "Interact",
  "input_tokens": 15000,
  "output_tokens": 2000,
  "status": "completed"
}
```

A consumer processes the event and updates the relevant metrics.

---

## 25.13 Batch vs streaming vs micro-batch

| Batch | Stream | Micro-batch |
|---|---|---|
| Processes grouped records | Processes continuously arriving events | Processes small groups at short intervals |
| Usually higher latency | Usually lower latency | Intermediate latency |
| Simpler operational model | More complex state and event handling | Balances complexity and latency |
| Monthly reporting | Live usage monitoring | Refresh dashboard every minute |
| Historical LLM processing | Live session events | Small scheduled extraction batches |

### Practical architecture for your projects

| Project | Suitable processing approach |
|---|---|
| Historical judicial data extraction | Batch |
| Case status synchronization | Scheduled incremental batch |
| Live Interact responses | Event streaming |
| LLM usage monitoring | Streaming or micro-batch |
| Contract expiry notifications | Scheduled batch |
| Monthly financial MIS | Batch |
| Singapore datahouse updates | Incremental batch or events where supported |

---

# Part D: Full Loading and Incremental Loading

## 25.14 What is full loading?

Full loading means extracting and loading the complete dataset every time the pipeline runs.

Suppose your database contains one million judgments.

```text
Monday    → Process 1,000,000 judgments
Tuesday   → Process 1,001,000 judgments
Wednesday → Process 1,002,000 judgments
```

Even though only 1,000 new judgments arrive every day, the entire dataset is processed again.

### Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Simple implementation | High processing cost |
| Easier reconciliation | Repeated processing |
| No complex change tracking | Increased network usage |
| Useful for small datasets | Difficult to scale |

Full loading may be appropriate for initial ingestion or small master tables.

---

## 25.15 What is incremental loading?

Incremental loading processes only records that have been added or modified since the previous successful execution.

```text
Initial Load → 1,000,000 records

Day 2 → 1,000 new records

Day 3 → 1,200 new records
        300 modified records
```

Instead of processing the entire dataset repeatedly, the pipeline processes only the changes.

### Example SQL

```sql
SELECT *
FROM judgments
WHERE updated_at > :last_successful_update
ORDER BY updated_at;
```

### Application to your Singapore data scraper

```text
Initial Historical Data Collection
              ↓
      Existing Datahouse
              ↓
         Scheduled Cron
              ↓
    Discover New or Modified Data
              ↓
     Download Required Documents
              ↓
      Normalize and Validate
              ↓
       Update the Datahouse
```

There is no need to download and analyze every historical document every day unless the source does not provide a reliable mechanism for detecting changes.

---

## 25.16 Full load vs incremental load

| Full loading | Incremental loading |
|---|---|
| Processes complete dataset | Processes changes |
| Simpler implementation | Requires change tracking |
| More computationally expensive | Generally more efficient |
| Suitable for initial migration | Suitable for ongoing synchronization |
| Often replaces a complete dataset | Usually inserts or updates records |

### Example cost calculation

Assume an illustrative AI extraction cost of ₹0.50 per document.

| Parameter | Value |
|---|---:|
| Existing documents | 10,00,000 |
| Daily new documents | 1,000 |
| Full processing cost | ₹5,00,000 |
| Incremental processing cost | ₹500 |

Incremental loading could dramatically reduce unnecessary LLM expenditure.

These are hypothetical costs, not actual model-provider pricing.

---

## 25.17 What is a watermark?

A watermark in an incremental batch pipeline is a stored value indicating how far the pipeline has successfully processed the source.

For example:

```json
{
  "source": "singapore_judgments",
  "last_processed_timestamp": "2026-12-10T18:30:00Z"
}
```

During the next execution:

```sql
SELECT *
FROM source_documents
WHERE updated_at > :watermark;
```

Once the new data has been successfully persisted, the watermark is advanced.

### Types of incremental watermarks

| Watermark type | Example |
|---|---|
| Timestamp | Last updated time |
| Sequential ID | Last processed transaction ID |
| Version number | Latest processed revision |
| API cursor | Pagination or synchronization token |
| Event offset | Kafka partition offset |
| Log position | PostgreSQL LSN |

In stream-processing systems, the term watermark also has a specialized meaning related to event-time progress and late-arriving events.

---

## 25.18 The problem with timestamp-only watermarks

Suppose these records exist:

| Document ID | Updated at |
|---|---|
| DOC101 | 10:00:00 |
| DOC102 | 10:00:00 |
| DOC103 | 10:00:00 |

Your pipeline processes DOC101 and then crashes.

If the watermark has already been updated to `10:00:00`, the next query using:

```sql
WHERE updated_at > '10:00:00'
```

may skip DOC102 and DOC103.

### Better approach: Composite cursor

Store both timestamp and identifier.

```sql
SELECT *
FROM documents
WHERE
    (updated_at, document_id)
    > (:last_timestamp, :last_id)
ORDER BY updated_at, document_id
LIMIT 1000;
```

This provides deterministic pagination when several records share the same timestamp.

The cursor should only advance after the corresponding records have been successfully persisted.

Composite cursors still require a reliable source update mechanism. Late-arriving records with older timestamps can otherwise be missed.

---

## 25.19 What are late-arriving records?

Suppose the pipeline last processed data at 6 PM.

At 8 PM, a new record appears with a source timestamp of 5 PM.

A simple timestamp-based incremental query might never retrieve it.

### Solution: Lookback window

```python
from datetime import timedelta

effective_watermark = (
    last_successful_watermark
    - timedelta(hours=24)
)
```

The pipeline rechecks a recent interval and uses idempotent writes to avoid unnecessary duplication.

```text
Previous Watermark
        ↓
Recheck Last 24 Hours
        ↓
Identify New or Modified Records
        ↓
Idempotent Upsert
```

The appropriate lookback duration depends on the source's update behavior.

Periodic full reconciliation may still be necessary to identify older corrections and deletions.

---

## 25.20 What is Change Data Capture (CDC)?

Change Data Capture is a technique for identifying and delivering changes made to source data.

Instead of repeatedly querying the entire database, CDC can capture operations such as:

```text
INSERT
UPDATE
DELETE
```

### Layman's example

Imagine maintaining a copy of an employee register.

Instead of requesting the entire register every day, the HR department sends only the changes:

```text
Employee 101 joined.

Employee 102 changed department.

Employee 103 resigned.
```

That is the basic idea behind CDC.

---

## 25.21 Types of CDC

| CDC approach | Working |
|---|---|
| Timestamp-based | Query records using their updated timestamps |
| Trigger-based | Database triggers record changes |
| Snapshot comparison | Compare current and previous datasets |
| Log-based | Read database transaction logs |
| Application events | Source application publishes change events |

### Log-based CDC architecture

```text
PostgreSQL
     ↓
Write-Ahead Log (WAL)
     ↓
CDC Connector
     ↓
Change Events
     ↓
Kafka / Event Infrastructure
     ↓
Downstream Consumers
     ↓
Data Warehouse / Search Index
```

Tools such as Debezium can capture PostgreSQL changes using logical replication, perform initial snapshots and subsequently stream change events. [Debezium](https://debezium.io/documentation/reference/stable/connectors/postgresql.html?utm_source=chatgpt.com)

---

## 25.22 What is PostgreSQL WAL?

WAL stands for **Write-Ahead Log**.

PostgreSQL records changes in its transaction log before the corresponding modified data pages need to be written to permanent storage.

WAL is important for crash recovery, replication and point-in-time recovery.

CDC tools can use PostgreSQL's logical decoding capabilities to obtain relevant logical change events.

### What is LSN?

LSN stands for **Log Sequence Number**.

It represents a position in the PostgreSQL WAL.

A CDC connector can track its processing position and resume consumption following interruptions, provided the necessary log information remains available.

---

## 25.23 CDC vs incremental polling

| CDC | Incremental polling |
|---|---|
| Captures source change events | Periodically queries source records |
| Can capture deletions | Hard deletes may be difficult to detect |
| Potentially low latency | Depends on polling frequency |
| More infrastructure complexity | Relatively straightforward |
| Requires suitable source access | Can work through APIs or websites |
| Useful for controlled databases | Useful for external public sources |

### Which would you use for court websites?

For an external court website, you generally do not have access to its database transaction logs.

Therefore, scheduled incremental scraping, source identifiers, content hashes, source timestamps and periodic reconciliation would be more practical.

For a PostgreSQL database controlled by your organization, log-based CDC may be appropriate.

---

# Part E: Loading Strategies

## 25.24 Append vs overwrite vs upsert

Suppose a case currently has this status:

```json
{
  "case_id": "CASE101",
  "status": "Pending"
}
```

Later, the source reports:

```json
{
  "case_id": "CASE101",
  "status": "Disposed"
}
```

How should the destination be updated?

| Strategy | Behaviour | Suitable use |
|---|---|---|
| Append | Insert a new row | Historical events and audit logs |
| Overwrite | Replace existing dataset or partition | Rebuild analytical summaries |
| Upsert | Insert new records or update existing ones | Current case status |
| Delete and insert | Remove selected records and reload them | Controlled partition refresh |
| Merge | Apply insert/update/delete rules | Data warehouse synchronization |

A case-tracking application may use both upsert and append.

The current case table stores the latest status, while the case history table stores historical changes.

---

## 25.25 PostgreSQL upsert

```sql
INSERT INTO cases (
    case_id,
    status,
    updated_at
)
VALUES (
    'CASE101',
    'Disposed',
    '2026-12-12 10:00:00+00'
)
ON CONFLICT (case_id)
DO UPDATE SET
    status = EXCLUDED.status,
    updated_at = EXCLUDED.updated_at;
```

This assumes that `case_id` has an appropriate unique constraint.

### Prevent outdated updates

Consider two events arriving out of order.

```text
New event: Disposed at 10 AM

Old event: Pending at 9 AM
```

The old event should not overwrite the newer state.

```sql
INSERT INTO cases (
    case_id,
    status,
    updated_at
)
VALUES (
    'CASE101',
    'Pending',
    '2026-12-12 09:00:00+00'
)
ON CONFLICT (case_id)
DO UPDATE SET
    status = EXCLUDED.status,
    updated_at = EXCLUDED.updated_at
WHERE
    EXCLUDED.updated_at > cases.updated_at;
```

For sources where different changes can share the same timestamp, use an authoritative version or additional ordering information.

---

## 25.26 Soft delete vs hard delete

### Hard delete

```sql
DELETE FROM cases
WHERE case_id = 'CASE101';
```

The record is removed from the table.

### Soft delete

```sql
UPDATE cases
SET
    is_deleted = TRUE,
    deleted_at = CURRENT_TIMESTAMP
WHERE case_id = 'CASE101';
```

The record remains available but is marked as deleted.

| Soft delete | Hard delete |
|---|---|
| Preserves historical information | Removes the record |
| Easier auditing and recovery | Reduces retained data |
| Requires filtering | Simpler active dataset |
| Suitable for many business histories | Suitable when actual removal is required |

A scraper should not automatically mark a document as deleted merely because one request failed or a page was temporarily unavailable.

Deletion detection requires reliable source evidence.

---

# Part F: Data Storage Architecture

## 25.27 OLTP vs OLAP

These are extremely important data engineering interview concepts.

### OLTP — Online Transaction Processing

OLTP systems handle operational transactions.

Examples:

```text
Create a user
Register a case
Upload a document
Update contract status
Save an LLM session
Process a subscription
```

### OLAP — Online Analytical Processing

OLAP systems support analytical queries across large datasets.

Examples:

```text
Calculate yearly revenue
Compare department productivity
Analyze five years of judgments
Calculate monthly LLM consumption
Identify historical case disposal trends
```

| OLTP | OLAP |
|---|---|
| Operational transactions | Analytical queries |
| Frequent small writes and reads | Large aggregations and scans |
| Current application state | Historical analysis |
| Often normalized schema | Often analytical or dimensional schema |
| Low-latency transactions | High analytical throughput |
| PostgreSQL/MySQL applications | Redshift, Snowflake, BigQuery and analytical engines |

PostgreSQL can also support analytical workloads. The distinction describes the workload and system design, not an absolute limitation of the database.

---

## 25.28 What is a data warehouse?

A data warehouse is a centralized analytical data store designed to support reporting, business intelligence and historical analysis.

```text
ERP ────────────┐
CRM ────────────┤
HRMS ───────────┼── ETL / ELT
Application ────┘       ↓
                  Data Warehouse
                         ↓
                  MIS / BI / AI
```

A data warehouse may contain sales, customer, employee, product and operational information in standardized analytical representations.

Its purpose is to provide consistent and reliable data for decision-making.

---

## 25.29 What is a data lake?

A data lake stores large volumes of information in flexible formats.

It may contain:

```text
Raw PDFs
HTML documents
JSON metadata
Images
Audio recordings
CSV files
Parquet datasets
Application logs
```

Cloud object storage such as Amazon S3 is commonly used as a foundation for data lakes.

### Your judicial Raw S3 bucket

```text
Raw S3
│
├── Supreme Court
├── High Courts
├── Tribunals
├── Regulators
└── Singapore
```

This resembles a document-oriented data lake because it preserves large volumes of original information in multiple formats.

Object storage alone does not provide every capability of a complete managed data lake; cataloging, governance and processing infrastructure may also be required.

---

## 25.30 What is a data lakehouse?

A data lakehouse combines flexible lake storage with warehouse-like data management and analytical capabilities.

```text
Object Storage
      +
Managed Table Format
      +
Transaction and Schema Management
      +
SQL / Analytical Processing
      ↓
Data Lakehouse
```

Technologies commonly associated with lakehouse architectures include Apache Iceberg, Delta Lake and Apache Hudi.

They can provide capabilities such as table metadata management, schema evolution, snapshots and transaction semantics over suitable storage.

### Data lake vs warehouse vs lakehouse

| Data lake | Data warehouse | Data lakehouse |
|---|---|---|
| Flexible raw storage | Structured analytical storage | Combines lake and warehouse characteristics |
| Supports many data formats | Optimized for analytical tables | Supports managed tables over flexible storage |
| Useful for raw PDFs and JSON | Useful for KPI dashboards | Useful for large analytical data platforms |
| Requires additional governance | Usually provides integrated management | Managed metadata and table operations |

---

## 25.31 What is a data mart?

A data mart is a focused analytical dataset designed for a particular department or business function.

```text
Enterprise Data Warehouse
           │
           ├── Finance Data Mart
           ├── HR Data Mart
           ├── Sales Data Mart
           └── Operations Data Mart
```

For your legal technology platform, you could design:

| Data mart | Metrics |
|---|---|
| LLM usage | Tokens, requests, latency, cost |
| Billing | Revenue, subscriptions, renewals |
| Contract analytics | Risk, approvals, expiry |
| Litigation analytics | Hearings, case status, pendency |
| Judicial ingestion | OCR success, processing failures, freshness |

A data mart simplifies department-specific reporting without requiring every dashboard to query the entire underlying platform.

---

# Part G: Medallion Architecture

## 25.32 What is medallion architecture?

Medallion architecture organizes data into successive quality layers.

```text
              DATA SOURCES
                   ↓
             BRONZE LAYER
                Raw Data
                   ↓
             SILVER LAYER
        Clean and Validated Data
                   ↓
               GOLD LAYER
          Business-Ready Data
                   ↓
          Reports / AI / Search
```

---

## 25.33 Bronze layer

The Bronze layer preserves raw source information.

For judicial ingestion:

```text
bronze/
├── supreme_court/
│   ├── pdf/
│   └── metadata/
├── high_courts/
├── tribunals/
└── singapore/
```

Store original documents, source URLs, timestamps, checksums, raw responses and ingestion identifiers.

### Why retain raw data?

If your transformation rules change, you can reprocess existing source data without necessarily scraping everything again.

It also supports auditing and troubleshooting.

---

## 25.34 Silver layer

The Silver layer contains cleaned and standardized information.

For your proposed pipeline:

```text
silver/
├── canonical_documents/
├── normalized_metadata/
├── extracted_text/
└── validated_ai_extractions/
```

Typical operations include entity resolution, metadata normalization, duplicate detection, canonical selection, OCR and schema validation.

Your Clean S3 bucket is conceptually similar to part of the Silver layer.

---

## 25.35 Gold layer

The Gold layer contains information optimized for specific downstream business requirements.

Examples:

```text
gold/
├── monthly_case_statistics/
├── court_performance/
├── judicial_search_records/
└── ingestion_quality_metrics/
```

This layer may contain aggregated tables, reporting datasets and search-ready projections.

### Applying medallion architecture to your project

| Layer | Your proposed implementation |
|---|---|
| Bronze | Raw S3 with original PDFs, HTML and JSON |
| Silver | Clean S3, normalized metadata and validated extraction outputs |
| Gold | Analytical tables, OpenSearch projections and MIS datasets |

This is a conceptual mapping of your architecture, not a requirement to rename your existing buckets.

---

# Part H: Data Warehouse Modeling

## 25.36 What is a fact table?

A fact table stores measurable business events or observations.

For an LLM usage dashboard:

| Request ID | User ID | Model ID | Date ID | Input tokens | Output tokens |
|---|---|---|---|---:|---:|
| REQ101 | U101 | M01 | D01 | 10000 | 2000 |
| REQ102 | U102 | M02 | D01 | 50000 | 5000 |

The table contains numerical measures and references to descriptive entities.

### Examples of facts

Revenue, transaction amount, token consumption, request duration, document-processing cost and number of completed operations.

---

## 25.37 What is a dimension table?

A dimension table contains descriptive information used to categorize or filter facts.

### Model dimension

| Model ID | Model name | Provider |
|---|---|---|
| M01 | Model A | Anthropic |
| M02 | Model B | AWS |

### Module dimension

| Module ID | Module name |
|---|---|
| MD01 | Ask |
| MD02 | Interact |
| MD03 | Draft |

### Date dimension

| Date ID | Date | Month | Quarter | Year |
|---|---|---|---|---|
| D01 | 2026-12-01 | December | Q4 | 2026 |

Dimensions allow management to analyze token consumption by provider, module, organization and reporting period.

---

## 25.38 Star schema

A star schema organizes a central fact table around related dimension tables.

```text
                   DIM_DATE
                       │
DIM_USER ────── FACT_LLM_USAGE ────── DIM_MODEL
                       │
                  DIM_MODULE
                       │
               DIM_ORGANIZATION
```

### Advantages

Star schemas simplify analytical queries and make business reporting relationships easier to understand.

Example:

```sql
SELECT
    m.module_name,
    SUM(f.input_tokens + f.output_tokens)
        AS total_tokens
FROM fact_llm_usage f
JOIN dim_module m
    ON f.module_id = m.module_id
GROUP BY m.module_name;
```

This could supply module-level usage statistics for an administrative dashboard.

---

## 25.39 Star schema vs snowflake schema

| Star schema | Snowflake schema |
|---|---|
| More denormalized dimensions | More normalized dimensions |
| Simpler joins | More joins |
| Convenient analytical queries | Reduces selected redundancy |
| Easier for reporting users | More complex relationships |

Example snowflake structure:

```text
Fact Sales
    ↓
Product Dimension
    ↓
Product Category
    ↓
Department
```

A star schema might retain category and department attributes directly in the product dimension.

---

## 25.40 What is data grain?

Data grain defines what one row represents.

This is one of the most important data warehouse modeling decisions.

| Dataset | Grain |
|---|---|
| LLM request table | One row per model request |
| Document table | One row per canonical document |
| Hearing table | One row per hearing |
| Daily usage summary | One row per organization, module and day |
| Monthly revenue summary | One row per region and month |

If the grain is undefined, aggregations may be incorrect.

For example, a single Interact session can produce multiple LLM requests.

Counting LLM request rows does not necessarily give you the number of user sessions.

---

# Part I: Slowly Changing Dimensions (SCD)

## 25.41 What is a Slowly Changing Dimension?

A Slowly Changing Dimension is a dimension containing descriptive attributes that change over time.

Suppose an employee moves from IT to Finance.

```text
Employee 101

January → IT

June → Finance
```

How should historical reports handle this change?

Different SCD strategies solve this problem.

---

## 25.42 SCD Type 0

Retain the original value permanently.

| Employee ID | Original department |
|---|---|
| 101 | IT |

Future changes do not overwrite this attribute.

Suitable for attributes intended to preserve their original value.

---

## 25.43 SCD Type 1

Overwrite the previous value.

Before:

| Employee ID | Department |
|---|---|
| 101 | IT |

After:

| Employee ID | Department |
|---|---|
| 101 | Finance |

No department history is retained in this dimension.

Suitable for correcting errors or maintaining current-state information.

---

## 25.44 SCD Type 2

Create a new dimension row whenever a tracked attribute changes.

| Dimension ID | Employee ID | Department | Valid from | Valid to | Current |
|---|---|---|---|---|---|
| 1 | 101 | IT | Jan 1 | Jun 1 | No |
| 2 | 101 | Finance | Jun 1 | NULL | Yes |

Here, the validity intervals use an exclusive end boundary.

Historical reports can identify which department the employee belonged to at a particular time.

### Application to judicial master data

SCD Type 2 could help track historical judge postings, authority name changes or organizational structures when historical accuracy is required.

The actual operational history of court cases may be better represented using dedicated event or history tables rather than treating every case status change as a dimension update.

---

## 25.45 SCD Type 3

Store the current and a limited number of previous values.

| Employee ID | Current department | Previous department |
|---|---|---|
| 101 | Finance | IT |

This preserves limited historical information without creating additional rows for every change.

### Comparison

| SCD type | Behaviour | History |
|---|---|---|
| Type 0 | Preserve original value | Original only |
| Type 1 | Overwrite existing value | No |
| Type 2 | Create versioned rows | Full tracked history |
| Type 3 | Store previous value in another column | Limited |

**SCD Type 2 is especially important for data warehouse interviews.**

---

# Part J: Data Partitioning and File Formats

## 25.46 What is data partitioning?

Partitioning divides a large dataset into smaller logical or physical sections.

Suppose you store 20 million judicial records.

Instead of keeping all records together:

```text
judgments.parquet
```

Organize the dataset into partitions:

```text
judgments/
├── year=2024/
│   ├── court=SC/
│   └── court=HC/
├── year=2025/
│   ├── court=SC/
│   └── court=HC/
└── year=2026/
    ├── court=SC/
    └── court=HC/
```

This resembles the year-and-court-based public judicial datasets you have worked with.

---

## 25.47 Partition pruning

Suppose your analytical query needs only Supreme Court judgments from 2025.

An appropriately partition-aware engine can avoid reading unrelated partitions.

```sql
SELECT COUNT(*)
FROM judgments
WHERE
    year = 2025
    AND court = 'SC';
```

This is called partition pruning.

It can significantly reduce data scanned, query duration and analytical processing cost.

---

## 25.48 Partitioning strategies

| Strategy | Example |
|---|---|
| Range partitioning | Divide records by year |
| List partitioning | Divide records by court |
| Hash partitioning | Distribute records by document ID hash |
| Time partitioning | Divide events by day or month |
| Composite partitioning | Divide by year and court |

### Common mistake

Partitioning by a unique document ID could create millions of tiny partitions.

This leads to excessive metadata and file-management overhead.

Choose partition keys based on common query filters, data volume and distribution.

---

## 25.49 Partitioning vs indexing vs sharding

| Partitioning | Indexing | Sharding |
|---|---|---|
| Divides a dataset into sections | Creates lookup structures | Distributes data across independent nodes |
| Improves data organization | Improves suitable query access | Distributes storage and workload |
| May remain within one system | Additional index storage | Requires distributed coordination |
| Example: Partition by year | Index on case number | Distribute organizations across database nodes |

They solve different problems and can coexist in the same architecture.

---

## 25.50 CSV vs JSONL vs Parquet vs Avro

| Format | Best suited for |
|---|---|
| CSV | Simple tabular exchange |
| JSON | Flexible structured records |
| JSONL | Incremental record processing |
| Parquet | Column-oriented analytics |
| Avro | Schema-based record serialization and streaming |
| PDF | Original human-readable documents |
| HTML | Original web content |

For your judicial pipeline, a sensible approach is to preserve original PDFs and HTML while storing large analytical metadata datasets in Parquet and operational records in PostgreSQL.

---

## 25.51 What is the small-file problem?

Suppose you write one small Parquet file for each document.

```text
DOC101.parquet
DOC102.parquet
DOC103.parquet
...
DOC1000000.parquet
```

Query engines may spend substantial time listing and opening files instead of processing their contents.

A better analytical storage design often combines many records into reasonably sized Parquet files.

This process is commonly called **compaction**.

Original PDFs can remain separate objects because each PDF is independently retrieved. Analytical metadata has different access patterns and may benefit from consolidation.

---

# Part K: Workflow Orchestration

## 25.52 What is orchestration?

Orchestration coordinates multiple tasks, ensuring they execute according to their dependencies and operational requirements.

Suppose your pipeline consists of:

```text
Scrape Website
      ↓
Download Documents
      ↓
Normalize Metadata
      ↓
Deduplicate
      ↓
OCR
      ↓
LLM Extraction
      ↓
Store Results
```

OCR should not begin before its required document becomes available.

An orchestration system manages such dependencies, retries, scheduling, execution state and monitoring.

---

## 25.53 Scheduler vs orchestrator vs queue

| Component | Responsibility |
|---|---|
| Scheduler | Decide when work should start |
| Orchestrator | Coordinate workflow dependencies |
| Queue | Hold work awaiting execution |
| Worker | Execute the work |
| Database | Persist state and results |

### Example architecture

```text
CRON / AIRFLOW
       ↓
Start Daily Synchronization
       ↓
Discover New Documents
       ↓
SQS Job Queue
       ↓
ECS Workers
       ↓
Process Documents
       ↓
PostgreSQL / S3
```

A scheduler is not necessarily a queue, and a queue is not necessarily a workflow orchestrator.

---

## 25.54 What is Apache Airflow?

Apache Airflow is a workflow orchestration platform used to define, schedule and monitor data workflows.

It is particularly useful when a pipeline contains multiple stages with dependencies.

```text
Extract Sales
      ↓
Clean Sales
      ↓
Calculate KPIs
      ↓
Generate AI Insights
      ↓
Publish MIS Report
```

Airflow coordinates the execution of these stages.

It does not need to perform the heavy numerical computation or LLM processing itself; tasks can delegate those operations to appropriate external services.

---

## 25.55 What is a DAG?

DAG stands for **Directed Acyclic Graph**.

| Word | Meaning |
|---|---|
| Directed | Dependencies have a defined direction |
| Acyclic | Dependencies do not form cycles |
| Graph | Tasks are represented as connected nodes |

Example:

```text
        EXTRACT
           │
     ┌─────┴─────┐
     ↓           ↓
 CLEAN SALES   CLEAN HR
     │           │
     └─────┬─────┘
           ↓
     COMBINE DATA
           ↓
     GENERATE MIS
```

The two cleaning tasks may execute concurrently, but the combination stage must wait for both required tasks.

### Why can't DAGs contain cycles?

A dependency such as:

```text
Task A waits for Task B

Task B waits for Task A
```

would make execution ordering impossible.

Retries may repeat individual tasks, but they are managed by the orchestration system rather than creating cyclic task dependencies.

---

## 25.56 Basic Airflow DAG example

The following uses the Airflow 3-style public SDK imports.

```python
from datetime import datetime, timedelta, timezone

from airflow.sdk import dag, task


@dag(
    dag_id="daily_business_mis",
    schedule="0 1 * * *",
    start_date=datetime(
        2026, 1, 1,
        tzinfo=timezone.utc
    ),
    catchup=False,
    max_active_runs=1,
    default_args={
        "retries": 3,
        "retry_delay": timedelta(minutes=5)
    }
)
def daily_business_mis():

    @task
    def extract():
        return {
            "raw_data_path":
                "s3://example-bucket/raw/sales.csv"
        }

    @task
    def transform(extracted):
        return {
            "clean_data_path":
                "s3://example-bucket/clean/sales.parquet"
        }

    @task
    def generate_report(transformed):
        print(
            "Generate report from:",
            transformed["clean_data_path"]
        )

    generate_report(
        transform(
            extract()
        )
    )


daily_business_mis()
```

### Important parameters

| Parameter | Meaning |
|---|---|
| `dag_id` | Workflow identifier |
| `schedule` | Scheduling configuration |
| `start_date` | Scheduling starting boundary |
| `catchup` | Whether eligible missed intervals should be scheduled automatically |
| `max_active_runs` | Limits concurrent DAG runs |
| `retries` | Number of retry attempts after failure |
| `retry_delay` | Waiting period between retries |

This DAG demonstrates orchestration and dependency definition. The task functions contain placeholder operations rather than actual S3 transformations.

---

## 25.57 What is an Airflow data interval?

A data interval represents the period of data a workflow execution is intended to process.

For example, a daily report may run after December 10 ends and process:

```text
Start: December 10, 00:00

End: December 11, 00:00
```

A well-designed historical pipeline should use its assigned interval rather than always querying data relative to the current time.

Airflow scheduling distinguishes workflow execution timing from the logical data period associated with the run. [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/dag-run.html?trk=article-ssr-frontend-pulse_little-text-block\&utm_source=chatgpt.com)

This distinction is essential when rerunning historical reports.

---

## 25.58 What is backfilling?

Backfilling means running a pipeline for historical periods that were not previously processed or need to be reprocessed.

### Example

Your judicial database contains:

```text
2020 → Completed

2021 → Completed

2022 → Missing

2023 → Completed

2024 → Completed
```

Running the ingestion pipeline specifically for 2022 is a backfill.

Other backfill scenarios include introducing a new metadata field, correcting an extraction bug and rebuilding historical financial reports.

---

## 25.59 Catchup vs backfill vs retry

| Concept | Meaning |
|---|---|
| Retry | Repeat a failed task attempt |
| Rerun | Execute an existing workflow or task again |
| Catchup | Schedule eligible historical intervals missed by a scheduled workflow |
| Backfill | Explicitly process a selected historical date range |

Airflow provides mechanisms for both interval-based scheduling and historical backfill execution. [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/dag-run.html?utm_source=chatgpt.com)

---

## 25.60 What is XCom in Airflow?

XCom is a mechanism for exchanging small pieces of information between tasks.

For example:

```python
{
    "document_id": "DOC101",
    "s3_key": "raw/DOC101.pdf",
    "status": "downloaded"
}
```

Avoid transferring entire multi-gigabyte DataFrames or large document contents through task metadata.

Instead:

```text
Task A saves large dataset to S3
                 ↓
Task A passes S3 reference
                 ↓
Task B retrieves the dataset
```

This keeps orchestration metadata relatively lightweight.

---

## 25.61 Airflow vs Prefect vs Dagster vs Celery vs Cron

| Technology | Primary purpose |
|---|---|
| Cron | Simple time-based scheduling |
| Airflow | Scheduled data workflow orchestration |
| Prefect | Python-oriented workflow orchestration |
| Dagster | Data-asset-oriented orchestration |
| Celery | Distributed task execution |
| AWS Step Functions | Managed state-machine orchestration |
| AWS EventBridge | Event routing and scheduling |
| AWS SQS | Message queue |
| n8n | Integration and visual workflow automation |

### Which would you choose?

For a simple Singapore source synchronization job running once a day, Cron may be sufficient initially.

For a pipeline involving many sources, dependencies, historical backfills, retries and monitoring, an orchestration platform may be more suitable.

For millions of independently executable document-processing tasks, a durable queue with scalable workers may be preferable to representing every document as a separate orchestration task.

---

# Part L: Reliability and Fault Tolerance

## 25.62 What is checkpointing?

Checkpointing saves processing progress so that a pipeline can resume after interruption.

Suppose you need to process one million documents.

```text
Total records: 1,000,000

Successfully processed: 650,000

Server crashed.
```

Without checkpoints:

```text
Restart from document 1.
```

With checkpoints:

```text
Resume from the last durably committed progress.
```

### Example checkpoint record

```json
{
  "pipeline_id": "judicial_ingestion",
  "source": "high_court",
  "partition": "year=2025",
  "processed_count": 650000,
  "last_processed_cursor": "cursor-650000",
  "status": "interrupted"
}
```

For independently processed concurrent jobs, a single maximum processed ID may be unsafe because lower-ID jobs could still be incomplete.

Maintain per-job state or contiguous committed progress where appropriate.

---

## 25.63 What is idempotency in ETL?

A pipeline is idempotent when repeating the same logical operation does not produce unintended duplicate effects.

Suppose the daily pipeline loads:

```text
DOC101
DOC102
DOC103
```

If it runs again, the database should not contain six logical records.

### Example

```sql
CREATE UNIQUE INDEX unique_source_document
ON documents (
    source,
    source_document_id
);
```

Then:

```sql
INSERT INTO documents (
    source,
    source_document_id,
    content
)
VALUES (
    'source_a',
    'DOC101',
    'Document content'
)
ON CONFLICT (
    source,
    source_document_id
)
DO NOTHING;
```

This prevents repeated insertion of the same logical source record.

For documents that can change, use version-aware upsert rules rather than always ignoring conflicts.

---

## 25.64 Idempotency in LLM processing

Suppose you have already analyzed a judgment using:

```text
Document: DOC101

Content hash: HASH001

Prompt version: V3

Schema version: V2

Model configuration: M1
```

You can generate a processing identity from these values.

```python
import hashlib
import json


def processing_key(
    document_id,
    content_hash,
    prompt_version,
    schema_version,
    model_config
):

    payload = json.dumps(
        {
            "document_id": document_id,
            "content_hash": content_hash,
            "prompt_version": prompt_version,
            "schema_version": schema_version,
            "model_config": model_config
        },
        sort_keys=True
    )

    return hashlib.sha256(
        payload.encode("utf-8")
    ).hexdigest()
```

If the same processing identity has a valid completed result, the pipeline may reuse it.

If the document content or extraction configuration changes, the identity changes and the document becomes eligible for reprocessing.

Job claiming and uniqueness constraints are still needed to prevent multiple workers from executing the same expensive request simultaneously.

---

## 25.65 What is a Dead Letter Queue?

A Dead Letter Queue, or DLQ, holds messages that cannot be successfully processed through the normal retry policy.

```text
Main Queue
     ↓
Worker
     ↓
Processing Failed
     ↓
Retry
     ↓
Retry Limit Reached
     ↓
Dead Letter Queue
     ↓
Investigation / Correction / Replay
```

### Example failed message

```json
{
  "job_id": "JOB101",
  "document_id": "DOC101",
  "stage": "ocr",
  "attempt_count": 3,
  "error": "Unsupported PDF structure"
}
```

The DLQ prevents repeatedly failing messages from indefinitely consuming normal processing capacity.

After resolving the underlying issue, eligible messages can be replayed.

---

## 25.66 What is a poison message?

A poison message is a job that repeatedly fails because of its content or another persistent condition.

Examples include an unreadable PDF, permanently invalid metadata, unsupported file type or malformed job payload.

Retrying it indefinitely will not necessarily help.

A reliable pipeline classifies errors:

| Error | Handling |
|---|---|
| Network timeout | Retry with backoff |
| Provider rate limit | Delay and retry according to policy |
| Invalid schema | Quarantine or correct |
| Corrupted file | Investigate or reacquire |
| Authentication failure | Alert and resolve configuration |
| Unsupported document | Route to alternative processing or review |

---

## 25.67 What is visibility timeout in SQS?

When an SQS worker receives a message, the message normally becomes temporarily hidden from competing consumers.

If the worker successfully completes processing, it deletes the message.

If processing does not finish before the visibility timeout expires, the message may become available again.

```text
Receive Message
      ↓
Message Temporarily Hidden
      ↓
Process Document
      │
      ├── Success → Delete Message
      │
      └── Failure / Crash → Eligible for Redelivery
```

Standard SQS queues use at-least-once delivery, so duplicate processing remains possible even with visibility timeout configured. [AWS Documentation](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html?utm_source=chatgpt.com)

For long OCR or LLM tasks, workers may need to extend message visibility while processing remains active.

---

# Part M: AWS Data Engineering Architecture

## 25.68 Important AWS services

| AWS service | Responsibility |
|---|---|
| S3 | Store raw and processed documents |
| EC2 | Virtual server infrastructure |
| ECS | Run and manage containerized applications |
| ECR | Store container images |
| SQS | Queue processing jobs |
| RDS | Managed relational database |
| Lambda | Event-driven short-duration execution |
| EventBridge | Scheduling and event routing |
| Step Functions | Workflow coordination |
| Glue | Data integration and cataloging |
| Athena | SQL analytics over supported S3 datasets |
| Redshift | Analytical data warehouse |
| OpenSearch | Search and analytical indexing |
| CloudWatch | Logs, metrics and alerts |
| Bedrock | Managed foundation-model capabilities |

---

## 25.69 EC2 vs ECS vs Lambda

| EC2 | ECS | Lambda |
|---|---|---|
| Virtual machines | Container orchestration | Managed function execution |
| Greater server control | Container lifecycle management | Event-driven execution |
| Suitable for persistent workloads | Suitable for scalable worker services | Suitable for bounded event-handling jobs |
| Manage infrastructure and processes | Manage container configuration | Manage function code and configuration |

### Practical application

Your scraping servers may require persistent execution environments, browser dependencies and controlled concurrency.

ECS or EC2 may be suitable depending on those requirements.

Lightweight tasks such as processing object-storage notifications or submitting jobs may be suitable for Lambda.

---

## 25.70 Proposed architecture for judicial data ingestion

```text
             COURT / REGULATOR WEBSITES
                         ↓
               EVENTBRIDGE / SCHEDULER
                         ↓
                 SCRAPER SERVICE
                         ↓
                    RAW S3
                         ↓
             NORMALIZATION SERVICE
                         ↓
             ENTITY RESOLUTION / DEDUP
                         ↓
                     CLEAN S3
                         ↓
                       SQS
                         ↓
        ┌────────────────┼────────────────┐
        ↓                ↓                ↓
    ECS Worker 1     ECS Worker 2     ECS Worker 3
        │                │                │
        └────────────────┼────────────────┘
                         ↓
               OCR / LLM EXTRACTION
                         ↓
                VALIDATED RESULTS
                         ↓
              ┌──────────┴──────────┐
              ↓                     ↓
          PostgreSQL            OpenSearch
              │                     │
              └──────────┬──────────┘
                         ↓
                     LEGALOS
```

CloudWatch can monitor the AWS processing infrastructure, while application-level execution records support detailed business monitoring.

This is a proposed architecture based on your existing judicial and case-tracking requirements.

---

## 25.71 Separate scraper infrastructure from LegalOS

Your requirement is that scrapers run on a different server, while LegalOS manages the frontend and backend application experience.

A suitable separation would be:

```text
SCRAPER INFRASTRUCTURE
│
├── Source Discovery
├── Scheduled Scraping
├── Document Downloads
├── Metadata Extraction
├── Retry Mechanisms
└── Datahouse Synchronization

             ↓

       DATA ACCESS APIs

             ↓

LEGALOS INFRASTRUCTURE
│
├── Django / FastAPI Backend
├── User Authentication
├── Case Registration
├── Case Tracking
├── Notification Management
├── Dashboard
└── Next.js Frontend
```

### Why separate them?

Scraping workloads can consume substantial network, CPU and memory resources.

Separating them from user-facing infrastructure improves fault isolation and allows the two environments to scale independently.

A scraper failure should not necessarily make LegalOS unavailable.

---

# Part N: Practical Project — Incremental Business ETL Pipeline

This is a useful interview project because it demonstrates Python, SQL, automation, data validation, incremental loading and MIS reporting.

## 25.72 Problem statement

A company receives daily transaction data from an ERP system.

The application must:

- Load historical transactions initially.
- Process new and modified transactions incrementally.
- Validate transaction data.
- Update PostgreSQL without duplicate records.
- Calculate monthly business KPIs.
- Supply verified metrics to an AI reporting service.
- Track processing success and failures.

### Technology stack

| Component | Technology |
|---|---|
| Extraction | Python |
| Transformation | Pandas |
| Validation | Pydantic |
| Storage | PostgreSQL |
| Scheduling | Cron or Airflow |
| Reporting | Pandas and SQL |
| AI insights | LLM |
| Dashboard | Streamlit or Next.js |

---

## 25.73 Step 1: Define source data

```python
records = [
    {
        "transaction_id": "TXN001",
        "region": "West",
        "revenue": "2500000",
        "expenses": "1500000",
        "updated_at": "2026-10-01T10:00:00Z"
    },
    {
        "transaction_id": "TXN002",
        "region": "South",
        "revenue": "1500000",
        "expenses": "900000",
        "updated_at": "2026-10-01T11:00:00Z"
    }
]
```

This illustrative source contains structured transaction records.

In production, it could be replaced by an API, CSV file or database query.

---

## 25.74 Step 2: Validate the records

```python
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class Transaction(BaseModel):

    transaction_id: str = Field(
        min_length=1
    )

    region: str = Field(
        min_length=1
    )

    revenue: Decimal

    expenses: Decimal

    updated_at: datetime
```

```python
validated = []

for record in records:

    transaction = Transaction.model_validate(
        record
    )

    validated.append(transaction)
```

Using `Decimal` helps preserve decimal monetary representations.

Actual financial validation should also define currency, permitted negative adjustments and accounting precision.

---

## 25.75 Step 3: Define PostgreSQL tables

### Transactions table

```sql
CREATE TABLE transactions (

    transaction_id TEXT PRIMARY KEY,

    region TEXT NOT NULL,

    revenue NUMERIC(18, 2) NOT NULL,

    expenses NUMERIC(18, 2) NOT NULL,

    updated_at TIMESTAMPTZ NOT NULL

);
```

### Pipeline checkpoints

```sql
CREATE TABLE pipeline_checkpoints (

    pipeline_name TEXT PRIMARY KEY,

    last_successful_update TIMESTAMPTZ,

    last_processed_id TEXT,

    updated_at TIMESTAMPTZ NOT NULL
        DEFAULT CURRENT_TIMESTAMP

);
```

### Pipeline execution logs

```sql
CREATE TABLE pipeline_runs (

    run_id UUID PRIMARY KEY,

    pipeline_name TEXT NOT NULL,

    status TEXT NOT NULL,

    records_extracted INTEGER DEFAULT 0,

    records_loaded INTEGER DEFAULT 0,

    records_failed INTEGER DEFAULT 0,

    started_at TIMESTAMPTZ NOT NULL,

    completed_at TIMESTAMPTZ,

    error_message TEXT

);
```

The checkpoint tracks source progress, while the execution log records what happened during each run.

---

## 25.76 Step 4: Implement idempotent loading

Install PostgreSQL's Python driver:

```bash
pip install "psycopg[binary]"
```

```python
import psycopg


UPSERT_SQL = """
INSERT INTO transactions (

    transaction_id,
    region,
    revenue,
    expenses,
    updated_at

)
VALUES (%s, %s, %s, %s, %s)

ON CONFLICT (transaction_id)
DO UPDATE SET

    region = EXCLUDED.region,
    revenue = EXCLUDED.revenue,
    expenses = EXCLUDED.expenses,
    updated_at = EXCLUDED.updated_at

WHERE
    EXCLUDED.updated_at >
    transactions.updated_at;
"""
```

Load a bounded batch:

```python
def load_transactions(connection, transactions):

    values = [
        (
            item.transaction_id,
            item.region,
            item.revenue,
            item.expenses,
            item.updated_at
        )
        for item in transactions
    ]

    with connection.cursor() as cursor:

        cursor.executemany(
            UPSERT_SQL,
            values
        )
```

The function accepts a database connection so that loading and checkpoint updates can participate in the same transaction.

---

## 25.77 Step 5: Update checkpoints safely

```python
CHECKPOINT_SQL = """
INSERT INTO pipeline_checkpoints (
    pipeline_name,
    last_successful_update,
    last_processed_id
)
VALUES (%s, %s, %s)

ON CONFLICT (pipeline_name)
DO UPDATE SET
    last_successful_update =
        EXCLUDED.last_successful_update,
    last_processed_id =
        EXCLUDED.last_processed_id,
    updated_at = CURRENT_TIMESTAMP

WHERE (
    pipeline_checkpoints.last_successful_update,
    pipeline_checkpoints.last_processed_id
) < (
    EXCLUDED.last_successful_update,
    EXCLUDED.last_processed_id
);
"""
```

### Combine persistence and checkpointing

```python
import os


def persist_batch(transactions):

    if not transactions:
        return

    last_record = max(
        transactions,
        key=lambda item: (
            item.updated_at,
            item.transaction_id
        )
    )

    with psycopg.connect(
        os.environ["DATABASE_URL"]
    ) as connection:

        load_transactions(
            connection,
            transactions
        )

        with connection.cursor() as cursor:

            cursor.execute(
                CHECKPOINT_SQL,
                (
                    "business_transactions",
                    last_record.updated_at,
                    last_record.transaction_id
                )
            )
```

The connection context commits successful operations together or rolls them back when an exception escapes.

### Why is this important?

```text
Write Transactions
        ↓
Update Checkpoint
        ↓
Commit Both Together
```

If a database failure occurs before commit, both operations roll back.

This avoids advancing the checkpoint while the corresponding transaction data remains unsaved.

This simplified implementation assumes that the batch represents a complete, ordered section of the source and that rejected records are not silently skipped. Production deployments must also coordinate concurrent runs and handle late arrivals.

---

## 25.78 Step 6: Generate business KPIs

Once transactions are available in PostgreSQL, calculate business metrics using deterministic SQL.

```sql
SELECT

    region,

    SUM(revenue) AS total_revenue,

    SUM(expenses) AS total_expenses,

    SUM(revenue - expenses) AS total_profit,

    ROUND(

        SUM(revenue - expenses)
        / NULLIF(SUM(revenue), 0)
        * 100,

        2

    ) AS profit_margin

FROM transactions

GROUP BY region;
```

Expected output for the example dataset:

| Region | Revenue | Expenses | Profit | Margin |
|---|---:|---:|---:|---:|
| West | ₹25 lakh | ₹15 lakh | ₹10 lakh | 40% |
| South | ₹15 lakh | ₹9 lakh | ₹6 lakh | 40% |

The verified data can now be consumed by the reporting application.

For monthly reporting, add an actual transaction or accounting date field. The source modification timestamp should not automatically be treated as the transaction date.

---

## 25.79 Step 7: Integrate an LLM reporting service

```python
import json


def build_report_prompt(metrics):

    return f"""
    You are a business performance analyst.

    Analyze the supplied verified metrics.

    Rules:
    - Do not invent numerical values.
    - Distinguish facts from hypotheses.
    - Highlight meaningful observations.
    - Recommend further investigation
      when evidence is incomplete.

    Metrics:

    {json.dumps(metrics, default=str)}
    """
```

### Example structured metrics

```json
{
  "total_revenue": 4000000,
  "total_expenses": 2400000,
  "total_profit": 1600000,
  "profit_margin": 40
}
```

The LLM's responsibility is to explain the verified performance, not recalculate the authoritative accounting figures.

---

## 25.80 Step 8: Schedule the ETL pipeline

A simple Linux Cron example:

```bash
crontab -e
```

```cron
0 1 * * * /opt/etl/venv/bin/python /opt/etl/main.py >> /var/log/business_etl.log 2>&1
```

This schedules the command at 1 AM according to the applicable Cron timezone configuration.

To prevent overlapping executions on a single Linux server:

```cron
0 1 * * * flock -n /tmp/business_etl.lock /opt/etl/venv/bin/python /opt/etl/main.py >> /var/log/business_etl.log 2>&1
```

`flock` can prevent two cooperating executions on the same host from holding the same local lock simultaneously.

For distributed execution, use an appropriate shared coordination mechanism.

---

# Part O: Advanced Pipeline Reliability

## 25.81 What is the transactional outbox pattern?

Suppose your backend needs to:

1. Save a newly discovered document in PostgreSQL.
2. Publish a processing message to SQS.

What happens if PostgreSQL succeeds but publishing the SQS message fails?

The document exists in the database but never gets processed.

### Transactional outbox solution

```text
Database Transaction
         │
         ├── Insert Document
         ├── Insert Outbox Event
         └── Commit
                  ↓
            Outbox Publisher
                  ↓
                 SQS
                  ↓
             Processing Worker
```

The document record and outgoing event are saved in the same database transaction.

A separate publisher reliably reads unpublished outbox events and delivers them to the queue.

The consumer must still support idempotency because the same event may be published more than once.

---

## 25.82 What is a data contract?

A data contract defines the expected interface between a data producer and its consumers.

Example:

```yaml
dataset: judicial_metadata

version: 1

required_fields:
  - document_id
  - source_url
  - court_id
  - case_number

freshness_requirement:
  maximum_delay_hours: 24

uniqueness:
  - document_id
```

A data contract can specify schema, business meaning, required fields, ownership, freshness and compatibility expectations.

### Application to your scraper and LegalOS

The scraper service produces normalized case data.

LegalOS consumes it through an agreed API or dataset schema.

If the scraper changes a field from:

```text
case_number
```

to:

```text
registration_number
```

without maintaining compatibility, the consuming application may break.

Versioned data contracts help prevent such integration failures.

---

## 25.83 What is schema evolution?

Schema evolution means changing a dataset's structure over time while managing compatibility.

Suppose the existing schema is:

```json
{
  "document_id": "DOC101",
  "court_id": "COURT001"
}
```

A newer version introduces:

```json
{
  "document_id": "DOC101",
  "court_id": "COURT001",
  "source_url": "..."
}
```

Adding a nullable field may be relatively easy to accommodate.

Removing or renaming a required field, changing its meaning or introducing an incompatible dtype may break downstream applications.

### Schema evolution strategies

| Change | Typical approach |
|---|---|
| Add optional field | Maintain compatibility |
| Rename field | Introduce new field and deprecate old one |
| Change data type | Version and migrate |
| Add mandatory field | Backfill and update consumers |
| Remove field | Deprecate before removal |

---

## 25.84 What is the difference between event time and processing time?

Suppose a court hearing occurred on December 10.

Your scraper discovers it on December 11.

The processing pipeline saves it on December 12.

| Timestamp | Value |
|---|---|
| Event time | December 10 |
| Ingestion time | December 11 |
| Processing time | December 12 |

All three timestamps represent different concepts.

A hearing dashboard should normally group hearings according to the actual hearing date, while an ingestion monitoring dashboard may group records according to their processing time.

Confusing these timestamps can produce incorrect business reports.

---

# Part P: Data Pipeline Monitoring and Observability

## 25.85 What should you monitor?

A production ETL system needs both infrastructure monitoring and business-level data monitoring.

| Metric | Meaning |
|---|---|
| Throughput | Records processed per unit of time |
| Success rate | Proportion of successful records |
| Failure rate | Proportion of failed records |
| Queue depth | Number of waiting jobs |
| Queue age | How long jobs have been waiting |
| Pipeline duration | Time required to complete execution |
| Data freshness | How current the destination data is |
| Processing lag | Delay between source event and processing |
| Duplicate rate | Proportion of redundant records |
| Schema failure rate | Records failing validation |
| Cost per record | Average processing expenditure |
| CPU and memory | Infrastructure utilization |

---

## 25.86 SLA vs SLO vs SLI

| Term | Full form | Meaning |
|---|---|---|
| SLI | Service Level Indicator | Measured service performance |
| SLO | Service Level Objective | Desired performance target |
| SLA | Service Level Agreement | Agreed service commitment |

### Example

For a case-tracking synchronization system:

```text
SLI:
Percentage of eligible case updates synchronized
within 24 hours.

SLO:
99% of eligible updates synchronized
within 24 hours.

SLA:
Contractually agreed synchronization commitment,
if applicable.
```

The SLI is what you measure. The SLO is the target. The SLA is the agreed commitment.

---

## 25.87 Practical monitoring dashboard

Suppose your daily ingestion pipeline produces these results.

| Metric | Value |
|---|---:|
| Documents discovered | 10,000 |
| Confirmed redundant records | 1,000 |
| Unique documents to process | 9,000 |
| Successfully processed | 8,700 |
| Failed documents | 300 |
| Total processing cost | ₹4,350 |

Processing success rate:

\[
\frac{8700}{9000}\times100=96.67\%
\]

Failure rate:

\[
\frac{300}{9000}\times100=3.33\%
\]

Redundant record rate:

\[
\frac{1000}{10000}\times100=10\%
\]

Cost per successful document:

\[
\frac{4350}{8700}=₹0.50
\]

These verified metrics could be passed to an LLM to generate an operational summary identifying processing failures, unusual costs and areas requiring investigation.

---

# Part Q: Scenario-Based Interview Questions

## Scenario 1: Process five million judicial documents efficiently

**Interviewer:** How would you build an automated data pipeline for five million PDFs?

**Suggested answer:**

I would separate source discovery, downloading, metadata normalization, deduplication, OCR, LLM extraction and persistence into independent processing stages.

Raw documents would be preserved in object storage. After normalization and canonical selection, unique documents would enter a durable processing queue.

Scalable workers would perform extraction with controlled concurrency and provider rate limits.

I would implement persistent job states, idempotent writes, checkpoints, retries, data lineage and monitoring to ensure the pipeline is recoverable and auditable.

---

## Scenario 2: Synchronize a public website every day

I would perform an initial historical load followed by scheduled incremental synchronization.

Where the source provides stable document identifiers or modification timestamps, I would use them to identify new and changed records.

Where reliable change indicators are unavailable, I would use source manifests, pagination, checksums, lookback windows and periodic reconciliation.

The pipeline would update the datahouse using idempotent operations rather than repeatedly inserting duplicate records.

---

## Scenario 3: Your ETL pipeline crashed after processing 70% of the dataset

I would resume from durable checkpoints or recover unfinished job states rather than restarting the entire workload.

Successful records would be identified through persistent processing identities and uniqueness constraints.

I would retry only unfinished or appropriately classified failed jobs.

---

## Scenario 4: Your scraper produces the same documents every day

I would maintain stable source identifiers and content hashes to distinguish newly discovered documents from previously processed records.

If an existing document has not changed, unnecessary OCR and LLM processing can be skipped.

If its content changes, I would create or update the appropriate document version and trigger selective reprocessing.

---

## Scenario 5: Your source API sends updates out of order

I would maintain an authoritative source version or modification timestamp and apply conditional upserts.

An older event should not overwrite a newer state.

I would separately preserve historical events when required and monitor late-arriving updates.

---

## Scenario 6: Airflow or Cron starts the same pipeline twice

I would prevent unnecessary overlap using scheduler-level concurrency controls or appropriate locking.

However, I would also design persistence operations to be idempotent because preventing every duplicate execution cannot always be guaranteed.

---

## Scenario 7: PostgreSQL is updated but OpenSearch is not

I would treat PostgreSQL or the selected authoritative data store as the source of truth.

Search indexing would be handled through a recoverable synchronization mechanism, such as an outbox-driven event or persistent indexing job.

Failed indexing operations would be retried independently, with periodic reconciliation between the database and search index.

---

## Scenario 8: Management wants historical monthly reports

I would build a pipeline that processes explicit reporting intervals rather than always using the current date.

This would support historical backfills, reproducible report generation and corrections to earlier datasets.

I would version the underlying transformations and report definitions to maintain traceability.

---

## Scenario 9: Would you choose ETL or ELT?

I would choose based on transformation requirements and infrastructure.

For structured business data, loading raw information into an analytical platform and transforming it using SQL may be efficient.

For unstructured legal documents requiring OCR, LLM extraction and validation, separate transformation services may be necessary.

A hybrid architecture would often be appropriate.

---

## Scenario 10: Your LLM extraction pipeline is too expensive

I would investigate duplicate processing, unnecessary document content, repeated retries and inappropriate model selection.

I would introduce preprocessing deduplication, content-based processing identities, selective reprocessing and batch inference where suitable.

I would measure cost per successful extraction while ensuring that optimization does not compromise extraction accuracy.

---

# Part R: Important Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is ETL?** | Extract, Transform and Load: transform data before loading it into the target system. |
| **2. What is ELT?** | Extract, Load and Transform: load raw data first and transform it within the target analytical environment. |
| **3. What is a data pipeline?** | A sequence of operations that moves and processes information between systems. |
| **4. What is batch processing?** | Processing grouped records as a workload. |
| **5. What is stream processing?** | Processing continuously arriving events. |
| **6. What is micro-batch processing?** | Processing small batches at frequent intervals. |
| **7. What is full loading?** | Loading the complete dataset during execution. |
| **8. What is incremental loading?** | Loading only new or modified records. |
| **9. What is a watermark?** | A value tracking processing progress or, in stream processing, event-time progress. |
| **10. What is CDC?** | Change Data Capture, a mechanism for identifying and delivering source data changes. |
| **11. What is WAL?** | PostgreSQL's Write-Ahead Log used for recording database changes and supporting recovery and replication. |
| **12. What is LSN?** | A Log Sequence Number representing a position in WAL. |
| **13. What is upsert?** | Insert a new record or update an existing matching record. |
| **14. What is OLTP?** | Systems optimized for operational transactions. |
| **15. What is OLAP?** | Systems optimized for analytical workloads. |
| **16. What is a data warehouse?** | A centralized analytical data store for reporting and historical analysis. |
| **17. What is a data lake?** | Flexible storage for large volumes of raw and processed information. |
| **18. What is a lakehouse?** | An architecture combining lake storage with warehouse-like management and analytics. |
| **19. What is a data mart?** | A focused analytical dataset for a specific business area. |
| **20. What is medallion architecture?** | Organizing data into Bronze, Silver and Gold quality layers. |
| **21. What is a fact table?** | A table storing business events or measurements at a defined grain. |
| **22. What is a dimension table?** | A table storing descriptive attributes used in analysis. |
| **23. What is a star schema?** | A central fact table connected to descriptive dimension tables. |
| **24. What is a snowflake schema?** | A dimensional model with more normalized dimension relationships. |
| **25. What is data grain?** | The definition of what one dataset row represents. |
| **26. What is SCD Type 1?** | Overwrite an existing dimension value. |
| **27. What is SCD Type 2?** | Maintain historical dimension versions using additional rows. |
| **28. What is partitioning?** | Dividing datasets into smaller logical or physical sections. |
| **29. What is partition pruning?** | Avoiding partitions irrelevant to a query. |
| **30. What is compaction?** | Consolidating small files or storage fragments into more efficient representations. |
| **31. What is Airflow?** | A platform for defining, scheduling and monitoring workflows. |
| **32. What is a DAG?** | A Directed Acyclic Graph representing task dependencies. |
| **33. What is backfilling?** | Processing historical data intervals. |
| **34. What is checkpointing?** | Persisting processing progress for recovery. |
| **35. What is idempotency?** | Repeating logical operations without unintended duplicate effects. |
| **36. What is a DLQ?** | A queue containing messages that could not be successfully processed under the configured policy. |
| **37. What is a poison message?** | A message that repeatedly fails because of a persistent problem. |
| **38. What is visibility timeout?** | The period during which a received queue message is temporarily hidden from competing consumers. |
| **39. What is ECS?** | AWS container orchestration infrastructure. |
| **40. What is SQS?** | AWS-managed message queuing service. |
| **41. What is data lineage?** | Tracking where data originates and how it changes. |
| **42. What is a data contract?** | An agreed specification governing data exchanged between systems. |
| **43. What is schema evolution?** | Managing changes to dataset structures over time. |
| **44. What is a transactional outbox?** | Persisting business changes and outgoing events atomically for reliable event publication. |
| **45. What is data freshness?** | How recently the available data reflects its source. |
| **46. What is data reconciliation?** | Comparing source and destination information to identify inconsistencies. |
| **47. What is event time?** | The time at which the represented event occurred. |
| **48. What is processing time?** | The time at which a pipeline processes an event or record. |
| **49. What is pipeline observability?** | Understanding pipeline behavior through logs, metrics, traces and execution state. |
| **50. How can AI be integrated into ETL?** | Use AI for semantic extraction, classification and interpretation, supported by deterministic validation and reliable persistence. |

---

# Part S: Relating This Topic to Your Professional Experience

Your existing legal technology work and proposed datahouse architecture cover many important data engineering concepts.

| Your project or feature | Relevant engineering concept |
|---|---|
| Supreme Court historical datasets | Initial full loading |
| High Court historical datasets | Partitioned data ingestion |
| Singapore data scraper | Incremental loading |
| Scheduled scraping cron | Workflow scheduling |
| Separate scraper server | Workload isolation |
| Raw S3 bucket | Bronze layer |
| Clean S3 bucket | Silver layer |
| Court and judge master data | Dimension tables and MDM |
| Metadata normalization | Transformation |
| Document UUID assignment | Stable identity management |
| Source-to-canonical mapping | Data lineage |
| Preprocessing deduplication | Data quality and cost optimization |
| OCR pipeline | Unstructured data transformation |
| Nemotron extraction | AI-powered ETL |
| JSON error fixing | Validation and recovery |
| SQS case-processing architecture | Distributed job delivery |
| ECS workers | Scalable execution |
| RDS PostgreSQL | Structured data persistence |
| OpenSearch indexing | Search-oriented data projection |
| Redis Streams | Event-driven data processing |
| LLM usage dashboard | Analytical data aggregation |
| Case status updates | Incremental synchronization |
| Batch processing | High-throughput execution |
| Document-processing monitoring | Pipeline observability |

## How to explain your experience during the interview

> I have worked on AI-powered legal technology applications and large-scale judicial data processing requirements involving multiple data sources, structured metadata and unstructured documents.
>
> My proposed data engineering architecture preserves original source documents in object storage, normalizes metadata, resolves entities using master data, identifies duplicate documents and selects canonical records.
>
> Unique documents can then undergo OCR and LLM-based structured extraction, followed by schema validation and persistence into appropriate downstream systems such as PostgreSQL and OpenSearch.
>
> For continuous synchronization, I would implement incremental loading, scheduled execution, durable job tracking, idempotent processing, retries and monitoring.
>
> I also understand how the resulting datasets can support automated MIS reporting, administrative dashboards and AI-powered business insights.

When presenting this experience, distinguish completed implementations from architectural components that are still planned or under development.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| ETL | Transform before target loading |
| ELT | Load before target transformation |
| Batch | Process records in groups |
| Streaming | Process continuous events |
| Full load | Process everything |
| Incremental load | Process changes |
| Watermark | Track progress |
| CDC | Capture source changes |
| WAL | Database change log |
| LSN | Log position |
| Upsert | Insert or update |
| Checkpoint | Resume interrupted processing |
| Idempotency | Prevent unintended duplicate effects |
| OLTP | Operational transactions |
| OLAP | Analytical queries |
| Data lake | Flexible raw storage |
| Data warehouse | Analytical data storage |
| Lakehouse | Lake and warehouse capabilities |
| Bronze | Raw information |
| Silver | Clean and validated information |
| Gold | Business-ready information |
| Fact table | Measurements and events |
| Dimension table | Descriptive attributes |
| Star schema | Fact surrounded by dimensions |
| SCD Type 1 | Overwrite |
| SCD Type 2 | Preserve version history |
| Partitioning | Divide datasets |
| Compaction | Consolidate small files |
| Airflow | Workflow orchestration |
| DAG | Task dependency graph |
| Backfill | Process historical periods |
| SQS | Message queue |
| DLQ | Persist failed messages for recovery |
| ECS | Container orchestration |
| Outbox | Reliable event publication |
| Data contract | Agreed data interface |
| Schema evolution | Manage structural changes |
| Observability | Understand pipeline execution |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| ETL vs ELT | Very High |
| Full vs incremental loading | Very High |
| Watermarks and checkpoints | Very High |
| Batch vs streaming | Very High |
| CDC fundamentals | Very High |
| Idempotency and upserts | Very High |
| Data warehouse vs data lake | Very High |
| Medallion architecture | Very High |
| Airflow and DAGs | Very High |
| Cron vs orchestration | Very High |
| Backfilling | Very High |
| AWS S3, SQS, ECS and RDS | Very High |
| Retry and DLQ mechanisms | Very High |
| Large-scale AI processing pipelines | Very High |
| Pipeline monitoring | Very High |
| Fact and dimension tables | High |
| Star schema | High |
| SCD Type 2 | High |
| Data partitioning | High |
| Transactional outbox | High |
| Schema evolution | High |
| Data contracts | High |
| PostgreSQL WAL and LSN | Medium to High |
| Advanced lakehouse technologies | Medium |

The code examples in this lesson are educational and have not been independently executed here. Infrastructure choices, financial costs, schedules and processing configurations are illustrative rather than measured production results.

---

# The Most Important Takeaway

For a production AI data engineering pipeline, remember the following architecture:

```text
EXTRACT
    → Collect data from original sources

PRESERVE
    → Retain raw information and provenance

NORMALIZE
    → Convert information into a common schema

DEDUPLICATE
    → Prevent redundant processing

TRANSFORM
    → Prepare structured and analytical data

AI PROCESSING
    → Extract semantic information

VALIDATE
    → Verify schemas, rules and evidence

LOAD
    → Persist reliable results

ORCHESTRATE
    → Coordinate scheduled and dependent tasks

MONITOR
    → Track quality, failures, performance and cost

RECOVER
    → Resume unfinished work safely
```

**A strong AI Engineer should be capable of building a complete, reliable data pipeline around an AI model—not merely writing code that calls an LLM API.**

---

# Preparation Progress: 25/48 Topics (52.08%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 8/17 | 47.06% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **25/48** | **52.08%** |

`██████████░░░░░░░░░░` **52.08%**

---

# Next: Topic 26 — Web Scraping and Automated Data Extraction

This will be particularly relevant to your experience with court websites, RBI press releases, Singapore data sources and judicial document collection.

| Upcoming concept | What you will learn |
|---|---|
| Web scraping | Extracting website information |
| Web crawling | Discovering and navigating pages |
| HTTP fundamentals | Requests, responses and status codes |
| HTML and DOM | Understanding webpage structure |
| Requests | Synchronous HTTP extraction |
| HTTPX | Asynchronous HTTP extraction |
| BeautifulSoup | HTML parsing |
| CSS selectors | Selecting webpage elements |
| XPath | Structured element selection |
| Scrapy | Scalable scraping framework |
| Selenium | Browser automation |
| Playwright | Browser-based data extraction |
| Static vs dynamic websites | Choosing an extraction strategy |
| API discovery | Understanding authorized data interfaces |
| Pagination | Collecting multiple pages |
| Sessions and cookies | Maintaining permitted session state |
| Rate limiting | Responsible request management |
| CAPTCHA | Understanding access restrictions |
| Robots.txt | Crawler directives |
| PDF downloads | Automated document collection |
| Incremental scraping | Discovering new and modified information |
| Concurrent scraping | Thread pools and asyncio |
| Scraper monitoring | Detecting extraction failures |
| AI-powered extraction | Structured semantic data extraction |
| Production architecture | Building recoverable scraper services |
| Practical project | Automated judicial data collection pipeline |

The next topic will help you explain how to design **scalable, reliable and responsible web scraping systems that continuously update a centralized datahouse.**
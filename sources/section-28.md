# Topic 28: SQL, PostgreSQL and Database Management

SQL is one of the **most important technical skills for your AI Engineer interview**, particularly because the job involves Python development, data analysis, automated MIS reporting and business dashboards.

Your existing experience with PostgreSQL, Django ORM, SQLAlchemy, RDS, judicial metadata and LLM usage tracking also gives you several practical examples to discuss during the interview.

In this topic, we will cover SQL fundamentals, advanced analytical queries, database internals, performance optimization and AI-powered database applications.

# Part A: Database Fundamentals

## 28.1 What is a database?

A database is an organized collection of information that can be stored, retrieved, updated and managed efficiently.

Imagine an organization maintaining information about employees, customers, transactions, expenses and departments.

Instead of maintaining hundreds of independent Excel files, it can store this information in a centralized database.

```text
Application
     ↓
Database Management System
     ↓
Stored Data
```

## 28.2 What is DBMS?

DBMS stands for **Database Management System**.

It is software that allows applications to manage databases.

Its responsibilities include data storage, retrieval, security, concurrent access, backup, recovery and integrity management.

## 28.3 What is RDBMS?

RDBMS stands for **Relational Database Management System**.

It organizes information into tables containing rows and columns and supports relationships between tables.

### Example: Employee table

| employee_id | name | department_id |
|---:|---|---:|
| 101 | Amit | 1 |
| 102 | Neha | 2 |
| 103 | Priya | 1 |

### Department table

| department_id | department_name |
|---:|---|
| 1 | IT |
| 2 | Finance |

The `department_id` creates a relationship between the tables.

Examples of relational database systems include PostgreSQL, MySQL, Oracle Database, SQLite and Microsoft SQL Server.

---

## 28.4 SQL vs NoSQL

| SQL databases | NoSQL databases |
|---|---|
| Primarily relational data models | Multiple nonrelational data models |
| Usually explicitly defined schemas | Often more flexible schemas |
| Tables and relationships | Documents, key-value pairs, graphs or wide columns |
| SQL query language | Database-specific query interfaces |
| Strong support for relational joins | Relationship capabilities vary |
| PostgreSQL, MySQL | MongoDB, Redis, Cassandra, Neo4j |

NoSQL databases can also support transactions and strong consistency. These properties depend on the particular database rather than whether it uses SQL.

### When should you use each?

| Requirement | Suitable database |
|---|---|
| Subscription and billing management | PostgreSQL |
| Employee information | PostgreSQL |
| Contract management | PostgreSQL |
| Flexible JSON documents | PostgreSQL JSONB or MongoDB |
| Temporary session caching | Redis |
| Live processing events | Redis Streams |
| Full-text legal search | OpenSearch |
| Vector similarity search | PostgreSQL with pgvector or vector-search engine |
| Knowledge graph relationships | Neo4j or another graph database |

A production AI application can use multiple storage technologies for different responsibilities. This is known as **polyglot persistence**.

---

## 28.5 What is PostgreSQL?

PostgreSQL is an open-source object-relational database management system.

Important capabilities include relational transactions, complex SQL queries, indexing, JSONB, extensibility, full-text search, concurrency management and replication.

With extensions such as pgvector, PostgreSQL can also support embedding storage and vector similarity search.

### Why PostgreSQL is useful for AI applications

```text
PostgreSQL
│
├── User and organization information
├── Document metadata
├── AI conversation history
├── Model usage records
├── Processing job status
├── Structured LLM output
├── Embedding vectors
└── Business analytics
```

You do not necessarily need a separate database for every AI feature.

---

# Part B: SQL Command Categories

## 28.6 What is SQL?

SQL stands for **Structured Query Language**.

It is used to define, retrieve, manipulate and control information in relational databases.

SQL is predominantly declarative.

Instead of specifying exactly how the database should search every row, you describe the result you want.

```sql
SELECT name
FROM employees
WHERE salary > 50000;
```

The database determines an appropriate execution strategy.

---

## 28.7 DDL, DML, DQL, DCL and TCL

| Category | Full form | Common commands |
|---|---|---|
| DDL | Data Definition Language | CREATE, ALTER, DROP, TRUNCATE |
| DML | Data Manipulation Language | INSERT, UPDATE, DELETE |
| DQL | Data Query Language | SELECT |
| DCL | Data Control Language | GRANT, REVOKE |
| TCL | Transaction Control Language | COMMIT, ROLLBACK, SAVEPOINT |

These categories are common teaching classifications; terminology can differ between SQL references.

### DDL example

```sql
CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    salary NUMERIC(12, 2)
);
```

### DML example

```sql
INSERT INTO employees
VALUES (101, 'Amit', 50000);
```

```sql
UPDATE employees
SET salary = 60000
WHERE employee_id = 101;
```

### DQL example

```sql
SELECT * FROM employees;
```

### DCL example

```sql
GRANT SELECT ON employees TO analyst;
```

### TCL example

```sql
BEGIN;

UPDATE employees
SET salary = 70000
WHERE employee_id = 101;

ROLLBACK;
```

The update is undone when the transaction is rolled back.

---

## 28.8 DELETE vs TRUNCATE vs DROP

| DELETE | TRUNCATE | DROP |
|---|---|---|
| Removes selected or all rows | Removes all rows | Removes the database object |
| Supports WHERE | Does not support WHERE | Does not support WHERE |
| Table remains | Table remains | Table no longer exists |
| Row-level deletion behavior | Bulk table-emptying operation | Schema modification |

```sql
DELETE FROM employees
WHERE employee_id = 101;
```

```sql
TRUNCATE TABLE employees;
```

```sql
DROP TABLE employees;
```

### Tricky interview question

Can TRUNCATE be rolled back?

**Yes, in PostgreSQL, TRUNCATE is transactional and can be rolled back before commit.**

Do not assume the transaction behavior of DDL operations is identical across all database systems.

---

# Part C: Data Types, Keys and Constraints

## 28.9 Important PostgreSQL data types

| Data type | Example use |
|---|---|
| INTEGER | Number of documents |
| BIGINT | Large token counts |
| NUMERIC | Monetary amounts |
| REAL | Approximate numerical values |
| DOUBLE PRECISION | Higher-precision floating-point values |
| VARCHAR | Bounded strings |
| TEXT | Document content |
| BOOLEAN | Active/inactive status |
| DATE | Judgment date |
| TIMESTAMP | Local date and time |
| TIMESTAMPTZ | Timestamp representing an instant |
| UUID | Session and document identifiers |
| JSONB | Structured extraction results |
| BYTEA | Binary data |
| ARRAY | Collections of compatible values |

### NUMERIC vs floating point

For financial information, prefer an appropriate exact decimal type.

```sql
salary NUMERIC(12, 2)
```

For approximate scientific measurements, embeddings and statistical calculations, floating-point types may be appropriate.

### TIMESTAMP vs TIMESTAMPTZ

`TIMESTAMP` stores date and time without timezone information.

`TIMESTAMPTZ` represents an instant and displays it according to the configured timezone. It does not preserve the original timezone name.

For an application operating across multiple countries, `TIMESTAMPTZ` is generally appropriate for events such as request creation and processing completion.

---

## 28.10 Types of database keys

| Key | Meaning |
|---|---|
| Primary key | Selected unique identifier for a row |
| Foreign key | Reference to a key in a related table |
| Candidate key | Minimal set of columns capable of uniquely identifying a row |
| Super key | Any set of columns capable of uniquely identifying a row |
| Alternate key | Candidate key not selected as primary key |
| Composite key | Key consisting of multiple columns |
| Natural key | Identifier originating from business information |
| Surrogate key | Artificial identifier generated for database usage |

### Example

```sql
CREATE TABLE documents (
    id UUID PRIMARY KEY,
    source TEXT NOT NULL,
    source_document_id TEXT NOT NULL,
    UNIQUE (source, source_document_id)
);
```

Here, `id` is a surrogate primary key.

The combination of `source` and `source_document_id` is a composite business key.

This is particularly useful for preventing duplicate judicial source records.

---

## 28.11 Primary key vs unique key

| Primary key | UNIQUE constraint |
|---|---|
| One primary key constraint per table | Multiple UNIQUE constraints allowed |
| Cannot contain NULL values | PostgreSQL ordinarily permits multiple NULL values |
| Identifies a row | Enforces uniqueness |
| Can contain multiple columns | Can contain multiple columns |

A primary key can be a composite key.

```sql
PRIMARY KEY (organization_id, user_id)
```

---

## 28.12 Foreign keys

A foreign key maintains referential integrity between related tables.

```sql
CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
```

```sql
CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER
        REFERENCES departments(department_id)
);
```

You cannot ordinarily assign an employee to a nonexistent department.

### Foreign key deletion behavior

| Action | Behavior |
|---|---|
| CASCADE | Delete or update related referencing records as applicable |
| SET NULL | Set referencing field to NULL |
| SET DEFAULT | Apply the configured default |
| RESTRICT | Prevent conflicting operation |
| NO ACTION | Require the constraint to be satisfied at its applicable checking time |

Be careful with `ON DELETE CASCADE` in legal applications. Deleting an organization or matter could otherwise remove associated records unintentionally.

---

## 28.13 Database constraints

```sql
CREATE TABLE transactions (

    transaction_id UUID PRIMARY KEY,

    invoice_number TEXT UNIQUE,

    revenue NUMERIC(18, 2) NOT NULL,

    currency CHAR(3) NOT NULL DEFAULT 'INR',

    status TEXT CHECK (
        status IN (
            'pending',
            'completed',
            'failed'
        )
    )
);
```

| Constraint | Purpose |
|---|---|
| PRIMARY KEY | Unique row identity |
| FOREIGN KEY | Referential integrity |
| UNIQUE | Prevent duplicate values |
| NOT NULL | Require a value |
| CHECK | Enforce a specified condition |
| DEFAULT | Supply a default when omitted |

Technically, `DEFAULT` provides a value rather than validating one.

**Database constraints protect data integrity even if application-level validation fails.**

---

# Part D: Database Normalization

## 28.14 What is database normalization?

Database normalization organizes relational data to reduce unnecessary duplication and avoid inconsistent updates.

Consider:

| Employee ID | Employee | Department | Department manager |
|---|---|---|---|
| 101 | Amit | IT | Rajesh |
| 102 | Neha | IT | Rajesh |
| 103 | Priya | Finance | Kavita |

The IT department manager is repeated in multiple rows.

If the IT manager changes, every relevant row must be updated.

A normalized design separates employee and department information.

```text
Employees
    ↓ department_id
Departments
```

---

## 28.15 Database anomalies

| Anomaly | Example |
|---|---|
| Insertion anomaly | Cannot create a department until an employee exists |
| Update anomaly | Manager information must be changed in multiple rows |
| Deletion anomaly | Deleting the last employee also removes department information |

Normalization helps reduce these problems.

---

## 28.16 First Normal Form — 1NF

In the conventional relational design interpretation, values should be atomic for their intended domain, without repeating groups of fields.

### Before

| Employee ID | Name | Skills |
|---|---|---|
| 101 | Amit | Python, SQL, AWS |

### After

| Employee ID | Skill |
|---|---|
| 101 | Python |
| 101 | SQL |
| 101 | AWS |

This representation makes individual skills easier to query, constrain and relate to other information.

PostgreSQL also supports arrays and JSONB, which can be appropriate when the application intentionally treats collections as a single attribute.

---

## 28.17 Second Normal Form — 2NF

A table must satisfy 1NF, and non-prime attributes must not depend on only part of a candidate key.

Consider:

| Student ID | Course ID | Student name | Course name | Marks |
|---|---|---|---|---:|
| 1 | C1 | Amit | Python | 80 |
| 1 | C2 | Amit | SQL | 90 |

Composite key:

```text
(student_id, course_id)
```

Student name depends only on `student_id`.

Course name depends only on `course_id`.

Marks depend on both.

The normalized solution is:

```text
Students(student_id, student_name)

Courses(course_id, course_name)

Results(student_id, course_id, marks)
```

---

## 28.18 Third Normal Form — 3NF

In the usual introductory formulation, a table should satisfy 2NF and avoid transitive dependencies of non-key attributes on candidate keys.

Example:

```text
employee_id → department_id → department_name
```

Instead of storing department names repeatedly in the employee table, move department information into a separate table.

```text
Employees(employee_id, name, department_id)

Departments(department_id, department_name)
```

---

## 28.19 What is BCNF?

BCNF stands for **Boyce-Codd Normal Form**.

For every nontrivial functional dependency, the determinant must be a super key.

BCNF is stricter than 3NF and addresses certain dependency problems that can remain in a 3NF design.

### Normalization comparison

| Normal form | Main objective |
|---|---|
| 1NF | Atomic values and elimination of repeating groups |
| 2NF | Eliminate partial dependencies |
| 3NF | Eliminate inappropriate transitive dependencies |
| BCNF | Ensure every nontrivial determinant is a super key |

For most application-development interviews, understanding the first three normal forms with examples is especially important.

---

## 28.20 What is denormalization?

Denormalization intentionally introduces selected redundancy to simplify or accelerate read operations.

For example, instead of calculating daily LLM usage from millions of request records every time a dashboard loads, maintain a summarized table.

```text
llm_request_logs
       ↓
daily_llm_usage_summary
       ↓
Dashboard
```

| Normalization | Denormalization |
|---|---|
| Reduces duplication | Intentionally introduces selected redundancy |
| Improves update consistency | Can improve analytical read performance |
| Often requires more joins | Can simplify queries |
| Suitable for operational data | Useful for reporting and search projections |

For your application, normalized PostgreSQL records can remain authoritative, while OpenSearch and analytical summary tables contain denormalized representations.

---

# Part E: SQL Queries and Filtering

Throughout the following examples, we will use this employee dataset.

```sql
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT,
    salary NUMERIC(12, 2),
    joining_date DATE
);
```

```sql
INSERT INTO employees VALUES
(101, 'Amit', 'IT', 50000, '2023-01-10'),
(102, 'Neha', 'IT', 80000, '2022-03-15'),
(103, 'Priya', 'HR', 60000, '2024-02-20'),
(104, 'Rahul', 'Finance', 70000, '2023-06-01'),
(105, 'Sneha', 'IT', 80000, '2021-08-12'),
(106, 'Karan', 'HR', 40000, '2025-01-15');
```

| Employee ID | Name | Department | Salary |
|---:|---|---|---:|
| 101 | Amit | IT | 50,000 |
| 102 | Neha | IT | 80,000 |
| 103 | Priya | HR | 60,000 |
| 104 | Rahul | Finance | 70,000 |
| 105 | Sneha | IT | 80,000 |
| 106 | Karan | HR | 40,000 |

## 28.21 SELECT, WHERE and DISTINCT

Retrieve selected columns:

```sql
SELECT name, salary
FROM employees;
```

Filter records:

```sql
SELECT *
FROM employees
WHERE salary > 60000;
```

Retrieve unique departments:

```sql
SELECT DISTINCT department
FROM employees;
```

Result:

```text
IT
HR
Finance
```

Without an `ORDER BY`, SQL does not guarantee the output order.

---

## 28.22 SQL filtering operators

| Operator | Purpose |
|---|---|
| `=` | Equality |
| `<>` or `!=` | Inequality |
| `>` | Greater than |
| `<` | Less than |
| `BETWEEN` | Inclusive range |
| `IN` | Match values in a collection |
| `LIKE` | Pattern matching |
| `ILIKE` | Case-insensitive pattern matching in PostgreSQL |
| `IS NULL` | Check missing values |
| `EXISTS` | Check whether a subquery returns rows |

Examples:

```sql
SELECT *
FROM employees
WHERE salary BETWEEN 50000 AND 80000;
```

```sql
SELECT *
FROM employees
WHERE department IN ('IT', 'Finance');
```

```sql
SELECT *
FROM employees
WHERE name ILIKE 'a%';
```

### LIKE wildcards

| Wildcard | Meaning |
|---|---|
| `%` | Zero or more characters |
| `_` | Exactly one character |

```sql
WHERE name LIKE 'A%'
```

Names starting with A.

```sql
WHERE name LIKE '%a'
```

Names ending with a.

```sql
WHERE name LIKE '%mit%'
```

Names containing mit.

---

## 28.23 Handling NULL values

NULL represents missing or unknown information.

The following is incorrect:

```sql
SELECT *
FROM employees
WHERE salary = NULL;
```

Correct:

```sql
SELECT *
FROM employees
WHERE salary IS NULL;
```

To retrieve non-missing values:

```sql
WHERE salary IS NOT NULL
```

### COALESCE

`COALESCE()` returns the first non-NULL argument.

```sql
SELECT
    name,
    COALESCE(salary, 0) AS salary
FROM employees;
```

Do not automatically replace unknown financial information with zero unless that is the intended business rule.

### NULLIF

Returns NULL if two expressions are equal.

```sql
SELECT
    profit / NULLIF(revenue, 0) * 100
    AS profit_margin
FROM sales;
```

This prevents division by zero.

---

## 28.24 ORDER BY, LIMIT and OFFSET

```sql
SELECT *
FROM employees
ORDER BY salary DESC, employee_id ASC
LIMIT 3;
```

Output:

| Name | Salary |
|---|---:|
| Neha | 80,000 |
| Sneha | 80,000 |
| Rahul | 70,000 |

Pagination:

```sql
SELECT *
FROM employees
ORDER BY employee_id
LIMIT 20 OFFSET 40;
```

This retrieves up to 20 rows after skipping 40 rows.

For large offsets, keyset pagination may be more efficient.

```sql
SELECT *
FROM employees
WHERE employee_id > 140
ORDER BY employee_id
LIMIT 20;
```

This is particularly relevant to APIs retrieving millions of judicial records.

---

# Part F: Aggregations and Business Analytics

## 28.25 Aggregate functions

| Function | Purpose |
|---|---|
| `COUNT()` | Count records or non-NULL values |
| `SUM()` | Calculate total |
| `AVG()` | Calculate arithmetic mean |
| `MIN()` | Find minimum |
| `MAX()` | Find maximum |
| `STDDEV()` | Calculate sample standard deviation in PostgreSQL |
| `VARIANCE()` | Calculate sample variance in PostgreSQL |

```sql
SELECT
    COUNT(*) AS total_employees,
    SUM(salary) AS total_salary,
    AVG(salary) AS average_salary,
    MAX(salary) AS highest_salary,
    MIN(salary) AS lowest_salary
FROM employees;
```

Result:

| Metric | Value |
|---|---:|
| Total employees | 6 |
| Total salary | ₹3,80,000 |
| Average salary | ₹63,333.33 |
| Highest salary | ₹80,000 |
| Lowest salary | ₹40,000 |

---

## 28.26 COUNT(*) vs COUNT(column) vs COUNT(DISTINCT column)

```sql
SELECT COUNT(*)
FROM employees;
```

Counts every row.

```sql
SELECT COUNT(salary)
FROM employees;
```

Counts rows containing a non-NULL salary.

```sql
SELECT COUNT(DISTINCT department)
FROM employees;
```

Counts unique non-NULL departments.

Result:

```text
3
```

This distinction matters when calculating document counts, active users, unique sessions and LLM requests.

One user session may generate multiple model requests, so counting request rows is not equivalent to counting sessions.

---

## 28.27 GROUP BY

`GROUP BY` combines records into categories and calculates aggregated results.

```sql
SELECT
    department,
    COUNT(*) AS employee_count,
    SUM(salary) AS total_salary,
    AVG(salary) AS average_salary
FROM employees
GROUP BY department;
```

Result:

| Department | Employees | Total salary | Average salary |
|---|---:|---:|---:|
| IT | 3 | 2,10,000 | 70,000 |
| HR | 2 | 1,00,000 | 50,000 |
| Finance | 1 | 70,000 | 70,000 |

This is equivalent to Pandas:

```python
df.groupby("department")["salary"].agg(
    ["count", "sum", "mean"]
)
```

Whenever the data already resides in PostgreSQL, consider performing suitable aggregations in SQL instead of loading all records into Pandas.

---

## 28.28 WHERE vs HAVING

This is one of the most frequently asked SQL interview questions.

### WHERE

Filters individual rows before aggregation.

```sql
SELECT
    department,
    AVG(salary)
FROM employees
WHERE salary > 50000
GROUP BY department;
```

### HAVING

Filters groups after aggregation.

```sql
SELECT
    department,
    AVG(salary) AS average_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 60000;
```

Result:

| Department | Average salary |
|---|---:|
| IT | 70,000 |
| Finance | 70,000 |

| WHERE | HAVING |
|---|---|
| Filters rows | Filters groups |
| Applied before grouping | Applied after grouping |
| Generally cannot directly filter using aggregate functions | Commonly uses aggregate conditions |

---

## 28.29 SQL logical execution order

Although we write SQL in this order:

```sql
SELECT
FROM
WHERE
GROUP BY
HAVING
ORDER BY
LIMIT
```

A simplified logical processing order is:

```text
FROM / JOIN
      ↓
WHERE
      ↓
GROUP BY
      ↓
HAVING
      ↓
SELECT
      ↓
DISTINCT
      ↓
ORDER BY
      ↓
LIMIT / OFFSET
```

The database optimizer may choose a different physical execution strategy.

### Interview question

Why can't you normally use a SELECT alias in WHERE?

```sql
SELECT
    revenue - expenses AS profit
FROM sales
WHERE profit > 10000;
```

Because the alias is introduced in the SELECT output and is not available to the WHERE clause in PostgreSQL.

Correct:

```sql
SELECT
    revenue - expenses AS profit
FROM sales
WHERE revenue - expenses > 10000;
```

Alternatively, use a subquery or CTE.

---

## 28.30 CASE WHEN

SQL's `CASE` expression implements conditional logic.

```sql
SELECT
    name,
    salary,
    CASE
        WHEN salary >= 80000 THEN 'High'
        WHEN salary >= 50000 THEN 'Medium'
        ELSE 'Low'
    END AS salary_category
FROM employees;
```

### Business dashboard example

```sql
SELECT
    region,
    revenue,
    target,
    CASE
        WHEN revenue >= target THEN 'Green'
        WHEN revenue >= target * 0.8 THEN 'Amber'
        ELSE 'Red'
    END AS performance_status
FROM sales;
```

This allows SQL to calculate deterministic business alerts before the information is supplied to an LLM.

---

## 28.31 Conditional aggregation

Suppose your document processing table contains multiple statuses.

```sql
SELECT
    COUNT(*) AS total_documents,

    COUNT(*) FILTER (
        WHERE status = 'completed'
    ) AS completed,

    COUNT(*) FILTER (
        WHERE status = 'failed'
    ) AS failed,

    COUNT(*) FILTER (
        WHERE status = 'in_progress'
    ) AS in_progress

FROM document_jobs;
```

This is particularly useful for your judicial ingestion monitoring dashboard.

An alternative using CASE:

```sql
SUM(
    CASE
        WHEN status = 'completed' THEN 1
        ELSE 0
    END
)
```

---

# Part G: SQL Joins

## 28.32 What is a join?

A join combines rows from multiple tables according to a relationship.

Consider:

### Employees

| Employee ID | Name | Department ID |
|---:|---|---:|
| 101 | Amit | 1 |
| 102 | Neha | 2 |
| 103 | Priya | NULL |

### Departments

| Department ID | Department |
|---:|---|
| 1 | IT |
| 2 | Finance |
| 3 | HR |

---

## 28.33 INNER JOIN

Returns matching records from both tables.

```sql
SELECT
    e.name,
    d.department_name
FROM employees e
INNER JOIN departments d
    ON e.department_id = d.department_id;
```

Result:

| Employee | Department |
|---|---|
| Amit | IT |
| Neha | Finance |

Priya is excluded because she has no matching department.

---

## 28.34 LEFT JOIN

Returns all records from the left table and matching records from the right table.

```sql
SELECT
    e.name,
    d.department_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id;
```

Result:

| Employee | Department |
|---|---|
| Amit | IT |
| Neha | Finance |
| Priya | NULL |

---

## 28.35 RIGHT JOIN

Returns all records from the right table and matching records from the left table.

```sql
SELECT
    e.name,
    d.department_name
FROM employees e
RIGHT JOIN departments d
    ON e.department_id = d.department_id;
```

Result:

| Employee | Department |
|---|---|
| Amit | IT |
| Neha | Finance |
| NULL | HR |

---

## 28.36 FULL OUTER JOIN

Returns matching and unmatched records from both tables.

```sql
SELECT
    e.name,
    d.department_name
FROM employees e
FULL OUTER JOIN departments d
    ON e.department_id = d.department_id;
```

Result:

| Employee | Department |
|---|---|
| Amit | IT |
| Neha | Finance |
| Priya | NULL |
| NULL | HR |

---

## 28.37 CROSS JOIN

Generates every possible combination between two tables.

```sql
SELECT
    r.region,
    m.month
FROM regions r
CROSS JOIN months m;
```

If there are five regions and twelve months:

\[
5 \times 12 = 60\text{ rows}
\]

This is useful for generating complete reporting calendars, including periods without transactions.

---

## 28.38 SELF JOIN

A self join joins a table with itself.

Suppose an employee table contains:

| Employee ID | Employee | Manager ID |
|---:|---|---:|
| 101 | Amit | 103 |
| 102 | Neha | 103 |
| 103 | Priya | NULL |

```sql
SELECT
    e.name AS employee,
    m.name AS manager
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id;
```

Result:

| Employee | Manager |
|---|---|
| Amit | Priya |
| Neha | Priya |
| Priya | NULL |

This is useful for hierarchical organizations, approval chains and team management.

---

## 28.39 Join summary

| Join | Result |
|---|---|
| INNER JOIN | Matching records |
| LEFT JOIN | All left records plus matches |
| RIGHT JOIN | All right records plus matches |
| FULL OUTER JOIN | All records from both sides |
| CROSS JOIN | Every possible combination |
| SELF JOIN | A table joined with itself |

---

## 28.40 Common join mistakes

### Mistake 1: Many-to-many row multiplication

Suppose a customer has three transactions and four support tickets.

Joining transactions and support tickets directly using customer ID could produce:

\[
3 \times 4 = 12\text{ rows}
\]

If you calculate revenue after this join, revenue may be counted four times.

**Solution:** Aggregate each dataset to the required grain before joining.

### Mistake 2: Accidentally converting LEFT JOIN into INNER JOIN

```sql
SELECT *
FROM customers c
LEFT JOIN orders o
    ON c.id = o.customer_id
WHERE o.status = 'completed';
```

Customers without matching orders are removed by the WHERE condition.

If you intend to retain all customers:

```sql
SELECT *
FROM customers c
LEFT JOIN orders o
    ON c.id = o.customer_id
    AND o.status = 'completed';
```

This is an extremely common business reporting bug.

---

# Part H: Subqueries, CTEs and Set Operations

## 28.41 What is a subquery?

A subquery is a query nested inside another query.

Find employees earning more than the company average:

```sql
SELECT name, salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);
```

Using our original employee dataset:

| Employee | Salary |
|---|---:|
| Neha | 80,000 |
| Rahul | 70,000 |
| Sneha | 80,000 |

---

## 28.42 What is a correlated subquery?

A correlated subquery references the outer query.

Find employees earning more than their department average:

```sql
SELECT
    e.name,
    e.department,
    e.salary
FROM employees e
WHERE e.salary > (

    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department = e.department

);
```

Result:

| Employee | Department | Salary |
|---|---|---:|
| Neha | IT | 80,000 |
| Sneha | IT | 80,000 |
| Priya | HR | 60,000 |

Correlated subqueries can be expensive for certain workloads, although database optimizers may rewrite or optimize them.

Window functions or joins can provide alternative implementations.

---

## 28.43 EXISTS vs IN

Find customers who have placed at least one order.

### Using IN

```sql
SELECT *
FROM customers
WHERE customer_id IN (
    SELECT customer_id
    FROM orders
);
```

### Using EXISTS

```sql
SELECT *
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);
```

| IN | EXISTS |
|---|---|
| Tests membership | Tests whether matching rows exist |
| Convenient for value collections | Convenient for relationship checks |
| NULL behavior requires attention | Often clearer for existence conditions |

Neither is universally faster. Examine the actual query execution plan.

### Important: NOT IN vs NOT EXISTS

If a `NOT IN` subquery returns NULL, the result may be unexpected because of SQL's three-valued logic.

For finding customers without orders:

```sql
SELECT *
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);
```

---

## 28.44 What is a CTE?

CTE stands for **Common Table Expression**.

A CTE defines a named intermediate query that can be referenced within a SQL statement.

```sql
WITH department_summary AS (

    SELECT
        department,
        AVG(salary) AS average_salary
    FROM employees
    GROUP BY department

)

SELECT *
FROM department_summary
WHERE average_salary > 60000;
```

### Advantages

CTEs make complex SQL queries easier to read, organize and maintain.

They are particularly helpful for multi-stage business analytics.

```sql
WITH monthly_sales AS (...),

monthly_profit AS (...),

performance_metrics AS (...)

SELECT *
FROM performance_metrics;
```

A CTE is not necessarily materialized as a temporary dataset. PostgreSQL may inline suitable CTEs or materialize them depending on their properties and configuration.

---

## 28.45 Recursive CTE

Recursive CTEs are useful for hierarchical information.

Examples include organization trees, team and sub-team relationships, folder structures and related contract records.

```sql
WITH RECURSIVE team_tree AS (

    SELECT
        id,
        name,
        parent_id,
        0 AS depth
    FROM teams
    WHERE parent_id IS NULL

    UNION ALL

    SELECT
        t.id,
        t.name,
        t.parent_id,
        tt.depth + 1
    FROM teams t
    JOIN team_tree tt
        ON t.parent_id = tt.id

)

SELECT *
FROM team_tree;
```

This assumes the hierarchy is acyclic. Production implementations should protect against malformed cyclic relationships.

---

## 28.46 UNION vs UNION ALL

```sql
SELECT document_id
FROM supreme_court_documents

UNION

SELECT document_id
FROM high_court_documents;
```

`UNION` removes duplicate output rows.

```sql
SELECT document_id
FROM supreme_court_documents

UNION ALL

SELECT document_id
FROM high_court_documents;
```

`UNION ALL` retains every row.

| UNION | UNION ALL |
|---|---|
| Removes duplicate rows | Preserves duplicate rows |
| Additional duplicate-elimination work | Generally less processing overhead |
| Useful for distinct combined results | Useful for combining complete datasets |

Other set operations:

| Operation | Purpose |
|---|---|
| `INTERSECT` | Records present in both result sets |
| `EXCEPT` | Records present in the first result but not the second |

---

# Part I: Window Functions — Extremely Important

Window functions are among the highest-priority SQL concepts for business analytics and MIS development.

## 28.47 What is a window function?

A window function performs calculations over related rows while preserving the original individual rows.

Compare:

```sql
SELECT
    department,
    AVG(salary)
FROM employees
GROUP BY department;
```

This produces one row per department.

A window function:

```sql
SELECT
    name,
    department,
    salary,

    AVG(salary) OVER (
        PARTITION BY department
    ) AS department_average

FROM employees;
```

Result:

| Employee | Department | Salary | Department average |
|---|---|---:|---:|
| Amit | IT | 50,000 | 70,000 |
| Neha | IT | 80,000 | 70,000 |
| Sneha | IT | 80,000 | 70,000 |
| Priya | HR | 60,000 | 50,000 |
| Karan | HR | 40,000 | 50,000 |
| Rahul | Finance | 70,000 | 70,000 |

All six employee rows are preserved.

This is similar to Pandas:

```python
df.groupby("department")["salary"].transform("mean")
```

---

## 28.48 Window function syntax

```sql
FUNCTION() OVER (
    PARTITION BY column
    ORDER BY column
    ROWS BETWEEN ...
)
```

| Component | Purpose |
|---|---|
| `OVER()` | Defines the window calculation |
| `PARTITION BY` | Divides rows into groups |
| `ORDER BY` | Defines ordering within groups |
| `ROWS BETWEEN` | Defines the window frame |

---

## 28.49 ROW_NUMBER vs RANK vs DENSE_RANK

This is a classic SQL interview question.

```sql
SELECT
    name,
    salary,

    ROW_NUMBER() OVER (
        ORDER BY salary DESC, employee_id
    ) AS row_number,

    RANK() OVER (
        ORDER BY salary DESC
    ) AS rank,

    DENSE_RANK() OVER (
        ORDER BY salary DESC
    ) AS dense_rank

FROM employees;
```

Result:

| Employee | Salary | ROW_NUMBER | RANK | DENSE_RANK |
|---|---:|---:|---:|---:|
| Neha | 80,000 | 1 | 1 | 1 |
| Sneha | 80,000 | 2 | 1 | 1 |
| Rahul | 70,000 | 3 | 3 | 2 |
| Priya | 60,000 | 4 | 4 | 3 |
| Amit | 50,000 | 5 | 5 | 4 |
| Karan | 40,000 | 6 | 6 | 5 |

### Remember

```text
ROW_NUMBER: 1, 2, 3, 4, 5

RANK:       1, 1, 3, 4, 5

DENSE_RANK: 1, 1, 2, 3, 4
```

| Function | Best use |
|---|---|
| ROW_NUMBER | Select exactly one record per group |
| RANK | Competition rankings with gaps |
| DENSE_RANK | Distinct rankings without gaps |

---

## 28.50 Find the second-highest salary

### Method 1: Subquery

```sql
SELECT MAX(salary)
FROM employees
WHERE salary < (
    SELECT MAX(salary)
    FROM employees
);
```

Result:

```text
70000
```

### Method 2: DISTINCT with OFFSET

```sql
SELECT DISTINCT salary
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC
LIMIT 1 OFFSET 1;
```

### Method 3: DENSE_RANK

```sql
WITH ranked AS (

    SELECT
        name,
        salary,

        DENSE_RANK() OVER (
            ORDER BY salary DESC NULLS LAST
        ) AS salary_rank

    FROM employees
    WHERE salary IS NOT NULL
)

SELECT name, salary
FROM ranked
WHERE salary_rank = 2;
```

Result:

```text
Rahul | 70000
```

---

## 28.51 Find the top three employees in each department

```sql
WITH ranked AS (

    SELECT
        name,
        department,
        salary,

        ROW_NUMBER() OVER (

            PARTITION BY department

            ORDER BY salary DESC NULLS LAST,
                     employee_id

        ) AS position

    FROM employees
    WHERE salary IS NOT NULL

)

SELECT *
FROM ranked
WHERE position <= 3;
```

Use `DENSE_RANK()` instead if the requirement is to include everyone belonging to the top three distinct salary levels.

---

## 28.52 LAG and LEAD

`LAG()` retrieves a previous row's value within an ordered window.

`LEAD()` retrieves a subsequent row's value.

Suppose monthly revenue is:

| Month | Revenue |
|---|---:|
| August | ₹40 lakh |
| September | ₹45 lakh |
| October | ₹50 lakh |
| November | ₹35 lakh |

```sql
SELECT
    month,
    revenue,

    LAG(revenue) OVER (
        ORDER BY month
    ) AS previous_revenue,

    LEAD(revenue) OVER (
        ORDER BY month
    ) AS next_revenue

FROM monthly_sales;
```

Assume `month` is a date column rather than an alphabetically sorted month name.

Result, in lakhs:

| Month | Revenue | Previous revenue | Next revenue |
|---|---:|---:|---:|
| August | 40 | NULL | 45 |
| September | 45 | 40 | 50 |
| October | 50 | 45 | 35 |
| November | 35 | 50 | NULL |

These functions are fundamental to time-series analysis.

---

## 28.53 Calculate month-over-month growth

```sql
WITH comparison AS (

    SELECT
        month,
        revenue,

        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_revenue

    FROM monthly_sales

)

SELECT
    month,
    revenue,

    ROUND(

        100.0
        * (revenue - previous_revenue)
        / NULLIF(previous_revenue, 0),

        2

    ) AS growth_pct

FROM comparison
ORDER BY month;
```

| Month | Revenue | Growth |
|---|---:|---:|
| August | ₹40L | N/A |
| September | ₹45L | 12.50% |
| October | ₹50L | 11.11% |
| November | ₹35L | -30.00% |

This assumes one row exists for each calendar month. Otherwise, LAG compares against the previous available observation, which may not be the previous month.

---

## 28.54 Running totals

```sql
SELECT
    month,
    revenue,

    SUM(revenue) OVER (

        ORDER BY month

        ROWS BETWEEN
            UNBOUNDED PRECEDING
            AND CURRENT ROW

    ) AS cumulative_revenue

FROM monthly_sales;
```

| Month | Revenue | Cumulative revenue |
|---|---:|---:|
| August | ₹40L | ₹40L |
| September | ₹45L | ₹85L |
| October | ₹50L | ₹135L |
| November | ₹35L | ₹170L |

Applications include cumulative sales, year-to-date expenditure, token quota usage and document-processing progress.

---

## 28.55 Rolling averages

```sql
SELECT
    date,
    revenue,

    AVG(revenue) OVER (

        ORDER BY date

        ROWS BETWEEN
            6 PRECEDING
            AND CURRENT ROW

    ) AS moving_average

FROM daily_sales;
```

This calculates the average of up to seven observations.

If the dataset has exactly one record per day, it represents a seven-day moving average.

Otherwise, seven observations and seven calendar days are not necessarily equivalent.

---

## 28.56 Percentage contribution

Calculate each region's contribution to total revenue:

```sql
SELECT
    region,
    revenue,

    ROUND(

        revenue * 100.0
        / NULLIF(
            SUM(revenue) OVER (),
            0
        ),

        2

    ) AS contribution_pct

FROM regional_sales;
```

This is useful for business dashboard visualizations and AI-generated performance summaries.

---

## 28.57 Retrieve the latest status of every case

This is directly applicable to your case-tracking project.

```sql
WITH latest_updates AS (

    SELECT
        case_id,
        status,
        updated_at,

        ROW_NUMBER() OVER (

            PARTITION BY case_id

            ORDER BY updated_at DESC,
                     update_id DESC

        ) AS row_num

    FROM case_history

)

SELECT
    case_id,
    status,
    updated_at

FROM latest_updates
WHERE row_num = 1;
```

Every case receives its most recent recorded status.

The secondary ordering field provides deterministic tie-breaking.

### PostgreSQL-specific alternative

```sql
SELECT DISTINCT ON (case_id)
    case_id,
    status,
    updated_at
FROM case_history
ORDER BY
    case_id,
    updated_at DESC,
    update_id DESC;
```

---

# Part J: PostgreSQL Internal Working

## 28.58 What happens when you execute a SQL query?

Consider:

```sql
SELECT *
FROM documents
WHERE document_id = 'DOC101';
```

PostgreSQL broadly follows this process:

```text
SQL Query
    ↓
Parser
    ↓
Parse Analysis
    ↓
Query Rewrite
    ↓
Query Planner / Optimizer
    ↓
Execution Plan
    ↓
Executor
    ↓
Storage / Buffer Access
    ↓
Query Result
```

| Component | Responsibility |
|---|---|
| Parser | Understand SQL syntax |
| Parse analysis | Resolve relations, columns and types |
| Rewriter | Apply relevant rewrite rules |
| Planner | Evaluate possible execution strategies |
| Executor | Execute the selected plan |
| Buffer manager | Manage cached database pages |
| Storage manager | Read and write stored information |

---

## 28.59 PostgreSQL storage architecture

```text
PostgreSQL Instance
│
├── Shared Buffers
├── WAL Buffers
├── Client Backend Processes
├── Checkpointer
├── Background Writer
├── WAL Writer
├── Autovacuum
└── Persistent Storage
      ├── Tables
      ├── Indexes
      └── WAL
```

Important concepts:

| Component | Meaning |
|---|---|
| Shared buffers | Cache database pages in memory |
| WAL | Write-Ahead Log |
| Work memory | Memory available to suitable query operations |
| Checkpointer | Coordinates checkpoint-related writes |
| Autovacuum | Performs automatic vacuuming and statistics maintenance |
| Background writer | Helps manage dirty shared-buffer writes |

PostgreSQL also benefits from operating-system filesystem caching.

---

## 28.60 What is WAL?

WAL stands for **Write-Ahead Log**.

Changes are logged before their corresponding modified data pages need to be persisted.

```text
Database Modification
          ↓
       WAL Record
          ↓
Required WAL Persistence
          ↓
Modified Data Pages
          ↓
Recovery Possible After Crash
```

WAL supports durability, crash recovery, replication and point-in-time recovery.

This is also related to Change Data Capture, which we discussed in Topic 25.

---

# Part K: Database Indexes

## 28.61 What is an index?

An index is an additional data structure that helps the database locate relevant records efficiently.

### Layman's example

Imagine a 1,000-page textbook.

Without an index, you may need to examine many pages to locate a topic.

With an index:

```text
Database normalization → Page 250
Transactions → Page 310
Indexes → Page 420
```

You can locate the relevant page more directly.

A database index serves a similar purpose.

---

## 28.62 Create an index

```sql
CREATE INDEX idx_documents_case_number
ON documents (case_number);
```

Query:

```sql
SELECT *
FROM documents
WHERE case_number = 'CA 123/2025';
```

PostgreSQL may use the index when the planner determines it is beneficial.

Creating an index does not guarantee that every relevant query will use it.

---

## 28.63 Important PostgreSQL index types

| Index type | Suitable application |
|---|---|
| B-tree | Equality, ranges and ordered access |
| Hash | Equality searches |
| GIN | JSONB, arrays and full-text search |
| GiST | Geospatial data, ranges and specialized search |
| SP-GiST | Suitable partitioned search structures |
| BRIN | Very large tables with physically correlated values |
| HNSW | Approximate vector similarity through pgvector |
| IVFFlat | Approximate vector similarity through pgvector |

---

## 28.64 B-tree index

B-tree is PostgreSQL's default general-purpose index type.

```sql
CREATE INDEX idx_employee_salary
ON employees (salary);
```

Suitable queries:

```sql
WHERE salary = 50000
```

```sql
WHERE salary > 50000
```

```sql
WHERE salary BETWEEN 50000 AND 80000
```

```sql
ORDER BY salary
```

Conceptually, a balanced tree helps narrow the search space rather than requiring inspection of every table row.

---

## 28.65 Composite index

An index can contain multiple columns.

```sql
CREATE INDEX idx_documents_court_year
ON documents (court_id, year);
```

Useful query:

```sql
SELECT *
FROM documents
WHERE court_id = 'COURT001'
AND year = 2025;
```

It may also efficiently support:

```sql
WHERE court_id = 'COURT001'
```

A query filtering only on year may receive less benefit, depending on the PostgreSQL version, data distribution and chosen execution strategy.

### Important interview concept

Composite index column ordering matters.

Choose index columns according to common filtering, sorting and range-query patterns rather than indexing every possible column combination.

---

## 28.66 Partial index

A partial index indexes only records satisfying a specified condition.

Suppose your job table contains millions of completed jobs but relatively few pending jobs.

```sql
CREATE INDEX idx_pending_jobs
ON document_jobs (created_at)
WHERE status = 'pending';
```

Worker query:

```sql
SELECT *
FROM document_jobs
WHERE status = 'pending'
ORDER BY created_at
LIMIT 100;
```

This is particularly useful for processing queues, active contracts and pending notifications.

---

## 28.67 Expression index

An expression index indexes the result of an expression.

```sql
CREATE INDEX idx_users_lower_email
ON users (LOWER(email));
```

Query:

```sql
SELECT *
FROM users
WHERE LOWER(email) = 'user@example.com';
```

This can support efficient case-insensitive lookup.

For substring matching such as:

```sql
WHERE name ILIKE '%sharma%'
```

A trigram index using PostgreSQL's `pg_trgm` extension may be more suitable than an ordinary B-tree index.

---

## 28.68 Covering index

A covering index can contain additional columns needed by a query.

```sql
CREATE INDEX idx_usage_org_date
ON llm_usage (organization_id, created_at)
INCLUDE (input_tokens, output_tokens);
```

This can make index-only scans possible for suitable queries, subject to visibility and planner considerations.

---

## 28.69 Advantages and disadvantages of indexes

| Advantages | Disadvantages |
|---|---|
| Faster suitable queries | Additional storage |
| Efficient lookup | Additional work during writes |
| Support sorting and joins | Index maintenance overhead |
| Support uniqueness enforcement | Too many indexes can hurt write performance |

### Interview question

Should you create an index on every column?

No. Indexes should be selected based on actual query workloads, data distribution and performance measurements.

---

# Part L: Query Optimization and EXPLAIN ANALYZE

## 28.70 What is EXPLAIN?

`EXPLAIN` displays the query execution plan chosen by PostgreSQL.

```sql
EXPLAIN
SELECT *
FROM documents
WHERE case_number = 'CA 123/2025';
```

A possible plan might include:

```text
Index Scan using idx_documents_case_number
on documents
```

Or:

```text
Seq Scan on documents
```

These are illustrative plan fragments, not measured results.

---

## 28.71 EXPLAIN vs EXPLAIN ANALYZE

| EXPLAIN | EXPLAIN ANALYZE |
|---|---|
| Displays estimated execution plan | Executes the query and reports actual execution information |
| Shows planner estimates | Shows actual timing and row counts |
| Ordinary query execution is not performed | Query side effects occur if applicable |

Example:

```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT *
FROM documents
WHERE case_number = 'CA 123/2025';
```

This can reveal actual execution time, estimated versus actual rows, buffer activity and execution operations.

**Be careful when using EXPLAIN ANALYZE with INSERT, UPDATE or DELETE because the statement really executes.** [PostgreSQL](https://www.postgresql.org/docs/current/using-explain.html?utm_source=chatgpt.com)

---

## 28.72 Important query execution operations

| Operation | Meaning |
|---|---|
| Sequential Scan | Inspect table rows directly |
| Index Scan | Locate rows through an index |
| Index Only Scan | Retrieve suitable information primarily from an index |
| Bitmap Heap Scan | Retrieve table pages identified through bitmap operations |
| Nested Loop | Match rows through repeated inner operations |
| Hash Join | Build and probe a hash table |
| Merge Join | Combine suitably ordered inputs |
| Sort | Order intermediate or final results |
| HashAggregate | Aggregate records using hashing |

A sequential scan is not necessarily bad. If a query retrieves most rows from a table, it may be more efficient than repeatedly accessing rows through an index.

---

## 28.73 How to optimize a slow SQL query

| Problem | Possible solution |
|---|---|
| Retrieving unnecessary columns | Select only required columns |
| Missing index | Create an appropriate index |
| Large OFFSET | Use keyset pagination |
| Repeated expensive aggregation | Summary table or materialized view |
| Large unnecessary joins | Filter or aggregate appropriately |
| N+1 queries | Fetch related records efficiently |
| Incorrect row estimates | Investigate statistics |
| Excessive sorting | Review indexes and query design |
| Large unbounded results | Pagination or streaming |
| Long-running transactions | Reduce transaction scope |

### Example: Avoid non-index-friendly filtering

Less suitable for an ordinary index on `created_at`:

```sql
SELECT *
FROM llm_usage
WHERE DATE(created_at) = '2026-12-01';
```

Alternative:

```sql
SELECT *
FROM llm_usage
WHERE created_at >=
      TIMESTAMPTZ '2026-12-01 00:00:00+05:30'
AND created_at <
      TIMESTAMPTZ '2026-12-02 00:00:00+05:30';
```

This explicitly defines the Indian business-day boundaries and can support suitable range-index access.

---

# Part M: Transactions and ACID

## 28.74 What is a transaction?

A transaction groups database operations into a logical unit of work.

Suppose a customer transfers ₹1,000 from account A to account B.

Two updates must occur:

```text
Deduct ₹1,000 from Account A

Add ₹1,000 to Account B
```

If only the first operation succeeds, the database becomes inconsistent.

A transaction ensures that the related operations can succeed or fail together.

```sql
BEGIN;

UPDATE accounts
SET balance = balance - 1000
WHERE account_id = 1;

UPDATE accounts
SET balance = balance + 1000
WHERE account_id = 2;

COMMIT;
```

This is a simplified example. Actual transfer implementations require balance validation, concurrency controls and appropriate accounting records.

---

## 28.75 What is ACID?

| Property | Meaning |
|---|---|
| Atomicity | Related transaction operations succeed or fail together |
| Consistency | Transactions preserve defined integrity rules |
| Isolation | Concurrent transactions behave according to isolation guarantees |
| Durability | Committed changes survive failures covered by durability guarantees |

### Application to your billing system

Suppose a successful payment must:

```text
Create payment record
       ↓
Activate subscription
       ↓
Allocate purchased token quota
       ↓
Create billing audit record
```

These related database changes should be coordinated atomically where possible.

Otherwise, a payment could be recorded without activating the corresponding subscription.

---

## 28.76 COMMIT vs ROLLBACK vs SAVEPOINT

```sql
BEGIN;

UPDATE employees
SET salary = 60000
WHERE employee_id = 101;

SAVEPOINT salary_updated;

UPDATE employees
SET salary = 70000
WHERE employee_id = 102;

ROLLBACK TO SAVEPOINT salary_updated;

COMMIT;
```

The first update is committed, while the second update is rolled back.

| Command | Purpose |
|---|---|
| BEGIN | Start transaction |
| COMMIT | Commit transaction |
| ROLLBACK | Undo uncommitted transaction changes |
| SAVEPOINT | Establish intermediate recovery point |
| ROLLBACK TO SAVEPOINT | Undo changes after a specific savepoint |

---

# Part N: Transaction Isolation Levels

## 28.77 Why is transaction isolation necessary?

Suppose two users access the same token quota simultaneously.

Available tokens:

```text
1,000
```

User A requests 700 tokens.

User B requests 600 tokens.

Both requests independently read the available balance as 1,000.

Both operations appear valid individually, but together they require 1,300 tokens.

Without suitable concurrency controls, the system may allocate more tokens than are available.

---

## 28.78 Common concurrency anomalies

| Anomaly | Meaning |
|---|---|
| Dirty read | Read another transaction's uncommitted changes |
| Non-repeatable read | Read the same row twice and observe different committed values |
| Phantom read | Repeat a predicate query and observe a different matching row set |
| Lost update | One update unintentionally overwrites another |
| Write skew | Concurrent updates violate a cross-record business invariant |

---

## 28.79 Isolation levels

PostgreSQL provides the following isolation behavior.

| Isolation level | Dirty reads | Non-repeatable reads | Phantom reads |
|---|---|---|---|
| Read Uncommitted | Prevented in PostgreSQL | Possible | Possible |
| Read Committed | Prevented | Possible | Possible |
| Repeatable Read | Prevented | Prevented | Prevented in PostgreSQL |
| Serializable | Prevented | Prevented | Prevented |

PostgreSQL treats Read Uncommitted as Read Committed. Read Committed is the default isolation level. Repeatable Read and Serializable may require applications to retry transactions following serialization failures. [PostgreSQL](https://www.postgresql.org/docs/18/sql-set-transaction.html?utm_source=chatgpt.com)

### Interview distinction

Repeatable Read can still permit certain serialization anomalies, such as write skew.

Serializable provides stronger guarantees by ensuring successfully committed transactions are consistent with some serial execution order.

---

## 28.80 What is MVCC?

MVCC stands for **Multi-Version Concurrency Control**.

Instead of requiring every transaction to overwrite and expose the same physical row version immediately, PostgreSQL maintains row versions and determines which versions are visible to each transaction or statement snapshot.

```text
Original Row Version
         ↓
Transaction Updates Row
         ↓
New Row Version Created
         ↓
Other Transactions See Versions
According to Visibility Rules
```

### Advantages

MVCC allows many reads and writes to proceed concurrently with reduced blocking between readers and writers.

It does not eliminate locks or all concurrency conflicts.

---

## 28.81 What is VACUUM?

Because PostgreSQL maintains row versions, updates and deletions can leave obsolete tuples behind.

VACUUM helps reclaim reusable space and maintain transaction-ID-related safety.

```sql
VACUUM documents;
```

Update planner statistics:

```sql
ANALYZE documents;
```

Combined:

```sql
VACUUM ANALYZE documents;
```

| VACUUM | ANALYZE |
|---|---|
| Handles obsolete tuple storage and related maintenance | Updates statistics used by the planner |
| Supports storage reuse | Supports better query planning |

Autovacuum ordinarily performs these maintenance operations automatically according to configured thresholds.

Ordinary VACUUM does not generally return all freed space to the operating system.

---

# Part O: Database Locks and Deadlocks

## 28.82 What is a database lock?

Locks coordinate concurrent access to shared database resources.

Examples include row locks, table locks and advisory locks.

```sql
BEGIN;

SELECT available_tokens
FROM organizations
WHERE id = 101
FOR UPDATE;
```

This locks the selected row against conflicting modifications until the transaction completes.

---

## 28.83 Solve concurrent token deduction

This is a particularly useful example from your LLM billing and quota management requirements.

Instead of:

```text
Read available tokens
       ↓
Check balance in Python
       ↓
Update balance
```

Use a conditional atomic update:

```sql
UPDATE organizations

SET available_tokens =
    available_tokens - 700

WHERE id = 101

AND available_tokens >= 700

RETURNING available_tokens;
```

If no row is returned, the deduction was not performed.

This helps prevent two concurrent requests from independently spending the same available balance.

For a complete quota system, validate positive deduction amounts and coordinate quota deductions with a usage ledger and idempotent request identity.

---

## 28.84 Optimistic vs pessimistic locking

### Pessimistic locking

Lock the record before modifying it.

```sql
SELECT *
FROM contracts
WHERE id = 101
FOR UPDATE;
```

### Optimistic locking

Use a version to detect concurrent modifications.

```sql
UPDATE contracts

SET
    status = 'approved',
    version = version + 1

WHERE id = 101
AND version = 5;
```

If no row is updated, another operation may have modified the record.

| Pessimistic locking | Optimistic locking |
|---|---|
| Acquires locks before relevant modification | Detects conflicting modification |
| May block other transactions | Usually requires conflict handling |
| Suitable for some high-contention operations | Suitable when conflicts are relatively uncommon |
| Example: Quota deduction | Example: Contract metadata editing |

---

## 28.85 What is a deadlock?

A deadlock occurs when transactions wait for resources held by each other.

```text
Transaction A
Locks Account 1
Waits for Account 2

Transaction B
Locks Account 2
Waits for Account 1
```

Neither transaction can proceed normally.

PostgreSQL detects database deadlocks and aborts one participating transaction to allow progress.

### How to prevent deadlocks

Acquire related locks in a consistent order, keep transactions short, avoid unnecessary network calls while holding locks and implement appropriate transaction retries.

---

# Part P: Views, Materialized Views and Database Automation

## 28.86 What is a view?

A view is a named query that applications can access like a table.

```sql
CREATE VIEW employee_summary AS

SELECT
    department,
    COUNT(*) AS employee_count,
    AVG(salary) AS average_salary

FROM employees

GROUP BY department;
```

Usage:

```sql
SELECT *
FROM employee_summary;
```

Views can simplify reporting queries and provide controlled data representations.

---

## 28.87 What is a materialized view?

A materialized view stores the results of its defining query.

```sql
CREATE MATERIALIZED VIEW daily_llm_usage AS

SELECT
    DATE_TRUNC(
        'day',
        created_at
    ) AS day,

    module,

    SUM(input_tokens) AS input_tokens,

    SUM(output_tokens) AS output_tokens

FROM llm_usage

GROUP BY 1, 2;
```

Refresh:

```sql
REFRESH MATERIALIZED VIEW daily_llm_usage;
```

| View | Materialized view |
|---|---|
| Stores query definition | Stores query results |
| Reflects source according to query execution visibility | Can become stale |
| May repeat expensive calculations | Can accelerate repeated analytical queries |
| No explicit result refresh normally required | Requires refresh |

For your super-admin token usage dashboard, materialized views or maintained summary tables could reduce repeated aggregation costs.

---

## 28.88 What is a trigger?

A trigger executes associated database logic when defined database events occur.

Example:

```sql
CREATE FUNCTION update_modified_timestamp()

RETURNS TRIGGER AS $$

BEGIN

    NEW.updated_at = CURRENT_TIMESTAMP;

    RETURN NEW;

END;

$$ LANGUAGE plpgsql;
```

Create trigger:

```sql
CREATE TRIGGER set_updated_at

BEFORE UPDATE ON contracts

FOR EACH ROW

EXECUTE FUNCTION update_modified_timestamp();
```

Whenever a contract row is updated, the trigger also updates its timestamp.

Other applications include audit history, change tracking and selected integrity operations.

Avoid putting complicated external API calls or expensive AI processing inside database triggers.

---

## 28.89 Stored procedures vs functions

| Function | Procedure |
|---|---|
| Returns a declared result, which may be void | Invoked as a procedure with CALL |
| Can be used in suitable SQL expressions | Not ordinarily invoked as an SQL expression |
| Cannot independently commit or roll back its surrounding transaction | Can support transaction control in permitted execution contexts |
| Suitable for reusable database calculations | Suitable for certain database-side workflows |

Example function:

```sql
CREATE FUNCTION calculate_profit(
    revenue NUMERIC,
    expenses NUMERIC
)

RETURNS NUMERIC

LANGUAGE SQL

IMMUTABLE

AS $$

    SELECT revenue - expenses;

$$;
```

Usage:

```sql
SELECT calculate_profit(100000, 70000);
```

Output:

```text
30000
```

---

# Part Q: PostgreSQL JSONB and AI Applications

## 28.90 JSON vs JSONB

PostgreSQL supports both JSON and JSONB.

| JSON | JSONB |
|---|---|
| Stores JSON input as text | Stores a decomposed binary representation |
| Preserves input formatting more closely | Does not preserve insignificant whitespace or object-key ordering |
| Processing generally requires reparsing | Convenient for repeated structured querying |
| Suitable for preserving original representation | Supports powerful querying and indexing |

For structured LLM outputs, JSONB is often appropriate when the application needs to query individual extracted fields.

---

## 28.91 Store structured LLM output

```sql
CREATE TABLE judgment_analysis (

    document_id UUID PRIMARY KEY,

    metadata JSONB NOT NULL

);
```

Example metadata:

```json
{
  "court": "Supreme Court",
  "case_number": "CA 123/2025",
  "judges": [
    "Justice A",
    "Justice B"
  ],
  "decision": "Appeal dismissed",
  "year": 2025
}
```

Extract a JSON field:

```sql
SELECT
    metadata -> 'judges'
FROM judgment_analysis;
```

Extract a field as text:

```sql
SELECT
    metadata ->> 'court'
FROM judgment_analysis;
```

| Operator | Result |
|---|---|
| `->` | JSON or JSONB value |
| `->>` | Text value |
| `@>` | JSONB containment check |
| `?` | Key or top-level string-element existence |

Query records:

```sql
SELECT *
FROM judgment_analysis
WHERE metadata @> '{"year": 2025}';
```

---

## 28.92 GIN index for JSONB

```sql
CREATE INDEX idx_judgment_metadata
ON judgment_analysis
USING GIN (metadata);
```

This can accelerate supported JSONB containment and existence queries. [PostgreSQL](https://www.postgresql.org/docs/16/datatype-json.html?utm_source=chatgpt.com)

### Should everything be stored inside JSONB?

No.

For stable fields frequently used in joins, constraints and filtering, ordinary typed columns may be more appropriate.

For your judicial data pipeline, a hybrid schema could be:

```text
judgments
│
├── document_id       UUID
├── court_id          UUID
├── case_number       TEXT
├── judgment_date    DATE
├── source_url       TEXT
├── extracted_data   JSONB
└── created_at       TIMESTAMPTZ
```

This combines relational integrity with flexible structured extraction data.

---

# Part R: Python Database Integration

## 28.93 Connect Python to PostgreSQL

Install Psycopg:

```bash
pip install "psycopg[binary]"
```

```python
import os
import psycopg

with psycopg.connect(
    os.environ["DATABASE_URL"]
) as connection:

    with connection.cursor() as cursor:

        cursor.execute(
            "SELECT employee_id, name FROM employees"
        )

        rows = cursor.fetchall()

        print(rows)
```

Use environment variables or an appropriate secret management service for database credentials.

---

## 28.94 Parameterized queries

Incorrect:

```python
query = f"""
SELECT *
FROM employees
WHERE name = '{name}'
"""

cursor.execute(query)
```

Correct:

```python
cursor.execute(

    """
    SELECT *
    FROM employees
    WHERE name = %s
    """,

    (name,)
)
```

Parameterized queries separate SQL instructions from supplied data.

This helps prevent SQL injection.

---

## 28.95 What is an ORM?

ORM stands for **Object-Relational Mapping**.

It allows applications to represent database records using programming-language objects.

```text
Python Class
      ↓
      ORM
      ↓
  SQL Query
      ↓
Database Table
```

Examples include Django ORM and SQLAlchemy ORM.

### Django model

```python
from django.db import models


class Employee(models.Model):

    name = models.CharField(
        max_length=100
    )

    department = models.CharField(
        max_length=100
    )

    salary = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
```

Retrieve employees:

```python
employees = Employee.objects.filter(
    salary__gt=50000
)
```

Equivalent SQL conceptually:

```sql
SELECT *
FROM employee
WHERE salary > 50000;
```

---

## 28.96 Important Django ORM methods

| Method | Purpose |
|---|---|
| `all()` | Retrieve queryset representing all records |
| `filter()` | Retrieve matching records |
| `exclude()` | Exclude matching records |
| `get()` | Retrieve exactly one matching object |
| `first()` | Retrieve first result or None |
| `create()` | Create and persist an object |
| `update()` | Update matching rows |
| `delete()` | Delete matching objects |
| `values()` | Retrieve selected dictionary-style fields |
| `values_list()` | Retrieve tuple or scalar-style fields |
| `exists()` | Check existence |
| `count()` | Count queryset results |
| `aggregate()` | Calculate aggregate results |
| `annotate()` | Add calculated values to queryset results |
| `bulk_create()` | Insert multiple objects efficiently |

---

## 28.97 `aggregate()` vs `annotate()`

### Aggregate

Returns a summarized result.

```python
from django.db.models import Avg

result = Employee.objects.aggregate(
    average_salary=Avg("salary")
)
```

Result:

```python
{
    "average_salary": ...
}
```

### Annotate

Adds calculated values to individual results or groups.

```python
from django.db.models import Count, Avg

result = (

    Employee.objects

    .values("department")

    .annotate(
        employee_count=Count("id"),
        average_salary=Avg("salary")
    )
)
```

This generates department-level summaries.

It is conceptually equivalent to SQL `GROUP BY`.

---

## 28.98 What is the N+1 query problem?

Suppose you retrieve 100 contracts, each associated with an owner.

```python
contracts = Contract.objects.all()

for contract in contracts:

    print(contract.owner.name)
```

This may execute:

```text
1 query to retrieve contracts

100 additional queries to retrieve owners

Total: 101 queries
```

This is called the **N+1 query problem**.

### Solution: select_related

```python
contracts = Contract.objects.select_related(
    "owner"
)

for contract in contracts:

    print(contract.owner.name)
```

This can retrieve the contracts and related owners using one joined query.

---

## 28.99 select_related vs prefetch_related

This is an extremely important Django interview question.

| select_related | prefetch_related |
|---|---|
| Uses SQL joins | Uses additional queries and combines results |
| Suitable for foreign key and one-to-one relationships | Suitable for many-to-many and reverse relationships |
| Retrieves related single-valued objects together | Retrieves related collections efficiently |

Example:

```python
contracts = Contract.objects.select_related(
    "owner"
)
```

```python
contracts = Contract.objects.prefetch_related(
    "reviewers"
)
```

Combined:

```python
contracts = (

    Contract.objects

    .select_related("owner")

    .prefetch_related("reviewers")
)
```

This could significantly improve contract details, history and matter-management API performance.

---

## 28.100 Django transactions

```python
from django.db import transaction


@transaction.atomic
def activate_subscription(user, plan):

    subscription = Subscription.objects.create(
        user=user,
        plan=plan
    )

    TokenAllocation.objects.create(
        subscription=subscription,
        tokens=plan.token_limit
    )
```

If an exception causes the transaction to roll back, the related database changes are rolled back together.

For sending external notifications after a successful database commit:

```python
transaction.on_commit(
    lambda: enqueue_notification(
        subscription.id
    )
)
```

For guaranteed recoverable event publication, consider the transactional outbox pattern discussed in Topic 25.

---

# Part S: SQLAlchemy and Async Database Operations

## 28.101 What is SQLAlchemy?

SQLAlchemy is a Python SQL toolkit and ORM.

It provides two important approaches:

| SQLAlchemy Core | SQLAlchemy ORM |
|---|---|
| SQL expression construction | Object-oriented database mapping |
| Explicit table and query operations | Models and relationships |
| Fine-grained SQL control | Convenient application-level persistence |

---

## 28.102 Asynchronous SQLAlchemy

Example using an asynchronous PostgreSQL driver:

```bash
pip install sqlalchemy asyncpg
```

```python
import os

from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker
)

engine = create_async_engine(

    os.environ["ASYNC_DATABASE_URL"],

    pool_pre_ping=True,

    pool_size=10,

    max_overflow=5
)

AsyncSessionLocal = async_sessionmaker(

    engine,

    expire_on_commit=False
)
```

Example database URL format:

```text
postgresql+asyncpg://user:password@host/database
```

Retrieve data:

```python
from sqlalchemy import text


async def get_documents():

    async with AsyncSessionLocal() as session:

        result = await session.execute(

            text("""
                SELECT id, name
                FROM documents
                LIMIT 100
            """)

        )

        return result.mappings().all()
```

This allows database I/O to cooperate with the asyncio event loop.

---

## 28.103 What is MissingGreenlet?

This is particularly relevant because you previously encountered this error while working with asynchronous SQLAlchemy.

`MissingGreenlet` can occur when SQLAlchemy attempts asynchronous database I/O from a context that does not support the expected asynchronous execution mechanism.

A common cause is implicit lazy loading.

```python
document = await session.get(
    Document,
    document_id
)

print(document.owner.name)
```

Accessing `document.owner` may unexpectedly require another database query.

### Possible solution: eager loading

```python
from sqlalchemy import select

from sqlalchemy.orm import selectinload

statement = (

    select(Document)

    .options(
        selectinload(Document.owner)
    )

    .where(
        Document.id == document_id
    )
)

result = await session.execute(statement)

document = result.scalar_one_or_none()
```

Other important considerations include avoiding expired-attribute access that triggers implicit I/O and keeping asynchronous session lifecycles properly scoped.

### Interview-ready answer

> In asynchronous SQLAlchemy applications, I avoid implicit database I/O through lazy-loaded relationships. I use explicit awaited queries, appropriate eager-loading strategies and independently scoped asynchronous sessions.

---

## 28.104 What is connection pooling?

Establishing a database connection introduces overhead.

A connection pool maintains reusable connections.

```text
Incoming API Requests
          ↓
    Connection Pool
    ├── Connection 1
    ├── Connection 2
    ├── Connection 3
    └── Connection 4
          ↓
      PostgreSQL
```

Instead of opening a new database connection for every request, the application can borrow and return existing connections.

### Important calculation

Suppose you deploy four FastAPI worker processes.

Each process uses:

```python
pool_size = 10

max_overflow = 5
```

The application could potentially open:

\[
4 \times (10+5)=60
\]

database connections under sufficient concurrent demand.

If you deploy three such instances:

\[
3 \times 60=180
\]

You must consider the database's total connection capacity and connections used by other services.

---

## 28.105 What is PgBouncer?

PgBouncer is a connection pooler for PostgreSQL.

```text
Django / FastAPI / Workers
             ↓
         PgBouncer
             ↓
     PostgreSQL Connections
```

It can help manage large numbers of application-side connections and reduce backend connection overhead.

Its pooling modes have different implications for session state, transactions and application compatibility.

---

## 28.106 Important async database rules

| Practice | Reason |
|---|---|
| Use one AsyncSession per independent concurrent task | Sessions contain mutable transaction state |
| Close sessions after use | Release resources |
| Avoid implicit lazy loading | Prevent unexpected asynchronous I/O |
| Keep transactions short | Reduce contention |
| Avoid holding database transactions during LLM calls | Prevent unnecessary connection and lock retention |
| Configure connection pools carefully | Prevent database overload |
| Use bounded concurrency | Protect database capacity |

For your Interact microservice, a good general design is:

```text
Read Required Session Data
          ↓
Close or Release Database Transaction
          ↓
Call Claude / Bedrock
          ↓
Receive AI Result
          ↓
Open Short Persistence Transaction
          ↓
Save Response and Usage Metrics
```

An LLM request can take considerable time. It should not unnecessarily occupy a database transaction throughout model generation.

---

# Part T: PostgreSQL Vector Database — pgvector

## 28.107 What is pgvector?

pgvector is an open-source PostgreSQL extension that provides vector storage and similarity-search functionality.

It supports exact nearest-neighbor search and approximate indexing approaches including HNSW and IVFFlat. [GitHub](https://github.com/pgvector/pgvector?utm_source=chatgpt.com)

It is useful for:

| Application | Example |
|---|---|
| RAG | Retrieve relevant document chunks |
| Semantic search | Find conceptually similar judgments |
| Recommendations | Find related products |
| Agent memory | Retrieve relevant previous interactions |
| Local AI applications | Store and search embeddings |

---

## 28.108 Enable pgvector

Assuming the extension is installed and available on the PostgreSQL server:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Create a document chunk table:

```sql
CREATE TABLE document_chunks (

    id BIGSERIAL PRIMARY KEY,

    document_id UUID NOT NULL,

    organization_id UUID NOT NULL,

    content TEXT NOT NULL,

    embedding VECTOR(768)

);
```

Here, each embedding contains 768 dimensions.

The dimension must match the selected embedding model.

---

## 28.109 Vector similarity operators

| Operator | Meaning |
|---|---|
| `<->` | Euclidean or L2 distance |
| `<=>` | Cosine distance |
| `<#>` | Negative inner product |

For a simplified three-dimensional example:

```sql
SELECT
    id,
    content,

    1 - (
        embedding <=> '[0.1, 0.5, 0.8]'
    ) AS similarity

FROM example_chunks

ORDER BY
    embedding <=> '[0.1, 0.5, 0.8]'

LIMIT 5;
```

This example assumes `example_chunks.embedding` has three dimensions.

Cosine similarity can be calculated as one minus cosine distance.

---

## 28.110 HNSW index

```sql
CREATE INDEX idx_chunk_embedding

ON document_chunks

USING hnsw (
    embedding vector_cosine_ops
);
```

HNSW stands for **Hierarchical Navigable Small World**.

It builds a graph-based structure that supports approximate nearest-neighbor search.

## 28.111 IVFFlat index

```sql
CREATE INDEX idx_chunk_embedding_ivf

ON document_chunks

USING ivfflat (
    embedding vector_cosine_ops
)

WITH (lists = 100);
```

IVFFlat partitions vectors into lists and searches selected candidate lists.

| HNSW | IVFFlat |
|---|---|
| Graph-based | Cluster/list-based |
| Often strong query speed-recall trade-off | Can offer lower index-building resource requirements |
| Can require substantial memory | Requires suitable data and index tuning |

These are approximate indexes, so retrieval accuracy and performance should be evaluated against representative queries. [GitHub](https://github.com/pgvector/pgvector?utm_source=chatgpt.com)

---

## 28.112 Multi-tenant vector retrieval

Suppose a user asks:

```text
Compare the termination clauses in my uploaded contracts.
```

The vector search must respect document permissions.

Conceptually:

```sql
SELECT
    document_id,
    content

FROM document_chunks

WHERE organization_id = :organization_id

AND document_id = ANY(:authorized_document_ids)

ORDER BY embedding <=> :query_embedding

LIMIT 10;
```

The placeholders represent application-bound parameters.

### Important security principle

Do not retrieve documents from every organization and rely on the LLM to ignore unauthorized information.

Apply document-access restrictions before retrieved content is supplied to the LLM.

This is particularly important for your private spaces, contract management and Interact features.

---

## 28.113 pgvector vs FAISS vs OpenSearch

| Feature | pgvector | FAISS | OpenSearch |
|---|---|---|---|
| Primary purpose | Vector search in PostgreSQL | Vector similarity library | Distributed search platform |
| Relational joins | Yes | Not built in | Different document-oriented capabilities |
| Transaction management | PostgreSQL transactions | Application-managed | Search-oriented persistence |
| Metadata filtering | SQL | Application or index-dependent | Supported search filters |
| Full-text search | PostgreSQL capabilities | Not its primary purpose | Strong search capabilities |
| Typical use | Existing PostgreSQL applications | Local or specialized vector search | Large search applications |

For OfflineLM, FAISS or SQLite-based local storage may be convenient depending on application requirements.

For LegalOS, pgvector could be evaluated when vectors need to be closely integrated with relational permissions and metadata.

For large judicial search workloads, OpenSearch may remain appropriate because of its search-oriented infrastructure.

---

# Part U: AI-Powered Text-to-SQL

## 28.114 What is Text-to-SQL?

Text-to-SQL converts natural-language questions into SQL queries.

User asks:

```text
Which region generated the highest revenue last month?
```

The AI generates an appropriate SQL query:

```sql
SELECT
    region,
    SUM(revenue) AS total_revenue

FROM sales

WHERE transaction_date >= :start_date
AND transaction_date < :end_date

GROUP BY region

ORDER BY total_revenue DESC

LIMIT 1;
```

The application executes the validated query and returns the result.

---

## 28.115 Text-to-SQL architecture

```text
User Question
      ↓
Authenticate User
      ↓
Retrieve Authorized Database Schema
      ↓
LLM Generates SQL
      ↓
SQL Parser and Policy Validation
      ↓
Read-Only Database Connection
      ↓
Execute Bounded Query
      ↓
Verified Query Results
      ↓
LLM Generates Explanation
      ↓
Dashboard / User Response
```

---

## 28.116 Why is Text-to-SQL risky?

An LLM may generate:

| Problem | Example |
|---|---|
| Invalid SQL | Incorrect column names |
| Incorrect business logic | Average of averages |
| Unauthorized query | Retrieve another organization's data |
| Excessive query cost | Large Cartesian joins |
| Incorrect joins | Duplicate revenue totals |
| Data modification | Generate UPDATE or DELETE statements |
| Incorrect date range | Mix reporting timezone boundaries |
| Hallucinated schema | Reference nonexistent tables |

---

## 28.117 How to secure Text-to-SQL

A production implementation should use multiple protection layers.

| Protection | Purpose |
|---|---|
| Read-only database role | Prevent ordinary database modifications |
| Authorized views | Restrict accessible tables and columns |
| Tenant-level permissions | Prevent cross-organization access |
| SQL AST validation | Validate the actual query structure |
| Statement restrictions | Permit only approved query operations |
| Function restrictions | Prevent unsafe or expensive function usage |
| Statement timeout | Limit expensive execution |
| Row limit | Bound returned results |
| Query logging | Preserve auditability |
| Semantic validation | Verify business metric definitions |

Merely checking:

```python
sql.strip().upper().startswith("SELECT")
```

is not sufficient security.

A SELECT statement can still invoke functions or consume excessive resources.

---

## 28.118 Read-only PostgreSQL role

Illustrative configuration:

```sql
CREATE ROLE ai_analyst LOGIN;
```

```sql
GRANT USAGE
ON SCHEMA reporting
TO ai_analyst;
```

```sql
GRANT SELECT
ON reporting.monthly_sales
TO ai_analyst;
```

```sql
ALTER ROLE ai_analyst
SET statement_timeout = '5s';
```

Use a restricted connection and read-only transactions as additional safeguards.

Ensure the role has no unintended inherited permissions and cannot bypass the application's access policy.

---

## 28.119 Semantic layer

A semantic layer defines consistent business metrics.

For example:

```yaml
metrics:

  revenue:
    expression: SUM(net_revenue)

  profit:
    expression: SUM(net_revenue - expenses)

  profit_margin:
    expression: >
      SUM(net_revenue - expenses)
      / NULLIF(SUM(net_revenue), 0)
      * 100
```

Rather than letting the LLM invent a different formula every time, the application provides approved metric definitions.

This is particularly important for your proposed AI-powered business analytics and automated MIS reporting project.

---

# Part V: Practical Project — SQL-Powered Business Analytics

## 28.120 Problem statement

Create a reporting database that can calculate company performance, monthly growth, regional profitability, target achievement and operational alerts.

### Create the table

All monetary values are stored in rupees.

```sql
CREATE TABLE sales_performance (

    month DATE NOT NULL,

    region TEXT NOT NULL,

    revenue NUMERIC(18, 2) NOT NULL,

    expenses NUMERIC(18, 2) NOT NULL,

    target NUMERIC(18, 2) NOT NULL,

    PRIMARY KEY (month, region)

);
```

Insert the sample data:

```sql
INSERT INTO sales_performance VALUES

('2026-10-01', 'West',
 2500000, 1500000, 2600000),

('2026-10-01', 'South',
 1500000, 900000, 1600000),

('2026-10-01', 'North',
 1000000, 600000, 1000000),

('2026-11-01', 'West',
 1400000, 1600000, 2800000),

('2026-11-01', 'South',
 1200000, 900000, 1700000),

('2026-11-01', 'North',
 900000, 600000, 1000000);
```

---

## 28.121 Calculate monthly business KPIs

```sql
SELECT

    month,

    SUM(revenue) AS revenue,

    SUM(expenses) AS expenses,

    SUM(revenue - expenses) AS profit,

    ROUND(

        SUM(revenue - expenses)
        / NULLIF(SUM(revenue), 0)
        * 100,

        2

    ) AS profit_margin,

    ROUND(

        SUM(revenue)
        / NULLIF(SUM(target), 0)
        * 100,

        2

    ) AS target_achievement

FROM sales_performance

GROUP BY month

ORDER BY month;
```

Expected output:

| KPI | October | November |
|---|---:|---:|
| Revenue | ₹50L | ₹35L |
| Expenses | ₹30L | ₹31L |
| Profit | ₹20L | ₹4L |
| Profit margin | 40% | 11.43% |
| Target achievement | 96.15% | 63.64% |

---

## 28.122 Calculate monthly growth using window functions

```sql
WITH monthly AS (

    SELECT
        month,
        SUM(revenue) AS revenue,
        SUM(revenue - expenses) AS profit

    FROM sales_performance

    GROUP BY month

),

comparison AS (

    SELECT
        *,

        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_revenue,

        LAG(profit) OVER (
            ORDER BY month
        ) AS previous_profit

    FROM monthly

)

SELECT

    month,

    revenue,

    profit,

    ROUND(

        100.0
        * (revenue - previous_revenue)
        / NULLIF(previous_revenue, 0),

        2

    ) AS revenue_growth,

    ROUND(

        100.0
        * (profit - previous_profit)
        / NULLIF(previous_profit, 0),

        2

    ) AS profit_growth

FROM comparison

ORDER BY month;
```

November results:

| Metric | Change |
|---|---:|
| Revenue growth | -30% |
| Profit growth | -80% |

---

## 28.123 Identify regional contribution to decline

```sql
WITH regional AS (

    SELECT

        region,

        SUM(revenue) FILTER (
            WHERE month = DATE '2026-10-01'
        ) AS october_revenue,

        SUM(revenue) FILTER (
            WHERE month = DATE '2026-11-01'
        ) AS november_revenue

    FROM sales_performance

    GROUP BY region

),

changes AS (

    SELECT
        *,
        november_revenue - october_revenue
            AS revenue_change

    FROM regional

)

SELECT

    region,

    october_revenue,

    november_revenue,

    revenue_change,

    ROUND(

        revenue_change * 100.0

        / NULLIF(
            SUM(revenue_change) OVER (),
            0
        ),

        2

    ) AS net_change_contribution

FROM changes

ORDER BY revenue_change;
```

Expected output:

| Region | Revenue decline | Contribution |
|---|---:|---:|
| West | ₹11 lakh | 73.33% |
| South | ₹3 lakh | 20% |
| North | ₹1 lakh | 6.67% |

The West region accounts for the largest share of the company's observed revenue decline.

This does not establish why its revenue declined.

---

## 28.124 Generate business alerts

```sql
SELECT

    month,

    region,

    revenue,

    revenue - expenses AS profit,

    CASE

        WHEN revenue - expenses < 0

            THEN 'Critical'

        WHEN target = 0

            THEN 'Target unavailable'

        WHEN revenue / target < 0.75

            THEN 'High'

        WHEN revenue = 0

            THEN 'Margin unavailable'

        WHEN
            (revenue - expenses)
            / revenue < 0.20

            THEN 'Medium'

        ELSE 'Normal'

    END AS alert_level

FROM sales_performance;
```

November output:

| Region | Alert |
|---|---|
| West | Critical |
| South | High |
| North | Normal |

These alert rules are illustrative business policies, not universal financial thresholds.

---

## 28.125 Send SQL results to an LLM

The database returns verified metrics:

```json
{
  "month": "2026-11",
  "revenue": 3500000,
  "expenses": 3100000,
  "profit": 400000,
  "profit_margin": 11.43,
  "revenue_growth": -30,
  "profit_growth": -80,
  "west_decline_contribution": 73.33
}
```

An LLM can generate an explanation such as:

> November revenue declined by 30%, while profitability decreased by 80%. The West region contributed 73.33% of the net revenue decline and requires prioritized investigation.
>
> Further analysis of regional sales volumes, customer retention and expense categories is necessary before determining the underlying causes.

This demonstrates the ideal separation:

```text
SQL
 ↓
Calculate verified numerical metrics

Python
 ↓
Transform and validate results

LLM
 ↓
Interpret the verified findings

Dashboard
 ↓
Present actionable information
```

---

# Part W: Practical SQL Coding Interview Questions

## Question 1: Find duplicate email addresses

```sql
SELECT
    email,
    COUNT(*) AS occurrences
FROM users
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;
```

---

## Question 2: Find departments with more than five employees

```sql
SELECT
    department,
    COUNT(*) AS employee_count
FROM employees
GROUP BY department
HAVING COUNT(*) > 5;
```

---

## Question 3: Find customers without orders

```sql
SELECT *
FROM customers c
WHERE NOT EXISTS (

    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id

);
```

---

## Question 4: Find the highest salary in each department

```sql
SELECT
    department,
    MAX(salary) AS highest_salary
FROM employees
GROUP BY department;
```

To retrieve employee names as well, use a suitable window function or join.

---

## Question 5: Find all employees receiving the highest salary

```sql
SELECT
    name,
    salary
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
);
```

Result:

```text
Neha  | 80000

Sneha | 80000
```

---

## Question 6: Find the Nth-highest distinct salary

```sql
WITH ranked AS (

    SELECT

        salary,

        DENSE_RANK() OVER (
            ORDER BY salary DESC
        ) AS salary_rank

    FROM employees
    WHERE salary IS NOT NULL

)

SELECT DISTINCT salary
FROM ranked
WHERE salary_rank = :n;
```

---

## Question 7: Find employees joining during the previous calendar month

```sql
SELECT *
FROM employees
WHERE joining_date >=
      DATE_TRUNC(
          'month',
          CURRENT_DATE
      ) - INTERVAL '1 month'

AND joining_date <
      DATE_TRUNC(
          'month',
          CURRENT_DATE
      );
```

---

## Question 8: Find total daily LLM usage by module

```sql
SELECT

    (created_at AT TIME ZONE
        'Asia/Kolkata')::date AS usage_date,

    module,

    COUNT(*) AS request_count,

    SUM(input_tokens) AS input_tokens,

    SUM(output_tokens) AS output_tokens,

    SUM(
        input_tokens + output_tokens
    ) AS total_tokens

FROM llm_usage

GROUP BY 1, 2

ORDER BY 1, 2;
```

This groups timestamp-aware request records using Indian business-day boundaries.

---

## Question 9: Calculate P95 API latency

```sql
SELECT

    module,

    AVG(latency_ms) AS average_latency,

    PERCENTILE_CONT(0.95)

        WITHIN GROUP (
            ORDER BY latency_ms
        ) AS p95_latency

FROM api_usage

GROUP BY module;
```

This could support your LLM performance and monitoring dashboard.

---

## Question 10: Calculate document processing success rate

```sql
SELECT

    COUNT(*) AS total_jobs,

    COUNT(*) FILTER (
        WHERE status = 'completed'
    ) AS completed_jobs,

    ROUND(

        COUNT(*) FILTER (
            WHERE status = 'completed'
        ) * 100.0

        / NULLIF(COUNT(*), 0),

        2

    ) AS completion_percentage

FROM document_jobs;
```

This calculates completion as a percentage of all jobs. If the desired metric is success rate among terminal jobs, the denominator should instead include only the relevant completed and failed jobs.

---

## Question 11: Find contracts expiring within 30 days

```sql
SELECT *
FROM contracts
WHERE expiry_date >= CURRENT_DATE

AND expiry_date <=
    CURRENT_DATE + 30;
```

Useful for your CLM renewal dashboard and notifications.

---

## Question 12: Find duplicate judicial source records

```sql
SELECT

    source,

    source_document_id,

    COUNT(*) AS occurrences

FROM raw_documents

GROUP BY
    source,
    source_document_id

HAVING COUNT(*) > 1;
```

A database uniqueness constraint can prevent these duplicates from being introduced into the canonical source-record table.

---

## Question 13: Find the latest record per document

```sql
SELECT DISTINCT ON (document_id)

    document_id,

    status,

    updated_at

FROM document_processing_history

ORDER BY

    document_id,

    updated_at DESC,

    id DESC;
```

---

## Question 14: Find total usage per organization and rank organizations

```sql
WITH organization_usage AS (

    SELECT

        organization_id,

        SUM(
            input_tokens + output_tokens
        ) AS total_tokens

    FROM llm_usage

    GROUP BY organization_id

)

SELECT

    *,

    DENSE_RANK() OVER (

        ORDER BY total_tokens DESC NULLS LAST

    ) AS usage_rank

FROM organization_usage;
```

---

## Question 15: Find records that are missing master court mappings

```sql
SELECT
    j.document_id,
    j.court_id
FROM judgments j

LEFT JOIN court_master c
    ON j.court_id = c.id

WHERE c.id IS NULL;
```

This is useful for judicial metadata validation and ingestion reconciliation.

---

# Part X: Important SQL Interview Questions and Answers

| Interview question | Interview-ready answer |
|---|---|
| **1. What is DBMS?** | Software for storing, retrieving and managing databases. |
| **2. What is RDBMS?** | A database management system based on relational data structures. |
| **3. What is SQL?** | Structured Query Language used to interact with relational databases. |
| **4. SQL vs NoSQL?** | Relational data models versus various nonrelational data models. |
| **5. What is a primary key?** | A selected non-NULL unique row identifier. |
| **6. What is a foreign key?** | A constraint referencing a key in another or the same table. |
| **7. What is a composite key?** | A key containing multiple columns. |
| **8. What is normalization?** | Organizing relations to reduce redundancy and dependency-related anomalies. |
| **9. What is 1NF?** | A normal form involving atomic domain values and no repeating groups. |
| **10. What is 2NF?** | Eliminates partial dependencies of non-prime attributes on candidate keys. |
| **11. What is 3NF?** | Addresses inappropriate transitive dependencies and related dependency conditions. |
| **12. What is BCNF?** | Requires every nontrivial functional dependency determinant to be a super key. |
| **13. What is denormalization?** | Introducing selected redundancy for practical read or reporting requirements. |
| **14. WHERE vs HAVING?** | WHERE filters rows; HAVING filters groups. |
| **15. COUNT(*) vs COUNT(column)?** | COUNT(*) counts rows; COUNT(column) excludes NULL values. |
| **16. INNER JOIN vs LEFT JOIN?** | Inner returns matches; left retains all left rows. |
| **17. What is a self join?** | Joining a table with itself. |
| **18. UNION vs UNION ALL?** | UNION removes duplicate result rows; UNION ALL retains them. |
| **19. What is a subquery?** | A query nested within another query. |
| **20. What is a CTE?** | A named intermediate query defined using WITH. |
| **21. What is a window function?** | A calculation over related rows without collapsing the original result rows. |
| **22. ROW_NUMBER vs RANK vs DENSE_RANK?** | Unique sequential numbering versus tied ranks with or without gaps. |
| **23. What is LAG?** | Access a previous row's value within an ordered window. |
| **24. What is LEAD?** | Access a following row's value within an ordered window. |
| **25. What is an index?** | An auxiliary structure supporting efficient data access. |
| **26. What is a composite index?** | An index containing multiple indexed columns. |
| **27. What is a partial index?** | An index covering records satisfying a predicate. |
| **28. What is a GIN index?** | An inverted-style index useful for supported JSONB, array and text-search operations. |
| **29. What is EXPLAIN ANALYZE?** | Execute a statement and report its actual execution characteristics. |
| **30. What is ACID?** | Atomicity, Consistency, Isolation and Durability. |
| **31. What is a transaction?** | A logical unit of database work. |
| **32. What is MVCC?** | Multi-Version Concurrency Control. |
| **33. What is WAL?** | Write-Ahead Log supporting durability and recovery. |
| **34. What is VACUUM?** | PostgreSQL maintenance that handles obsolete tuple storage and related responsibilities. |
| **35. What is a deadlock?** | A cyclic dependency involving transactions waiting for resources. |
| **36. What is optimistic locking?** | Detect conflicting updates using versions or equivalent conditions. |
| **37. What is pessimistic locking?** | Acquire locks before performing conflicting operations. |
| **38. What is a view?** | A named query. |
| **39. What is a materialized view?** | A stored query result requiring refresh. |
| **40. What is a trigger?** | Database logic executed in response to defined database events. |
| **41. JSON vs JSONB?** | Textual JSON representation versus a decomposed binary representation with richer indexing support. |
| **42. What is an ORM?** | Object-Relational Mapping between application objects and relational data. |
| **43. What is the N+1 problem?** | Repeated related-object queries following an initial query. |
| **44. select_related vs prefetch_related?** | SQL joins for suitable single-valued relations versus additional queries for related objects and collections. |
| **45. What is connection pooling?** | Reusing database connections rather than repeatedly creating them. |
| **46. What is PgBouncer?** | A PostgreSQL connection pooler. |
| **47. What is SQL injection?** | Untrusted input being interpreted as SQL instructions. |
| **48. What is pgvector?** | A PostgreSQL extension for vector storage and similarity search. |
| **49. What is Text-to-SQL?** | Generating SQL queries from natural-language questions. |
| **50. How do you secure AI-generated SQL?** | Restricted database access, structural SQL validation, authorization, execution limits and semantic checks. |

---

# Part Y: Scenario-Based Interview Questions

## Scenario 1: Your PostgreSQL query takes 30 seconds

**Suggested answer:**

I would first inspect the query execution plan using `EXPLAIN (ANALYZE, BUFFERS)` in an appropriate environment.

I would investigate sequential scans, inefficient joins, unnecessary sorting, incorrect row estimates and missing indexes.

I would also check whether the query retrieves more data than required.

Depending on the findings, I would optimize indexes, rewrite the query, introduce pagination or maintain suitable analytical summaries.

---

## Scenario 2: Two users consume the same organization's available token quota simultaneously

I would avoid relying on separate unprotected read-and-update operations.

I would use an atomic conditional update or an appropriate row-locking transaction to ensure the deduction occurs only when sufficient quota remains.

I would also maintain idempotent request identifiers and a usage ledger to prevent duplicate deductions.

---

## Scenario 3: Your dashboard repeatedly aggregates 100 million records

I would investigate database-side aggregation, time-based partitioning, suitable indexes, materialized views and precomputed summary tables.

For daily or monthly KPIs, maintaining aggregated results incrementally may be much more efficient than repeatedly scanning every underlying transaction.

I would clearly define data freshness requirements before selecting the aggregation strategy.

---

## Scenario 4: Your application becomes slow because of Django ORM queries

I would inspect the generated SQL and identify query counts.

Common problems include N+1 queries, unnecessary fields, repeated queryset evaluation and inefficient filtering.

I would use `select_related()`, `prefetch_related()`, appropriate indexes and database-side aggregations where applicable.

---

## Scenario 5: Your FastAPI service runs out of database connections

I would review pool configuration, worker counts, application replicas and database connection limits.

I would investigate whether sessions are being closed correctly and whether long-running transactions remain open during LLM calls.

I would introduce appropriately bounded connection pools and consider a connection pooler such as PgBouncer if justified.

---

## Scenario 6: You need to store millions of structured LLM extraction results

I would use a hybrid relational and JSONB schema.

Frequently queried identifiers, dates and foreign keys would be stored in typed relational columns.

Flexible extraction-specific fields could be stored in JSONB.

I would implement appropriate constraints, indexes, partitioning, schema versioning and document provenance.

---

## Scenario 7: Your AI agent must query a company's database

I would expose approved read-only database tools rather than provide unrestricted database access.

The agent would receive only the authorized schema and business metric definitions.

Generated queries would undergo structural and semantic validation, with tenant restrictions, timeouts, result limits and audit logging.

The LLM would explain verified query results rather than fabricate numerical answers.

---

## Scenario 8: You need vector search without introducing another database

I would evaluate pgvector because it integrates vector similarity search with PostgreSQL.

This would allow embeddings, document metadata and relational authorization information to coexist.

I would compare exact search with approximate indexing and benchmark retrieval accuracy, latency, filtering behavior and storage requirements before selecting the implementation.

---

## Scenario 9: Your judicial database contains duplicate documents

I would distinguish source-record duplication from logical document duplication.

For source records, I would introduce appropriate composite uniqueness constraints.

For logical duplicates, I would use normalized metadata, document fingerprints and verified canonical identifiers.

Source-to-canonical mappings would be retained to preserve provenance.

---

## Scenario 10: Your LLM batch result is saved, but the usage record is missing

I would examine whether the related database operations were coordinated within an appropriate transaction.

Where the response and usage record represent one required logical persistence operation, I would commit them together.

For changes spanning separate services, I would consider durable events, idempotent consumers and reconciliation rather than assuming a single local database transaction can cover every external operation.

---

# Part Z: Relating SQL to Your Professional Experience

Your existing projects give you several strong examples for database-related interview questions.

| Your project or feature | Relevant database concept |
|---|---|
| Django application backend | ORM and relational modeling |
| FastAPI microservice | Async SQLAlchemy |
| InteractContext | Session-state persistence |
| ContextLog | Conversation history |
| Batch audit logs | Job lifecycle management |
| MissingGreenlet resolution | Async database access |
| Judicial metadata | Relational and JSONB schemas |
| Court and judge master data | Foreign keys and normalization |
| Canonical document UUID | Stable primary keys |
| Source-to-canonical mapping | Relational integrity |
| Judicial data deduplication | Composite uniqueness constraints |
| LLM usage dashboard | Aggregation and window functions |
| Daily/hourly token monitoring | Time-series SQL |
| Billing and quota allocation | ACID and concurrency |
| Subscription upgrades | Transaction consistency |
| Private spaces | Object-level authorization |
| Contract approval workflow | Transactional status updates |
| Contract expiry notifications | Date queries |
| Case tracking | Latest-record selection |
| RDS deployment | Managed database infrastructure |
| OfflineLM | Local database and vector storage |
| AI business analytics project | Text-to-SQL and verified metrics |

## How to explain your SQL experience during the interview

> I have experience working with PostgreSQL through Django ORM and asynchronous SQLAlchemy in AI-powered legal technology applications.
>
> My work involves managing document metadata, user sessions, conversation history, processing job states and LLM usage records.
>
> I understand relational schema design, joins, indexing, transactions, asynchronous database operations and connection management.
>
> For business analytics, I would use SQL aggregations, CTEs and window functions to calculate verified metrics such as revenue, profitability, growth, token usage and operational performance.
>
> I also understand how PostgreSQL can support AI applications through JSONB storage, vector extensions and controlled natural-language database querying.

When presenting your experience, distinguish features you have implemented from approaches you understand or propose.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| DBMS | Database management software |
| RDBMS | Relational database management |
| DDL | Define database structure |
| DML | Modify data |
| DQL | Retrieve data |
| DCL | Control access |
| TCL | Control transactions |
| Primary key | Unique row identity |
| Foreign key | Relationship integrity |
| 1NF | Atomic values |
| 2NF | No partial dependencies |
| 3NF | Address transitive dependencies |
| BCNF | Every nontrivial determinant is a super key |
| GROUP BY | Group and summarize |
| HAVING | Filter groups |
| CASE WHEN | Conditional logic |
| JOIN | Combine related records |
| CTE | Named intermediate query |
| Window function | Calculate without collapsing rows |
| ROW_NUMBER | Sequential numbering |
| RANK | Ranking with gaps |
| DENSE_RANK | Ranking without gaps |
| LAG | Previous value |
| LEAD | Next value |
| B-tree | General-purpose ordered index |
| GIN | Inverted-style index |
| BRIN | Block-range summaries |
| Partial index | Index selected rows |
| EXPLAIN | Estimated query plan |
| EXPLAIN ANALYZE | Actual execution information |
| ACID | Transaction guarantees |
| WAL | Write-Ahead Log |
| MVCC | Multiple row versions |
| VACUUM | Obsolete tuple maintenance |
| Deadlock | Cyclic resource waiting |
| View | Stored query definition |
| Materialized view | Stored query result |
| Trigger | Event-driven database logic |
| JSONB | Queryable structured JSON representation |
| ORM | Object-relational mapping |
| N+1 | Repeated related-record queries |
| Connection pool | Reusable connections |
| pgvector | PostgreSQL vector search |
| Text-to-SQL | Natural language converted into SQL |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| SELECT, WHERE and GROUP BY | Very High |
| WHERE vs HAVING | Very High |
| SQL joins | Very High |
| Subqueries | Very High |
| CTEs | Very High |
| Window functions | Very High |
| ROW_NUMBER, RANK and DENSE_RANK | Very High |
| LAG and LEAD | Very High |
| Business KPI calculations | Very High |
| Second-highest and Nth-highest salary | Very High |
| Database indexes | Very High |
| EXPLAIN ANALYZE | Very High |
| ACID properties | Very High |
| Transactions and concurrency | Very High |
| Django ORM | Very High |
| N+1 query optimization | Very High |
| SQLAlchemy async operations | Very High |
| Connection pooling | Very High |
| Text-to-SQL | Very High |
| SQL injection prevention | Very High |
| JSONB | High |
| pgvector | High |
| MVCC | High |
| WAL | High |
| Isolation levels | High |
| Materialized views | High |
| Database normalization | High |
| Deadlocks | High |
| PostgreSQL internal architecture | Medium to High |
| Recursive CTEs | Medium to High |
| Stored procedures and triggers | Medium |

The SQL and Python examples are educational and have not been executed against your database. Example schemas, pool sizes, index choices and business rules should be adapted and tested before production use.

---

# The Most Important Takeaway

For your AI Engineer role, SQL should be treated as the foundation of reliable structured-data analysis.

```text
POSTGRESQL
    → Store reliable structured information

SQL
    → Retrieve and calculate accurate metrics

INDEXES
    → Optimize data access

TRANSACTIONS
    → Maintain consistency

DJANGO ORM / SQLALCHEMY
    → Integrate databases with Python

JSONB
    → Store flexible AI extraction outputs

PGVECTOR
    → Enable semantic retrieval

TEXT-TO-SQL
    → Enable natural-language data queries

LLM
    → Explain verified findings

DASHBOARD
    → Present actionable business insights
```

**Do not use an LLM to perform calculations that SQL can execute accurately, efficiently and deterministically.**

---

# Preparation Progress: 28/48 Topics (58.33%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 11/17 | 64.71% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **28/48** | **58.33%** |

`████████████░░░░░░░░` **58.33%**

---

# Next: Topic 29 — Excel Automation Using Python

This is particularly important because your target role explicitly requires automating repetitive reporting activities and developing MIS reports.

| Upcoming concept | What you will learn |
|---|---|
| Excel automation | Automate spreadsheet operations |
| Pandas | Read and transform Excel datasets |
| OpenPyXL | Create and modify workbooks |
| XlsxWriter | Generate formatted Excel reports |
| Workbook and worksheet | Excel file structure |
| Cell formatting | Professional report presentation |
| Excel formulas | Automated calculations |
| Conditional formatting | Highlight business performance |
| Data validation | Controlled spreadsheet input |
| Excel charts | Automated visual reporting |
| Pivot tables | Summarize business information |
| Multiple worksheets | Consolidated MIS reports |
| VLOOKUP and XLOOKUP | Data lookup concepts |
| SUMIF and SUMIFS | Conditional aggregation |
| COUNTIF and COUNTIFS | Conditional counting |
| Excel templates | Reusable reporting formats |
| Large Excel files | Memory-efficient processing |
| Excel to PostgreSQL | Automated data ingestion |
| PostgreSQL to Excel | Automated reporting |
| AI-powered Excel analysis | Natural-language insights |
| Email automation | Deliver recurring reports |
| Practical project | Automated monthly business MIS workbook |

The next topic will help you understand how to **replace repetitive manual Excel reporting with Python and AI-powered automation**.

Say **Next** to continue with Topic 29.
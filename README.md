# Azure Data Engineering Journey

## About This Repository

This repository documents my structured, hands-on learning journey in Azure Data Engineering, progressing from foundational concepts to practical data pipelines and production-style engineering scenarios.

The goal is to develop skills in data ingestion, transformation, storage, data quality, orchestration, troubleshooting, and cloud-based data platform development.

## Technologies and Skills

The learning roadmap includes:

- **SQL Server:** Advanced SQL, joins, CTEs, window functions, and query optimization.
- **Python:** Programming, Pandas, REST APIs, ETL, and automation.
- **Azure:** Azure SQL, ADLS Gen2, Azure Data Factory, and cloud fundamentals.
- **Azure Databricks:** PySpark, distributed processing, and Delta Lake.
- **Data Architecture:** Medallion architecture, incremental loading, and CDC.
- **Data Modeling:** Fact tables, dimension tables, star schemas, and SCD.
- **Power BI:** Power Query, DAX, dashboards, and data visualization.
- **Azure AI:** Azure AI Search, embeddings, RAG, and AI-assisted analytics.
- **Production Engineering:** Data quality, testing, monitoring, security, and CI/CD.
- **Git and GitHub:** Version control and technical documentation.

## Learning Progress

| Module | Status |
|---|---|
| 01 — Data Engineering Fundamentals | Completed |
| 02 — SQL and Advanced Database Development | In Progress |
| 03 — Python, Pandas, APIs, and ETL | Planned |
| 04 — Azure Fundamentals, Azure SQL, and ADLS Gen2 | Planned |
| 05 — Azure Data Factory | Planned |
| 06 — Azure Databricks and PySpark | Planned |
| 07 — Delta Lake, Medallion Architecture, and CDC | Planned |
| 08 — Data Modeling and Data Warehousing | Planned |
| 09 — Power BI, Power Query, and DAX | Planned |
| 10 — Security, Monitoring, Testing, and CI/CD | Planned |
| 11 — Azure AI, Embeddings, and RAG | Planned |
| 12 — RetailOps 360 Capstone Project | Planned |

**Target Completion:** January 31, 2027

**Daily Study Target:** 8 hours

Every module includes deep learning, industry use cases, hands-on labs,
troubleshooting, interview Q&A, notes, and GitHub documentation.

## Module 01 — Data Engineering Fundamentals

### Concepts Introduced

- Data and Data Engineering
- Data sources and ingestion
- Data storage and transformation
- Data pipelines and monitoring
- ETL vs. ELT
- Structured, semi-structured, and unstructured data
- Database, table, row, column, and schema
- Primary keys and data quality fundamentals

### Current Hands-on Progress

- Verified Git installation on Ubuntu.
- Verified Python installation.
- Created a dedicated Azure Data Engineering workspace.
- Created initial technical learning notes.

Local SQL Server Day 1 Practical Completed.Azure Cloud deployment is pending.

### Day 1 — SQL Server Hands-on Lab

**Environment:** Ubuntu 24.04 LTS, Microsoft SQL Server 2025 Enterprise Developer Edition, sqlcmd.

**Database:** RetailOps360  
**Table:** dbo.customers

**Completed Tasks:**
- Installed and configured Microsoft SQL Server 2025.
- Connected to SQL Server using sqlcmd.
- Created and verified the RetailOps360 database.
- Created the dbo.customers table.
- Practiced single-row and multi-row INSERT statements.
- Executed SELECT queries to retrieve customer records.
- Troubleshot invalid column name errors (Msg 207).
- Tested duplicate primary key rejection (Msg 2627).
- Verified stored records using COUNT(*).

**Validation Results:**
- Total customer records: 4
- Primary key duplicate test: Rejected as expected
- Existing customer records: Preserved

**Skills Practiced:**
SQL DDL, DML, database schemas, primary keys, data integrity, troubleshooting, and basic validation.

**Scope:** Local SQL Server learning lab. Azure cloud deployment is planned for future modules.

## Module 02 — SQL and Database Development

### Day 2 — SQL Querying and Data Quality (Completed)

**Environment:** SQL Server 2025 on Ubuntu 24.04, using sqlcmd.

**Database:** RetailOps360
**Table:** dbo.customers

**SQL Skills Practiced:**
- SELECT, column aliases, and WHERE filtering
- Comparison operators and AND, OR, NOT
- ORDER BY with ascending, descending, and multiple-column sorting
- DISTINCT and COUNT(DISTINCT)
- IS NULL, IS NOT NULL, and SQL three-valued logic
- COUNT(*), COUNT(column), LEN(), and DATALENGTH()
- Targeted UPDATE statements with WHERE
- SQL syntax troubleshooting and data validation

**Verified Lab Results:**
- Total customer records: 8
- Non-NULL city records: 7
- Unique non-NULL city values: 6
- Customer 107 (SUNNY): Empty city string
- Customer 108 (AKHIL): Actual SQL NULL
- Final data quality query: Identified both incomplete city records

**Engineering Lessons:**
- NULL and empty strings are different.
- Non-NULL data is not necessarily valid business data.
- Empty strings can affect DISTINCT and COUNT results.
- WHERE clauses are essential for targeted updates.
- SQL query results must be validated against business requirements.
- Whitespace-only values require additional validation.

**Scope:** Completed and verified in the local SQL Server learning lab.
Azure implementation and advanced SQL topics remain in progress.

### Day 3 — SQL Aggregations and Sales Reporting

**Environment:** Local SQL Server 2025, RetailOps360 database.

**Completed Hands-on:**
- Created dbo.orders with primary key, foreign key, and CHECK constraints.
- Inserted and verified five sample retail orders.
- Practiced SUM(), AVG(), MIN(), MAX(), and COUNT().
- Applied WHERE filters to aggregate calculations.
- Built status-wise and customer-wise reports using GROUP BY.
- Filtered grouped results using HAVING.
- Investigated SQL syntax and metadata errors.

**Verified Results:**
- Total orders: 5
- Total order amount: 6400.00
- Delivered orders: 3
- Delivered order amount: 3500.00
- Average order amount: 1280.00
- Lowest order amount: 400.00
- Highest order amount: 2500.00

**Final Business Challenge — DE-206:**
Identified customers whose non-cancelled order amounts total
at least 1000. Verified customers: 101, 102, and 104.

**Engineering Lessons:**
- WHERE filters individual rows before grouping.
- GROUP BY creates business reporting groups.
- HAVING filters aggregated groups.
- Order amounts are not automatically recognized revenue.
- Financial calculations must follow verified business rules.
- AI-assisted reporting should use validated SQL metrics.

**Status:** Day 3 local SQL hands-on completed.
Advanced SQL, Azure deployment, and AI implementation remain in progress.

### Day 4 — SQL JOINs and Data Reconciliation

**Environment:** SQL Server 2025, RetailOps360 database.

**Completed Skills:**
- INNER JOIN and filtering with WHERE
- LEFT JOIN and LEFT anti-join patterns
- RIGHT JOIN and equivalent LEFT JOIN queries
- FULL OUTER JOIN
- ON vs WHERE filtering differences
- One-to-many relationships and join row counts
- CTE and UNION ALL fundamentals
- Missing relationship and orphan order detection
- SQL logical error investigation

**Verified Practical Results:**
- Customer records: 8
- Order records: 5
- INNER JOIN result: 5 rows
- Customer-preserving LEFT JOIN: 9 rows
- Customers without orders: 4
- Simulated orphan order: 9999 referencing customer 999
- Final reconciliation simulation: 5 unmatched rows

**Production Engineering Lessons:**
- Validate JOIN conditions and business relationships.
- Incorrect JOIN predicates can inflate result counts.
- LEFT and RIGHT JOIN preserve different inputs.
- ON and WHERE placement can change outer JOIN results.
- Data reconciliation helps identify missing relationships.
- SQL-verified data quality results can support AI-assisted incident analysis.

**Status:** Day 4 local SQL practicals completed and verified.
Advanced SQL and Azure AI implementation remain in progress.

### Day 5 — SQL Subqueries and Data Validation

**Environment:** Microsoft SQL Server 2025, Ubuntu 24.04, RetailOps360 database.

**SQL Script:** [`sql/day05_subqueries.sql`](sql/day05_subqueries.sql)

#### Topics Practiced

- Scalar subqueries in SELECT and WHERE clauses
- Above-average order analysis
- Multi-row subqueries using IN and NOT IN
- Duplicate values in subquery results
- EXISTS and NOT EXISTS
- SQL NULL handling and three-valued logic
- Correlated subqueries
- Customer-wise order counts
- LEFT JOIN and GROUP BY comparisons
- COUNT(*) versus COUNT(column)
- SQL troubleshooting and result validation

#### Verified Practical Results

| Validation | Result |
|---|---|
| Total customers | 8 |
| Total orders | 5 |
| Customers with delivered orders | 3 |
| Customers without orders | 4 |
| NOT IN with simulated NULL | 0 rows |
| NOT EXISTS with simulated NULL | 4 rows |
| NULL-filtered NOT IN | 4 rows |
| Correlated customer order count | 8 rows |
| LEFT JOIN customer order count | 8 rows |

#### SQL Troubleshooting

- Investigated scalar subqueries returning multiple rows (SQL Server Msg 512).
- Demonstrated the NULL-related NOT IN reporting problem.
- Compared equivalent SQL approaches for business correctness.
- Verified why COUNT(*) and COUNT(column) differ with LEFT JOIN.

#### Production Engineering Lessons

- SQL queries must implement verified business requirements.
- Successful query execution does not guarantee correct business results.
- NULL values require explicit data quality investigation.
- Unmatched records must not inflate business metrics.
- Query performance should be evaluated using execution plans and representative datasets.

#### Validation

The Day 5 SQL script was executed against the local RetailOps360 database using sqlcmd with error checking enabled.

**Execution status:** Successful (exit code 0).

**Scope:** Local SQL Server practical. Azure cloud and AI implementation remain planned.

### Day 6 — SQL Common Table Expressions (CTEs)

**Environment:** Ubuntu 24.04 LTS, Microsoft SQL Server 2025 Developer Edition, RetailOps360 database.

**Focus:** Organizing SQL transformations using Common Table Expressions and comparing CTEs with derived-table subqueries.

**Completed Hands-on Exercises:**

- Created a CTE to retrieve delivered orders.
- Filtered business records using `WHERE` conditions inside a CTE.
- Referenced a named CTE from an outer query.
- Calculated delivered order counts using `COUNT(*)`.
- Calculated delivered order amounts using `SUM()`.
- Implemented equivalent reporting logic using a derived-table subquery.
- Compared query structure, readability, and CTE scope.

**Verified Results:**

| Validation | Actual Result |
|---|---|
| Delivered orders | 3 |
| Delivered order amount | 3500.00 |
| CTE aggregation | Passed |
| Derived-table aggregation | Passed |
| CTE and subquery result comparison | Matched |

**Engineering Lessons:**

- CTEs help structure readable SQL transformations.
- A CTE is scoped to the immediately following SQL statement.
- CTEs do not create permanent database tables.
- CTEs and derived tables can produce equivalent results.
- CTEs do not automatically guarantee better query performance.
- Business calculations must be validated against source records.

**SQL Implementation:** `sql/day06_cte_fundamentals.sql`

**Status:** Day 6 Topic 1 completed and verified. Additional Day 6 SQL practice remains in progress.

#### Topic 2 — CTE-Based Customer Reporting

**Business Requirement:** Generate a customer-wise report showing successfully delivered order counts and total delivered order amounts.

**Implementation:**

- Filtered delivered orders using a Common Table Expression.
- Joined the filtered CTE result with the customers table.
- Retrieved customer names and delivered order amounts.
- Calculated customer-wise order counts using `COUNT(*)`.
- Calculated customer-wise totals using `SUM()`.
- Grouped results using `GROUP BY`.
- Validated grouping rules and investigated SQL Server error Msg 8120.

**Verified Results:**

| Customer | Delivered Orders | Delivered Amount |
|---|---:|---:|
| RAVI | 1 | 1500.00 |
| MANI | 1 | 750.00 |
| SUVARNA | 1 | 1250.00 |

**Engineering Insights:**

- CTEs can be joined with database tables to build business reports.
- Aggregation levels must match business reporting requirements.
- Incorrect grouping can cause SQL errors or inaccurate metrics.
- Customers without matching delivered orders are excluded by the current `INNER JOIN`.
- Delivered order amounts should not automatically be treated as recognized revenue without confirmed business rules.

**SQL Implementation:** `sql/day06_cte_customer_reporting.sql`

**Environment:** Local SQL Server 2025 on Ubuntu 24.04 LTS.

**Status:** Topic 2 hands-on implementation completed and verified. Azure cloud deployment remains pending.

## Flagship Project — RetailOps 360

### Production-Style Azure Data Reliability and Revenue Analytics Platform

The planned capstone will simulate a retail business processing orders, customers, payments, and refunds.

**Planned capabilities:**

- Multi-source data ingestion
- Incremental data loading
- Bronze, Silver, and Gold data layers
- Data validation and duplicate detection
- Revenue and refund reconciliation
- Late-arriving data processing
- Pipeline failure investigation and recovery
- Monitoring and operational documentation
- Power BI dashboards and DAX business metrics
- Fact and dimension data modeling
- Security, CI/CD, and production reliability
- Azure AI-powered incident investigation and RAG

Implementation details and verified results will be added as the project progresses.

## Engineering Approach

Each topic follows a practical learning workflow:

1. Understand the concept and its technical foundations.
2. Examine realistic industry use cases.
3. Implement hands-on exercises.
4. Investigate errors and troubleshooting scenarios.
5. Practice technical interview questions.
6. Document completed work.
7. Maintain source code through Git and GitHub.

## Project Integrity

This repository distinguishes conceptual learning, local simulations, and actual Azure deployments. Only verified implementations will be documented as completed projects.

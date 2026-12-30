# Azure Data Engineering Journey

> **Detailed concept-by-concept coverage & job-readiness evidence:** [MASTER_SKILL_COVERAGE.md](MASTER_SKILL_COVERAGE.md). This expands the original 12-module plan; no new roadmap or reset.

## About This Repository

This repository documents my structured, hands-on learning journey in Azure Data Engineering, progressing from foundational concepts to practical data pipelines and production-style engineering scenarios.

The goal is to develop skills in data ingestion, transformation, storage, data quality, orchestration, troubleshooting, and cloud-based data platform development.

## Technologies and Skills

The learning roadmap includes:

- **SQL Server:** T-SQL, joins, CTEs, window functions, views, stored procedures, transactions, indexes, execution plans, and performance tuning.
- **Python:** Programming fundamentals, virtual environments, Pandas, REST APIs, CSV, JSON, Parquet, logging, testing, and ETL automation.
- **Azure Fundamentals:** Azure Portal, Azure CLI, subscriptions, resource groups, regions, networking basics, and cost management.
- **Azure Storage:** Azure SQL, ADLS Gen2, storage accounts, containers, RBAC, and ACLs.
- **Azure Data Factory:** Linked services, datasets, integration runtimes, copy activities, parameters, triggers, monitoring, and error handling.
- **Azure Databricks:** PySpark, Spark SQL, distributed processing, Auto Loader, Unity Catalog, Lakeflow Jobs, and Lakeflow Pipelines.
- **Delta Lake:** Medallion architecture, MERGE, incremental loading, CDC, checkpointing, schema evolution, and optimization.
- **Data Modeling:** Fact tables, dimension tables, star schemas, surrogate keys, SCD Type 1 and Type 2, and data warehousing.
- **Power BI:** Power Query, DAX, semantic models, dashboards, Power BI Service, scheduled refresh, and row-level security.
- **Production Engineering:** Data quality, automated testing, GitHub Actions, CI/CD, monitoring, security, governance, recovery, and cost optimization.
- **Azure AI:** Microsoft Foundry, Azure OpenAI, Azure AI Search, embeddings, vector search, RAG, evaluation, and AI-assisted analytics.
- **Git and GitHub:** Version control, branching, pull requests, project documentation, and collaborative development.

## Learning Progress

| Module | Core Topics and Tools | Status |
|---|---|---|
| 01 — Data Engineering Fundamentals | ETL/ELT, OLTP/OLAP, batch/streaming, business requirements, SLAs, data contracts, file formats; Linux/bash, Git/GitHub workflow; requirements and data contracts | Completed |
| 02 — SQL and Advanced Database Development | SQL Server, joins, CTEs, window functions, views, stored procedures, transactions, indexes, execution plans, query tuning; data types, type conversions, DDL/DML, conditional/date/string functions, NULL semantics; advanced/rare SQL reference | ✅ Core Learning Completed |
| 03 — Python, Pandas, APIs, and ETL | Python, Pandas, Requests, PyArrow, Pytest, CSV/JSON/Parquet, logging, exception handling; Python types/OOP/typing/async, API pagination/auth/retries, NumPy, Arrow/Parquet internals, automated tests | ✅ Guided learning complete; follow-ups open |
| 04 — Azure Fundamentals, Azure SQL, and ADLS Gen2 | Azure Portal, Azure CLI, subscriptions, resource groups, Azure SQL, ADLS Gen2, RBAC, ACLs, storage security; Entra ID/managed identity, Key Vault, private endpoints/DNS, cost budgets, ADLS ACLs and Azure SQL performance | In progress — A01–A08 guided labs complete, A09 next |
| 05 — Azure Data Factory | Linked services, datasets, integration runtimes, copy activities, data flows, parameters, triggers, retries, monitoring; control-flow activities, expressions, schema drift, self-hosted IR, idempotent replay, managed VNet | Planned |
| 06 — Azure Databricks and PySpark | Spark architecture, DataFrames, transformations, joins, partitioning, shuffles, Unity Catalog, Auto Loader, Lakeflow Jobs; Spark driver/executors/Catalyst, shuffle/skew/AQE, Structured Streaming, state/checkpoints, Unity Catalog | Planned |
| 07 — Delta Lake, Medallion Architecture, and CDC | Bronze/Silver/Gold, Delta MERGE, UPSERT, CDC, watermarks, checkpointing, schema evolution, OPTIMIZE, VACUUM; Delta transaction log, time travel, schema enforcement, SCD2, idempotent CDC replay, clustering/retention | Planned |
| 08 — Data Modeling and Data Warehousing | Facts, dimensions, star schema, snowflake schema, surrogate keys, SCD Type 1/2, data marts, reconciliation; ER diagrams, normalization, dimensional grain, bridge/factless facts, late-arriving dimensions | Planned |
| 09 — Power BI, Power Query, and DAX | Power BI Desktop, Power Query, DAX, semantic models, KPIs, dashboards, Power BI Service, refresh, RLS; Power Query M/folding, DAX context, time intelligence, RLS/OLS, Direct Lake, XMLA and tuning | Planned |
| 10 — Security, Monitoring, Testing, and CI/CD | Key Vault, Managed Identity, Microsoft Entra ID, GitHub Actions, Azure Monitor, Log Analytics, alerts, governance, lineage, costs; data contracts, freshness SLAs, Purview lineage, incident recovery, IaC, CI/CD and security | Planned |
| 11 — Azure AI, Embeddings, and RAG | Microsoft Foundry, Azure OpenAI, Azure AI Search, chunking, embeddings, hybrid/vector search, RAG, evaluation, AI security; Azure AI Search hybrid/vector, retrieval evaluation, prompt-injection defenses and token cost | Planned |
| 12 — RetailOps 360 Capstone Project | End-to-end Azure pipelines, data quality, incremental loads, Power BI, AI integration, monitoring, security, testing, documentation; real sprint tickets, failure drills, independent debugging, operational runbooks and interviews | Planned |


**Learning approach:** Consistent, focused daily study with production-oriented practice.

Every module follows the complete learning workflow:

1. Deep theoretical explanation from beginner level.
2. Real-world business requirements and industry use cases.
3. Detailed query/code explanation and visualization.
4. Hands-on implementation and output verification.
5. Troubleshooting, performance, and security practices.
6. Technical interview questions and answers.
7. Practical notes in notes.txt.
8. SQL, Python, and project source files.
9. Professional README documentation.
10. Git commit and GitHub push.

Core topic coverage and hands-on verification are recorded separately; conceptual review is not proof of implementation.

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


<!-- BEGIN SUPPLEMENTARY SQL PREREQUISITES -->
### Supplementary Day 1–5 SQL foundations — historical prerequisite repair record

**Original Day 1–6 lab history remains completed where verified.** These are *additional prerequisites discovered during the audit*, not new course modules or completed exercises. The core prerequisite review and Day 6 continuation are now recorded below. A feature used in a query does not mean its full syntax/options have been taught.

| ID | Existing lesson gap to repair | Status |
|---|---|---|
| F01 | All SQL data types: numeric, string, binary, date/time and specialized types | CONCEPT REVIEWED — ranges, storage and type selection; detailed labs deferred |
| F02 | Decimal precision/scale, rounding, overflow and storage | CONCEPT REVIEWED — precision, scale, DECIMAL/MONEY/FLOAT; detailed labs deferred |
| F03 | CHAR/VARCHAR/NCHAR/NVARCHAR, Unicode/UTF-8 and collations | CONCEPT REVIEWED — Unicode, UTF-8, collation; detailed labs deferred |
| F04 | CAST, CONVERT, TRY_CAST, TRY_CONVERT and implicit conversions | Verified locally — 8/8 tests passed |
| F05 | CREATE/ALTER/DROP/TRUNCATE and safe schema changes | Verified local — practiced subset |
| F06 | DEFAULT, UNIQUE, IDENTITY, composite keys and FK cascades | Verified local — core labs; cascades reviewed |
| F07 | INSERT...SELECT, UPDATE/DELETE safety and OUTPUT | Verified local — core labs; OUTPUT reviewed |
| F08 | BETWEEN, LIKE/ESCAPE, TOP and OFFSET/FETCH | Verified local — core labs; remaining options reviewed |
| F09 | CASE WHEN, IIF and conditional logic | Verified local — 7 practicals |
| F10 | ISNULL, COALESCE and NULLIF | Verified locally — 10 practicals; assessment 8/8 |
| F11 | TRIM, SUBSTRING, REPLACE, CONCAT and other string functions | VERIFIED LOCAL — selected labs; remaining functions concept reviewed |
| F12 | DATEADD, DATEDIFF, DATEPART, EOMONTH and time zones | VERIFIED LOCAL — 3 earlier labs; time-zone conversion reviewed conceptually |
| F13 | ROUND, CEILING, FLOOR, numeric edge cases and safe division | VERIFIED LOCAL — ROUND lab; integer division and overflow reviewed conceptually |
| F14 | SELF/CROSS/composite-key JOINs | CONCEPT REVIEWED — JOIN cardinality and duplication validation; labs not run |
| F15 | ER diagrams, relations and 1NF/2NF/3NF | CONCEPT REVIEWED — modeling labs deferred |
| F16 | Conditional aggregation and KPI validation | VERIFIED LOCAL — status-count practical |
| F17 | UNION/UNION ALL, EXCEPT, INTERSECT | CONCEPT REVIEWED — no new lab |
| F18 | sys catalogs, INFORMATION_SCHEMA and database metadata | CONCEPT REVIEWED — no new lab |
| F19 | DECLARE/SET, IF/ELSE, WHILE and batch scope | CONCEPT REVIEWED — batch scope and error propagation; transaction labs deferred |
| F20 | Parameterized queries, basic permissions and SQL injection protection | CONCEPT REVIEWED — parameters and permissions; security labs deferred |
| F21 | Date-wise/month-wise trend reporting and fiscal boundaries | CONCEPT REVIEWED — fiscal boundaries and date reporting; no new lab |
| F22 | Reproducible schema/seed scripts, cleanup, negative tests, data dictionary | CONCEPT REVIEWED — seed, cleanup, negative/integration tests and data dictionary; full implementation deferred |

**Sequence:** F01–F04 → F05–F07 → F08–F13 → F14–F18 → F19–F22. Each item requires simple teaching, hands-on proof, Q&A and repository documentation. Use separate safe test data; preserve historical RetailOps360 records.
<!-- END SUPPLEMENTARY SQL PREREQUISITES -->

<!-- BEGIN F01-F09 PROGRESS -->
### Supplementary foundations F01–F09 — interactive practice update

- F01–F03: initial concept review; follow-up conceptual coverage recorded below.
- F04: conversion practical verified locally; 8/8 tests passed.
- F05: CREATE/ALTER/TRUNCATE/DROP tested on a separate table.
- F06: CHECK, IDENTITY, DEFAULT, UNIQUE and composite keys tested; FK cascade rules reviewed.
- F07: INSERT...SELECT copied 2 rows; UPDATE and DELETE each affected 1 intended row; OUTPUT reviewed.
- F08: BETWEEN (2 rows), NOT BETWEEN (3), LIKE patterns, TOP (2); additional options reviewed.
- F09: all seven CASE/IIF exercises verified against the existing retail seed data. City validation: 6 nonblank, 1 empty, 1 NULL; IIF: 3 high, 2 low.
- Replay script: [`sql/f01_f09_foundations.sql`](sql/f01_f09_foundations.sql). Interactive evidence is distinct from consolidated replay validation. The script uses session-local test tables and reads the original customers/orders without changing them.
- F10 subsequently completed; see F10 progress below. Day 6 Topic 5 was subsequently verified; see advanced SQL progress.
<!-- END F01-F09 PROGRESS -->

<!-- BEGIN F10 PROGRESS -->
### F10 — NULL handling functions
- ISNULL, COALESCE, NULLIF: 10 interactive SQL practicals verified against user-reported outputs; assessment 8/8.
- Covered NULL replacement, numeric calculations, return type/length, silent truncation, ordered fallback, zero and empty strings, standardization, nested functions and division-by-zero prevention.
- SQL practice: [`sql/f10_null_handling.sql`](sql/f10_null_handling.sql). Consolidated F10 replay validation is separate from interactive evidence.
- F11–F22 subsequent learning is recorded in the batch progress below. Day 6 Topic 5 was subsequently verified; see advanced SQL progress.
<!-- END F10 PROGRESS -->

<!-- BEGIN F11-F22 PROGRESS -->
### Supplementary foundations F11–F22 — selected practice and concept review
- F11: TRIM, UPPER/LOWER, LEN, DATALENGTH, REPLACE and SUBSTRING outputs verified interactively. LTRIM/RTRIM, LEFT/RIGHT, CONCAT/CONCAT_WS, CHARINDEX, STRING_SPLIT/STRING_AGG and remaining functions reviewed conceptually; no new execution claimed.
- F12: date component extraction, DATEADD and DATEDIFF verified (5 orders each); other date/time functions reviewed.
- F13: ROUND discount calculation verified (5 orders); output retains decimal scale. Other numeric functions reviewed.
- F16: total 5, delivered 3, pending 1, cancelled 1 verified.
- F14–F15 and F17–F22: conceptual review; see follow-up coverage below. Earlier lab evidence remains unchanged.
- Outstanding practical depth: see foundation gap review below; advanced labs remain deferred, not verified.
- Replay: [`sql/f11_f22_foundations.sql`](sql/f11_f22_foundations.sql). Only interactively verified queries are replayed; original business tables remain read-only. Consolidated replay status is not inferred from interactive results.
- Historical checkpoint (now superseded): Day 6 Topic 5 — CTE vs temporary tables. Advanced audit topics remain tracked; no full mastery claim.
<!-- END F11-F22 PROGRESS -->

<!-- BEGIN FOUNDATION GAP REVIEW -->
### Foundation gap review

Foundational gap review: F01–F03, F12–F14 and F19–F22 reviewed conceptually. Earlier verified practicals remain unchanged. No new SQL labs were executed during this review. Detailed storage/encoding edge cases, JOIN validation, transaction/security tests, reproducible setup and integration tests remain practical follow-ups; dedicated modeling and advanced A-topics remain tracked. Consolidated replay validation is separate. Historical checkpoint (now superseded): Day 6 Topic 5 — CTE vs temporary tables.
<!-- END FOUNDATION GAP REVIEW -->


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

#### Topic 3 — Multiple CTEs and Business Filtering

**Environment:** SQL Server 2025, RetailOps360 database.

**Completed Practical Skills:**

- Single CTE recap and multiple CTE definitions.
- Referencing a previous CTE from another CTE.
- Customer-wise reporting using COUNT, SUM, and GROUP BY.
- Filtering calculated totals using an outer WHERE.
- Comparing individual-row WHERE and grouped-total HAVING.
- Simulating multiple customer orders without modifying source tables.
- Investigating SQL Server Msg 207 involving SELECT aliases.

**Verified Results:**

| Practical | Result |
|---|---|
| Delivered customer report | 3 customers |
| Delivered totals >= 1000 | Customers 101 and 104 |
| Simulated customer 105 | 2 orders, 1100.00 |
| Incorrect individual-order filtering | 0 rows |
| Correct HAVING filtering | Customer 105, 1100.00 |
| Multiple simulated customers | 105: 1100.00; 106: 500.00 |
| Interview Q&A | 3/3 correct |

**SQL Implementation:** `sql/day06_multiple_ctes.sql`

**Scope:** Local SQL Server practice. Original database records were not modified.

**Status:** Day 6 Topic 3 completed and verified.



#### Topic 4 — CTE + LEFT JOIN Reporting

**Business Requirement:** Preserve all customers while
reporting delivered order counts.

**Completed Practicals:**

- 4.1.1 — CTE + LEFT JOIN: 8 customers.
- 4.1.2 — COUNT(*) vs COUNT(column): NULL handling.
- 4.1.3 — Filtering in ON: 8 rows retained.
- 4.1.4 — Filtering in WHERE: 1 matching row.
- 4.2 — Interview Q&A: 3/3 correct.

**Engineering Lessons:**

- LEFT JOIN preserves unmatched left-side records.
- COUNT(column) ignores NULL values.
- Filtering in ON and WHERE can produce different results.
- Validate business metrics and row counts.

**SQL File:** `sql/day06_cte_left_join.sql`

**Status:** Hands-on verified; saved SQL script validation pending.


<!-- BEGIN REMAINING ADVANCED SQL -->
### Day 6 continuation and advanced SQL — core coverage

| ID | Topic | Evidence / status |
|---|---|---|
| A01 | CTE scope, recursive CTE, MAXRECURSION | Concept reviewed; prior CTE labs verified; recursive lab deferred |
| A02 | Temporary tables, table variables, TVPs, tempdb | Local temp table: 3 delivered orders, total 3500; other forms concept only; TVP implementation deferred |
| A03 | Ranking and partitioned ROW_NUMBER | Ranking output verified for distinct amounts; ties and NTILE conceptual; latest order per customer: 4 rows |
| A04 | LAG/LEAD, frames and running totals | Verified: adjacent order amounts and running totals 1500, 4000, 4750, 5150, 6400 |
| A05 | PIVOT/UNPIVOT, CROSS/OUTER APPLY | Concept reviewed; labs deferred |
| A06 | ROLLUP, CUBE, GROUPING SETS | Concept reviewed; labs deferred |
| A07 | Views, UDFs, procedures, dynamic SQL | Verified view 3 rows, scalar UDF 5 discounts, procedure 3 rows; other UDFs/dynamic SQL conceptual |
| A08 | ACID, transactions, isolation, locks, deadlocks | Verified rollback: 2000 to 1500; isolation and locking conceptual |
| A09 | TRY/CATCH, THROW, XACT_STATE, savepoints | Concept reviewed; dedicated failure lab deferred |
| A10 | Indexes, plans, statistics, Query Store, tuning | Verified index creation and plan: clustered scan, actual/estimated 2 rows, 2 logical reads, 0 physical reads; other tuning conceptual |
| A11 | Columnstore, partitioning, compression, bulk loads | Concept reviewed; labs deferred |
| A12 | JSON, XML, OPENROWSET, SQL Server 2025 enhancements | OPENJSON verified: 2 rows; XML, external files and version-specific features conceptual |
| A13 | Watermark, CDC, Change Tracking, MERGE, temporal tables | ID-watermark extraction verified: 1004 and 1005; full incremental pipeline and other labs deferred |
| A14 | Permissions, encryption, RLS, masking, audit | Concept reviewed; security labs deferred |
| A15 | Warehouse, facts/dimensions, SCD, reconciliation | Verified source/view counts 3 and totals 3500; independent target, warehouse and SCD labs deferred |

Core SQL learning pass: 37/37 grouped topics (F01–F22 and A01–A15), with selected local practicals verified through user-reported sqlcmd output. This is not exhaustive practical mastery or Azure deployment. Specialized SQL features received a brief reference overview. Detailed feature checkboxes remain open where evidence is incomplete.

Assessment: Round 1 15/20 (75%; initial pass mark 16/20 not met); targeted retest 7/10; mini retest 3/3. Round 2 AI-assisted query interpretation: Q1 3/4, Q2 3/4 (6/8 attempted); remaining questions and Round 3 deferred at learner request. Continue SQL practice in future projects. No full assessment pass or job-ready claim.

Next checkpoint: Module 04 — Azure Fundamentals, Azure SQL, and ADLS Gen2. The original 12-module roadmap is retained. Prior local SQL history is preserved. Consolidated replay execution and final checks passed; individual output comparison remains pending.

Replay: [`sql/day06_advanced_sql.sql`](sql/day06_advanced_sql.sql).
<!-- END REMAINING ADVANCED SQL -->


## Module 03 — Python for Azure Data Engineering + AI

- [x] Python environment verification
- [x] VS Code Python setup
- [x] Introduction to programming and Python
- [x] print() function
- [x] String and numerical expressions
- [x] Multiple print() arguments
- [x] RetailOps360 record count practical
- [x] Interview Q&A and notes
- [x] Variables — concepts and guided practicals
- [x] Data Types and None
- [x] Type Casting — guided mixed assessment
- [x] Python Operators — guided practice
- [x] Conditional Statements — guided practice
- [x] String Operations — guided practice
- [x] Lists — guided practice
- [x] Tuples — guided practice
- [x] Sets — guided practice
- [x] Dictionaries — guided practice
- [x] Loops — guided practice
- [x] Functions — guided practice
- [x] Exception Handling — guided practice
- [x] Modules, Packages and Virtual Environments — guided practice
- [x] Date and Time Handling — guided practice
- [x] File Handling and CSV — guided practice
- [x] JSON Handling — guided practice
- [x] REST APIs — guided practice
- [x] Pandas and NumPy — guided practice
- [x] PyArrow and Parquet — guided practice
- [x] Logging and Debugging — guided practice
- [x] Data Quality and Automated Testing — guided practice
- [x] End-to-End Python ETL Project — guided local capstone

**Python Version:** 3.14.8

**Learning Scope:** Job-relevant Python for Azure Data Engineering and AI.

<!-- BEGIN PYTHON TOPICS -->

---

### Topic 01 — Introduction to Python

**Concepts Covered:**
- Programming and programming languages.
- Python fundamentals.
- Python interpreter and code execution.
- Python usage in Azure Data Engineering.
- Data processing and automation.

**Environment:**
- Ubuntu 24.04 LTS
- Python 3.14.8
- Visual Studio Code
- Microsoft Python Extension

**Status:** Conceptual learning and environment
verification completed.

---

### Topic 02 — print() Function

**Concepts Covered:**
- Built-in functions.
- Function calling syntax.
- Strings and numerical expressions.
- Multiple arguments.
- Default space and newline behavior.

**Business Requirement:**
Display RetailOps360 pipeline messages and calculate
the total customer records received from two cities.

**Verified Practical Results:**

| Validation | Result |
|---|---|
| Hyderabad customer records | 7500 |
| Chennai customer records | 4500 |
| Total customer records | 12000 |
| Program execution | Successful |
| Practical assessment | 5/5 |

**Engineering Lessons:**
- Use print() for quick local debugging.
- Validate intermediate calculation results.
- Prefer logging for production monitoring.
- Never display credentials or sensitive data.

**Python Implementation:**
[01_print_function.py](python/01_print_function.py)

**Status:** Hands-on completed and verified locally.

---

### Topic 03 — Python Variables

**Concepts Covered:**
- Variables and value assignment.
- Variable naming rules and snake_case.
- Case sensitivity and reassignment.
- Meaningful variable names.
- Logical error identification and correction.
- Readable and maintainable coding practices.

**Business Requirement:**
RetailOps360 customer and order record reconciliation.

**Verified Practical Results:**

| Validation | Result |
|---|---:|
| Total customer records | 12000 |
| Reassigned customer count | 8000 |
| Total received records | 20000 |
| After duplicate removal | 19500 |
| Final valid customer records | 19300 |
| Total orders | 12000 |
| Rejected orders | 400 |
| Valid orders | 11600 |

**Assessment:**
- Naming rules: 6/8.
- Naming rules retest: 5/5.
- Guided practicals: All expected results matched.
- Independent implementation: Further practice required.

**Engineering Lessons:**
- Preserve original record counts.
- Use meaningful intermediate variables.
- Separate total, rejected and valid records.
- Validate business logic, not only syntax.
- Prefer readable and maintainable code.
- Rejected record categories must not overlap.

**Python Implementation:**
[02_variables.py](python/02_variables.py)

**Status:** Concepts and guided practicals completed.

---

### Topic 04 — Python Data Types and None

**DE-103 · RetailOps360 simulation** — Flag missing contact fields without changing the source value.

| Practical | Observed result |
| --- | --- |
| Integer counts | 10,000 received, 250 failed, 9,750 successful |
| Float durations | 40.5 seconds (sample data) |
| Pipeline status and validation | str and bool |
| Missing city | NoneType, missing flag True |
| Guided email checks | None, empty and whitespace → True. Populated → False. |
| Independent mobile check | Whitespace → True. Other mobile inputs pending. |

**Assessment** — Boolean 6/6, equality 4/4, OR retest 4/4. Corrected a NameError.
Practice explaining short-circuit evaluation in English.

**Python Implementation:** [03_data_types.py](python/03_data_types.py)

---

### Topic 05 — Python Type Casting

**RetailOps360 · DEV simulation** — Convert source text into usable counts, durations, filenames and configuration flags while keeping original values for troubleshooting.

| Exercise | Observed result |
| --- | --- |
| Branch reconciliation | Text concatenation produced 75004500. Integer addition produced 12000. |
| DE-104 · Three branches | 20,000 orders |
| DE-105–107 · Conversion errors | Invalid strings and None mapped to None. Valid count 6500 preserved. |
| DE-108–109 · Measurements | 40.5 seconds and 476.5 MB |
| DE-110–111 · Dynamic filenames | customers_105.csv and orders_Vijayawada_205.csv after prefix correction |
| DE-113 · Rejected records | 250 rejected records → True |
| DE-114 · Mixed summary | 25,000 total, 500 failed, 24,500 successful, 45.75 seconds, enabled True, failures True, customers_305.csv |

**Assessment** — DE-107 and DE-109 completed independently. DE-114 completed with guidance. The observed pipeline name was `customer_Ingestion`. Recheck capitalization against `Customer_Ingestion` and repeat independently.

**Source** — [04_type_casting.py](python/04_type_casting.py)

---

### Topic 06 — Python Operators

**RetailOps360 · DEV simulation** — Calculate batch metrics and decide whether processing may continue. No live pipeline or alert was triggered.

- Arithmetic and assignment: running totals, percentages, full batches, remainder and retry delay.
- Comparison and logic: inclusive thresholds, file readiness and alert conditions.
- Membership and identity: supported formats and missing values.
- Precedence: parentheses corrected the success rate from 9995.0 to 95.0.

**DE-125 · Guided run** — Source 25,000, target 24,500, batch size 1,000, allowed failure rate 3%, CSV, enabled.

| Check | Expected | Observed |
| --- | --- | --- |
| Assumed failed records | 500 | 500 |
| Failure percentage | 2.0% | 2.0% |
| Complete batches | 24 | 24 |
| Remaining records | 500 | 500 |
| Records match | False | False |
| Within limit | True | True |
| File supported | True | True |
| Can continue | True | True |
| Send alert | False | False |

**Scope** — This exercise treats the entire count gap as failed rows. Investigate unexplained differences before making a production decision. Independent testing remains pending.

**Source** — [05_operators.py](python/05_operators.py)

---

### Topic 07 — Conditional Statements

**RetailOps360 | Simulated tickets DE-126 to DE-134**

Used `if`, `elif`, `else`, nested checks and logical operators to validate incoming files and classify pipeline runs. A missing file takes priority over file format and row count checks.

**DE-134 guided test results**

| Total | Failed | Expected | Observed |
| ---: | ---: | --- | --- |
| 25,000 | 500 | WARNING | WARNING, 2% |
| 25,000 | 2,000 | CRITICAL | CRITICAL, 8% |
| 0 | 0 | EMPTY | EMPTY |
| 1,000 | 1,500 | ERROR | Invalid failed records |
| 25,000 | 0 | SUCCESS | SUCCESS, 0% |
| 25,000 | -500 | ERROR | Negative record count |
| 25,000 | 1,250 | WARNING | WARNING, 5% on rerun |

Validate counts before division. For a nonempty valid batch, zero failures mean success. Positive rates through 5% trigger a warning. Higher rates are critical.

**Assessment** — 7/7 guided cases matched across manual runs. Independent implementation pending.

**Python implementation** — [06_conditional_statements.py](python/06_conditional_statements.py)

---

### Topic 08 — String Operations

**RetailOps360 | Simulated DEV tickets DE-135 to DE-148**

- Clean whitespace, normalize case and remove unwanted separators.
- Split filenames into fields, join strings and build paths with f-strings.
- Check prefixes, suffixes, character types and length. Locate and count log messages.
- Validate the number of fields before indexing. Slice the date into year, month and day.

**DE-148 customer file validation** — All seven guided manual runs matched the expected results.

| Input case | Expected and observed result |
|---|---|
| Mixed case CSV with surrounding spaces | Ready for ingestion |
| XLSX extension | Unsupported file format |
| Missing branch segment | Invalid filename structure |
| Date containing AB | Invalid date format |
| Orders dataset | Unsupported dataset |
| Branch ending in 123 | Invalid branch name |
| Double extension .csv.zip | Invalid file extension structure |

Generated path: `bronze/customers/2026/12/22/customers_hyderabad_20261222.csv`

The exercise builds a path locally. Calendar validation, file content checks and independent implementation remain open.

**Python implementation** — [07_string_operations.py](python/07_string_operations.py)

---

### Topic 09 — Lists

**RetailOps360 | Simulated DEV tickets DE-149 to DE-165**

- Selected files by index, sliced batches and updated list entries.
- Compared append, extend, insert, remove and pop. Used a copy to preserve the original batch.
- Sorted files, checked membership and counted occurrences of a specific filename.
- Summarized 30,000 records across five branches. Checked for empty input before calculating the average.

**DE-165 file validation** — All four guided manual runs matched expectations.

| Scenario | Files after filtering | Expected and observed decision |
|---|---:|---|
| Valid morning and evening batches | 4 | Pipeline ready to start |
| orders.csv in both batches | 5 | Error: Duplicate orders detected |
| customers.csv missing | 3 | Error: Customer file missing |
| Both batches empty | 0 | Warning: No files received |

The empty-list check runs first. The duplicate check covers only `orders.csv`, and `remove()` excludes only the first matching test file. This local simulation prints a decision without running an Azure pipeline.

**Python implementation** — [08_lists.py](python/08_lists.py)

---

### Topic 10 — Tuples

**RetailOps360 | Simulated DEV tickets DE-166 to DE-171**

- Used indexing and slicing to read supported formats. Handled the TypeError raised by item assignment.
- Unpacked a customer row and file metadata by position. Checked membership, counts and first matching positions.

**DE-171 file ingestion validation** — All four guided manual runs matched expectations.

| File | Records | Format supported | Expected and observed result |
|---|---:|---|---|
| customers.csv | 25,000 | Yes | Ready for ingestion |
| customers.xlsx | 25,000 | No | Unsupported file format |
| customers.csv | 0 | Yes | Empty file warning |
| customers.parquet | -500 | Yes | Invalid record count |

The simulation checks the supplied metadata. It does not inspect file contents or start an Azure pipeline.

**Python implementation** — [09_tuples.py](python/09_tuples.py)

---

### Topic 11 — Sets

**RetailOps360 | Simulated DEV tickets DE-172 to DE-182**

- Compared unique customer IDs across branches and identified overlapping batches.
- Checked required column names using subset, superset and difference operations.
- Preserved the input lists to count repeated IDs before comparing unique keys.

**DE-182 customer ID reconciliation** — All four guided manual runs matched expectations.

| Source rows | Target rows | Finding | Observed decision |
|---:|---:|---|---|
| 6 | 6 | Same six unique IDs | Passed |
| 6 | 6 | Missing 103, extra 107 | Data mismatch |
| 6 | 7 | Target repeated 106 once | Duplicate error |
| 0 | 0 | Empty source and target | Empty source warning |

The exercise assumes one row per customer ID. Matching keys alone cannot confirm that other column values match.

**Python implementation** — [10_sets.py](python/10_sets.py)

---

### Topic 12 — Dictionaries

**RetailOps360 | Simulated DEV tickets DE-183 to DE-195**

- Created key-value records, accessed values by key and handled absent keys using get().
- Added, updated and removed fields. Inspected keys(), values() and items().
- Extracted nested values and fields from lists of dictionaries.
- Checked mandatory keys using sets, distinguished NULL and blank email values, and preserved a flat source record with copy().

**DE-195 customer API record validation** — Four guided manual runs matched expectations.

| Scenario | Observed decision |
|---|---|
| Complete record with spaces and mixed case | Cleaned record and added processing metadata |
| Missing email key | Mandatory fields missing |
| Email set to None | Customer email missing |
| Whitespace-only email | Customer email missing |

The successful case uses batch 305 in DEV. This synthetic exercise validates key presence and email availability, then cleans string fields. It does not call a REST API, validate every field's type or email syntax, or write data to Azure. Avoid logging actual customer details.

**Python implementation** — [11_dictionaries.py](python/11_dictionaries.py)

---

### Topic 13 — Loops

**RetailOps360 | Simulated DEV tickets DE-196 to DE-209**

- Iterated files and records using for, range(), dictionary items() and lists of dictionaries.
- Used counters and accumulators, enumerate() and zip() for batch monitoring and record-count reconciliation.
- Controlled iteration with break, continue and pass; simulated bounded retry attempts with while.
- Practiced nested loops and list comprehensions for file selection.

**DE-209 batch metadata validation** — Guided practical, one mixed scenario.

| Validation | Observed result |
|---|---:|
| Total files | 7 |
| Accepted files | 2 |
| Rejected files | 5 |
| Accepted records | 35000 |

Accepted customers.csv and orders.parquet. Rejected test.csv, a duplicate orders.parquet, products.xlsx, and two files with invalid or empty counts.

The exercise uses synthetic metadata, not actual file ingestion. Duplicate checking tracks previously accepted names. Unexpected metadata types, partial batches, real API retries and independent implementation remain follow-ups.

**Python implementation** — [12_loops.py](python/12_loops.py)

---

### Topic 14 — Functions

**RetailOps360 | Simulated DEV tickets DE-210 to DE-226**

- Defined and called reusable functions with parameters, positional and keyword arguments, defaults, and return values (including tuple unpacking).
- Practiced variable-length arguments (*args and **kwargs), local/global scope, conditional and loop-based functions.
- Used lambda for sorting, map() for conversion, and filter() for selecting valid counts.
- Validated numeric inputs before calculation; used early returns to prevent division by zero. Five guided cases matched expected results.
- Added docstrings and type hints; hints do not enforce types at runtime.

**DE-226 modular pipeline health monitor** — Guided practical using synthetic metadata.

| Validation | Observed result |
|---|---:|
| Total pipelines | 6 |
| SUCCESS | 1 |
| WARNING | 2 |
| CRITICAL | 1 |
| EMPTY | 1 |
| ERROR | 1 |

Separate functions validate counts, classify pipeline status and summarize results. The simulation uses a 5% warning threshold; the exact boundary was exercised in Returns (5%). Negative, non-integer and impossible counts are invalid. Empty source has no measurable failure percentage. Actual Azure monitoring, malformed metadata handling, configurable threshold validation, automated tests and independent implementation remain follow-ups.

**Python implementation** — [13_functions.py](python/13_functions.py)

---

### Topic 15 — Exception Handling

**RetailOps360 | Simulated DEV tickets DE-227 to DE-236**

- Practiced try/except, specific exception types, multiple handlers and grouped exception handling with as e.
- Used else for successful operations and finally for cleanup simulation.
- Raised business-rule exceptions and defined custom DataQualityError and BatchValidationError classes.
- Simulated bounded connection retries with exponential backoff, success on the third attempt, and a re-raise branch for exhausted attempts.
- Combined reusable validation, rejection summaries and a simulated downstream readiness check.

**DE-236 batch validation** — Guided practical with synthetic file metadata.

| Validation | Observed result |
|---|---:|
| Total files | 6 |
| Accepted files | 2 |
| Rejected files | 4 |
| Accepted record count | 35000 |
| Batch status | BLOCKED |

Rejected invalid count text (ValueError), None (TypeError), absent record-count key (KeyError), and a negative count (BatchValidationError). BLOCKED is a printed status, not an enforced orchestration failure. The exercises do not open actual files, establish API/database connections, or persist rejected records. Exhausted retries, nonretryable errors, jitter, idempotency, malformed metadata, secure logging, actual failure propagation and independent implementation remain follow-ups.

**Python implementation** — [14_exception_handling.py](python/14_exception_handling.py)

---

### Topic 16 — Modules, Packages and Virtual Environments

**RetailOps360 | Simulated DEV tickets DE-237 to DE-244**

- Used math and statistics, explicit imports, aliases, custom modules and a regular package.
- Reused validation and reconciliation functions from validation_utils.py and calculations from retail_utils.
- Verified that the main guard runs a test during direct execution, but not when the module is imported.
- Created and activated .venv on Ubuntu after resolving missing ensurepip support; verified the project interpreter and Python 3.14.8.
- Installed requests 2.34.2 using pip, captured five pinned packages in requirements.txt and verified a separate fresh virtual environment.

| Validation | Observed result |
|---|---|
| Total batches for 25500 / 5000 | 6 |
| Source-to-target difference | 500 |
| Successful records / failure percentage | 24500 / 2.0% |
| Main guard during module import | Test output absent |
| Virtual environment active | True |
| Requests installed and reproduced | 2.34.2 |
| Dependency compatibility in reproduced environment | No broken requirements found |

**Source:** [15_modules_packages.py](python/15_modules_packages.py), [validation_utils.py](python/validation_utils.py), [retail_utils](python/retail_utils/), [requirements.txt](requirements.txt).

The environment reproduction was verified on the same local Ubuntu/Python platform via cached package distributions. It is not a cross-platform or production deployment test. Keep .venv, caches and credentials out of Git. Actual API calls, secure dependency review and independent implementation remain follow-ups.

---

### Topic 17 — Date and Time Handling

**RetailOps360 | Simulated DEV tickets DE-245 to DE-252**

- Created date and datetime objects, extracted date/time attributes and generated date-based filenames and partition paths with strftime().
- Parsed and standardized dates with strptime(); invalid calendar dates were rejected.
- Used timedelta for historical load dates and calculated a simulated duration of 2730 seconds.
- Converted an IST timestamp to UTC using zoneinfo and astimezone().
- Applied incremental watermark filtering with an exclusive lower bound and inclusive upper bound; revised the equivalent SQL WHERE predicate.

**DE-252 UTC incremental selection and validation** — Guided practical with five synthetic records.

| Validation | Observed result |
|---|---|
| Incremental candidate IDs | 102, 103 |
| Rejected IDs | 105 |
| Candidate count | 2 |
| Destination | bronze/customers/2026/12/29/ |
| Batch status | BLOCKED |
| Watermark unchanged | 2026-12-28 10:00:00 UTC |

The exact lower boundary was excluded; the exact upper boundary was included. The invalid calendar timestamp was rejected. No actual data ingestion, folder creation or watermark persistence occurred. The exercise assumes dictionary keys and timestamp strings are present. Test missing timezones, malformed metadata, successful commit, identical timestamps arriving late, late data, safe reruns and independent implementation separately.

**Python implementation** — [16_date_time_handling.py](python/16_date_time_handling.py)

---

### Topic 18 — File Handling and CSV

**RetailOps360 | Simulated DEV tickets DE-253 to DE-262**

- Created, read and appended local text files with context managers and explicit UTF-8 encoding; read logs line by line.
- Used pathlib for folders, paths, file names, extensions, existence checks and size metadata.
- Handled a missing source file; discussed permission errors and file modes.
- Wrote and read CSV data using writer(), reader(), DictReader() and DictWriter(), with headers and explicit numeric conversion.
- Validated synthetic customer records, standardized strings, identified duplicate IDs and retained rejected rows with reasons.

**DE-262 local CSV data quality pipeline** — Guided practical.

| Validation | Observed result |
|---|---:|
| Source records | 6 |
| Valid output records | 2 |
| Rejected output records | 4 |
| Count reconciliation | Passed |

Output files were re-read and counted. Rejection rules cover invalid IDs, blank mandatory fields and duplicate accepted IDs. Generated synthetic input/output files remain in ignored logs/p18_practice/; the source script recreates them. No Azure storage or database writes occurred.

Count reconciliation is not proof of full row-level correctness. Missing/ragged rows, empty CSVs, encoding and permission failures, duplicate policy, safe publication, streaming at scale and independent implementation remain follow-ups.

**Python implementation** — [17_file_handling_csv.py](python/17_file_handling_csv.py)

---

### Topic 19 — JSON Handling

**RetailOps360 | Simulated DEV tickets DE-263 to DE-271**

- Converted JSON strings to Python objects and back using loads() and dumps().
- Read and wrote local JSON files using load() and dump(), mapping JSON objects, arrays, booleans and null to Python types.
- Extracted nested customer/order values and flattened one-to-many orders into tabular records.
- Handled malformed JSON and checked mandatory field presence. Read and wrote JSON Lines one record at a time.

**DE-271 local JSON ETL** — Guided practical on synthetic nested orders.

| Validation | Observed result |
|---|---:|
| Source orders | 6 |
| Valid output orders | 3 |
| Rejected output orders | 3 |
| Total valid amount | 7000 |
| Count reconciliation | Passed |

Validated amounts as nonnegative integers, rejected repeated accepted order IDs and retained rejection reasons. Output JSON files were re-read for counts and the accepted amount. Generated practice files remain in ignored logs/p19_practice/. No live API calls or cloud writes occurred.

The exercise assumes known customer/order structure. Full schema and ID validation, malformed envelopes, duplicate policy, decimal monetary precision, row-level reconciliation, large-file processing, secure logs and independent implementation remain follow-ups.

**Python implementation** — [18_json_handling.py](python/18_json_handling.py)

---

### Topic 20 — REST APIs

**RetailOps360 | Simulated DEV tickets DE-272 to DE-280**

- Used Requests to retrieve a JSON object and a list of records from the public JSONPlaceholder practice API. Verified status codes, response types, query parameters and filtering.
- Investigated HTTP 200 and 404 responses, handled HTTP and connection exceptions, and used request timeouts and Accept headers. API keys, bearer tokens and OAuth discussed conceptually; no real credentials used.
- Practiced offset pagination with a page limit, duplicate ID and oversized-page checks. Retrieved three pages containing 4, 4 and 2 records.
- Configured a Requests Session with bounded GET retries, status-specific retry policy and backoff. The observed request succeeded without retries; failure recovery was not exercised.
- Practiced POST with a synthetic batch report and received HTTP 201 and simulated ID 101. The practice service does not persist the submitted report.

**DE-280 local API ETL** — Guided public API extraction, validation and local JSON outputs.

| Validation | Observed result |
|---|---:|
| Source records | 10 |
| Valid records | 10 |
| Rejected records | 0 |
| Count reconciliation | Passed |
| Expected IDs matched | Passed |

Validated integer IDs, userId filter and duplicate accepted IDs; expected IDs 11–20 matched. Raw, valid and rejected outputs were written to ignored logs/p20_practice/. Reconciliation was in memory; output file read-back was not verified. No enterprise API credentials or Azure writes were used.

Follow-ups: malformed payload/row tests, authentication, cursor/link pagination contracts, retry exhaustion and rate-limit simulation, full schema validation, atomic publishing, read-back and independent implementation.

**Python implementation** — [19_rest_apis.py](python/19_rest_apis.py)

---

### Topic 21 — Pandas and NumPy

**RetailOps360 | Simulated DEV tickets DE-281 to DE-302**

- Created and inspected DataFrames, selected columns and rows, combined boolean conditions, and used label-based loc and position-based iloc.
- Read local CSV and JSON files, detected missing values, removed exact duplicate rows, converted invalid numeric values to missing values and standardized strings.
- Added, renamed and removed columns; sorted data; aggregated branch totals with groupby; joined matching customer/order IDs and concatenated branch datasets.
- Used apply for custom functions, map for dictionary lookups, datetime conversion with invalid dates mapped to NaT, NumPy arrays and reductions, and vectorized subtraction and conditional assignment.
- Exported a local CSV without the pandas index and checked record counts after reading it back.

**DE-302 — Local guided order ETL**

| Validation | Observed result |
|---|---:|
| Source orders | 6 |
| Valid orders | 3 |
| Rejected orders | 3 |
| Total valid amount | 7000.0 |
| Count reconciliation after read-back | Passed |
| Expected accepted order IDs (501, 502, 505) | Matched |

The synthetic exercise detected exact repeated source rows, rejected nonnumeric and negative amounts, standardized city names, preserved original amounts and assigned rejection reasons. Valid and rejected CSVs were read back from ignored logs/p21_practice/etl/. Invalid amount takes precedence if a row also matches the duplicate condition. The test did not cover conflicting business keys, full schema checks, currency precision, nonfinite values, all row-level fields, malformed inputs, or real cloud systems.

**Environment:** Pandas 3.1.2 and NumPy 2.6.0 imported successfully in the local virtual environment; pip check reported no broken requirements. The pinned dependency snapshot is in [requirements.txt](requirements.txt).

Follow-ups: additional join types, null-key join behavior, join cardinality validation, deterministic business-key deduplication, nullable dtypes, timezones, memory/performance and chunking, exact monetary types, atomic publishing, fuller negative tests and independent implementation.

**Python implementation** — [20_pandas_numpy.py](python/20_pandas_numpy.py)

---

### Topic 22 — PyArrow and Parquet

**RetailOps360 | Simulated DEV tickets DE-303 to DE-310**

- Created and read local Parquet files using pandas with the PyArrow engine; inspected preserved column types.
- Selected only required columns and filtered on city during reads. Observed projection and filtered results; actual bytes/row groups skipped were not measured.
- Inspected Arrow schema, Parquet footer metadata, row counts and row groups: three records, three columns and one row group for the customer example.
- Compared CSV, Snappy Parquet and ZSTD Parquet on a 10,000-row synthetic dataset with repeated city/status values.

| File format | Observed size (bytes) |
|---|---:|
| CSV | 218918 |
| Snappy Parquet | 59852 |
| ZSTD Parquet | 30154 |

- Wrote a Hive-style year/month partitioned dataset and read only December (order IDs 503 and 504). Added a create-once guard and complete ID check to prevent duplicate partition writes during local lesson reruns; the updated code requires a rerun on the learning machine.

**DE-310 — Local CSV-to-Parquet ETL**

| Validation | Observed result |
|---|---:|
| Source valid orders (from P21) | 3 |
| Target orders | 3 |
| Explicit Arrow schema comparison | Passed |
| Count reconciliation | Passed |
| Transformed Arrow table equality after read-back | Passed |

Defined integer order ID, string city and integer whole-rupee amount fields. Converted the validated pandas data to an Arrow Table, wrote Snappy Parquet, and read it back for schema and table-value checks. Local artifacts are in ignored logs/p22_practice/. PyArrow 27.0.0 imported successfully; pip check reported no broken requirements. Dependency snapshot in requirements.txt.

Follow-ups: schema evolution, nullability, decimal precision, row-group/partition sizing, actual I/O and compression benchmarking, corruption checks, atomic publishing/idempotent batch design, integration with cloud storage and independent implementation. The local create-once guard is not a transactional production write strategy.

**Python implementation** — [21_pyarrow_parquet.py](python/21_pyarrow_parquet.py)

---

### Topic 23 — Logging and Debugging

**RetailOps360 | Simulated DEV tickets DE-311 to DE-317**

- Practiced the five standard log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL), severity filtering, logger names, local timestamps and parameterized log messages using the Python standard library.
- Configured file and console handlers; redirected the stream to stdout for local VS Code selected-code execution. Used force=True only in isolated examples to replace existing configuration.
- Logged an intentional ValueError with logger.exception(), observed its traceback and continued the validation attempt.
- Calculated expected and actual target counts, isolated an unexplained 500-record difference, and distinguished symptom detection from confirmed root cause.

**DE-317 — Simulated batch monitoring**

| Pipeline | Expected | Target | Observed status |
|---|---:|---:|---|
| Customers | 9750 | 9750 | SUCCESS |
| Orders | 24500 | 24000 | FAILED |
| Payments | 15000 | 15000 | SUCCESS |

| Validation | Observed result |
|---|---|
| Total pipelines | 3 |
| Successful / failed | 2 / 1 |
| Orders difference | 500 |
| Batch status | BLOCKED |

The exercise emitted an error for Orders, logged the batch state and reported the local batch_monitoring.log path under ignored logs/p23_practice/. Console results were observed; the log file was not independently read back. The batch status is a simulation, not actual downstream orchestration or a nonzero job exit. The monitoring file is overwritten per local practice run, not a production retention strategy.

Follow-ups: secure structured logs and correlation IDs, UTC, rotation/retention, central logging and alerts, actual investigation of missing IDs and transformation logic, exception propagation, failure exit codes, orchestration integration, and independent debugging.

**Python implementation** — [22_logging_debugging.py](python/22_logging_debugging.py)

---

### Topic 24 — Data Quality and Automated Testing

**RetailOps360 | Simulated DEV tickets DE-318 to DE-327**

- Practiced completeness, uniqueness and validity rules; checked required columns and the customer ID dtype, identified NULL/blank fields, flagged all conflicting business-key rows and validated positive amount/quantity business rules.
- Compared source/target record counts and ID sets, detecting missing ID 503 and unexpected ID 505 despite matching counts.
- Used assertions for four normal/boundary unit cases; extracted reusable calculation and key-reconciliation functions into a separate module.
- Created a pytest suite with normal, empty, all-valid, all-rejected, expected-error, temporary CSV integration and equal-count/different-ID regression tests. Pytest 9.2.0 installed and pip check passed.

**Automated tests:** 7 passed locally using `.venv/bin/python -m pytest tests/test_data_quality.py -v`.

**DE-327 — Guided quality gate**

| Validation | Observed result |
|---|---:|
| Source orders | 6 |
| Valid orders | 2 |
| Rejected orders | 4 |
| In-memory count reconciliation | Passed |
| Quality gate | BLOCKED |

The synthetic fixture flags both rows with duplicate order ID 502, invalid amount/quantity for 503 and a missing amount for 505. Combined boolean masks avoid double counting rejected rows. The strict rule blocks the simulated batch when any record is rejected; this is not a deployed pipeline or an actual orchestrator failure.

Follow-ups: robust schema checks before column access, full field/type/finiteness validation, strict integer counter types, missing business keys, duplicate-specific reconciliation tests, actual quality-gate automated pass/blocked tests, rejected-row reason tracking, output read-back, CI/CD integration and independent implementation.

**Python implementation** — [23_data_quality_testing.py](python/23_data_quality_testing.py)  
**Reusable functions** — [quality_utils.py](python/quality_utils.py)  
**Automated tests** — [test_data_quality.py](tests/test_data_quality.py)

---

### Topic 25 — End-to-End Python ETL Project

**RetailOps360 | Guided local capstone — Order Ingestion Pipeline**

1. Generated three synthetic customer rows in CSV and eight synthetic order rows in JSON.
2. Extracted both sources and checked required column names.
3. Cleaned names/cities; converted raw amounts and dates while retaining raw order fields.
4. Quarantined invalid amount/date/quantity and duplicate order IDs; flagged both rows of a conflicting ID.
5. Enriched orders using a left join with many-to-one cardinality validation and a merge indicator. Rejected orders whose customer was missing from the master.
6. Wrote valid orders to Snappy Parquet and rejected orders to CSV in local staging. Re-read both outputs and reconciled counts, ID multiplicities using Counter, and accepted table equality.
7. Encapsulated stages in reusable functions with a main runner, console/file logging, exception propagation, and a JSON audit summary. Staging completed but the strict publishing gate was blocked for the mixed batch. No actual production publication or cloud resource was created.
8. Executed automated mixed-batch, clean-batch, missing-schema and rerun tests.

**Observed final local execution**

| Validation | Result |
|---|---|
| Source customers | 3 |
| Source orders | 8 |
| Accepted orders | 3 (501, 502, 507) |
| Rejected orders | 5 |
| Accepted amount | 6000.0 |
| Count reconciliation | Passed |
| ID multiplicity reconciliation | Passed |
| Accepted table read-back equality | Passed |
| Local staging status | STAGING_COMPLETED |
| Production publishing gate (simulated) | BLOCKED |
| Automated test suite | 11 passed (7 P24 + 4 P25) |

The capstone tests covered the mixed case, a clean case with a passing gate, missing required column with failed audit status, and repeated local overwrite runs (three accepted rows after rerun). They also checked the accepted IDs and mixed-batch audit JSON. Generated raw/staging/audit/log artifacts are under ignored logs/p25_practice/.

**Reproduce locally**

- Run `.venv/bin/python python/24_etl_project.py` from the repository root.
- Run `.venv/bin/python -m pytest tests/test_data_quality.py tests/test_retail_etl.py -v` for the 11 automated tests. Fixtures are synthetic; project execution regenerates its local practice inputs and overwrites fixed staging outputs.

**Implementation** — [24_etl_project.py](python/24_etl_project.py), [retail_etl.py](python/retail_etl.py), [test_retail_etl.py](tests/test_retail_etl.py).

**Limitations / follow-up:** Full source/target types and null-key constraints, finite and exact decimal monetary values, malformed/empty payloads, all-rejected case, duplicate master negative test, complete rejected-row content checks, reason precedence/all-reasons capture, safe atomic and versioned output publication, stale artifacts after failed reruns, secure logging, distributed execution, actual Azure deployment, and independent implementation and troubleshooting remain open. The local overwrite rerun test is not proof of production idempotency or transactional safety.

---

**Module 03 guided learning status:** 25/25 planned topics complete, with locally executed guided practice and 11 passing automated tests for P24/P25. Independent implementation, advanced Python features and production deployment remain open in the skill tracker. No senior-level or job-ready mastery claim.

**Module 03 handover:** Module 04 — Azure Fundamentals, Azure SQL, and ADLS Gen2.

<!-- END PYTHON TOPICS -->

<!-- BEGIN MODULE 04 A01-A04 -->
## Module 04 — Azure Fundamentals, Azure SQL, and ADLS Gen2

### Azure foundation — A01–A04 (30 December 2026)

| Topic | Coverage | Evidence |
|---|---|---|
| A01 — Cloud computing and Azure introduction | Cloud versus on-premises; RetailOps360 architecture | Azure Portal sign-in and active subscription observed |
| A02 — Service and deployment models | IaaS, PaaS, SaaS; public, private, hybrid | Concept reviewed; no workload deployment |
| A03 — Portal, subscriptions and budget | Pay-As-You-Go, Owner at subscription scope; cost and alerts | Subscription active; monthly INR 10 budget and all three alert conditions observed |
| A04 — Tenant, management groups, resource groups and tags | Resource hierarchy, create and verify DEV group, cleanup awareness | Resource group created; Central India; three tags; zero resources shown |

**Verified cloud configuration:** `rg-retailops360-dev` (Central India); Project=RetailOps360, Environment=DEV, Purpose=Learning. Budget `retailops360-learning-budget` resets monthly; actual cost alerts 50% (INR 5) and 100% (INR 10), forecasted cost alert 100% (INR 10); email recipient configured. No billable workload deployed or alert delivery tested. Budgets notify, not a hard cap. Previous resource groups no longer appeared in the portal list after learner cleanup; detailed deletion audit not checked.

**Reproducible portal runbook:** [Azure foundation and cost safety](azure/00_foundation_portal.md).

**Current Checkpoint:** A09. Broad cloud permissions, deployment, quotas, CLI, IaC and independent competency remain open.
<!-- END MODULE 04 A01-A04 -->

### Azure regions, identity and Key Vault — A05–A08

Reviewed Central India availability zones and inherited RBAC. Created a user-assigned identity, verified its Entra service principal and deployed a DEV vault. Practiced secret versioning, firewall troubleshooting and recovery.

[Portal steps and verification limits](azure/01_identity_key_vault.md)

## Flagship Project — RetailOps 360

### Production-Style Azure Data Reliability and Revenue Analytics Platform

The planned capstone will simulate a retail business processing orders, customers, payments, and refunds.

**Planned capabilities:**

- Multi-source retail data ingestion from SQL databases, files, and APIs
- Azure Data Factory pipeline development and orchestration
- Azure Data Lake Storage Gen2 integration
- Bronze, Silver, and Gold Delta Lake architecture
- Databricks and PySpark transformations
- Incremental processing, CDC, and late-arriving data handling
- Duplicate detection, missing-value checks, and data quality validation
- Fact and dimension modeling with SCD implementation
- Revenue, payment, and refund reconciliation
- Power BI sales, revenue, and operational dashboards
- Pipeline monitoring, alerting, retries, and failure recovery
- Azure Key Vault, managed identities, and secure data access
- GitHub-based version control, testing, and CI/CD
- Data governance, lineage, and cloud cost monitoring
- Azure AI Search, embeddings, and RAG-based incident investigation
- Production documentation, architecture diagrams, and interview demonstrations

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

<!-- BEGIN LOCAL SQL REPLAY GUIDE -->
## Reproducible local SQL replay

- Setup: [`sql/00_replay_setup.sql`](sql/00_replay_setup.sql) creates a separate, uniquely named `RetailOps360_Replay_*` database with the final learning fixtures (8 customers, 5 orders), practice view, function, procedure and index. It refuses to overwrite an existing database.
- Runner: [`scripts/run_sql_replay.py`](scripts/run_sql_replay.py) redirects all 13 original learning scripts to this disposable database and stops on SQL errors.
- Final checks: [`sql/99_replay_validation.sql`](sql/99_replay_validation.sql) asserts the baseline counts and totals, missing-city fixtures, rollback amount and view totals.
- From the repository root, run `python3 scripts/run_sql_replay.py` on the local SQL Server host; enter the SQL login password when prompted. Use `--user` for a different local login with the necessary database creation and inspection permissions. Local development only; no production connection.
- Logs are stored in ignored `logs/`. The disposable database is retained for inspection; the original `RetailOps360` is not modified. No password is stored or committed.
- **Replay status:** All 13 SQL learning scripts executed successfully in an isolated local replay database. Final baseline validation checks passed: 8 customers, 5 orders, total amount 6400.00, 3 delivered orders, delivered amount 3500.00. Individual output-row comparison remains pending. Exit success plus final checks is not proof of every individual result or full SQL mastery.
<!-- END LOCAL SQL REPLAY GUIDE -->

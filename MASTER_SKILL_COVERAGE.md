# Master Skill Coverage, Prerequisite Audit & Job-Readiness Tracker

**Track:** Azure Data Engineering + AI + Power BI | **Audit date:** 2026-12-04 | **Coverage:** Core, advanced, rare and legacy features.

> This is the consolidated syllabus and evidence tracker for the existing 12-module learning journey. `README.md`, `notes.txt` and all previous SQL practicals remain authoritative historical records. This tracker does not claim that every vendor feature has been mastered or can be exhaustively practiced within the target date.

## Non-negotiable teaching rules

1. **Mentioned ≠ taught ≠ exercised ≠ verified ≠ job-ready.** A feature used incidentally in another SQL query does not count as a completed lesson.
2. Prerequisite-first learning: terminology, all relevant options/parameters, syntax, internal behavior, real industry use, when/not to use, security, performance, edge cases, error handling, Q&A and hands-on output.
3. **One small hands-on exercise at a time** in beginner-friendly Romanized Telugu-English. Verify the user's output and debug before the next exercise.
4. Each verified concept gets `notes.txt`, safe runnable SQL/Python/project source, expected/actual output, README entry and explicit Git commit. No secrets/logs staged.
5. Track core, advanced, niche/obscure, platform-specific, legacy and deprecated features separately. Deprecated, costly, inaccessible or unsafe features may be **REFERENCE REVIEWED** or **LAB BLOCKED**; never mark such items VERIFIED.
6. Before beginning each module, compare current official vendor references, version/release notes and the syllabus. Add newly discovered subfeatures into this tracker. No finite course can guarantee every undocumented or future feature.
7. A local SQL Server simulation is not an Azure cloud deployment. Do not infer practical cloud experience from notes alone.
8. Two objectives: **A. Independently perform actual data engineering work** (deadline priority) and **B. Broad specialist/obscure reference mastery** (extended track). Both remain visible.

**Status legend:** `NOT STARTED`, `PARTIAL`, `IN PROGRESS`, `VERIFIED LOCAL`, `VERIFIED CLOUD`, `REFERENCE REVIEWED`, `LAB BLOCKED`, `JOB READY`.

## Current 12-module roadmap

| Module | Coverage | Actual status |
|---|---|---|
| 01 | DE fundamentals, ETL/ELT, system and data concepts | Intro completed locally |
| 02 | Microsoft SQL Server 2025 and T-SQL | Core coverage complete; selected local labs verified; practical depth and assessment follow-ups remain |
| 03 | Python, REST APIs, Pandas, NumPy, PyArrow, Parquet, ETL | 25/25 planned guided topics complete — advanced and independent follow-ups open |
| 04 | Azure foundation, Azure SQL, ADLS Gen2 | In progress — A01–A08 guided labs complete, A09 next |
| 05 | Azure Data Factory, orchestration and integration runtimes | Planned |
| 06 | Azure Databricks, PySpark, Spark SQL, Unity Catalog, Lakeflow | Planned |
| 07 | Delta Lake, Medallion, CDC and incremental processing | Planned |
| 08 | Data modeling, SQL warehousing, star schemas, SCD | Planned |
| 09 | Power BI Desktop/Service, Power Query M, DAX | Planned |
| 10 | Security, monitoring, data quality, testing, CI/CD | Planned |
| 11 | Azure OpenAI/Foundry, Azure AI Search, embeddings, RAG | Planned |
| 12 | RetailOps360 production-style capstone and job preparation | Planned |

## Verified historical work — preserve, do not redo unnecessarily

- [x] Day 1: database/table creation, INSERT/SELECT, primary key duplicate rejection, counts.
- [x] Day 2: comparisons/logical filters, ORDER BY, DISTINCT, SQL NULL vs blank, data quality.
- [x] Day 3: `dbo.orders` and sample order constraints, SUM/AVG/MIN/MAX/COUNT, GROUP BY/HAVING.
- [x] Day 4: INNER/LEFT/RIGHT/FULL joins, anti joins, ON vs WHERE, simulated orphan reconciliation.
- [x] Day 5: scalar/multi-row/correlated subqueries, IN/NOT IN/EXISTS and NULL behavior.
- [x] Day 6 Topic 1: CTE fundamentals and derived-table comparison.
- [x] Day 6 Topic 2: CTE with INNER JOIN and aggregation.
- [x] Day 6 Topic 3: multiple CTEs and business-total filtering; Q&A.
- [x] Day 6 Topic 4: CTE with LEFT JOIN; COUNT(*) vs COUNT(column), ON vs WHERE; Q&A and script test.

**Source evidence:** `notes.txt`, `README.md` and nine `sql/day01_*.sql` to `sql/day06_*.sql` files already tracked. The presence of a script proves only its described exercise, not all adjacent language features.

**Exact pause point:** Module 04 A09; SQL core coverage complete, selected labs verified.

**Current learning checkpoint:** Module 04 A09. SQL deferred labs and assessments remain tracked below.

## Prerequisite repair — 22 grouped SQL gaps

| ID | Topic that still needs complete theory + lab + Q&A | Audit status |
|---|---|---|
| F01 | Data types: all families, signed/unsigned ranges, storage sizes, type choices | CONCEPT REVIEWED — ranges, storage and type selection; detailed labs deferred |
| F02 | Precision, scale, decimal/money vs float, rounding and overflow | CONCEPT REVIEWED — precision, scale, DECIMAL/MONEY/FLOAT; detailed labs deferred |
| F03 | Unicode, CHAR/VARCHAR/NCHAR/NVARCHAR, bytes, collation | CONCEPT REVIEWED — Unicode, UTF-8, collation; detailed labs deferred |
| F04 | CAST/CONVERT/TRY_CAST/TRY_CONVERT, style codes, implicit conversion | VERIFIED LOCAL — 8/8 tests passed |
| F05 | CREATE/ALTER/DROP/TRUNCATE, safe schema evolution | VERIFIED LOCAL — PRACTICED SUBSET |
| F06 | IDENTITY, DEFAULT, UNIQUE, composite keys, constraints and cascades | VERIFIED LOCAL — CORE LABS; CASCADES REVIEWED |
| F07 | INSERT...SELECT, DELETE, UPDATE safely, OUTPUT clause, validation | VERIFIED LOCAL — CORE LABS; OUTPUT REVIEWED |
| F08 | BETWEEN, LIKE patterns/ESCAPE, TOP, OFFSET/FETCH | VERIFIED LOCAL — CORE LABS; REMAINING OPTIONS REVIEWED |
| F09 | CASE WHEN, IIF and conditional expressions | VERIFIED LOCAL — 7 PRACTICALS |
| F10 | ISNULL, COALESCE, NULLIF and NULL-safe metrics | VERIFIED LOCAL — 10 PRACTICALS; ASSESSMENT 8/8 |
| F11 | String functions, TRIM, SUBSTRING, CONCAT, REPLACE, CHARINDEX, STRING_AGG | VERIFIED LOCAL — selected labs; remaining functions concept reviewed |
| F12 | Date/time functions DATEADD, DATEDIFF, DATEPART, EOMONTH, UTC | VERIFIED LOCAL — 3 earlier labs; time-zone conversion reviewed conceptually |
| F13 | Arithmetic, ROUND, CEILING, FLOOR, integer division, overflow | VERIFIED LOCAL — ROUND lab; integer division and overflow reviewed conceptually |
| F14 | SELF JOIN, CROSS JOIN, composite joins, duplication traps | CONCEPT REVIEWED — JOIN cardinality and duplication validation; labs not run |
| F15 | ER diagrams, PK/FK modeling, normalization 1NF/2NF/3NF | CONCEPT REVIEWED — modeling labs deferred |
| F16 | Conditional aggregates and reconciled business metrics | VERIFIED LOCAL — status-count practical |
| F17 | UNION, UNION ALL, EXCEPT, INTERSECT | CONCEPT REVIEWED — no new lab |
| F18 | Metadata: INFORMATION_SCHEMA, sys schema/catalog views | CONCEPT REVIEWED — no new lab |
| F19 | T-SQL DECLARE, SET, IF/ELSE, WHILE, batches and GO | CONCEPT REVIEWED — batch scope and error propagation; transaction labs deferred |
| F20 | SQL permissions, parameterization, injection defense | CONCEPT REVIEWED — parameters and permissions; security labs deferred |
| F21 | Daily/monthly and fiscal-date reporting | CONCEPT REVIEWED — fiscal boundaries and date reporting; no new lab |
| F22 | Reproducible schema, seed data, integration checks, clean-up | CONCEPT REVIEWED — seed, cleanup, negative/integration tests and data dictionary; full implementation deferred |

**Repair order:** F01–F04 → F05–F07 → F08–F13 → F14–F18 → F19–F22. The statuses describe **structured teaching/lab evidence**, not whether a function was ever mentioned.

## Full feature inventory by technology

All checkboxes start unchecked unless explicitly verified above. Break grouped categories into granular per-feature/per-option child items during each module, using the correct official version reference.

### SQL Server 2025 / T-SQL — core, advanced, obscure and legacy

- [ ] Exact/approximate numeric, date/time, character/binary, Unicode, JSON/vector/version, XML, GUID, rowversion, hierarchyid, geography/geometry, sql_variant, user-defined data types.
- [ ] Legacy types `text`, `ntext`, `image`; syntax deprecations, compatibility levels, data-type conversion consequences.
- [ ] Database and table DDL, constraints, IDENTITY, sequences, computed columns, DEFAULT, CHECK, FK, cascade, schema migrations.
- [ ] DML/queries: INSERT/SELECT/UPDATE/DELETE/OUTPUT/TRUNCATE/MERGE, sorting, pagination, filters, NULL/UNKNOWN, types of expressions.
- [ ] Full scalar functions: text, numeric, date/time, system, JSON/XML, conversion and NULL-handling families.
- [ ] Aggregate and grouping extensions: DISTINCT, conditional aggregations, GROUPING SETS/ROLLUP/CUBE.
- [ ] JOINs including SELF/CROSS/semi/anti/APPLY, join grain/cardinality, composite keys; subqueries and set operators.
- [ ] CTE single/multiple/recursive, MAXRECURSION/scope, temp tables, table variables, TVPs and tempdb.
- [ ] OVER/window functions: ROW_NUMBER/RANK/DENSE_RANK/NTILE/LAG/LEAD, frames, running totals, PIVOT and UNPIVOT.
- [ ] Programmability: variables/control flow, stored procedures, views, indexed views, UDFs, dynamic SQL and safe parameterization.
- [ ] Transactions, ACID, isolation, locking/deadlocks, snapshot, error-handling TRY/CATCH/THROW, savepoints.
- [ ] Clustered/nonclustered/filtered/columnstore indexes, statistics, plans, Query Store, SARGability, parallel plans, partitioning, compression.
- [ ] CDC, Change Tracking, temporal tables, bulk load, SQL Agent, catalog/DMV monitoring, permissions, RLS, encryption, backups/recovery.
- [ ] Less-used SQL features: graph, triggers, cursors, CLR, Service Broker, linked servers, XQuery, spatial and specialized administrative APIs.
- [ ] SQL production project: stable retail dataset, full schema, audit metrics, edge cases, tests, tuning and incident runbook.

### Python, APIs, Pandas, NumPy, Arrow, Parquet

- [x] P03: Variable fundamentals and assignment.
- [x] Variable naming rules and snake_case.
- [x] Reassignment and case sensitivity.
- [x] Guided record reconciliation practicals.
- [x] Logical error troubleshooting.
- [x] Naming assessment: 6/8; retest: 5/5.
- [ ] Independent variables implementation.
- [x] P04: Data Types and None. Guided email 4/4, independent mobile whitespace passed.
- [ ] Follow-up: mobile None, empty and populated inputs. Repeat without guidance.
- [x] P05: Type Casting — guided mixed assessment, independent conversion exercises.
- [ ] P05 follow-up: independently combine conversions, validate unexpected flags and recheck pipeline name casing.
- [x] P06: Python Operators — guided exercises, DE-125 matched 9/9 expected outputs in one scenario.
- [ ] P06 independent follow-up: guard zero source and invalid batch size, investigate target surplus, test threshold equality and unsupported format.
- [x] P07: Conditional Statements — DE-134 matched 7/7 guided manual cases.
- [ ] P07 independent follow-up — implement the rules without a template and test just below, at and above 5%.
- [x] P08: String Operations — DE-148 matched 7/7 guided manual cases.
- [ ] P08 follow-up: calendar validation in P17 and independent implementation assessment.
- [x] P09: Lists — DE-165 matched 4/4 guided manual cases.
- [ ] P09 follow-up: duplicate detection across all filenames with sets and loops. Independent implementation unassessed.
- [x] P10: Tuples — DE-171 matched 4/4 guided manual cases. Independent implementation unassessed.
- [x] P11: Sets — DE-182 matched 4/4 guided manual cases. Independent implementation unassessed.
- [x] P12: Dictionaries — DE-195 matched 4/4 guided manual cases. Independent implementation unassessed.
- [ ] P12 follow-up: validate types, all required field values and nested records; avoid printing sensitive fields.
- [x] P13: Loops — DE-196 to DE-209 guided exercises; final mixed scenario matched expected output (7 files, 2 accepted, 5 rejected, 35000 accepted records).
- [ ] P13 follow-up: partial batches, unexpected metadata types, duplicate policy, actual API retry/pagination and independent implementation.
- [x] P14: Functions — DE-210 to DE-226 guided exercises; five safe-metrics cases and six integrated pipeline classifications matched expected results.
- [ ] P14 follow-up: independently refactor existing code, test malformed metadata and threshold configuration, add automated tests; review mutable defaults and avoid logging sensitive metadata.
- [x] P15: Exception Handling — DE-227 to DE-236 guided exercises; retry succeeded on attempt three; six-file validation matched expected results (2 accepted, 4 rejected, 35000 accepted records, BLOCKED).
- [ ] P15 follow-up: actual failure propagation, file/permission errors, exhausted and nonretryable attempts, safe retries and idempotency, persistent quarantine, secure logging, automated tests and independent implementation.
- [x] P16: Modules, Packages and Virtual Environments — DE-237 to DE-244 guided exercises; custom module/package, main guard, isolated environment and pinned dependency reproduction verified locally.
- [ ] P16 follow-up: independent module design, dependency security review, platform compatibility, packaging and controlled deployment.
- [x] P17: Date and Time Handling — DE-245 to DE-252 guided exercises; date parsing, UTC conversion and incremental window boundaries verified. Final batch blocked with two candidate IDs and one invalid timestamp.
- [ ] P17 follow-up: missing timezone and malformed metadata tests, late arrivals and tied timestamps, idempotent reruns, successful load and persisted watermark, independent implementation.
- [x] P18: File Handling and CSV — DE-253 to DE-262 guided exercises; text and CSV files processed locally. Final output re-read: 6 source, 2 valid, 4 rejected; count reconciliation passed.
- [ ] P18 follow-up: malformed and empty CSVs, header drift, actual permission/encoding failures, row-level reconciliation, safe output publication, streaming and independent implementation.
- [x] P19: JSON Handling — DE-263 to DE-271 guided exercises; serialization, nested flattening, malformed syntax, required keys, JSONL and local ETL verified. Final 6 source, 3 valid, 3 rejected, valid amount 7000, count reconciliation passed.
- [ ] P19 follow-up: schema and type validation, malformed envelopes and missing IDs, duplicate policy, decimal monetary precision, large JSON/JSONL, secure logging and independent implementation.
- [x] P20: REST APIs — DE-272 to DE-280 guided exercises; GET, query parameters, status handling, headers, offset pagination, bounded retry configuration, simulated POST and local ETL. Final 10 source, 10 valid, 0 rejected; in-memory count and expected IDs matched.
- [ ] P20 follow-up: malformed responses, real authentication in approved environments, cursor/link pagination, retry exhaustion, rate limits, full schema validation, atomic publishing, file read-back and independent implementation.
- [x] P21: Pandas and NumPy — DE-281 to DE-302 guided exercises; DataFrames, filtering, indexing, CSV/JSON, missing values, exact duplicates, casting, strings, column transforms, sorting, groupby, inner merge, concat, apply/map, dates, NumPy reductions, vectorization and CSV read-back. Final ETL: 6 source, 3 valid, 3 rejected, sum 7000.0, count and expected IDs matched.
- [ ] P21 follow-up: additional joins, cardinality/null-key validation, business-key deduplication, full schema and negative tests, nullable dtypes, timezones, precision, memory/chunking, atomic publishing, full row-level reconciliation and independent implementation.
- [x] P22: PyArrow and Parquet — DE-303 to DE-310 guided exercises; read/write, column selection, read filtering, schema/footer metadata, compression comparison, year/month partitioning and explicit Arrow schema. Final 3 source/3 target, schema, count and transformed table equality passed after read-back.
- [ ] P22 follow-up: rerun guard validation on local machine, schema evolution/nullability/decimal types, corruption, row-group/partition sizing, measured I/O, atomic/idempotent publishing, cloud integration and independent implementation.
- [x] P23: Logging and Debugging — DE-311 to DE-317 guided exercises; severity filters, formatted/named logs, file and console handlers, exception tracebacks, reconciliation and simulated batch monitoring. Final 3 pipelines, 2 successful, 1 failed, Orders difference 500, batch BLOCKED.
- [ ] P23 follow-up: file read-back, secure structured logs/correlation IDs, UTC/rotation, central logging/alerts, confirmed root cause and missing-ID investigation, exception propagation, real orchestration and independent debugging.
- [x] P24: Data Quality and Automated Testing — DE-318 to DE-327 guided exercises; required columns/type, null/blank, duplicate keys, business rules, count/ID reconciliation, assertions, pytest unit/integration/regression tests (7 passed), and local quality gate (6 source, 2 valid, 4 rejected, count matched, BLOCKED).
- [ ] P24 follow-up: robust full-schema/type validation, strict counter types, missing keys, duplicate and quality-gate test cases, reason tracking, read-back, CI/CD integration and independent implementation.
- [x] P25: End-to-End Python ETL Project — guided local RetailOps360 capstone. CSV/JSON sources, transformation, validation, guarded many-to-one join, Parquet/CSV staging, count/key multiplicity/accepted-table reconciliation, logging, audit, failure propagation. 8 source orders, 3 valid, 5 rejected, 6000.0 accepted amount; staging completed, publishing gate BLOCKED. All 11 P24/P25 tests passed (4 capstone tests).
- [ ] P25 follow-up: full typed schema/keys/decimal precision, rejected payload verification, malformed/empty and all-rejected inputs, duplicate master/invalid quantity tests, atomic/versioned publishing, failure recovery, secure logging, orchestration, Azure assets and independent implementation.

**Module 03 checkpoint:** 25/25 planned guided topics complete. Detailed capability checkboxes and independent assessments remain open. P25 adds clean/blocked gate cases, missing-column failure, audit verification and local overwrite rerun testing; it does not close all P24 follow-ups. Next: Module 04 — Azure Fundamentals, Azure SQL, and ADLS Gen2.

**Production practice across the existing 12 modules**
- P0: Daily SQL reconciliation, Python/API/file validation, Azure SQL, ADLS, ADF, PySpark, Delta, incremental loads, tests, access controls and incident recovery.
- P1: Modeling, streaming, governance, BI, deployment, performance, cost and AI-ready data pipelines.
- P2: Comparative platform overviews and specialist internals as needed.
- Track guided, independent and reviewed work separately. Use synthetic data and simulated approvals. Weekly reviews include troubleshooting, communication and rollback.


- [ ] Python grammar, types, casting, truthiness, operators, functions, comprehensions, generator/iterator protocol, closures, decorators, classes, dataclasses.
- [ ] Standard library modules, pathlib/IO, CSV/JSON, datetime/time zones, regular expressions, logging, argparse, typing, context managers, errors.
- [ ] venv, pip, pyproject, packaging, dependency pinning, tests/pytest, mocks, security and configuration.
- [ ] Threading, multiprocessing, asyncio, interpreter/memory internals, performance profiling and rare advanced language constructs.
- [ ] REST/HTTP API methods, headers, pagination, OAuth, rate limits, retries, timeouts, error codes, idempotent extraction.
- [ ] SQL connectivity, parameterized statements, transactions, connection pools, bulk inserts.
- [ ] NumPy ndarray/dtypes/shape/broadcasting/vectorization; Pandas Series/DataFrame, join/groupby/window/missing values, schemas.
- [ ] Arrow columnar structures and Parquet schema, compression, row groups, partitions, null/dictionary encodings and compatibility.
- [ ] Independent ticket: paginated API -> validated, reliable Parquet output + SQL audit with unit/integration tests.

### Linux, Git, GitHub and real team workflow

- [ ] Shell, filesystem, permissions, pipelines, redirects, sed/awk/grep, systemctl, cron, logs, networking and Bash scripting.
- [ ] Git init/add/commit/log/diff, branch/merge/rebase/stash/reset/reflog, recovery, bisect, cherry-pick, tags and rare plumbing commands.
- [ ] GitHub branches, PRs, reviews, issues, protected secrets, releases, GitHub Actions, CI/CD and workflows.
- [ ] Product tickets, Definition of Done, acceptance criteria, daily standups, runbooks, code review and postmortems.

### Azure Foundation, Azure SQL and ADLS Gen2

<!-- BEGIN MODULE 04 A01-A04 -->
- A01: REFERENCE REVIEWED — cloud introduction; VERIFIED CLOUD — active subscription and portal access.
- A02: REFERENCE REVIEWED — IaaS/PaaS/SaaS and public/private/hybrid cloud.
- A03: VERIFIED CLOUD — subscription overview and INR 10 monthly budget with actual 50%, actual 100%, forecasted 100% email alerts. Alert delivery, real spending and automatic remediation not tested; no hard spending cap.
- A04: REFERENCE REVIEWED — tenant and management-group hierarchy; VERIFIED CLOUD — creation of empty DEV resource group in Central India and three tags observed. Learner cleanup left zero previous groups listed, but activity-log and dependency audit not independently verified.
- Keep broad checklist open until remaining CLI, Bicep, quotas, deployments, cost monitoring, permissions, and recovery evidence is available.
<!-- END MODULE 04 A01-A04 -->

### Module 04 — A05–A08 evidence

- A05 — Region and zone reference reviewed.
- A06 — Entra directory and inherited subscription Owner observed.
- A07 — User-assigned identity and active service principal observed.
- A08 — Vault deployment, version states and restored portal access observed. Learner reported role assignments and secret recovery. Workload access and firewall cleanup remain unverified.

[Lab evidence](azure/01_identity_key_vault.md)

- [ ] Tenant/subscription/resource groups/regions/tags, Azure Portal, CLI, resource deployment, Bicep, budgets, quotas and safe clean-up.
- [ ] Microsoft Entra ID, RBAC, Azure ADLS ACLs, managed identity, service principal, Key Vault, least privilege.
- [ ] VNet, subnets, private endpoints, DNS, storage firewall, endpoints, TLS and troubleshooting.
- [ ] ADLS hierarchical namespace, containers/filesystems, directories, lifecycle, tiers, redundancy, encryption, versioning and soft delete.
- [ ] Azure SQL connections, scaling, performance, backups, monitoring, migration, Azure-vs-SQL Server differences, auth and auditing.
- [ ] Advanced cloud permissions, policy, diagnostic settings, resource locks and deployment recovery.

### Azure Data Factory

- [ ] Factory, pipelines, datasets, linked services, Azure/self-hosted/SSIS integration runtimes, Copy Activity.
- [ ] Connectors (SQL/REST/Blob/ADLS etc), datasets, mappings, file formats, schema drift, secure parameters, dynamic expressions.
- [ ] All relevant control-flow activity families: Lookup, Get Metadata, ForEach, Until, Switch, If, Web, Fail, Execute Pipeline, variables.
- [ ] Mapping Data Flows, Spark compute, transformations, debug, optimization, supported features.
- [ ] Schedule/tumbling/event triggers, watermark incremental ingestion, concurrency, backfill, retry, timeout and dependency handling.
- [ ] Monitoring, alerts, secrets, managed networks, Git integration, publish/CI-CD, deployment templates, connector-specific rare options.
- [ ] Ticket: safely recover failed SQL-to-ADLS incremental loads without duplication.

### Azure Databricks, PySpark, Spark SQL, Unity Catalog, Lakeflow

- [ ] Workspaces, jobs, notebooks, clusters/serverless, access modes, cluster policies, Git folders and cost.
- [ ] Spark architecture: driver, executors, jobs/stages/tasks, DAG, lazy evaluation, Catalyst and physical plans.
- [ ] DataFrames, RDD, Spark SQL, schemas, null/ANSI behavior, arrays/maps/structs and supported APIs.
- [ ] DataFrame transformations/joins/groupby/windows/UDF, streaming microbatches, checkpointing, watermark and state stores.
- [ ] Performance: partitions, shuffle, skew, broadcast, caching, spills, AQE and OOM troubleshooting.
- [ ] Unity Catalog privileges, tables, volumes, lineage, Auto Loader/cloudFiles, Lakeflow Jobs/Pipelines and expectations.
- [ ] Advanced Spark SQL functions, API-specific options, platform versions and operational failure drills.

### Delta Lake, Warehousing and Modeling

- [ ] Bronze/Silver/Gold, Delta log/ACID, snapshots, schema enforcement/evolution, writes, MERGE/UPSERT, CDC/change data feed.
- [ ] SCD1/SCD2, watermarks, late-arriving events, reruns, checkpoint/restart, idempotency and reconciliation.
- [ ] OPTIMIZE, VACUUM, time travel, retention, compaction, clustering/ZORDER and Delta protocol/version features.
- [ ] ERDs, 1NF/2NF/3NF, OLTP/OLAP, star/snowflake, fact/dimension grain, surrogate keys, date dimension and bridge tables.

### Power BI, Power Query M and DAX

- [ ] Power BI Desktop/Service, workspaces, data modes (Import/DirectQuery/Direct Lake), gateways, refresh and licensing.
- [ ] Power Query M syntax, types, transforms, joins, functions, query folding and incremental refresh.
- [ ] Relationships, cardinality, cross-filtering, model quality; DAX filter/row context, CALCULATE, iterators, dates, advanced functions.
- [ ] Measures/columns/tables, calculation groups, dynamic formats, virtual tables, semantics and DAX performance.
- [ ] Reports, accessibility, visuals, drillthrough/bookmarks, RLS/OLS, deployment, XMLA and REST APIs.

### Fabric, Synapse, KQL and streaming

- [ ] Fabric OneLake, Lakehouse/Warehouse, shortcuts, mirroring, capacity, governance, SQL endpoints.
- [ ] Synapse serverless/dedicated SQL, external tables, lake queries and version/service differences.
- [ ] Azure Event Hubs, eventstreams, Eventhouse, KQL, Structured Streaming, late events and backpressure.

### Production Engineering, Azure AI and RAG

- [ ] Data contracts, unit/integration/E2E tests, CI/CD, IaC, approvals, dev/test/prod security and rollback.
- [ ] Data SLAs/SLOs, freshness/completeness, logs, metrics, alerts, incident triage and postmortems.
- [ ] Purview/catalog/lineage, encryption/RBAC, private networking, cost controls, disaster recovery.
- [ ] Azure OpenAI/Foundry, API versions/models, embeddings, vector similarity, chunking and Azure AI Search index fields.
- [ ] Keyword/vector/hybrid/semantic retrieval, RAG grounding and evaluation, prompt injection defense, PII and access control.
- [ ] RetailOps360 capstone: SQL/API/CSV -> ADLS -> ADF -> PySpark -> Delta -> Warehouse -> Power BI -> RAG with full operational runbooks.

## Job-readiness tickets and acceptance criteria

| Ticket | Work a team may assign | Observable passing proof |
|---|---|---|
| T01 | Fix duplicate customers, missing keys, wrong delivered-order counts | Correct SQL, counts, unit tests, explanation |
| T02 | Load external API to raw data | Pagination, rate limits, backoff, timeout, logs, validated file |
| T03 | Implement secure ADLS ingestion | ACL/RBAC + identity, correct raw structure, cost/teardown |
| T04 | Build ADF incremental pipeline | Watermark, schedule, recovery, safe rerun |
| T05 | Transform data with PySpark | Bronze/Silver tests, partition/skew evidence |
| T06 | Implement Delta MERGE and SCD2 | No duplicates, correct history, late-data test |
| T07 | Model a data warehouse | Fact/dimension grain, metrics reconciliation |
| T08 | Build Power BI reporting | DAX metric checks, refresh, permission tests |
| T09 | Troubleshoot broken production pipeline | Root-cause timeline, repair, incident report |
| T10 | Optimize slow query/Spark job | Before/after benchmark and plan |
| T11 | Deploy securely via CI/CD | Tests, secrets handling, PR, approvals, rollback |
| T12 | Build RAG incident search | Retrieval/grounding evaluation and access control |

**JOB READY gate:** Independently clarify requirements, plan, implement, test negative cases, debug a deliberately broken pipeline, measure cost/performance, explain each design choice, commit reviewed code, deploy/monitor and communicate as a professional. Practice mock SQL/Python/Azure/Spark/Power BI/AI technical interviews and a full project walkthrough.

## Evidence template for every individual feature

```text
Feature ID + technology/version:
Official documentation URL + checked date:
Preconditions / dependencies:
Definition, syntax, documented options and alternatives:
When to use / when not to use:
Internals, security, performance and cost:
Business ticket + input data:
Expected result:
User-verified actual result:
Negative/edge-case tests + troubleshooting:
Interview Q&A / independent challenge:
notes.txt / source path / README / commit SHA:
Status (NOT STARTED / PARTIAL / IN PROGRESS / VERIFIED LOCAL / VERIFIED CLOUD / REFERENCE REVIEWED / LAB BLOCKED / JOB READY):
```

## Official source of truth for version-specific details

- [SQL Server 2025 T-SQL language reference](https://learn.microsoft.com/en-us/sql/t-sql/language-reference?view=sql-server-ver17)
- [SQL Server 2025 release changes](https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2025?view=sql-server-ver17)
- [Python language reference](https://docs.python.org/3/reference/)
- [Python standard library](https://docs.python.org/3/library/)
- [Pandas reference](https://pandas.pydata.org/docs/reference/index.html)
- [PyArrow Python](https://arrow.apache.org/docs/python/)
- [Azure Data Factory docs](https://learn.microsoft.com/en-us/azure/data-factory/)
- [Azure Databricks docs](https://learn.microsoft.com/en-us/azure/databricks/)
- [ADLS Gen2 introduction](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction)
- [PySpark reference](https://spark.apache.org/docs/latest/api/python/reference/index.html)
- [Delta Lake docs](https://docs.delta.io/)
- [Power BI docs](https://learn.microsoft.com/en-us/power-bi/)
- [DAX function reference](https://learn.microsoft.com/en-us/dax/dax-function-reference)
- [Microsoft Fabric docs](https://learn.microsoft.com/en-us/fabric/)
- [Fabric Data Engineer DP-700 skills](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700)
- [Azure AI Search docs](https://learn.microsoft.com/en-us/azure/search/)
- [Microsoft Foundry docs](https://learn.microsoft.com/en-us/azure/ai-foundry/)
- [Git reference](https://git-scm.com/docs)
- [GitHub Actions docs](https://docs.github.com/en/actions)

**Review rule:** New version -> new audit -> update feature inventory. A checked heading is not proof of every parameter; break down each source's feature/options when that technology starts.

<!-- BEGIN FOUNDATION GAP REVIEW -->
### Foundation gap review

Foundational gap review: F01–F03, F12–F14 and F19–F22 reviewed conceptually. Earlier verified practicals remain unchanged. No new SQL labs were executed during this review. Detailed storage/encoding edge cases, JOIN validation, transaction/security tests, reproducible setup and integration tests remain practical follow-ups; dedicated modeling and advanced A-topics remain tracked. Consolidated replay validation is separate. Historical checkpoint (now superseded): Day 6 Topic 5 — CTE vs temporary tables.
<!-- END FOUNDATION GAP REVIEW -->

<!-- BEGIN ADVANCED SQL EVIDENCE -->
## Advanced SQL A01–A15 — coverage and evidence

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

Replay: `sql/day06_advanced_sql.sql`. Broad feature inventory remains unchecked where not fully verified.
<!-- END ADVANCED SQL EVIDENCE -->

<!-- BEGIN REPLAY PREPARATION -->
### Reproducible SQL replay follow-up

Schema/seed fixtures, isolated replay runner and final baseline checks are prepared; All 13 SQL learning scripts executed successfully in an isolated local replay database. Final baseline validation checks passed: 8 customers, 5 orders, total amount 6400.00, 3 delivered orders, delivered amount 3500.00. Individual output-row comparison remains pending. The runner covers the 13 existing SQL learning scripts without modifying the original RetailOps360 database. See README for instructions. Deferred practicals and interview assessment remain unchanged.
<!-- END REPLAY PREPARATION -->

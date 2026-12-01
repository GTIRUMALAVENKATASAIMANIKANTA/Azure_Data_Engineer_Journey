/*
============================================================
AZURE DATA ENGINEERING + AI JOURNEY
DAY 06 — TOPIC 02

CTE WITH JOIN AND GROUP BY

Project: RetailOps360
Database: Microsoft SQL Server 2025

Purpose:
Build customer-wise delivered order reports.

All queries are read-only.
============================================================
*/

USE RetailOps360;
GO


-- =========================================================
-- PRACTICAL 01: Filter delivered orders using CTE
-- =========================================================

WITH delivered_orders AS
(
    SELECT
        o.customer_id,
        o.order_amount
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
)
SELECT
    d.customer_id,
    d.order_amount
FROM delivered_orders AS d
ORDER BY d.customer_id;
GO


-- =========================================================
-- PRACTICAL 02: CTE with INNER JOIN
-- Retrieve customer names and delivered order amounts
-- =========================================================

WITH delivered_orders AS
(
    SELECT
        o.customer_id,
        o.order_amount
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
)
SELECT
    c.customer_id,
    c.customer_name,
    d.order_amount
FROM dbo.customers AS c
INNER JOIN delivered_orders AS d
    ON c.customer_id = d.customer_id
ORDER BY c.customer_id;
GO


-- =========================================================
-- PRACTICAL 03: Customer-wise delivered order reporting
-- CTE + INNER JOIN + GROUP BY + COUNT + SUM
-- =========================================================

WITH delivered_orders AS
(
    SELECT
        o.customer_id,
        o.order_amount
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
)
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(*) AS delivered_order_count,
    SUM(d.order_amount) AS delivered_total_amount
FROM dbo.customers AS c
INNER JOIN delivered_orders AS d
    ON c.customer_id = d.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY c.customer_id;
GO


-- =========================================================
-- PRACTICAL 04: GROUP BY column validation
-- =========================================================

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(*) AS total_rows
FROM dbo.customers AS c
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY c.customer_id;
GO


/*
============================================================
VERIFIED RESULTS

Practical 01:
3 delivered orders.

Practical 02:
RAVI    1500.00
MANI     750.00
SUVARNA 1250.00

Practical 03:
RAVI    1 order   1500.00
MANI    1 order    750.00
SUVARNA 1 order   1250.00

Practical 04:
8 customer groups.
Each customer has total_rows = 1.

Status:
All four practicals completed and verified.
============================================================
*/

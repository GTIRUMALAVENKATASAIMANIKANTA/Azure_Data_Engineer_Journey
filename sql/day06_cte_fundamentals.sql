/*
============================================================
Azure Data Engineering + AI Journey
Day 06 — Common Table Expressions (CTE)

Project: RetailOps360
Database: Microsoft SQL Server 2025

Topics:
1. Basic CTE
2. Aggregations using CTE
3. Derived Table / Subquery comparison

All queries are read-only.
============================================================
*/

USE RetailOps360;
GO


-- =========================================================
-- PRACTICAL 01: Retrieve delivered orders using a CTE
-- =========================================================

WITH delivered_orders AS
(
    SELECT
        o.order_id,
        o.customer_id,
        o.order_amount
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
)
SELECT
    d.order_id,
    d.customer_id,
    d.order_amount
FROM delivered_orders AS d
ORDER BY d.order_id;
GO


-- =========================================================
-- PRACTICAL 02: Calculate delivered order metrics using CTE
-- =========================================================

WITH delivered_orders AS
(
    SELECT
        o.order_amount
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
)
SELECT
    COUNT(*) AS total_delivered_orders,
    SUM(d.order_amount) AS total_delivered_amount
FROM delivered_orders AS d;
GO


-- =========================================================
-- PRACTICAL 03: Same metrics using a derived table
-- =========================================================

SELECT
    COUNT(*) AS total_delivered_orders,
    SUM(d.order_amount) AS total_delivered_amount
FROM
(
    SELECT
        o.order_amount
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
) AS d;
GO

/*
============================================================
VERIFIED RESULTS

Practical 01:
Delivered orders = 3
Order IDs = 1001, 1003, 1005

Practical 02:
Total delivered orders = 3
Total delivered amount = 3500.00

Practical 03:
Total delivered orders = 3
Total delivered amount = 3500.00

These results were verified against the local
RetailOps360 SQL Server database.
============================================================
*/

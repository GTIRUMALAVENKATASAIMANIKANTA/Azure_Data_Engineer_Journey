-- ============================================================
-- AZURE DATA ENGINEERING + AI JOURNEY
-- DAY 05: SQL SUBQUERIES AND BUSINESS DATA VALIDATION
-- Project: RetailOps360
-- Database: Microsoft SQL Server 2025
-- ============================================================
--
-- Topics:
-- 1. Scalar Subqueries
-- 2. Multi-row Subqueries
-- 3. IN and NOT IN
-- 4. NULL Handling
-- 5. EXISTS and NOT EXISTS
-- 6. Correlated Subqueries
-- 7. LEFT JOIN and Aggregation
--
-- Safety:
-- All practical queries are read-only.
-- No INSERT, UPDATE, DELETE, or DROP operations.
-- ============================================================

USE RetailOps360;
GO


-- ============================================================
-- PRACTICAL 01: Calculate Average Order Amount
-- ============================================================

SELECT
    AVG(order_amount) AS average_order_amount
FROM dbo.orders;
GO


-- ============================================================
-- PRACTICAL 02: Orders Above Overall Average
-- ============================================================

SELECT
    order_id,
    customer_id,
    order_amount,
    order_status
FROM dbo.orders
WHERE order_amount >
(
    SELECT AVG(order_amount)
    FROM dbo.orders
)
ORDER BY order_amount DESC;
GO


-- ============================================================
-- PRACTICAL 03: Customers With Above-Average Orders
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    o.order_id,
    o.order_amount,
    o.order_status
FROM dbo.orders AS o
INNER JOIN dbo.customers AS c
    ON o.customer_id = c.customer_id
WHERE o.order_amount >
(
    SELECT AVG(order_amount)
    FROM dbo.orders
)
ORDER BY o.order_amount DESC;
GO


-- ============================================================
-- PRACTICAL 04: Delivered Orders Above Delivered Average
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    o.order_id,
    o.order_amount,
    o.order_status
FROM dbo.orders AS o
INNER JOIN dbo.customers AS c
    ON o.customer_id = c.customer_id
WHERE o.order_status = N'DELIVERED'
  AND o.order_amount >
(
    SELECT AVG(order_amount)
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
)
ORDER BY o.order_amount DESC;
GO


-- ============================================================
-- PRACTICAL 05: Scalar Subquery in SELECT
-- ============================================================

SELECT
    o.order_id,
    o.order_amount,
    (
        SELECT AVG(order_amount)
        FROM dbo.orders
        WHERE order_status = N'DELIVERED'
    ) AS delivered_average
FROM dbo.orders AS o
WHERE o.order_status = N'DELIVERED'
ORDER BY o.order_id;
GO


-- ============================================================
-- PRACTICAL 06: Scalar Subquery Returning No Rows
-- Expected: NULL
-- ============================================================

SELECT
    (
        SELECT order_amount
        FROM dbo.orders
        WHERE order_id = 9999
    ) AS missing_order_amount;
GO


-- ============================================================
-- PRACTICAL 07: Scalar Subquery Error Investigation
-- ============================================================

-- A scalar subquery must return at most one value.
--
-- The following query would produce Msg 512 because
-- multiple delivered orders exist.
--
-- Intentionally commented out so the complete SQL
-- practice file executes successfully.
--
-- SELECT
--     (
--         SELECT order_amount
--         FROM dbo.orders
--         WHERE order_status = N'DELIVERED'
--     ) AS delivered_amount;


-- ============================================================
-- PRACTICAL 08: Fix Scalar Subquery Using AVG
-- ============================================================

SELECT
    (
        SELECT AVG(order_amount)
        FROM dbo.orders
        WHERE order_status = N'DELIVERED'
    ) AS delivered_average;
GO


-- ============================================================
-- PRACTICAL 09: IN With Delivered Orders
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE c.customer_id IN
(
    SELECT o.customer_id
    FROM dbo.orders AS o
    WHERE o.order_status = N'DELIVERED'
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 10: IN With Duplicate Subquery Values
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE c.customer_id IN
(
    SELECT o.customer_id
    FROM dbo.orders AS o
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 11: INNER JOIN Comparison
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    o.order_id
FROM dbo.customers AS c
INNER JOIN dbo.orders AS o
    ON c.customer_id = o.customer_id
ORDER BY c.customer_id, o.order_id;
GO


-- ============================================================
-- PRACTICAL 12: NOT IN - Customers Without Orders
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE c.customer_id NOT IN
(
    SELECT o.customer_id
    FROM dbo.orders AS o
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 13: NOT IN With NULL
-- Expected: 0 rows
-- ============================================================

WITH sample_order_customers AS
(
    SELECT customer_id
    FROM dbo.orders

    UNION ALL

    SELECT CAST(NULL AS INT)
)
SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE c.customer_id NOT IN
(
    SELECT customer_id
    FROM sample_order_customers
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 14: NOT EXISTS With NULL
-- Expected: 4 customers without orders
-- ============================================================

WITH sample_order_customers AS
(
    SELECT customer_id
    FROM dbo.orders

    UNION ALL

    SELECT CAST(NULL AS INT)
)
SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE NOT EXISTS
(
    SELECT 1
    FROM sample_order_customers AS o
    WHERE o.customer_id = c.customer_id
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 15: NULL-Safe NOT IN
-- ============================================================

WITH sample_order_customers AS
(
    SELECT customer_id
    FROM dbo.orders

    UNION ALL

    SELECT CAST(NULL AS INT)
)
SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE c.customer_id NOT IN
(
    SELECT customer_id
    FROM sample_order_customers
    WHERE customer_id IS NOT NULL
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 16: EXISTS With Delivered Orders
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name
FROM dbo.customers AS c
WHERE EXISTS
(
    SELECT 1
    FROM dbo.orders AS o
    WHERE o.customer_id = c.customer_id
      AND o.order_status = N'DELIVERED'
)
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 17: Correlated Subquery - Order Counts
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    (
        SELECT COUNT(*)
        FROM dbo.orders AS o
        WHERE o.customer_id = c.customer_id
    ) AS total_orders
FROM dbo.customers AS c
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 18: LEFT JOIN and GROUP BY
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM dbo.customers AS c
LEFT JOIN dbo.orders AS o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY c.customer_id;
GO


-- ============================================================
-- PRACTICAL 19: COUNT(*) vs COUNT(column)
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(*) AS joined_rows,
    COUNT(o.order_id) AS total_orders
FROM dbo.customers AS c
LEFT JOIN dbo.orders AS o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY c.customer_id;
GO


-- ============================================================
-- END OF DAY 05 SQL PRACTICE
-- ============================================================

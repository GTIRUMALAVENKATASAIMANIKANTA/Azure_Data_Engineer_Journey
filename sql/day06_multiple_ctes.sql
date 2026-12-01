/*
RetailOps360 — Day 06, Topic 03
Multiple CTEs and Business Filtering

Environment: SQL Server 2025
All queries are read-only.
No permanent records are inserted.
*/

USE RetailOps360;
GO

-- 3.2: Multiple CTE customer report
WITH delivered_orders AS
(
    SELECT customer_id, order_amount
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
),
customer_totals AS
(
    SELECT
        customer_id,
        COUNT(*) AS delivered_order_count,
        SUM(order_amount) AS delivered_total_amount
    FROM delivered_orders
    GROUP BY customer_id
)
SELECT *
FROM customer_totals
ORDER BY customer_id;
GO

-- Verified: 101=1500, 103=750, 104=1250


-- 3.3.1: Filter customer totals >= 1000
WITH delivered_orders AS
(
    SELECT customer_id, order_amount
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
),
customer_totals AS
(
    SELECT
        customer_id,
        COUNT(*) AS delivered_order_count,
        SUM(order_amount) AS delivered_total_amount
    FROM delivered_orders
    GROUP BY customer_id
)
SELECT *
FROM customer_totals
WHERE delivered_total_amount >= 1000
ORDER BY customer_id;
GO

-- Verified: customers 101 and 104


-- 3.3.3: Simulated customer total
WITH sample_orders AS
(
    SELECT 105 AS customer_id, 600.00 AS order_amount
    UNION ALL
    SELECT 105, 500.00
),
customer_totals AS
(
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        SUM(order_amount) AS total_amount
    FROM sample_orders
    GROUP BY customer_id
)
SELECT *
FROM customer_totals
WHERE total_amount >= 1000;
GO

-- Verified: customer 105, 2 orders, 1100.00


-- 3.3.4: Individual-row filtering investigation
WITH sample_orders AS
(
    SELECT 105 AS customer_id, 600.00 AS order_amount
    UNION ALL
    SELECT 105, 500.00
)
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    SUM(order_amount) AS total_amount
FROM sample_orders
WHERE order_amount >= 1000
GROUP BY customer_id;
GO

-- Verified: 0 rows
-- Correct SQL syntax, incorrect for customer-total requirement.


-- 3.3.5: HAVING filters grouped totals
WITH sample_orders AS
(
    SELECT 105 AS customer_id, 600.00 AS order_amount
    UNION ALL
    SELECT 105, 500.00
)
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    SUM(order_amount) AS total_amount
FROM sample_orders
GROUP BY customer_id
HAVING SUM(order_amount) >= 1000;
GO

-- Verified: customer 105, 2 orders, 1100.00


-- 3.3.6: Multiple customers with two CTEs
WITH sample_orders AS
(
    SELECT 105 AS customer_id, 600.00 AS order_amount
    UNION ALL
    SELECT 105, 500.00
    UNION ALL
    SELECT 106, 300.00
    UNION ALL
    SELECT 106, 200.00
),
customer_totals AS
(
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        SUM(order_amount) AS total_amount
    FROM sample_orders
    GROUP BY customer_id
)
SELECT *
FROM customer_totals
ORDER BY customer_id;
GO

-- Verified:
-- 105 | 2 | 1100.00
-- 106 | 2 | 500.00


/*
ERROR INVESTIGATION — SQL SERVER MSG 207

Incorrect:
HAVING total_amount >= 600

Reason:
The SELECT alias total_amount cannot be referenced
directly in HAVING within the same SELECT statement.

Correct:
HAVING SUM(order_amount) >= 600

Alternative:
Calculate total_amount in a CTE, then filter
using WHERE in an outer query.
*/

/*
Day 06 — Topic 04: CTE + LEFT JOIN
Database: RetailOps360
Read-only SQL practicals.
*/

USE RetailOps360;
GO

-- 4.1.1: All customers with delivered order counts
WITH delivered_orders AS
(
    SELECT order_id, customer_id
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
)
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(d.order_id) AS delivered_order_count
FROM dbo.customers AS c
LEFT JOIN delivered_orders AS d
    ON c.customer_id = d.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY c.customer_id;
GO
-- Expected: 8 customers, 5 with zero delivered orders


-- 4.1.2: COUNT(*) vs COUNT(column)
WITH delivered_orders AS
(
    SELECT order_id, customer_id
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
)
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(*) AS count_all_rows,
    COUNT(d.order_id) AS actual_delivered_orders
FROM dbo.customers AS c
LEFT JOIN delivered_orders AS d
    ON c.customer_id = d.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY c.customer_id;
GO
-- Expected: SAI has COUNT(*)=1, COUNT(d.order_id)=0


-- 4.1.3: Filter inside ON preserves customers
WITH delivered_orders AS
(
    SELECT order_id, customer_id
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
)
SELECT
    c.customer_id,
    c.customer_name,
    d.order_id
FROM dbo.customers AS c
LEFT JOIN delivered_orders AS d
    ON c.customer_id = d.customer_id
    AND d.order_id = 1001
ORDER BY c.customer_id;
GO
-- Expected: 8 rows; only RAVI matches order 1001


-- 4.1.4: Filter inside WHERE removes unmatched rows
WITH delivered_orders AS
(
    SELECT order_id, customer_id
    FROM dbo.orders
    WHERE order_status = N'DELIVERED'
)
SELECT
    c.customer_id,
    c.customer_name,
    d.order_id
FROM dbo.customers AS c
LEFT JOIN delivered_orders AS d
    ON c.customer_id = d.customer_id
WHERE d.order_id = 1001
ORDER BY c.customer_id;
GO
-- Expected: 1 row; RAVI with order 1001

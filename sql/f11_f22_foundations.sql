-- F11-F22 selected interactive practical replay (SQL Server / RetailOps360)
-- Conceptual-only lessons are documented in notes.txt, not claimed as executed labs.
-- Read-only; existing customer/order records are not modified.
USE RetailOps360;
GO
-- F11: TRIM (original introductory example)
SELECT TRIM('   MANI   ') AS result1, TRIM('   SAI MANI   ') AS result2,
       TRIM('   VIJAYAWADA') AS result3;
GO
-- F11: actual customer-based exercises
SELECT customer_id, city, UPPER(city) AS standardized_city FROM dbo.customers ORDER BY customer_id;
SELECT customer_id, city, LOWER(city) AS standardized_city FROM dbo.customers ORDER BY customer_id;
SELECT customer_id, customer_name, LEN(customer_name) AS name_length,
       city, LEN(city) AS city_length FROM dbo.customers ORDER BY customer_id;
SELECT customer_id, customer_name, LEN(customer_name) AS character_count,
       DATALENGTH(customer_name) AS byte_count FROM dbo.customers ORDER BY customer_id;
-- Illustrative text replacement only, not an approved geographic correction.
SELECT customer_id, customer_name, city AS original_city,
       REPLACE(city, 'KAILASAM', 'KAILASH') AS cleaned_city FROM dbo.customers ORDER BY customer_id;
-- User's actual output used length 2 rather than the original proposed length 3.
SELECT customer_id, city, SUBSTRING(city, 1, 2) AS city_code FROM dbo.customers ORDER BY customer_id;
SELECT customer_id, city, SUBSTRING(city, 4, 4) AS extracted_city FROM dbo.customers ORDER BY customer_id;
GO
-- F12: three verified date exercises
SELECT order_id, order_date, YEAR(order_date) AS order_year, MONTH(order_date) AS order_month,
       DAY(order_date) AS order_day, DATEPART(QUARTER, order_date) AS order_quarter,
       DATENAME(MONTH, order_date) AS month_name FROM dbo.orders ORDER BY order_id;
SELECT order_id, order_date, DATEADD(DAY, 3, order_date) AS expected_delivery_date,
       DATEADD(DAY, -7, order_date) AS previous_week_date FROM dbo.orders ORDER BY order_id;
SELECT order_id, order_date, DATEDIFF(DAY, order_date, '20261025') AS days_difference
FROM dbo.orders ORDER BY order_id;
GO
-- F13: verified sample discount calculation (ROUND retains scale)
SELECT order_id, order_amount, ROUND(order_amount * 0.075, 2) AS discount_amount
FROM dbo.orders ORDER BY order_id;
GO
-- F16: verified conditional counts
SELECT COUNT(*) AS total_orders,
       SUM(CASE WHEN order_status='DELIVERED' THEN 1 ELSE 0 END) AS delivered_orders,
       SUM(CASE WHEN order_status='PENDING' THEN 1 ELSE 0 END) AS pending_orders,
       SUM(CASE WHEN order_status='CANCELLED' THEN 1 ELSE 0 END) AS cancelled_orders
FROM dbo.orders;
GO
PRINT 'F11-F22 selected replay finished. Compare output against documented historical seed expectations.';
GO

-- F01-F09 supplementary SQL practice and replay
-- SQL Server 2025 / RetailOps360. Existing business tables are read-only.
-- Local temporary tables replace persistent practice tables to avoid collisions.
-- IF/THROW and TRY/CATCH below are validation scaffolding, covered later.
USE RetailOps360;
GO
-- F01-F04: concept examples; not previously verified as a complete lab.
SELECT CAST('2500' AS INT) AS Amount,
       CAST('125.75' AS DECIMAL(10,2)) AS Price,
       TRY_CAST('ABC' AS INT) AS InvalidNumber,
       CONVERT(VARCHAR(10), CAST('20261209' AS DATE), 23) AS ISODate,
       TRY_CONVERT(DATE, '09/12/2026', 103) AS ParsedDate,
       TRY_CONVERT(DATE, '35/12/2026', 103) AS InvalidDate,
       CAST(125.789 AS DECIMAL(5,2)) AS RoundedAmount,
       TRY_CAST(1500.50 AS DECIMAL(5,2)) AS OverflowAmount,
       100 + 50.5 AS ImplicitConversion;
GO
-- F05: create, add/alter/drop column, truncate, drop.
DROP TABLE IF EXISTS #schema_test;
CREATE TABLE #schema_test (customer_id INT, customer_name VARCHAR(50));
ALTER TABLE #schema_test ADD email VARCHAR(255) NULL;
ALTER TABLE #schema_test ALTER COLUMN email VARCHAR(320) NULL;
IF COL_LENGTH('tempdb..#schema_test', 'email') <> 320 OR COL_LENGTH('tempdb..#schema_test', 'email') IS NULL
    THROW 51000, 'F05: email length mismatch', 1;
ALTER TABLE #schema_test DROP COLUMN email;
INSERT INTO #schema_test VALUES (101,'ravi'),(102,'mani'),(103,'kiran');
TRUNCATE TABLE #schema_test;
IF EXISTS (SELECT 1 FROM #schema_test) THROW 51000, 'F05: truncate failed', 1;
DROP TABLE #schema_test;
PRINT 'F05 PASS';
GO
-- F06: constraint enforcement, identity/default, duplicate business keys.
DROP TABLE IF EXISTS #check_test;
CREATE TABLE #check_test (order_id INT, amount DECIMAL(10,2) NOT NULL CHECK (amount >= 0));
INSERT INTO #check_test VALUES (101,1500);
BEGIN TRY
    INSERT INTO #check_test VALUES (102,-500);
    THROW 51000, 'F06: expected CHECK rejection', 1;
END TRY
BEGIN CATCH
    IF ERROR_NUMBER() <> 547 THROW;
    PRINT 'Expected CHECK error 547';
END CATCH;
SELECT * FROM #check_test;
DROP TABLE #check_test;
DROP TABLE IF EXISTS #identity_test;
CREATE TABLE #identity_test (customer_id INT IDENTITY(1,1) PRIMARY KEY, customer_name VARCHAR(50));
INSERT INTO #identity_test (customer_name) VALUES ('ravi'),('mani'),('kiran');
ALTER TABLE #identity_test ADD status VARCHAR(20) NOT NULL DEFAULT 'active';
INSERT INTO #identity_test (customer_name) VALUES ('arjun');
ALTER TABLE #identity_test ADD UNIQUE (customer_name);
BEGIN TRY
    INSERT INTO #identity_test (customer_name) VALUES ('ravi');
    THROW 51000, 'F06: expected UNIQUE rejection', 1;
END TRY
BEGIN CATCH
    IF ERROR_NUMBER() NOT IN (2601,2627) THROW;
    PRINT 'Expected UNIQUE rejection';
END CATCH;
SELECT * FROM #identity_test ORDER BY customer_id;
IF (SELECT COUNT(*) FROM #identity_test WHERE status='active') <> 4
    THROW 51000, 'F06: DEFAULT mismatch', 1;
DROP TABLE #identity_test;
DROP TABLE IF EXISTS #composite_test;
CREATE TABLE #composite_test (order_id INT, product_id VARCHAR(10), quantity INT, PRIMARY KEY (order_id,product_id));
INSERT INTO #composite_test VALUES (101,'P01',2),(101,'P02',1),(102,'P01',3);
BEGIN TRY
    INSERT INTO #composite_test VALUES (101,'P01',5);
    THROW 51000, 'F06: expected composite key rejection', 1;
END TRY
BEGIN CATCH
    IF ERROR_NUMBER() <> 2627 THROW;
    PRINT 'Expected composite PRIMARY KEY error 2627';
END CATCH;
SELECT * FROM #composite_test ORDER BY order_id,product_id;
PRINT 'F06 PASS (practiced subset)';
GO
-- F07: insert-select, safe update/delete and post-change validation.
DROP TABLE IF EXISTS #filtered_orders;
CREATE TABLE #filtered_orders (order_id INT, product_id VARCHAR(10), quantity INT);
INSERT INTO #filtered_orders (order_id,product_id,quantity)
SELECT order_id,product_id,quantity FROM #composite_test WHERE quantity >= 2;
IF (SELECT COUNT(*) FROM #filtered_orders) <> 2 THROW 51000, 'F07: insert-select count mismatch', 1;
SELECT * FROM #filtered_orders WHERE order_id=101 AND product_id='P01';
UPDATE #filtered_orders SET quantity=5 WHERE order_id=101 AND product_id='P01';
IF @@ROWCOUNT <> 1 THROW 51000, 'F07: UPDATE count mismatch', 1;
SELECT * FROM #filtered_orders ORDER BY order_id;
SELECT * FROM #filtered_orders WHERE order_id=102 AND product_id='P01';
DELETE FROM #filtered_orders WHERE order_id=102 AND product_id='P01';
IF @@ROWCOUNT <> 1 THROW 51000, 'F07: DELETE count mismatch', 1;
IF (SELECT COUNT(*) FROM #filtered_orders WHERE order_id=101 AND product_id='P01' AND quantity=5) <> 1
    THROW 51000, 'F07: final record mismatch', 1;
SELECT * FROM #filtered_orders;
-- OUTPUT was taught as an overview; replay it only on a temporary table.
UPDATE #filtered_orders SET quantity=10
OUTPUT inserted.order_id, deleted.quantity AS old_quantity, inserted.quantity AS new_quantity
WHERE order_id=101 AND product_id='P01';
DROP TABLE #filtered_orders;
DROP TABLE #composite_test;
PRINT 'F07 PASS (practiced subset)';
GO
-- F08: historical practice; read-only against the RetailOps360 seed data.
SELECT * FROM dbo.orders WHERE order_amount BETWEEN 1000 AND 2000 ORDER BY order_id;
SELECT * FROM dbo.orders WHERE order_amount NOT BETWEEN 1000 AND 2000 ORDER BY order_id;
SELECT * FROM dbo.customers WHERE customer_name LIKE 'R%' ORDER BY customer_id;
SELECT * FROM dbo.customers WHERE customer_name LIKE '%A' ORDER BY customer_id;
SELECT * FROM dbo.customers WHERE customer_name LIKE '%AN%' ORDER BY customer_id;
SELECT * FROM dbo.customers WHERE customer_name LIKE '____' ORDER BY customer_id;
SELECT * FROM dbo.customers WHERE customer_name LIKE '___' ORDER BY customer_id;
SELECT TOP (2) * FROM dbo.orders ORDER BY order_amount DESC,order_id ASC;
-- Overview examples: pagination and special wildcard handling.
SELECT * FROM dbo.orders ORDER BY order_id OFFSET 2 ROWS FETCH NEXT 2 ROWS ONLY;
SELECT CASE WHEN 'orders_2026.csv' LIKE 'orders!_%' ESCAPE '!' THEN 'Matched' ELSE 'Not matched' END AS EscapeExample;
GO
-- F09: seven verified interactive exercises.
SELECT order_id,order_amount,CASE WHEN order_amount>=2000 THEN 'High Value' WHEN order_amount>=1000 THEN 'Medium Value' ELSE 'Low Value' END AS order_category FROM dbo.orders ORDER BY order_id;
-- Intentional logical error: order 1002 gets Medium Value, not High Value.
SELECT order_id,order_amount,CASE WHEN order_amount>=1000 THEN 'Medium Value' WHEN order_amount>=2000 THEN 'High Value' ELSE 'Low Value' END AS order_category FROM dbo.orders ORDER BY order_id;
-- Status mapping is an illustrative business rule, not a universal definition of cancellation.
SELECT order_id,order_status,CASE order_status WHEN 'DELIVERED' THEN 'Completed' WHEN 'PENDING' THEN 'Processing' WHEN 'CANCELLED' THEN 'Failed' ELSE 'Unknown' END AS new_status FROM dbo.orders ORDER BY order_id;
SELECT order_id,order_status,CASE WHEN order_status='DELIVERED' THEN 'Completed' END AS new_status FROM dbo.orders ORDER BY order_id;
SELECT customer_id,customer_name,city,CASE WHEN city IS NULL THEN 'Missing City' WHEN city='' THEN 'Empty City' ELSE 'Valid City' END AS city_validation FROM dbo.customers ORDER BY customer_id;
SELECT order_id,order_status,order_amount,CASE WHEN order_status='DELIVERED' THEN CASE WHEN order_amount>=1000 THEN 'High Value' ELSE 'Low Value' END ELSE 'Not Completed' END AS order_category FROM dbo.orders ORDER BY order_id;
SELECT order_id,order_amount,IIF(order_amount>=1000,'High Value','Low Value') AS order_category FROM dbo.orders ORDER BY order_id;
PRINT 'F01-F09 replay finished. Compare read-only results against documented seed-data expectations.';
GO

-- F04: Verified conversion tests (8/8 passed).
SELECT
    CAST('2500' AS INT) AS Cast_Result,
    CONVERT(INT, '1500') AS Convert_Result,
    TRY_CAST('ABC' AS INT) AS Try_Cast_Result,
    TRY_CONVERT(DATE, '09/12/2026', 103) AS Date_Result,
    TRY_CONVERT(DATE, '35/12/2026', 103) AS Invalid_Date,
    CAST(125.789 AS DECIMAL(5,2)) AS Rounded_Value,
    TRY_CAST(1500.50 AS DECIMAL(5,2)) AS Overflow_Result,
    100 + 50.5 AS Implicit_Result;
GO

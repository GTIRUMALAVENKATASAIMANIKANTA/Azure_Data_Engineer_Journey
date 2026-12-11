-- F10: NULL handling functions; 10 interactive practicals verified.
-- SQL Server / RetailOps360. Read-only queries; no source data changes.
-- Canonical examples use consistent spelling and original teaching inputs.
USE RetailOps360;
GO

-- 1. ISNULL: six nonblank cities unchanged, SUNNY empty, AKHIL Unknown.
SELECT customer_id, customer_name, city AS original_city,
       ISNULL(city, 'Unknown') AS updated_city
FROM dbo.customers ORDER BY customer_id;
GO

-- 2. Numeric NULL handling. Expected: 1500, NULL, NULL, 1500.
SELECT 1500 AS order_amount, NULL AS discount_amount,
       1500 - NULL AS without_isnull,
       1500 - ISNULL(NULL, 0) AS with_isnull;
GO

-- 3. Silent truncation. Expected: Unk, Unknown.
SELECT ISNULL(CAST(NULL AS VARCHAR(3)), 'Unknown') AS truncated_result,
       ISNULL(CAST(NULL AS VARCHAR(20)), 'Unknown') AS correct_result;
GO

-- 4. Ordered fallback. Expected: Hyderabad, Vijayawada, Unknown, NULL.
SELECT COALESCE(NULL, NULL, 'Hyderabad', 'Guntur') AS first_available,
       COALESCE(NULL, 'Vijayawada', 'Mangalagiri') AS second_available,
       COALESCE(NULL, NULL, 'Unknown') AS default_value,
       COALESCE(CAST(NULL AS VARCHAR(20)), NULL) AS all_null;
GO

-- 5. Empty string is not NULL. Expected: GUNTUR, MANGALAGIRI, empty.
-- The interactive example used Vijaywada instead of Mangalagiri.
SELECT COALESCE('GUNTUR', 'VIJAYAWADA') AS Ravi,
       COALESCE(NULL, 'MANGALAGIRI') AS Mani,
       COALESCE('', 'TENALI') AS Sai;
GO

-- 6. NULLIF comparisons. Expected: NULL, 100, 200, NULL, NULL, 25.
SELECT NULLIF(100, 100) AS result1,
       NULLIF(100, 200) AS result2,
       NULLIF(200, 100) AS result3,
       NULLIF(0, 0) AS result4,
       NULLIF('', '') AS result5,
       NULLIF(25, 0) AS result6;
GO

-- 7. Standardize missing cities. SUNNY and AKHIL become NULL in output.
SELECT customer_id, customer_name, city AS original_city,
       NULLIF(city, '') AS cleaned_city
FROM dbo.customers ORDER BY customer_id;
GO

-- 8. Nested cleaning and fallback. Two Unknown values, six unchanged.
SELECT customer_id, customer_name, city AS original_city,
       NULLIF(city, '') AS cleaned_city,
       COALESCE(NULLIF(city, ''), 'Unknown') AS final_city
FROM dbo.customers ORDER BY customer_id;
GO

-- 9. Safe division. Expected: 10000, 60000, NULL.
SELECT 50000 / NULLIF(5, 0) AS mobile_avg_price,
       120000 / NULLIF(2, 0) AS laptop_avg_price,
       0 / NULLIF(0, 0) AS tablet_avg_price;
GO

-- 10. Return-length comparison. Expected: Unk, Unknown.
SELECT ISNULL(CAST(NULL AS VARCHAR(3)), 'Unknown') AS isnull_result,
       COALESCE(CAST(NULL AS VARCHAR(3)), 'Unknown') AS coalesce_result;
GO
PRINT 'F10 replay finished. Compare results with documented expectations.';
GO

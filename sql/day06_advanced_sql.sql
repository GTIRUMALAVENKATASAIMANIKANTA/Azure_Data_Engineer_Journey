-- Local RetailOps360 advanced SQL learning replay.
-- Requires existing customers/orders seed data and previously created practice objects.
-- Read-only source queries; rollback uses a separate session-local copy.
-- Canonical replay of selected verified exercises; not yet executed as a batch.
USE RetailOps360;
GO
-- A02
DROP TABLE IF EXISTS #delivered_orders;
SELECT order_id, customer_id, order_amount INTO #delivered_orders
FROM dbo.orders WHERE order_status='DELIVERED';
SELECT * FROM #delivered_orders;
SELECT COUNT(*) AS total_delivered_orders, SUM(order_amount) AS total_amount FROM #delivered_orders;
DROP TABLE #delivered_orders;
GO
-- A03: canonical aliases; original distinct-amount output cannot prove tie behavior.
SELECT order_id, order_amount,
 ROW_NUMBER() OVER(ORDER BY order_amount DESC,order_id) AS row_num,
 RANK() OVER(ORDER BY order_amount DESC) AS order_rank,
 DENSE_RANK() OVER(ORDER BY order_amount DESC) AS dense_rank
FROM dbo.orders;
SELECT order_id,customer_id,order_date,
 ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY order_date DESC,order_id DESC) AS row_num
FROM dbo.orders;
WITH ranked_orders AS (
 SELECT order_id,customer_id,order_date,
 ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY order_date DESC,order_id DESC) AS row_num
 FROM dbo.orders
)
SELECT order_id,customer_id,order_date FROM ranked_orders WHERE row_num=1;
GO
-- A04
SELECT order_id,order_date,order_amount,
 LAG(order_amount) OVER(ORDER BY order_date,order_id) AS previous_amount,
 LEAD(order_amount) OVER(ORDER BY order_date,order_id) AS next_amount
FROM dbo.orders ORDER BY order_date,order_id;
SELECT order_id,order_date,order_amount,
 SUM(order_amount) OVER(ORDER BY order_date,order_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM dbo.orders ORDER BY order_date,order_id;
GO
-- A07: previously created local objects, no overwrite on replay.
-- Original teaching definitions for reference only:
/*
CREATE OR ALTER VIEW dbo.vw_delivered_orders AS
SELECT order_id,customer_id,order_amount FROM dbo.orders WHERE order_status='DELIVERED';
GO
CREATE OR ALTER FUNCTION dbo.fn_discount(@amount DECIMAL(18,2))
RETURNS DECIMAL(18,2) AS BEGIN RETURN @amount * 0.10; END;
GO
CREATE OR ALTER PROCEDURE dbo.usp_get_orders @status VARCHAR(20) AS
BEGIN SET NOCOUNT ON;
 SELECT order_id,customer_id,order_status FROM dbo.orders WHERE order_status=@status;
END;
GO
*/
SELECT * FROM dbo.vw_delivered_orders;
SELECT order_id,order_amount,dbo.fn_discount(order_amount) AS discount FROM dbo.orders;
EXEC dbo.usp_get_orders @status='DELIVERED';
GO
-- A08: safer replay adaptation; observed original lab updated dbo.orders and rolled back.
DROP TABLE IF EXISTS #rollback_orders;
SELECT order_id,order_amount INTO #rollback_orders FROM dbo.orders WHERE order_id=1001;
BEGIN TRANSACTION;
UPDATE #rollback_orders SET order_amount=2000 WHERE order_id=1001;
SELECT * FROM #rollback_orders;
ROLLBACK TRANSACTION;
SELECT * FROM #rollback_orders;
DROP TABLE #rollback_orders;
GO
-- A10: existing index inspection. Original lab created:
-- CREATE NONCLUSTERED INDEX IX_orders_customer_id ON dbo.orders(customer_id);
EXEC sp_helpindex 'dbo.orders';
SET STATISTICS PROFILE ON;
SET STATISTICS IO ON;
GO
SELECT * FROM dbo.orders WHERE customer_id=101;
GO
SET STATISTICS PROFILE OFF;
SET STATISTICS IO OFF;
GO
-- A12
DECLARE @json NVARCHAR(MAX)=N'[{"order_id":1001,"amount":1500,"status":"DELIVERED"},{"order_id":1002,"amount":2500,"status":"PENDING"}]';
SELECT * FROM OPENJSON(@json) WITH(order_id INT '$.order_id',amount DECIMAL(10,2) '$.amount',status VARCHAR(20) '$.status');
GO
-- A13
DECLARE @last_watermark INT=1003;
SELECT order_id,customer_id,order_date,order_amount,order_status FROM dbo.orders WHERE order_id>@last_watermark;
GO
-- A15: demonstration only, not independent target reconciliation.
SELECT 'SOURCE' AS data_source,COUNT(*) AS record_count,SUM(order_amount) AS total_amount FROM dbo.orders WHERE order_status='DELIVERED'
UNION ALL
SELECT 'TARGET_VIEW',COUNT(*),SUM(order_amount) FROM dbo.vw_delivered_orders;
GO

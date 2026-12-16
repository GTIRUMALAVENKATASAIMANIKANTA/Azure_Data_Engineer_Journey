-- Executed in the disposable replay database after all learning scripts.
SET NOCOUNT ON;
IF DB_NAME() NOT LIKE N'RetailOps360[_]Replay[_]%'
    THROW 51000, 'Unsafe validation database', 1;
IF (SELECT COUNT(*) FROM dbo.customers) <> 8
    THROW 51000, 'Customer count mismatch', 1;
IF (SELECT COUNT(*) FROM dbo.orders) <> 5
    THROW 51000, 'Order count mismatch', 1;
IF (SELECT SUM(order_amount) FROM dbo.orders) <> 6400
    THROW 51000, 'Order amount mismatch', 1;
IF (SELECT COUNT(*) FROM dbo.orders WHERE order_status=N'DELIVERED') <> 3
    THROW 51000, 'Delivered count mismatch', 1;
IF (SELECT SUM(order_amount) FROM dbo.orders WHERE order_status=N'DELIVERED') <> 3500
    THROW 51000, 'Delivered amount mismatch', 1;
IF (SELECT COUNT(*) FROM dbo.vw_delivered_orders) <> 3
    THROW 51000, 'View count mismatch', 1;
IF (SELECT SUM(order_amount) FROM dbo.vw_delivered_orders) <> 3500
    THROW 51000, 'View amount mismatch', 1;
IF NOT EXISTS (SELECT 1 FROM dbo.customers WHERE customer_id=107 AND DATALENGTH(city)=0)
    THROW 51000, 'Blank city fixture missing', 1;
IF NOT EXISTS (SELECT 1 FROM dbo.customers WHERE customer_id=108 AND city IS NULL)
    THROW 51000, 'NULL city fixture missing', 1;
IF NOT EXISTS (SELECT 1 FROM dbo.orders WHERE order_id=1001 AND order_amount=1500)
    THROW 51000, 'Rollback fixture changed', 1;
SELECT DB_NAME() AS replay_database,
       (SELECT COUNT(*) FROM dbo.customers) AS customers,
       (SELECT COUNT(*) FROM dbo.orders) AS orders,
       (SELECT SUM(order_amount) FROM dbo.orders) AS total_amount,
       (SELECT COUNT(*) FROM dbo.vw_delivered_orders) AS delivered_orders,
       (SELECT SUM(order_amount) FROM dbo.vw_delivered_orders) AS delivered_amount;
PRINT 'REPLAY FINAL CHECKS PASS';
GO

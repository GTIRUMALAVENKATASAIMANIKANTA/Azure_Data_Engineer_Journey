-- Disposable LOCAL SQL Server replay database, never the original RetailOps360.
-- Run through scripts/run_sql_replay.py; it supplies a unique ReplayDatabase.
:On Error exit
USE master;
GO
IF N'$(ReplayDatabase)' NOT LIKE N'RetailOps360[_]Replay[_]%'
    THROW 51000, 'Unsafe replay database name', 1;
IF DB_ID(N'$(ReplayDatabase)') IS NOT NULL
    THROW 51000, 'Replay database already exists; refusing overwrite', 1;
GO
CREATE DATABASE [$(ReplayDatabase)];
GO
USE [$(ReplayDatabase)];
GO
SET XACT_ABORT ON;
BEGIN TRANSACTION;
CREATE TABLE dbo.customers (
    customer_id INT NOT NULL PRIMARY KEY,
    customer_name NVARCHAR(100) NOT NULL,
    city NVARCHAR(100) NULL
);
CREATE TABLE dbo.orders (
    order_id INT NOT NULL PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    order_amount DECIMAL(12,2) NOT NULL,
    order_status NVARCHAR(20) NOT NULL,
    CONSTRAINT FK_orders_customers FOREIGN KEY (customer_id) REFERENCES dbo.customers(customer_id),
    CONSTRAINT CK_orders_nonnegative_amount CHECK (order_amount >= 0)
);
INSERT dbo.customers (customer_id, customer_name, city) VALUES
(101,N'RAVI',N'MANGALAGIRI'),(102,N'SAI',N'VIJAYAWADA'),
(103,N'MANI',N'GUNTUR'),(104,N'SUVARNA',N'GANNAVARAM'),
(105,N'SIVA',N'KAILASAM'),(106,N'PARVATHI',N'KAILASAM'),
(107,N'SUNNY',N''),(108,N'AKHIL',NULL);
INSERT dbo.orders (order_id,customer_id,order_date,order_amount,order_status) VALUES
(1001,101,'20261020',1500,N'DELIVERED'),
(1002,102,'20261021',2500,N'PENDING'),
(1003,103,'20261022',750,N'DELIVERED'),
(1004,101,'20261023',400,N'CANCELLED'),
(1005,104,'20261024',1250,N'DELIVERED');
CREATE NONCLUSTERED INDEX IX_orders_customer_id ON dbo.orders(customer_id);
COMMIT TRANSACTION;
GO
CREATE VIEW dbo.vw_delivered_orders AS
SELECT order_id,customer_id,order_amount FROM dbo.orders WHERE order_status=N'DELIVERED';
GO
CREATE FUNCTION dbo.fn_discount(@amount DECIMAL(18,2))
RETURNS DECIMAL(18,2) AS
BEGIN RETURN @amount * 0.10; END;
GO
CREATE PROCEDURE dbo.usp_get_orders @status VARCHAR(20) AS
BEGIN
    SET NOCOUNT ON;
    SELECT order_id,customer_id,order_status FROM dbo.orders WHERE order_status=@status;
END;
GO
-- Replay fixtures reflect the final observed local learning dataset.
-- No original database rows are copied, overwritten or deleted.

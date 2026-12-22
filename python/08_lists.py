# 1. Python Lists

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv",
    "payments.csv"
]

total_files = len(source_files)

print("Source files:", source_files)
print("Total files:", total_files)
print("Data type:", type(source_files))

# 2. List Indexing

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv",
    "payments.csv"
]

first_file = source_files[0]
second_file = source_files[1]
last_file = source_files[-1]
second_last_file = source_files[-2]

print("First file:", first_file)
print("Second file:", second_file)
print("Last file:", last_file)
print("Second last file:", second_last_file)

# 3. List Slicing - Batch Processing

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv",
    "payments.csv",
    "inventory.csv",
    "returns.csv"
]

first_batch = source_files[0:3]
second_batch = source_files[3:6]
last_two_files = source_files[-2:]

print("First batch:", first_batch)
print("Second batch:", second_batch)
print("Last two files:", last_two_files)

# 4. Append Method

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv"
]

print("Before adding:", source_files)

source_files.append("payments.csv")

total_files = len(source_files)

print("After adding:", source_files)
print("Total files:", total_files)

# 5. Extend Method

morning_files = [
    "customers.csv",
    "orders.csv",
    "products.csv"
]

evening_files = [
    "payments.csv",
    "inventory.csv",
    "returns.csv"
]

morning_files.extend(evening_files)

total_files = len(morning_files)

print("Combined files:", morning_files)
print("Total files:", total_files)

# 6. Insert Method

processing_files = [
    "orders.csv",
    "payments.csv",
    "returns.csv"
]

print("Before insertion:", processing_files)

processing_files.insert(0, "customers.csv")

print("After insertion:", processing_files)
print("Total files:", len(processing_files))

# 7. Remove Method

source_files = [
    "customers.csv",
    "orders.csv",
    "test.csv",
    "payments.csv"
]

print("Before removal:", source_files)

source_files.remove("test.csv")

print("After removal:", source_files)
print("Total files:", len(source_files))

# 8. Pop Method

pending_files = [
    "customers.csv",
    "orders.csv",
    "payments.csv"
]

current_file = pending_files.pop(0)

remaining_count = len(pending_files)

print("Current file:", current_file)
print("Pending files:", pending_files)
print("Remaining count:", remaining_count)

# 9. Sort Method

source_files = [
    "orders_20261223.csv",
    "orders_20261221.csv",
    "orders_20261222.csv"
]

print("Original files:", source_files)

source_files.sort()

print("Ascending order:", source_files)

source_files.sort(reverse=True)

print("Descending order:", source_files)

# 10. Sorted Function

source_files = [
    "orders_20261223.csv",
    "orders_20261221.csv",
    "orders_20261222.csv"
]

processing_files = sorted(source_files)

print("Original files:", source_files)
print("Processing files:", processing_files)

# 11. Duplicate File Detection

source_files = [
    "customers.csv",
    "orders.csv",
    "payments.csv",
    "orders.csv"
]

orders_count = source_files.count("orders.csv")

has_duplicates = orders_count > 1

print("Orders file count:", orders_count)
print("Has duplicates:", has_duplicates)

# 12. Mandatory File Validation

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv"
]

customer_file_available = "customers.csv" in source_files
payment_file_missing = "payments.csv" not in source_files

print("Customer file available:", customer_file_available)
print("Payment file missing:", payment_file_missing)

if payment_file_missing:
    print("Alert: Mandatory file missing")
else:
    print("Start pipeline")

# 13. Copy Method

source_files = [
    "customers.csv",
    "orders.csv",
    "test.csv",
    "payments.csv"
]

processing_files = source_files.copy()

processing_files.remove("test.csv")

print("Original files:", source_files)
print("Processing files:", processing_files)

# 14. Updating List Items

source_files = [
    "customers.csv",
    "orders.csv",
    "payments.csv"
]

print("Before update:", source_files)

source_files[1] = "orders.parquet"

print("After update:", source_files)
print("Total files:", len(source_files))

# 15. List Aggregations

branch_records = [7500, 4500, 8000, 6000, 4000]

total_records = sum(branch_records)
highest_records = max(branch_records)
lowest_records = min(branch_records)
total_branches = len(branch_records)
average_records = total_records / total_branches

print("Total records:", total_records)
print("Highest records:", highest_records)
print("Lowest records:", lowest_records)
print("Total branches:", total_branches)
print("Average records:", average_records)

# 16. Empty List Handling

branch_records = []

if not branch_records:
    print("Warning: No records received")

else:
    total_records = sum(branch_records)
    average_records = total_records / len(branch_records)

    print("Total records:", total_records)
    print("Average records:", average_records)

print("Validation completed")

# 1. Final Mixed Production Practical

morning_files = [
    "customers.csv",
    "orders.csv",
    "test.csv"
]

evening_files = [
    "payments.csv",
    "products.csv"
]

processing_files = morning_files.copy()

processing_files.extend(evening_files)

if "test.csv" in processing_files:
    processing_files.remove("test.csv")

processing_files.sort()

total_files = len(processing_files)

orders_count = processing_files.count("orders.csv")

has_duplicates = orders_count > 1

customer_missing = "customers.csv" not in processing_files

print("Original morning files:", morning_files)
print("Processing files:", processing_files)
print("Total files:", total_files)
print("Duplicate orders:", has_duplicates)
print("Customer missing:", customer_missing)

if not processing_files:
    print("Warning: No files received")

elif customer_missing:
    print("Error: Customer file missing")

elif has_duplicates:
    print("Error: Duplicate orders detected")

else:
    print("Pipeline ready to start")

print("Validation completed")

# 1.1 Final Mixed Production Practical Duplicate File Detection

morning_files = [
    "customers.csv",
    "orders.csv",
    "test.csv"
]

evening_files = [
    "payments.csv",
    "products.csv",
    "orders.csv"
]

processing_files = morning_files.copy()

processing_files.extend(evening_files)

if "test.csv" in processing_files:
    processing_files.remove("test.csv")

processing_files.sort()

total_files = len(processing_files)

orders_count = processing_files.count("orders.csv")

has_duplicates = orders_count > 1

customer_missing = "customers.csv" not in processing_files

print("Original morning files:", morning_files)
print("Processing files:", processing_files)
print("Total files:", total_files)
print("Duplicate orders:", has_duplicates)
print("Customer missing:", customer_missing)

if not processing_files:
    print("Warning: No files received")

elif customer_missing:
    print("Error: Customer file missing")

elif has_duplicates:
    print("Error: Duplicate orders detected")

else:
    print("Pipeline ready to start")

print("Validation completed")

# 1.2 Final Mixed Production Practical Mandatory Customer File Missing

morning_files = [
    "orders.csv",
    "test.csv"
]

evening_files = [
    "payments.csv",
    "products.csv"
]

processing_files = morning_files.copy()

processing_files.extend(evening_files)

if "test.csv" in processing_files:
    processing_files.remove("test.csv")

processing_files.sort()

total_files = len(processing_files)

orders_count = processing_files.count("orders.csv")

has_duplicates = orders_count > 1

customer_missing = "customers.csv" not in processing_files

print("Original morning files:", morning_files)
print("Processing files:", processing_files)
print("Total files:", total_files)
print("Duplicate orders:", has_duplicates)
print("Customer missing:", customer_missing)

if not processing_files:
    print("Warning: No files received")

elif customer_missing:
    print("Error: Customer file missing")

elif has_duplicates:
    print("Error: Duplicate orders detected")

else:
    print("Pipeline ready to start")

print("Validation completed")

# 1.3 Final Mixed Production Practical Empty File List

morning_files = []

evening_files = []

processing_files = morning_files.copy()

processing_files.extend(evening_files)

if "test.csv" in processing_files:
    processing_files.remove("test.csv")

processing_files.sort()

total_files = len(processing_files)

orders_count = processing_files.count("orders.csv")

has_duplicates = orders_count > 1

customer_missing = "customers.csv" not in processing_files

print("Original morning files:", morning_files)
print("Processing files:", processing_files)
print("Total files:", total_files)
print("Duplicate orders:", has_duplicates)
print("Customer missing:", customer_missing)

if not processing_files:
    print("Warning: No files received")

elif customer_missing:
    print("Error: Customer file missing")

elif has_duplicates:
    print("Error: Duplicate orders detected")

else:
    print("Pipeline ready to start")

print("Validation completed")
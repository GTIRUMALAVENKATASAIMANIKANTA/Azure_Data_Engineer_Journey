# 1. Python Loops

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv",
    "payments.csv"
]

for file_name in source_files:
    print("Processing file:", file_name)

print("All files processed")

# 2. Range - Batch Processing

total_records = 25000
batch_size = 5000

for start in range(0, total_records, batch_size):
    end = start + batch_size

    print("Processing records:", start + 1, "to", end)

print("All batches completed")

# 3. For Loop With Conditions

source_files = [
    "customers.csv",
    "orders.parquet",
    "products.xlsx",
    "payments.csv",
    "test.txt"
]

valid_count = 0
rejected_count = 0

for file_name in source_files:
    if file_name.endswith(".csv") or file_name.endswith(".parquet"):
        print("Accepted:", file_name)
        valid_count += 1
    else:
        print("Rejected:", file_name)
        rejected_count += 1

print("Total files:", len(source_files))
print("Valid files:", valid_count)
print("Rejected files:", rejected_count)

# 4. Loop with Dictionaries

table_records = {
    "customers": 10000,
    "orders": 25000,
    "products": 5000,
    "payments": 15000
}

total_records = 0

for table_name, record_count in table_records.items():

    print("Table:", table_name, "| Records:", record_count)

    total_records += record_count

print("Total tables:", len(table_records))
print("Total records:", total_records)

# 5. Loop with List of Dictionaries

customers = [
    {"customer_id": 101, "email": "ravi@example.com"},
    {"customer_id": 102, "email": None},
    {"customer_id": 103, "email": "suresh@example.com"},
    {"customer_id": 104, "email": "   "}
]

valid_customers = []
rejected_customers = []

for customer in customers:

    customer_id = customer["customer_id"]
    email = customer.get("email")

    if email is None or email.strip() == "":
        rejected_customers.append(customer_id)

    else:
        valid_customers.append(customer_id)

print("Valid customer IDs:", valid_customers)
print("Rejected customer IDs:", rejected_customers)

print("Total customers:", len(customers))
print("Valid customers:", len(valid_customers))
print("Rejected customers:", len(rejected_customers))

# 6. Enumerate

source_files = [
    "customers.csv",
    "orders.csv",
    "products.csv",
    "payments.csv"
]

for file_number, file_name in enumerate(source_files, start=1):

    print("File number:", file_number, "| File:", file_name)

print("Total files:", len(source_files))

# 6. Zip - Source to Target Reconciliation

table_names = ["customers", "orders", "products"]

source_counts = [10000, 25000, 5000]

target_counts = [10000, 24500, 5000]

for table, source, target in zip(
    table_names, source_counts, target_counts
):

    difference = source - target

    print("Table:", table)
    print("Source:", source)
    print("Target:", target)
    print("Difference:", difference)

    if source == target:
        print("Status: MATCH")
    else:
        print("Status: MISMATCH")

    print("----------------")

# 7. Break - Stop on Pipeline Failure

pipeline_tasks = {
    "customer_ingestion": "SUCCESS",
    "order_ingestion": "FAILED",
    "data_transformation": "PENDING",
    "report_refresh": "PENDING"
}

for task_name, status in pipeline_tasks.items():

    print("Checking task:", task_name)

    if status == "FAILED":
        print("ERROR: Task failed")
        print("Stopping downstream processing")
        break

    print("Status:", status)

print("Monitoring completed")

# 8. Continue - Skip Empty Files

file_records = {
    "customers.csv": 10000,
    "orders.csv": 0,
    "products.csv": 5000,
    "payments.csv": 15000
}

for file_name, record_count in file_records.items():

    if record_count == 0:
        print("Skipping empty file:", file_name)
        continue

    print("Processing:", file_name, "| Records:", record_count)

print("Batch completed")

# 9. Pass Statement

source_files = [
    "customers.csv",
    "orders.xlsx",
    "payments.csv"
]

for file_name in source_files:

    if file_name.endswith(".xlsx"):
        pass

    else:
        print("Processing:", file_name)

    print("Checked:", file_name)

print("Validation completed")

# 10. While Loop - API Retry Simulation

attempt = 1
max_attempts = 3

while attempt <= max_attempts:

    print("API request attempt:", attempt)

    attempt += 1

print("Maximum attempts completed")

# 11. Nested Loops - Branch File Processing

branches = ["Hyderabad", "Vijayawada", "Chennai"]

datasets = ["customers", "orders"]

total_files = 0

for branch in branches:

    for dataset in datasets:

        file_name = f"{dataset}_{branch}.csv"

        print("Processing:", file_name)

        total_files += 1

print("Total files:", total_files)

# List Comprehension

source_files = [
    "customers.csv",
    "orders.parquet",
    "products.csv",
    "payments.xlsx",
    "inventory.csv"
]

valid_files = [
    file_name for file_name in source_files
    if file_name.endswith(".csv")
]

print("Original files:", source_files)
print("Valid CSV files:", valid_files)
print("Total valid files:", len(valid_files))

# Final Mixed Loops Practical

source_files = [
    {"name": "customers.csv", "records": 10000},
    {"name": "orders.parquet", "records": 25000},
    {"name": "test.csv", "records": 100},
    {"name": "orders.parquet", "records": 25000},
    {"name": "payments.csv", "records": 0},
    {"name": "products.xlsx", "records": 5000},
    {"name": "inventory.csv", "records": -20}
]

accepted_files = []
rejected_files = []
seen_files = set()

total_records = 0

for file in source_files:

    file_name = file["name"]
    record_count = file["records"]

    if file_name == "test.csv":
        reason = "Test file"

    elif file_name in seen_files:
        reason = "Duplicate file"

    elif not file_name.endswith((".csv", ".parquet")):
        reason = "Unsupported format"

    elif record_count <= 0:
        reason = "Invalid or empty record count"

    else:
        accepted_files.append(file_name)
        seen_files.add(file_name)

        total_records += record_count

        print("Accepted:", file_name)

        continue

    rejected_files.append(file_name)

    print("Rejected:", file_name, "| Reason:", reason)

print("----------------------")
print("Total files:", len(source_files))
print("Accepted files:", len(accepted_files))
print("Rejected files:", len(rejected_files))
print("Total accepted records:", total_records)
print("Batch validation completed")
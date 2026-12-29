# 1. File Writing and Reading

from pathlib import Path

folder = Path("logs/p18_practice")
folder.mkdir(parents=True, exist_ok=True)

file_path = folder / "pipeline_status.txt"

with open(file_path, "w", encoding="utf-8") as file:
    file.write("Customer pipeline completed successfully")

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

print("File content:", content)
print("File exists:", file_path.exists())

# 2. Append Mode

from pathlib import Path

file_path = Path("logs/p18_practice/pipeline_status.txt")

with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nOrders pipeline completed successfully")
    file.write("\nPayments pipeline failed")

with open(file_path, "r", encoding="utf-8") as file:
    print(file.read())

# 3. Line-by-Line Reading

from pathlib import Path

file_path = Path("logs/p18_practice/pipeline_status.txt")

failed_count = 0

with open(file_path, "r", encoding="utf-8") as file:

    for line in file:

        if "failed" in line.lower():
            print("Failure detected:", line.strip())
            failed_count += 1

print("Total failed pipelines:", failed_count)

# 4. File Metadata

from pathlib import Path

file_path = Path("logs/p18_practice/pipeline_status.txt")

print("File name:", file_path.name)
print("File extension:", file_path.suffix)
print("Parent folder:", file_path.parent)
print("File exists:", file_path.exists())
print("Is file:", file_path.is_file())
print("File size in bytes:", file_path.stat().st_size)

# 5. File Exception Handling

from pathlib import Path

file_path = Path("logs/p18_practice/missing_orders.csv")

try:
    with open(file_path, "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("ERROR: Source file missing")

except PermissionError:
    print("ERROR: Access denied")

finally:
    print("File validation completed")

# 6. CSV Writing

import csv
from pathlib import Path

file_path = Path("logs/p18_practice/customers.csv")

customers = [
    [101, "Ravi", "Hyderabad"],
    [102, "Suresh", "Vijayawada"],
    [103, "Kiran", "Chennai"]
]

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["customer_id", "name", "city"])
    writer.writerows(customers)

print("CSV file created:", file_path)
print("Total customer records:", len(customers))

# 7. CSV Reading

import csv
from pathlib import Path

file_path = Path("logs/p18_practice/customers.csv")

total_records = 0

with open(file_path, "r", newline="", encoding="utf-8") as file:

    reader = csv.reader(file)
    header = next(reader)

    print("Columns:", header)

    for row in reader:
        print("Customer:", row)
        total_records += 1

print("Total records:", total_records)

# 8. CSV DictReader

import csv
from pathlib import Path

file_path = Path("logs/p18_practice/customers.csv")

with open(file_path, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        customer_id = int(row["customer_id"])

        print("Customer ID:", customer_id)
        print("Name:", row["name"])
        print("City:", row["city"])
        print("--------------------")

# 9. CSV DictWriter

import csv
from pathlib import Path

file_path = Path("logs/p18_practice/cleaned_customers.csv")

customers = [
    {"customer_id": 101, "name": "Ravi", "city": "Hyderabad"},
    {"customer_id": 102, "name": "Suresh", "city": "Vijayawada"},
    {"customer_id": 103, "name": "Kiran", "city": "Chennai"}
]

columns = ["customer_id", "name", "city"]

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()
    writer.writerows(customers)

print("Output file:", file_path)
print("Records written:", len(customers))

# 10. CSV Data Quality Pipeline

import csv
from pathlib import Path

folder = Path("logs/p18_practice")

source_path = folder / "raw_customers.csv"
valid_path = folder / "valid_customers.csv"
rejected_path = folder / "rejected_customers.csv"

columns = ["customer_id", "name", "city"]

source_data = [
    [101, "  ravi  ", "hyderabad"],
    [102, "SURESH", "vijayawada"],
    [101, "Ravi", "Hyderabad"],
    [103, "Kiran", ""],
    ["N/A", "Mani", "Chennai"],
    [104, "", "Tirupati"]
]

# Create synthetic source CSV

with open(source_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(source_data)

# Validate and transform

valid_records = []
rejected_records = []
seen_ids = set()
total_records = 0

with open(source_path, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    if reader.fieldnames != columns:
        raise ValueError("Unexpected source columns")

    for row in reader:

        total_records += 1

        raw_id = row["customer_id"].strip()
        name = row["name"].strip()
        city = row["city"].strip()

        reason = ""

        if not raw_id.isdecimal() or int(raw_id) <= 0:
            reason = "Invalid customer ID"

        elif not name or not city:
            reason = "Mandatory value missing"

        elif int(raw_id) in seen_ids:
            reason = "Duplicate customer ID"

        if reason:
            rejected_records.append({
                **row,
                "reason": reason
            })

        else:
            seen_ids.add(int(raw_id))

            valid_records.append({
                "customer_id": int(raw_id),
                "name": name.title(),
                "city": city.title()
            })

# Write valid records

with open(valid_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(valid_records)

# Write rejected records

with open(rejected_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns + ["reason"])
    writer.writeheader()
    writer.writerows(rejected_records)

# Read output files and reconcile

with open(valid_path, "r", encoding="utf-8", newline="") as file:
    valid_count = sum(1 for row in csv.DictReader(file))

with open(rejected_path, "r", encoding="utf-8", newline="") as file:
    rejected_count = sum(1 for row in csv.DictReader(file))

print("Source records:", total_records)
print("Valid records:", valid_count)
print("Rejected records:", rejected_count)
print("Reconciliation passed:",
      total_records == valid_count + rejected_count)

print("Valid file:", valid_path)
print("Rejected file:", rejected_path)


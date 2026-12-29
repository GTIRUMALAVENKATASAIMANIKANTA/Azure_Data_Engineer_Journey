# 1. JSON Parsing

import json

json_data = '''
{
    "customer_id": 101,
    "name": "Ravi",
    "city": "Hyderabad",
    "active": true,
    "email": null
}
'''

customer = json.loads(json_data)

print("Original data type:", type(json_data))
print("Converted data type:", type(customer))
print("Customer ID:", customer["customer_id"])
print("Active:", customer["active"])
print("Email:", customer["email"])

# 2. Python to JSON

import json

pipeline_status = {
    "pipeline_name": "Customer_Ingestion",
    "total_records": 25000,
    "failed_records": 500,
    "success": True,
    "error_message": None
}

json_output = json.dumps(pipeline_status, indent=4)

print(json_output)
print("Data type:", type(json_output))

# 3. Writing JSON Files

import json
from pathlib import Path

folder = Path("logs/p19_practice")
folder.mkdir(parents=True, exist_ok=True)

file_path = folder / "customers.json"

customers = [
    {"customer_id": 101, "name": "Ravi", "city": "Hyderabad"},
    {"customer_id": 102, "name": "Suresh", "city": "Vijayawada"}
]

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(customers, file, indent=4)

print("JSON file created:", file_path)
print("Total records:", len(customers))
print("File exists:", file_path.exists())

# 4. Reading JSON Files

import json
from pathlib import Path

file_path = Path("logs/p19_practice/customers.json")

with open(file_path, "r", encoding="utf-8") as file:
    customers = json.load(file)

for customer in customers:
    print("Customer ID:", customer["customer_id"])
    print("Name:", customer["name"])
    print("City:", customer["city"])
    print("--------------------")

print("Total records:", len(customers))

# 5. Nested JSON

import json

raw_json = '''
{
    "customer_id": 101,
    "name": "Ravi",
    "address": {
        "city": "Hyderabad",
        "state": "Telangana"
    },
    "orders": [
        {"order_id": 501, "amount": 1500},
        {"order_id": 502, "amount": 2500}
    ]
}
'''

customer = json.loads(raw_json)

print("Customer ID:", customer["customer_id"])
print("City:", customer["address"]["city"])
print("State:", customer["address"]["state"])

total_amount = 0

for order in customer["orders"]:
    print("Order ID:", order["order_id"])
    total_amount += order["amount"]

print("Total orders:", len(customer["orders"]))
print("Total order amount:", total_amount)

# 6. Flattening Nested JSON

customer = {
    "customer_id": 101,
    "name": "Ravi",
    "address": {
        "city": "Hyderabad"
    },
    "orders": [
        {"order_id": 501, "amount": 1500},
        {"order_id": 502, "amount": 2500}
    ]
}

flat_records = []

for order in customer["orders"]:

    record = {
        "customer_id": customer["customer_id"],
        "name": customer["name"],
        "city": customer["address"]["city"],
        "order_id": order["order_id"],
        "amount": order["amount"]
    }

    flat_records.append(record)

for record in flat_records:
    print(record)

print("Total flattened records:", len(flat_records))

# 7. JSON Validation

import json

payloads = [
    '{"customer_id": 101, "name": "Ravi"}',
    '{"customer_id": 102, "name": "Suresh"',
    '{"customer_id": 103}'
]

required_fields = {"customer_id", "name"}

for payload in payloads:

    try:
        record = json.loads(payload)

        missing_fields = required_fields - set(record.keys())

        if missing_fields:
            print("ERROR: Missing fields:", missing_fields)

        else:
            print("Valid record:", record)

    except json.JSONDecodeError:
        print("ERROR: Invalid JSON format")

    print("--------------------")

# 8.JSON Lines (JSONL / NDJSON)

import json
from pathlib import Path

file_path = Path("logs/p19_practice/orders.jsonl")

orders = [
    {"order_id": 501, "amount": 1500},
    {"order_id": 502, "amount": 2500},
    {"order_id": 503, "amount": 3000}
]

with open(file_path, "w", encoding="utf-8") as file:
    for order in orders:
        file.write(json.dumps(order) + "\n")

total_amount = 0

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        order = json.loads(line)

        print("Order ID:", order["order_id"])
        total_amount += order["amount"]

print("Total amount:", total_amount)

# 9. JSON ETL Pipeline

import json
from pathlib import Path

folder = Path("logs/p19_practice")
folder.mkdir(parents=True, exist_ok=True)

source_path = folder / "raw_orders.json"
valid_path = folder / "valid_orders.json"
rejected_path = folder / "rejected_orders.json"

source_data = {
    "customers": [
        {
            "customer_id": 101,
            "orders": [
                {"order_id": 501, "amount": 1500},
                {"order_id": 502, "amount": 2500},
                {"order_id": 503, "amount": -100}
            ]
        },
        {
            "customer_id": 102,
            "orders": [
                {"order_id": 502, "amount": 2500},
                {"order_id": 504, "amount": 3000},
                {"order_id": 505}
            ]
        }
    ]
}

# Extract

with open(source_path, "w", encoding="utf-8") as file:
    json.dump(source_data, file, indent=4)

with open(source_path, "r", encoding="utf-8") as file:
    data = json.load(file)

# Transform and validate

valid_records = []
rejected_records = []
seen_ids = set()
total_records = 0

for customer in data["customers"]:

    for order in customer["orders"]:

        total_records += 1

        order_id = order["order_id"]
        amount = order.get("amount")

        record = {
            "customer_id": customer["customer_id"],
            "order_id": order_id,
            "amount": amount
        }

        if type(amount) is not int or amount < 0:
            record["reason"] = "Invalid or missing amount"
            rejected_records.append(record)

        elif order_id in seen_ids:
            record["reason"] = "Duplicate order ID"
            rejected_records.append(record)

        else:
            seen_ids.add(order_id)
            valid_records.append(record)

# Load

with open(valid_path, "w", encoding="utf-8") as file:
    json.dump(valid_records, file, indent=4)

with open(rejected_path, "w", encoding="utf-8") as file:
    json.dump(rejected_records, file, indent=4)

# Validate output

with open(valid_path, "r", encoding="utf-8") as file:
    valid_output = json.load(file)

with open(rejected_path, "r", encoding="utf-8") as file:
    rejected_output = json.load(file)

print("Source orders:", total_records)
print("Valid orders:", len(valid_output))
print("Rejected orders:", len(rejected_output))
print("Total valid amount:", sum(r["amount"] for r in valid_output))
print("Reconciliation passed:",
      total_records == len(valid_output) + len(rejected_output))

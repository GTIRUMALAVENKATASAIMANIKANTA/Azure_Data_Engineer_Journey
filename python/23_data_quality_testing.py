# 1. Data Quality Rules

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 101],
    "name": ["Ravi", None, "Kiran", "Ravi"],
    "age": [25, 30, -5, 25]
})

missing_names = df["name"].isna().sum()

duplicate_ids = df["customer_id"].duplicated().sum()

invalid_ages = (df["age"] < 0).sum()

print("Total records:", len(df))
print("Missing names:", missing_names)
print("Duplicate IDs:", duplicate_ids)
print("Invalid ages:", invalid_ages)

# 2. Schema Validation

import pandas as pd
from pandas.api.types import is_integer_dtype

df = pd.DataFrame({
    "customer_id": [101, 102],
    "name": ["Ravi", "Suresh"]
})

required_columns = {"customer_id", "name", "city"}

actual_columns = set(df.columns)

missing_columns = required_columns - actual_columns

id_type_valid = is_integer_dtype(df["customer_id"])

print("Missing columns:", missing_columns)
print("Customer ID type valid:", id_type_valid)

if missing_columns or not id_type_valid:
    print("ERROR: Schema validation failed")
else:
    print("SUCCESS: Schema validation passed")

# 3. NULL and Blank Validation

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104],
    "email": ["ravi@example.com", None, "", "   "]
})

null_condition = df["email"].isna()

blank_condition = df["email"].fillna("").str.strip() == ""

missing_condition = null_condition | blank_condition

invalid_customers = df[missing_condition]

print("Invalid customers:")
print(invalid_customers)

print("Missing email count:", len(invalid_customers))

# 4. Duplicate Business Key Validation

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 101, 103],
    "name": ["Ravi", "Suresh", "Ravi Kumar", "Kiran"]
})

duplicate_condition = df.duplicated(
    subset=["customer_id"],
    keep=False
)

duplicate_records = df[duplicate_condition]

print("Conflicting customer records:")
print(duplicate_records)

print("Affected records:", len(duplicate_records))

print("Duplicate IDs:", duplicate_records["customer_id"].nunique())

# 5. Business Rule Validation

import pandas as pd

df = pd.DataFrame({
    "order_id": [501, 502, 503, 504],
    "amount": [1500, -500, 2500, 1000],
    "quantity": [2, 1, 0, 3]
})

invalid_amount = df["amount"] <= 0

invalid_quantity = df["quantity"] < 1

rejected_condition = invalid_amount | invalid_quantity

valid_df = df[~rejected_condition]

rejected_df = df[rejected_condition]

print("Valid orders:")
print(valid_df)

print("Rejected orders:")
print(rejected_df)

print("Valid count:", len(valid_df))
print("Rejected count:", len(rejected_df))

# 6. Source-to-Target Reconciliation

import pandas as pd

source_df = pd.DataFrame({
    "order_id": [501, 502, 503, 504]
})

target_df = pd.DataFrame({
    "order_id": [501, 502, 504, 505]
})

source_count = len(source_df)
target_count = len(target_df)

source_ids = set(source_df["order_id"])
target_ids = set(target_df["order_id"])

missing_ids = source_ids - target_ids
extra_ids = target_ids - source_ids

count_match = source_count == target_count

ids_match = source_ids == target_ids

print("Source count:", source_count)
print("Target count:", target_count)
print("Count match:", count_match)
print("Missing IDs:", missing_ids)
print("Extra IDs:", extra_ids)
print("IDs match:", ids_match)

# 7. Unit Testing

def calculate_valid_records(total, rejected):

    if total < 0 or rejected < 0 or rejected > total:
        raise ValueError("Invalid record counts")

    return total - rejected


assert calculate_valid_records(10000, 500) == 9500

assert calculate_valid_records(0, 0) == 0

assert calculate_valid_records(10000, 0) == 10000

assert calculate_valid_records(500, 500) == 0

print("All 4 unit tests passed")

# 10. Production Data Quality Gate

import pandas as pd

df = pd.DataFrame({
    "order_id": [501, 502, 502, 503, 504, 505],
    "amount": [1500, 2500, 2600, -500, 3000, None],
    "quantity": [2, 1, 1, 0, 1, 2]
})

required_columns = ["order_id", "amount", "quantity"]

missing_columns = set(required_columns) - set(df.columns)

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# Validation rules

null_condition = df[required_columns].isna().any(axis=1)

duplicate_condition = df.duplicated(
    subset=["order_id"],
    keep=False
)

business_condition = (
    (df["amount"] <= 0) |
    (df["quantity"] < 1)
)

rejected_condition = (
    null_condition |
    duplicate_condition |
    business_condition
)

# Separate records

valid_df = df[~rejected_condition]

rejected_df = df[rejected_condition]

source_count = len(df)
valid_count = len(valid_df)
rejected_count = len(rejected_df)

reconciliation = source_count == valid_count + rejected_count

print("Source records:", source_count)
print("Valid records:", valid_count)
print("Rejected records:", rejected_count)
print("Count reconciliation:", reconciliation)

if rejected_count == 0 and reconciliation:
    print("Quality gate: PASSED")
    print("Ready for downstream processing")
else:
    print("Quality gate: BLOCKED")
    print("Investigation required")
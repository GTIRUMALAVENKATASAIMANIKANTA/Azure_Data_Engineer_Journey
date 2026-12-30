# 1. Creating a DataFrame

import pandas as pd

customer_data = {
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"],
    "city": ["Hyderabad", "Vijayawada", "Chennai"]
}

df = pd.DataFrame(customer_data)

print(df)
print("Data type:", type(df))

# 2. DataFrame Inspection

print("First two records:")
print(df.head(2))

print("Last two records:")
print(df.tail(2))

print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

print("Data types:")
print(df.dtypes)

print("Dataset information:")
df.info()

# 3. Selecting Columns

import pandas as pd

customers = {
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"],
    "city": ["Hyderabad", "Vijayawada", "Chennai"]
}

df = pd.DataFrame(customers)

print("Single column:")
print(df["name"])

print("Multiple columns:")
print(df[["customer_id", "city"]])

print("Single column type:", type(df["name"]))
print("Multiple columns type:", type(df[["customer_id", "city"]]))

# 4. Filtering Rows

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104],
    "name": ["Ravi", "Suresh", "Kiran", "Mani"],
    "status": ["Active", "Inactive", "Active", "Inactive"]
})

active_customers = df[df["status"] == "Active"]

print("Active customers:")
print(active_customers)

print("Total customers:", len(df))
print("Active customers count:", len(active_customers))

# 5. Multiple Conditions Filtering

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104],
    "city": ["Hyderabad", "Hyderabad", "Chennai", "Hyderabad"],
    "status": ["Active", "Inactive", "Active", "Active"]
})

city_condition = df["city"] == "Hyderabad"
status_condition = df["status"] == "Active"

combined_condition = city_condition & status_condition

filtered_customers = df[combined_condition]

print("Filtered customers:")
print(filtered_customers)

# 6. loc and iloc

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"],
    "city": ["Hyderabad", "Vijayawada", "Chennai"]
}, index=[10, 20, 30])

print("Using loc:", df.loc[20, "name"])

print("Using iloc:", df.iloc[1, 1])

print("First row:")
print(df.iloc[0])

# 7. Reading CSV and JSON

import pandas as pd

csv_df = pd.read_csv("logs/p18_practice/customers.csv")

json_df = pd.read_json("logs/p19_practice/customers.json")

print("CSV data:")
print(csv_df)
print("CSV records:", len(csv_df))

print("JSON data:")
print(json_df)
print("JSON records:", len(json_df))

# 8. Missing Values

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104],
    "city": ["Hyderabad", None, "Chennai", None]
})

print("Original data:")
print(df)

print("Missing values count:")
print(df.isna().sum())

missing_customers = df[df["city"].isna()]

valid_customers = df[df["city"].notna()]

print("Missing city records:")
print(missing_customers)

print("Valid city records:")
print(valid_customers)

# 9. Duplicate Records

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 101, 103, 102],
    "name": ["Ravi", "Suresh", "Ravi", "Kiran", "Suresh"]
})

duplicate_condition = df.duplicated()

duplicate_records = df[duplicate_condition]

cleaned_df = df.drop_duplicates()

print("Duplicate records:")
print(duplicate_records)

print("Cleaned records:")
print(cleaned_df)

print("Source count:", len(df))
print("Duplicate count:", len(duplicate_records))
print("Cleaned count:", len(cleaned_df))

# 10. Data Type Conversion

import pandas as pd

df = pd.DataFrame({
    "branch": ["Hyderabad", "Chennai", "Vijayawada"],
    "records": ["10000", "5000", "N/A"]
})

df["converted_records"] = pd.to_numeric(df["records"], errors="coerce")

print(df)

print("Total valid records:", df["converted_records"].sum())

# 11. String Cleaning

import pandas as pd

df = pd.DataFrame({
    "name": ["  ravi  ", "SURESH", " kIRAN "],
    "city": ["hyderabad", " CHENNAI ", "vijayawada"]
})

df["cleaned_name"] = df["name"].str.strip().str.title()

df["cleaned_city"] = df["city"].str.strip().str.upper()

print(df)

# 12. Adding, Renaming and Dropping Columns

import pandas as pd

df = pd.DataFrame({
    "cust_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"],
    "temp_code": ["A1", "A2", "A3"]
})

# Add new column
df["status"] = "Active"

# Rename columns
df = df.rename(columns={
    "cust_id": "customer_id",
    "name": "customer_name"
})

# Drop unwanted column
df = df.drop(columns=["temp_code"])

print(df)

# 13. Sorting

import pandas as pd

df = pd.DataFrame({
    "branch": ["Hyderabad", "Chennai", "Vijayawada"],
    "records": [10000, 5000, 15000]
})

ascending_df = df.sort_values(by="records", ascending=True)

descending_df = df.sort_values(by="records", ascending=False)

print("Ascending order:")
print(ascending_df)

print("Descending order:")
print(descending_df)

# 14. GroupBy and Aggregation

import pandas as pd

df = pd.DataFrame({
    "branch": ["Hyderabad", "Chennai", "Hyderabad", "Chennai"],
    "orders": [5000, 3000, 7000, 2000]
})

grouped_data = df.groupby("branch")

total_orders = grouped_data["orders"].sum()

print("Branch-wise total orders:")
print(total_orders)

# 15. Merge and Joins

import pandas as pd

customers = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"]
})

orders = pd.DataFrame({
    "order_id": [501, 502, 503],
    "customer_id": [101, 102, 104],
    "amount": [1500, 2500, 3000]
})

merged_df = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="inner"
)

print("Merged records:")
print(merged_df)

# 16. Concatenation

import pandas as pd

hyderabad = pd.DataFrame({
    "customer_id": [101, 102],
    "city": ["Hyderabad", "Hyderabad"]
})

chennai = pd.DataFrame({
    "customer_id": [103, 104],
    "city": ["Chennai", "Chennai"]
})

combined_df = pd.concat(
    [hyderabad, chennai],
    ignore_index=True
)

print("Combined records:")
print(combined_df)

print("Total records:", len(combined_df))

# 17. Apply and Map

import pandas as pd

df = pd.DataFrame({
    "pipeline": ["Customers", "Orders", "Payments"],
    "failed_records": [0, 500, 0],
    "status_code": [1, 0, 1]
})

def check_status(count):
    if count == 0:
        return "SUCCESS"
    else:
        return "WARNING"

df["validation_status"] = df["failed_records"].apply(check_status)

status_mapping = {
    1: "COMPLETED",
    0: "FAILED"
}

df["pipeline_status"] = df["status_code"].map(status_mapping)

print(df)

# 18. DateTime Operations

import pandas as pd

df = pd.DataFrame({
    "order_id": [501, 502, 503],
    "order_date": ["29-12-2026", "30-12-2026", "31-02-2026"]
})

df["converted_date"] = pd.to_datetime(
    df["order_date"],
    format="%d-%m-%Y",
    errors="coerce"
)

df["year"] = df["converted_date"].dt.year
df["month"] = df["converted_date"].dt.month
df["day"] = df["converted_date"].dt.day

print(df)

# 19. NumPy Fundamentals

import numpy as np

daily_records = np.array([10000, 15000, 20000, 25000])

print("Daily records:", daily_records)
print("Data type:", type(daily_records))
print("Array shape:", daily_records.shape)

print("Total records:", np.sum(daily_records))
print("Average records:", np.mean(daily_records))
print("Minimum records:", np.min(daily_records))
print("Maximum records:", np.max(daily_records))

# 20. Vectorized Operations

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "pipeline": ["Customers", "Orders", "Payments"],
    "total_records": [10000, 25000, 15000],
    "failed_records": [0, 500, 100]
})

df["successful_records"] = (
    df["total_records"] - df["failed_records"]
)

failure_condition = df["failed_records"] > 0

df["status"] = np.where(
    failure_condition,
    "WARNING",
    "SUCCESS"
)

print(df.to_string(index=False))

# 21. CSV Export and Reconciliation

import pandas as pd
from pathlib import Path

df = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"]
})

output_folder = Path("logs/p21_practice")

output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "customers.csv"

df.to_csv(output_file, index=False)

target_df = pd.read_csv(output_file)

source_count = len(df)
target_count = len(target_df)

records_match = source_count == target_count

print("Output file:", output_file)
print("Source records:", source_count)
print("Target records:", target_count)
print("Count reconciliation:", records_match)

# 22. Production ETL Practical

import pandas as pd
from pathlib import Path

folder = Path("logs/p21_practice/etl")
folder.mkdir(parents=True, exist_ok=True)

# Step 1: Create synthetic source data

source = pd.DataFrame({
    "order_id": [501, 502, 502, 503, 504, 505],
    "city": ["hyderabad", "chennai", "chennai",
             "hyderabad", "chennai", "vijayawada"],
    "amount": ["1500", "2500", "2500", "N/A", "-100", "3000"]
})

source.to_csv(folder / "source_orders.csv", index=False)

# Step 2: Extract

df = pd.read_csv(
    folder / "source_orders.csv",
    keep_default_na=False,
    dtype={"amount": str}
)

# Step 3: Identify duplicates

duplicate_condition = df.duplicated()

# Step 4: Clean and convert data

df["city"] = df["city"].str.strip().str.upper()

df["converted_amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)

# Step 5: Validate data

invalid_condition = (
    df["converted_amount"].isna() |
    (df["converted_amount"] < 0)
)

df["rejection_reason"] = ""

df.loc[duplicate_condition, "rejection_reason"] = "Duplicate"

df.loc[invalid_condition, "rejection_reason"] = "Invalid amount"

# Step 6: Separate records

valid_condition = df["rejection_reason"] == ""
rejected_condition = df["rejection_reason"] != ""

valid_df = df[valid_condition]
rejected_df = df[rejected_condition]

# Step 7: Load

valid_df.to_csv(folder / "valid_orders.csv", index=False)

rejected_df.to_csv(folder / "rejected_orders.csv", index=False)

# Step 8: Read back and reconcile

target_valid = pd.read_csv(folder / "valid_orders.csv")
target_rejected = pd.read_csv(folder / "rejected_orders.csv")

source_count = len(df)
valid_count = len(target_valid)
rejected_count = len(target_rejected)

reconciliation = source_count == valid_count + rejected_count

ids_match = target_valid["order_id"].tolist() == [501, 502, 505]

print("Source records:", source_count)
print("Valid records:", valid_count)
print("Rejected records:", rejected_count)
print("Total valid amount:", target_valid["converted_amount"].sum())
print("Count reconciliation:", reconciliation)
print("Expected IDs matched:", ids_match)


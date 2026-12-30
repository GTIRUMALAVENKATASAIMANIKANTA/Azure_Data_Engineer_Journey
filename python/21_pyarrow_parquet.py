# 1. Creating a Parquet File

import pandas as pd
from pathlib import Path

df = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Suresh", "Kiran"],
    "city": ["Hyderabad", "Chennai", "Vijayawada"]
})

folder = Path("logs/p22_practice")
folder.mkdir(parents=True, exist_ok=True)

file_path = folder / "customers.parquet"

df.to_parquet(file_path, engine="pyarrow", index=False)

print("Parquet file:", file_path)
print("File exists:", file_path.exists())
print("Total records:", len(df))

# 2. Reading Parquet Files

import pandas as pd

file_path = "logs/p22_practice/customers.parquet"

df = pd.read_parquet(file_path, engine="pyarrow")

print("Customer records:")
print(df)

print("Total records:", len(df))

print("Column data types:")
print(df.dtypes)

# 3. Column Pruning

import pandas as pd

file_path = "logs/p22_practice/customers.parquet"

required_columns = ["customer_id", "city"]

df = pd.read_parquet(
    file_path,
    engine="pyarrow",
    columns=required_columns
)

print(df)
print("Loaded columns:", df.columns.tolist())
print("Total columns:", len(df.columns))

# 4. Predicate Pushdown

import pandas as pd

file_path = "logs/p22_practice/customers.parquet"

filter_condition = [
    ("city", "==", "Hyderabad")
]

df = pd.read_parquet(
    file_path,
    engine="pyarrow",
    filters=filter_condition
)

print("Filtered customers:")
print(df)

print("Total records:", len(df))

# 5. Schema and Metadata Validation

import pyarrow.parquet as pq

file_path = "logs/p22_practice/customers.parquet"

parquet_file = pq.ParquetFile(file_path)

print("Schema:")
print(parquet_file.schema_arrow)

print("Total rows:", parquet_file.metadata.num_rows)

print("Total columns:", parquet_file.metadata.num_columns)

print("Row groups:", parquet_file.metadata.num_row_groups)

# 6. Compression and File Size

import pandas as pd
from pathlib import Path

df = pd.DataFrame({
    "customer_id": range(1, 10001),
    "city": ["Hyderabad"] * 10000,
    "status": ["Active"] * 10000
})

folder = Path("logs/p22_practice")
folder.mkdir(parents=True, exist_ok=True)

csv_file = folder / "compression_test.csv"
snappy_file = folder / "snappy_test.parquet"
zstd_file = folder / "zstd_test.parquet"

df.to_csv(csv_file, index=False)

df.to_parquet(snappy_file, compression="snappy", index=False)

df.to_parquet(zstd_file, compression="zstd", index=False)

print("Total records:", len(df))
print("CSV size:", csv_file.stat().st_size, "bytes")
print("Snappy size:", snappy_file.stat().st_size, "bytes")
print("ZSTD size:", zstd_file.stat().st_size, "bytes")

# 7. Partitioned Parquet Datasets

import pandas as pd

df = pd.DataFrame({
    "order_id": [501, 502, 503, 504],
    "year": [2026, 2026, 2026, 2026],
    "month": [11, 11, 12, 12],
    "amount": [1500, 2500, 3000, 4000]
})

output_path = "logs/p22_practice/partitioned_orders"

# Create once; avoid writing duplicate files on exercise reruns.
from pathlib import Path

if not Path(output_path).exists():
    df.to_parquet(
        output_path,
        engine="pyarrow",
        partition_cols=["year", "month"],
        index=False
    )

# Read-only check of the complete practice dataset.
partition_check = pd.read_parquet(output_path, engine="pyarrow")
if sorted(partition_check["order_id"].tolist()) != [501, 502, 503, 504]:
    raise ValueError("Unexpected partition records. Inspect the local practice dataset before rerunning.")

print("Partitioned dataset created:", output_path)

december_orders = pd.read_parquet(
    output_path,
    filters=[("month", "==", 12)]
)

print("December orders:")
print(december_orders)

print("Total December orders:", len(december_orders))

# 8. Production Parquet ETL

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

# Extract
source_df = pd.read_csv(
    "logs/p21_practice/etl/valid_orders.csv"
)

# Transform
df = source_df[["order_id", "city", "converted_amount"]]

df = df.rename(columns={
    "converted_amount": "amount_rupees"
})

# Define target schema
expected_schema = pa.schema([
    ("order_id", pa.int64()),
    ("city", pa.string()),
    ("amount_rupees", pa.int64())
])

# Convert DataFrame to Arrow Table
arrow_table = pa.Table.from_pandas(
    df,
    schema=expected_schema,
    preserve_index=False
)

# Load
output_file = "logs/p22_practice/valid_orders.parquet"

pq.write_table(
    arrow_table,
    output_file,
    compression="snappy"
)

# Read back and validate
target_table = pq.read_table(output_file)

schema_match = target_table.schema.equals(expected_schema)

count_match = len(source_df) == target_table.num_rows

data_match = arrow_table.equals(target_table)

print("Source records:", len(source_df))
print("Target records:", target_table.num_rows)
print("Schema matched:", schema_match)
print("Count reconciliation:", count_match)
print("Data reconciliation:", data_match)
print("Output file:", output_file)
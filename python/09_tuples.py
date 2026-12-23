# 1. Python Tuples

supported_formats = ("csv", "json", "parquet")

total_formats = len(supported_formats)

print("Supported formats:", supported_formats)
print("Total formats:", total_formats)
print("Data type:", type(supported_formats))

# 2. Tuple Indexing and Slicing

supported_formats = ("csv", "json", "parquet", "xml")

first_format = supported_formats[0]
last_format = supported_formats[-1]
first_two_formats = supported_formats[0:2]
last_two_formats = supported_formats[-2:]

print("First format:", first_format)
print("Last format:", last_format)
print("First two formats:", first_two_formats)
print("Last two formats:", last_two_formats)

# 3. Tuple Immutability

supported_formats = ("csv", "json", "parquet")

print("Original formats:", supported_formats)

try:
    supported_formats[0] = "xlsx"

except TypeError:
    print("Error: Tuple items cannot be modified")

print("Final formats:", supported_formats)

# 4. Tuple Unpacking

customer_record = (105, "Ravi", "Hyderabad")

customer_id, customer_name, customer_city = customer_record

print("Customer ID:", customer_id)
print("Customer name:", customer_name)
print("Customer city:", customer_city)

# 5. Tuple Methods and Membership

supported_formats = ("csv", "json", "parquet", "csv")

csv_count = supported_formats.count("csv")
parquet_position = supported_formats.index("parquet")

is_csv_supported = "csv" in supported_formats
is_excel_unsupported = "xlsx" not in supported_formats

print("CSV count:", csv_count)
print("Parquet position:", parquet_position)
print("CSV supported:", is_csv_supported)
print("Excel unsupported:", is_excel_unsupported)

# 1. Final Tuple Production Practical

supported_formats = ("csv", "json", "parquet")

file_metadata = ("customers.csv", "csv", 25000)

file_name, file_format, total_records = file_metadata

is_supported = file_format in supported_formats

print("File name:", file_name)
print("File format:", file_format)
print("Total records:", total_records)
print("Supported format:", is_supported)

if not is_supported:
    print("ERROR: Unsupported file format")

elif total_records < 0:
    print("ERROR: Invalid record count")

elif total_records == 0:
    print("WARNING: Empty file")

else:
    print("File ready for ingestion")

print("Validation completed")

# 1.1 Final Tuple Production Practical Unsupported File Format

supported_formats = ("csv", "json", "parquet")

file_metadata = ("customers.xlsx", "xlsx", 25000)

file_name, file_format, total_records = file_metadata

is_supported = file_format in supported_formats

print("File name:", file_name)
print("File format:", file_format)
print("Total records:", total_records)
print("Supported format:", is_supported)

if not is_supported:
    print("ERROR: Unsupported file format")

elif total_records < 0:
    print("ERROR: Invalid record count")

elif total_records == 0:
    print("WARNING: Empty file")

else:
    print("File ready for ingestion")

print("Validation completed")

# 1.2 Final Tuple Production Practical Empty File Format

supported_formats = ("csv", "json", "parquet")

file_metadata = ("customers.csv", "csv", 0)

file_name, file_format, total_records = file_metadata

is_supported = file_format in supported_formats

print("File name:", file_name)
print("File format:", file_format)
print("Total records:", total_records)
print("Supported format:", is_supported)

if not is_supported:
    print("ERROR: Unsupported file format")

elif total_records < 0:
    print("ERROR: Invalid record count")

elif total_records == 0:
    print("WARNING: Empty file")

else:
    print("File ready for ingestion")

print("Validation completed")

# 1.3 Final Tuple Production Practical Invalid Record Count (Final Test)

supported_formats = ("csv", "json", "parquet")

file_metadata = ("customers.parquet", "parquet", -500)

file_name, file_format, total_records = file_metadata

is_supported = file_format in supported_formats

print("File name:", file_name)
print("File format:", file_format)
print("Total records:", total_records)
print("Supported format:", is_supported)

if not is_supported:
    print("ERROR: Unsupported file format")

elif total_records < 0:
    print("ERROR: Invalid record count")

elif total_records == 0:
    print("WARNING: Empty file")

else:
    print("File ready for ingestion")

print("Validation completed")
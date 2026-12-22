# 1. String Operations

customer_name = "   Ravi Kumar   "

cleaned_name = customer_name.strip()

print("Original name:", customer_name)
print("Cleaned name:", cleaned_name)

# 2. lstrip() & rstrip() Operations

customer_code = "   CUST105   "

left_cleaned = customer_code.lstrip()
right_cleaned = customer_code.rstrip()
fully_cleaned = customer_code.strip()

print("Original:", repr(customer_code))
print("Left cleaned:", repr(left_cleaned))
print("Right cleaned:", repr(right_cleaned))
print("Fully cleaned:", repr(fully_cleaned))

# 3. Data Standardization (lower(), upper(), title())

customer_city = "vIjAyAwAdA"

lower_city = customer_city.lower()
upper_city = customer_city.upper()
title_city = customer_city.title()

print("Original city:", customer_city)
print("Lowercase:", lower_city)
print("Uppercase:", upper_city)
print("Title case:", title_city)

# 4. Method Chaining

customer_city = "   vIjAyAwAdA   "

standardized_city = customer_city.strip().upper()

print("Original city:", repr(customer_city))
print("Standardized city:", standardized_city)

# 5. Replace Method

customer_mobile = "98765-43210"

cleaned_mobile = customer_mobile.replace("-", "")

print("Original mobile:", customer_mobile)
print("Cleaned mobile:", cleaned_mobile)

# 5.1 Multiple Replacements

customer_mobile = "987-65 432-10"

cleaned_mobile = customer_mobile.replace("-", "").replace(" ", "")

print("Original mobile:", customer_mobile)
print("Cleaned mobile:", cleaned_mobile)

# 6. Split Method

file_name = "orders_Vijayawada_20261222.csv"

file_parts = file_name.split("_")

print("Original file:", file_name)
print("File parts:", file_parts)
print("Data type:", type(file_parts))

# 6.1 Split Individual Values Extraction

file_name = "orders_Vijayawada_20261222.csv"

file_parts = file_name.split("_")

dataset_name = file_parts[0]
branch_name = file_parts[1]
file_date = file_parts[2]

print("Dataset name:", dataset_name)
print("Branch name:", branch_name)
print("File date:", file_date)

# 6.2 Split, Individual Values Extraction, Date and Extension Extraction

file_name = "orders_Vijayawada_20261222.csv"

file_parts = file_name.split("_")

dataset_name = file_parts[0]
branch_name = file_parts[1]
date_with_extension = file_parts[2]

date_parts = date_with_extension.split(".")

file_date = date_parts[0]
file_extension = date_parts[1]

print("Dataset name:", dataset_name)
print("Branch name:", branch_name)
print("File date:", file_date)
print("File extension:", file_extension)

# Independent Practical - Customer File Metadata Extraction

file_name = "customers_Hyderabad_20261225.parquet"

file_parts = file_name.split("_")

dataset_name = file_parts[0]
branch_name = file_parts[1]
date_with_extension = file_parts[2]

date_parts = date_with_extension.split(".")

file_date = date_parts[0]
file_extension = date_parts[1]

print("Dataset name:", dataset_name)
print("Branch name:", branch_name)
print("File date:", file_date)
print("File extension:", file_extension)

# 7. Join Method

dataset_name = "orders"
branch_name = "Vijayawada"
file_date = "20261222"

file_parts = [dataset_name, branch_name, file_date]

file_name = "_".join(file_parts)

print("File parts:", file_parts)
print("File name:", file_name)
print("Data type:", type(file_name))

# 7.1 Join Method Dynamic Filename Generation

dataset_name = "customers"
branch_name = "Hyderabad"
file_date = "20261225"
file_extension = "parquet"

file_parts = [dataset_name, branch_name, file_date]

base_name = "_".join(file_parts)

file_name = base_name + "." + file_extension

print("Base name:", base_name)
print("Complete file name:", file_name)

# 8. File Name Validation

file_name = "customers_Hyderabad_20261225.parquet"

is_customer_file = file_name.startswith("customers_")
is_parquet_file = file_name.endswith(".parquet")

print("Customer file:", is_customer_file)
print("Parquet file:", is_parquet_file)

# 9. Find and Count Methods

pipeline_log = "ERROR: File missing | ERROR: Invalid data"

error_position = pipeline_log.find("ERROR")
error_count = pipeline_log.count("ERROR")

print("First error position:", error_position)
print("Total errors:", error_count)

# 10. Length Validation

customer_mobile = "9876543210"

mobile_length = len(customer_mobile)

is_valid_length = mobile_length == 10

print("Mobile length:", mobile_length)
print("Valid length:", is_valid_length)

# 11. String Indexing and Slicing

file_date = "20261222"

first_character = file_date[0]
last_character = file_date[-1]

year = file_date[0:4]
month = file_date[4:6]
day = file_date[6:8]

print("First character:", first_character)
print("Last character:", last_character)
print("Year:", year)
print("Month:", month)
print("Day:", day)

# 12. Dynamic Folder Path Using f-strings

dataset_name = "customers"
year = "2026"
month = "12"
day = "22"
batch_id = 105

folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"

file_name = f"{dataset_name}_{batch_id}.parquet"

full_path = f"{folder_path}{file_name}"

print("Folder path:", folder_path)
print("File name:", file_name)
print("Full path:", full_path)

# 13. String Validation Methods

customer_mobile = "9876543210"
customer_name = "Ravi"
customer_code = "CUST105"
customer_city = "   "

is_mobile_valid = (
    len(customer_mobile) == 10
    and customer_mobile.isdigit()
)

is_name_valid = customer_name.isalpha()
is_code_valid = customer_code.isalnum()
is_city_blank = customer_city.isspace()

print("Mobile valid:", is_mobile_valid)
print("Name valid:", is_name_valid)
print("Code valid:", is_code_valid)
print("City blank:", is_city_blank)

# 1. Final Mixed Production Practical

raw_file_name = "   Customers_Hyderabad_20261222.CSV   "

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")

# 1.1 Final Mixed Production Practical Unsupported File Format

raw_file_name = "Customers_Hyderabad_20261222.xlsx"

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")

# 1.2  Final Mixed Production Practical Invalid Filename Structure

raw_file_name = "Customers_20261222.csv"

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")

# 1.3  Final Mixed Production Practical Invalid Date Format

raw_file_name = "Customers_Hyderabad_2026AB22.csv"

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")

# 1.4  Final Mixed Production Practical Unsupported Dataset

raw_file_name = "Orders_Hyderabad_20261222.csv"

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")

# 1.5  Final Mixed Production Practical Invalid Branch Name

raw_file_name = "Customers_Hyderabad123_20261222.csv"

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")

# 1.6  Final Mixed Production Practical Invalid Extension Structure

raw_file_name = "Customers_Hyderabad_20261222.csv.zip"

# Step 1 - Clean and standardize

cleaned_file_name = raw_file_name.strip().lower()

# Step 2 - Split filename

file_parts = cleaned_file_name.split("_")

# Step 3 - Validate filename structure

if len(file_parts) != 3:
    print("ERROR: Invalid filename structure")

else:
    dataset_name = file_parts[0]
    branch_name = file_parts[1]
    date_parts = file_parts[2].split(".")

    if len(date_parts) != 2:
        print("ERROR: Invalid file extension structure")

    else:
        file_date = date_parts[0]
        file_extension = date_parts[1]

        # Step 4 - Validate metadata

        if dataset_name != "customers":
            print("ERROR: Unsupported dataset")

        elif not branch_name.isalpha():
            print("ERROR: Invalid branch name")

        elif not file_date.isdigit() or len(file_date) != 8:
            print("ERROR: Invalid date format")

        elif file_extension not in ["csv", "parquet"]:
            print("ERROR: Unsupported file format")

        else:
            # Step 5 - Extract date

            year = file_date[0:4]
            month = file_date[4:6]
            day = file_date[6:8]

            # Step 6 - Generate destination path

            folder_path = f"bronze/{dataset_name}/{year}/{month}/{day}/"
            full_path = f"{folder_path}{cleaned_file_name}"

            print("Dataset:", dataset_name)
            print("Branch:", branch_name)
            print("File date:", file_date)
            print("Extension:", file_extension)
            print("Destination:", full_path)
            print("Status: Ready for ingestion")

print("Validation completed")


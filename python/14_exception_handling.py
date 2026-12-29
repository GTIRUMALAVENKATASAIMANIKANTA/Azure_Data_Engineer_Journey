# 1. try and except

raw_count = "N/A"

try:
    converted_count = int(raw_count)

    print("Converted count:", converted_count)

except ValueError:
    print("ERROR: Invalid record count")

print("Validation completed")

# 2. Common Exceptions

try:
    count = int(None)

except TypeError:
    print("ERROR: Unsupported data type")


try:
    percentage = 500 / 0

except ZeroDivisionError:
    print("ERROR: Total records cannot be zero")


try:
    customer = {"customer_id": 101}

    email = customer["email"]

except KeyError:
    print("ERROR: Mandatory email field missing")


try:
    files = []

    first_file = files[0]

except IndexError:
    print("ERROR: No source files available")


print("All validations completed")

# 3. Multiple except Blocks

raw_counts = ["10000", "N/A", None, "25000"]

valid_counts = []
rejected_count = 0

for raw_count in raw_counts:

    try:
        converted_count = int(raw_count)
        valid_counts.append(converted_count)

        print("Accepted:", converted_count)

    except ValueError:
        rejected_count += 1
        print("Rejected:", raw_count, "| Invalid value")

    except TypeError:
        rejected_count += 1
        print("Rejected:", raw_count, "| Invalid data type")


print("--------------------")
print("Valid counts:", valid_counts)
print("Total valid records:", sum(valid_counts))
print("Rejected entries:", rejected_count)

# 4. Exception Messages

raw_counts = ["10000", "N/A", None]

for raw_count in raw_counts:

    try:
        converted_count = int(raw_count)
        print("Accepted:", converted_count)

    except (ValueError, TypeError) as e:
        print("Rejected value:", raw_count)
        print("Exception type:", type(e).__name__)
        print("Error details:", str(e))
        print("--------------------")

# 5. else Block

raw_counts = ["10000", "N/A", "25000"]

for raw_count in raw_counts:

    try:
        converted_count = int(raw_count)

    except ValueError:
        print("ERROR: Invalid count:", raw_count)

    else:
        print("Conversion successful:", converted_count)
        print("Ready for next validation")

    print("--------------------")

# 6. finally Block

raw_counts = ["25000", "N/A"]

for raw_count in raw_counts:

    print("Opening source connection")

    try:
        converted_count = int(raw_count)
        print("Records processed:", converted_count)

    except ValueError:
        print("ERROR: Invalid record count")

    finally:
        print("Closing source connection")

    print("--------------------")

# 7. raise Statement

def validate_reconciliation(source_count, target_count):

    if source_count != target_count:
        difference = source_count - target_count

        raise ValueError(
            f"Record count mismatch. Difference: {difference}"
        )

    return "Reconciliation successful"


test_cases = [
    (10000, 10000),
    (10000, 9500)
]

for source, target in test_cases:

    try:
        result = validate_reconciliation(source, target)
        print(result)

    except ValueError as e:
        print("ERROR:", e)

    print("--------------------")

# 8. Custom Exceptions

class DataQualityError(Exception):
    pass


def validate_failure_rate(total_records, failed_records):

    failure_rate = (failed_records / total_records) * 100

    if failure_rate > 5:
        raise DataQualityError(
            f"Failure rate exceeded limit: {failure_rate}%"
        )

    return failure_rate


test_cases = [
    (10000, 200),
    (10000, 800)
]

for total, failed in test_cases:

    try:
        result = validate_failure_rate(total, failed)
        print("Validation passed:", result, "%")

    except DataQualityError as e:
        print("Exception:", type(e).__name__)
        print("ERROR:", e)

    print("--------------------")

# 9. Retry Logic

import time


def fetch_source_data(attempt):

    if attempt < 3:
        raise ConnectionError("Temporary connection failure")

    return 25000


max_attempts = 3

for attempt in range(1, max_attempts + 1):

    print("Attempt:", attempt)

    try:
        records = fetch_source_data(attempt)

    except ConnectionError as e:
        print("ERROR:", e)

        if attempt == max_attempts:
            print("All attempts failed")
            raise

        waiting_seconds = 2 ** (attempt - 1)

        print("Retrying after", waiting_seconds, "seconds")

        time.sleep(waiting_seconds)

    else:
        print("Connection successful")
        print("Records received:", records)
        break

print("Ingestion completed")

# 10. Integrated Exception Handling

class BatchValidationError(Exception):
    pass


def validate_batch_file(file):
    file_name = file["name"]
    record_count = file["records"]

    if type(record_count) not in (str, int):
        raise TypeError("Unsupported record count type")

    record_count = int(record_count)

    if record_count <= 0:
        raise BatchValidationError("Invalid or empty record count")

    return file_name, record_count


source_files = [
    {"name": "customers.csv", "records": "10000"},
    {"name": "orders.csv", "records": "25000"},
    {"name": "payments.csv", "records": "N/A"},
    {"name": "products.csv", "records": None},
    {"name": "inventory.csv"},
    {"name": "returns.csv", "records": "-500"}
]

accepted_files = []
rejected_files = []
total_records = 0

for file in source_files:

    try:
        file_name, record_count = validate_batch_file(file)

    except (
        ValueError,
        TypeError,
        KeyError,
        BatchValidationError
    ) as e:

        rejected_files.append({
            "file": file.get("name", "Unknown"),
            "error": type(e).__name__
        })

        print("Rejected:", file.get("name", "Unknown"),
              "| Error:", type(e).__name__)

    else:
        accepted_files.append(file_name)
        total_records += record_count

        print("Accepted:", file_name)

    finally:
        print("File validation completed")


print("--------------------")
print("Total files:", len(source_files))
print("Accepted files:", len(accepted_files))
print("Rejected files:", len(rejected_files))
print("Total accepted records:", total_records)

if rejected_files:
    print("Batch status: BLOCKED")
else:
    print("Batch status: READY")
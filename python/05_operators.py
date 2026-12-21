###Arthmetic Operators

# 1. Addition Operator (+)

hyderabad_records = 7500
chennai_records = 4500

total_records = hyderabad_records + chennai_records

print("Total records:", total_records)

# 2. Subtraction Operator (-)

total_records = 12000
failed_records = 500

successful_records = total_records - failed_records

print("Successful records:", successful_records)

# 3. Multiplication Operator (*)

daily_records = 25000
number_of_days = 7

weekly_records = daily_records * number_of_days

print("Weekly records:", weekly_records)

# 4. Division Operator (/)

weekly_records = 175000
number_of_days = 7

average_daily_records = weekly_records / number_of_days

print("Average daily records:", average_daily_records)
print("Data type:", type(average_daily_records))

# 4.1 ZeroDivisionError Handling

total_records = 0
failed_records = 0

try:
    failure_percentage = (failed_records / total_records) * 100
except ZeroDivisionError:
    failure_percentage = None

print("Failure percentage:", failure_percentage)


# 5. Floor Division Operator (//)

total_records = 10500
batch_size = 1000

complete_batches = total_records // batch_size

print("Complete batches:", complete_batches)
print("Data type:", type(complete_batches))

# 6. Modulus Operator (%)

total_records = 10500
batch_size = 1000

complete_batches = total_records // batch_size
remaining_records = total_records % batch_size

print("Complete batches:", complete_batches)
print("Remaining records:", remaining_records)

# 7. Exponentiation Operator (**)

retry_attempt = 3

waiting_seconds = 2 ** retry_attempt

print("Retry attempt:", retry_attempt)
print("Waiting time:", waiting_seconds, "seconds")

###Arithmetic Operators Mixed Practical

# Arithmetic Operators - Mixed Practical

hyderabad_records = 15000
chennai_records = 10000
failed_records = 500
batch_size = 1000
retry_attempt = 3

total_records = hyderabad_records + chennai_records

successful_records = total_records - failed_records

failure_percentage = (failed_records / total_records) * 100

complete_batches = successful_records // batch_size

remaining_records = successful_records % batch_size

retry_waiting_time = 2 ** retry_attempt

print("Total records:", total_records)
print("Successful records:", successful_records)
print("Failure percentage:", failure_percentage, "%")
print("Complete batches:", complete_batches)
print("Remaining records:", remaining_records)
print("Retry waiting time:", retry_waiting_time, "seconds")

# Comparison Operators

source_records = 25000
target_records = 24500
failure_percentage = 2.0
allowed_failure_percentage = 2.0

records_match = source_records == target_records
records_mismatch = source_records != target_records

source_has_more = source_records > target_records
source_has_less = source_records < target_records

limit_reached = failure_percentage >= allowed_failure_percentage
within_limit = failure_percentage <= allowed_failure_percentage

print("Records match:", records_match)
print("Records mismatch:", records_mismatch)
print("Source has more:", source_has_more)
print("Source has less:", source_has_less)
print("Limit reached:", limit_reached)
print("Within limit:", within_limit)

## Logical Operators

# Logical Operators - AND

file_exists = True
data_valid = False

can_start_pipeline = file_exists and data_valid

print("File available:", file_exists)
print("Data valid:", data_valid)
print("Can start pipeline:", can_start_pipeline)

# Logical Operators - OR

pipeline_failed = False
data_quality_issue = True

send_alert = pipeline_failed or data_quality_issue

print("Pipeline failed:", pipeline_failed)
print("Data quality issue:", data_quality_issue)
print("Send alert:", send_alert)

# Logical Operators - NOT

file_exists = False

file_missing = not file_exists

print("File exists:", file_exists)
print("File missing:", file_missing)

# Assignment Operators

total_records = 0

total_records += 5000
print("After batch 1:", total_records)

total_records += 3000
print("After batch 2:", total_records)

total_records += 2000
print("After batch 3:", total_records)

valid_records = total_records
valid_records -= 500

print("Total records:", total_records)
print("Valid records:", valid_records)

# Membership Operators

allowed_formats = ["csv", "json", "parquet"]

file_format = "csv"

is_supported = file_format in allowed_formats
is_unsupported = file_format not in allowed_formats

print("File supported:", is_supported)
print("File unsupported:", is_unsupported)

# Identity Operators

customer_email = None

is_email_missing = customer_email is None
is_email_available = customer_email is not None

print("Email missing:", is_email_missing)
print("Email available:", is_email_available)

# Operator Precedence

total_records = 10000
failed_records = 500

wrong_percentage = total_records - failed_records / total_records * 100

correct_percentage = (
    (total_records - failed_records) / total_records
) * 100

print("Wrong percentage:", wrong_percentage)
print("Correct percentage:", correct_percentage)

## Final Mixed Production Practical

source_records = 25000
target_records = 24500
batch_size = 1000
allowed_failure_percentage = 3.0
file_format = "csv"
pipeline_enabled = True

# Arithmetic operators
failed_records = source_records - target_records

failure_percentage = (failed_records / source_records) * 100

complete_batches = target_records // batch_size
remaining_records = target_records % batch_size

# Comparison operators
records_match = source_records == target_records
within_limit = failure_percentage <= allowed_failure_percentage

# Membership operators
allowed_formats = ["csv", "json", "parquet"]
is_supported = file_format in allowed_formats

# Logical operators
can_continue = pipeline_enabled and is_supported and within_limit

send_alert = not within_limit or not is_supported

# Output
print("Failed records:", failed_records)
print("Failure percentage:", failure_percentage, "%")
print("Complete batches:", complete_batches)
print("Remaining records:", remaining_records)
print("Records match:", records_match)
print("Within limit:", within_limit)
print("File supported:", is_supported)
print("Can continue:", can_continue)
print("Send alert:", send_alert)
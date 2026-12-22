## Conditional Statement

# 1. IF Statement

failed_records = 250

if failed_records > 0:
    print("Warning: Failed records detected")

print("Validation completed")

# If condition records Fail

failed_records = 0

if failed_records > 0:
    print("Warning: Failed records detected")

print("Validation completed")

# 2. IF-ELSE Statement

source_records = 25000
target_records = 24500

if source_records == target_records:
    print("Validation passed")
else:
    print("Validation failed")

print("Record count verification completed")

# 3. IF-ELIF-ELSE Statement

failure_percentage = 3.5

if failure_percentage == 0:
    print("Pipeline status: SUCCESS")

elif failure_percentage <= 5:
    print("Pipeline status: WARNING")

else:
    print("Pipeline status: CRITICAL")

print("Monitoring completed")

# 4. Nested IF Statement

file_exists = True
total_records = 15000

if file_exists:
    if total_records > 0:
        print("Start data processing")
    else:
        print("Warning: Empty file")
else:
    print("Error: Source file missing")

print("File validation completed")

# 4.1 Nested IF Statement


file_exists = True
total_records = 0

if file_exists:
    if total_records > 0:
        print("Start data processing")
    else:
        print("Warning: Empty file")
else:
    print("Error: Source file missing")

print("File validation completed")

# 4.2 Nested IF Statement


file_exists = False
total_records = 0

if file_exists:
    if total_records > 0:
        print("Start data processing")
    else:
        print("Warning: Empty file")
else:
    print("Error: Source file missing")

print("File validation completed")

# 5. Multiple Conditions - AND

file_exists = True
data_valid = True
pipeline_enabled = True

if file_exists and data_valid and pipeline_enabled:
    print("Pipeline ready to start")
else:
    print("Pipeline execution blocked")

print("Validation completed")

# 6. Multiple Conditions - OR

pipeline_failed = False
data_quality_issue = True

if pipeline_failed or data_quality_issue:
    print("Alert: Investigation required")
else:
    print("Pipeline healthy")

print("Monitoring completed")

# 7. Multiple Conditions - NOT

file_exists = False

if not file_exists:
    print("Error: Source file missing")
    print("Processing blocked")
else:
    print("File available")
    print("Processing started")

print("Validation completed")

# 8. Production Pipeline Validation

pipeline_enabled = True
file_exists = True
file_format = "csv"
total_records = 25000

allowed_formats = ["csv", "json", "parquet"]

if not pipeline_enabled:
    print("Pipeline disabled")

elif not file_exists:
    print("Error: Source file missing")

elif file_format not in allowed_formats:
    print("Error: Unsupported file format")

elif total_records < 0:
    print("Error: Invalid record count")

elif total_records == 0:
    print("Warning: Empty file")

else:
    print("All validations passed")
    print("Start data processing")

print("Validation completed")

# 8.1 Production Pipeline Validation

pipeline_enabled = True
file_exists = True
file_format = "xlsx"
total_records = 25000

allowed_formats = ["csv", "json", "parquet"]

if not pipeline_enabled:
    print("Pipeline disabled")

elif not file_exists:
    print("Error: Source file missing")

elif file_format not in allowed_formats:
    print("Error: Unsupported file format")

elif total_records < 0:
    print("Error: Invalid record count")

elif total_records == 0:
    print("Warning: Empty file")

else:
    print("All validations passed")
    print("Start data processing")

print("Validation completed")

# 8.2 Production Pipeline Validation

pipeline_enabled = True
file_exists = False
file_format = "xlsx"
total_records = 0

allowed_formats = ["csv", "json", "parquet"]

if not pipeline_enabled:
    print("Pipeline disabled")

elif not file_exists:
    print("Error: Source file missing")

elif file_format not in allowed_formats:
    print("Error: Unsupported file format")

elif total_records < 0:
    print("Error: Invalid record count")

elif total_records == 0:
    print("Warning: Empty file")

else:
    print("All validations passed")
    print("Start data processing")

print("Validation completed")

# 1. Final Mixed Practical

pipeline_name = "Customer_Ingestion"
total_records = 25000
failed_records = 500

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")

#1.1 Final Mixed Practical Critical Failure

pipeline_name = "Customer_Ingestion"
total_records = 25000
failed_records = 2000

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")

#1.2 Final Mixed Practical Empty Source

pipeline_name = "Customer_Ingestion"
total_records = 0
failed_records = 0

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")

#1.3 Final Mixed Practical Invalid Record Count

pipeline_name = "Customer_Ingestion"
total_records = 1000
failed_records = 1500

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")

#1.4 Final Mixed Practical Successful Pipeline

pipeline_name = "Customer_Ingestion"
total_records = 25000
failed_records = 0

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")

#1.5 Final Mixed Practical Negative Record Count

pipeline_name = "Customer_Ingestion"
total_records = 25000
failed_records = -500

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")

#1.6 Final Mixed Practical Boundary Testing

pipeline_name = "Customer_Ingestion"
total_records = 25000
failed_records = 1250

if total_records < 0 or failed_records < 0:
    print("ERROR: Negative record count")

elif failed_records > total_records:
    print("ERROR: Invalid failed records")

elif total_records == 0:
    print("EMPTY: No records received")

else:
    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    print("Pipeline name:", pipeline_name)
    print("Successful records:", successful_records)
    print("Failure percentage:", failure_percentage, "%")

    if failure_percentage == 0:
        print("Pipeline status: SUCCESS")

    elif failure_percentage <= 5:
        print("Pipeline status: WARNING")

    else:
        print("Pipeline status: CRITICAL")

print("Monitoring completed")
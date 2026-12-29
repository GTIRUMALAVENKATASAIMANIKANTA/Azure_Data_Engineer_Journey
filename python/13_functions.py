# 1. Introduction to Functions

def validate_pipeline():
    print("Checking source files")
    print("Validating records")
    print("Pipeline validation completed")


validate_pipeline()

# 2. Parameters and Arguments

def monitor_pipeline(pipeline_name, total_records):
    print("Pipeline name:", pipeline_name)
    print("Total records:", total_records)
    print("--------------------")


monitor_pipeline("Customer_Ingestion", 10000)
monitor_pipeline("Orders_Ingestion", 25000)
monitor_pipeline("Payments_Ingestion", 15000)

# 3. Return Statement

def calculate_successful_records(total_records, failed_records):
    successful_records = total_records - failed_records

    return successful_records


customer_records = calculate_successful_records(10000, 250)
order_records = calculate_successful_records(25000, 500)

total_successful_records = customer_records + order_records

print("Successful customer records:", customer_records)
print("Successful order records:", order_records)
print("Total successful records:", total_successful_records)

# 4. Returning Multiple Values

def calculate_metrics(total_records, failed_records):
    successful_records = total_records - failed_records

    failure_percentage = (failed_records / total_records) * 100

    return successful_records, failure_percentage


successful, failure_rate = calculate_metrics(25000, 500)

print("Successful records:", successful)
print("Failure percentage:", failure_rate, "%")

# 5. Default Parameters

def configure_pipeline(pipeline_name, environment="DEV", batch_size=5000):
    print("Pipeline name:", pipeline_name)
    print("Environment:", environment)
    print("Batch size:", batch_size)
    print("--------------------")


configure_pipeline("Customer_Ingestion")

configure_pipeline("Orders_Ingestion", "QA")

configure_pipeline("Payments_Ingestion", "UAT", 10000)

# 6. Positional and Keyword Arguments

def pipeline_config(pipeline_name, environment, batch_size):
    print("Pipeline name:", pipeline_name)
    print("Environment:", environment)
    print("Batch size:", batch_size)
    print("--------------------")


# Positional arguments
pipeline_config("Customer_Ingestion", "DEV", 5000)

# Keyword arguments
pipeline_config(
    batch_size=10000,
    pipeline_name="Orders_Ingestion",
    environment="QA"
)

# 7. Variable-Length Arguments

def calculate_total_records(*record_counts):
    total_records = sum(record_counts)

    print("Received counts:", record_counts)
    print("Total records:", total_records)
    print("--------------------")


calculate_total_records(5000, 7500)

calculate_total_records(10000, 15000, 20000)

calculate_total_records(5000, 6000, 7000, 8000)

# 8. Variable-Length Keyword Arguments

def display_metadata(**metadata):
    for key, value in metadata.items():
        print(key, ":", value)

    print("--------------------")


display_metadata(
    pipeline_name="Customer_Ingestion",
    environment="DEV",
    batch_id=305
)

display_metadata(
    pipeline_name="Orders_Ingestion",
    environment="QA",
    total_records=25000,
    status="SUCCESS"
)

# 9. Local and Global Variables

environment = "DEV"


def process_records(total_records, failed_records):
    successful_records = total_records - failed_records

    print("Environment:", environment)
    print("Successful records:", successful_records)


process_records(25000, 500)

print("Global environment:", environment)

# 10. Functions with Conditional Statements

def validate_record_count(record_count):

    if record_count < 0:
        return "INVALID"

    elif record_count == 0:
        return "EMPTY"

    else:
        return "VALID"


customer_status = validate_record_count(25000)
order_status = validate_record_count(0)
payment_status = validate_record_count(-500)

print("Customer file:", customer_status)
print("Order file:", order_status)
print("Payment file:", payment_status)

# 11. Functions with Loops

def clean_customer_names(customer_names):
    cleaned_names = []

    for name in customer_names:
        cleaned_name = name.strip().title()

        cleaned_names.append(cleaned_name)

    return cleaned_names


raw_names = ["   ravi   ", "SURESH", "  kIRAN  ", "mani"]

standardized_names = clean_customer_names(raw_names)

print("Original names:", raw_names)
print("Cleaned names:", standardized_names)
print("Total cleaned records:", len(standardized_names))

# 12. Lambda Functions

pipelines = [
    {"name": "Customers", "records": 10000},
    {"name": "Orders", "records": 25000},
    {"name": "Products", "records": 5000},
    {"name": "Payments", "records": 15000}
]

sorted_pipelines = sorted(
    pipelines,
    key=lambda pipeline: pipeline["records"],
    reverse=True
)

for pipeline in sorted_pipelines:
    print(pipeline["name"], ":", pipeline["records"])

# 13. map() Function

raw_record_counts = ["10000", "25000", "5000", "15000"]

converted_counts = list(map(int, raw_record_counts))

total_records = sum(converted_counts)

print("Original counts:", raw_record_counts)
print("Converted counts:", converted_counts)
print("Total records:", total_records)
print("Data type:", type(converted_counts[0]))

# 14. filter() Function

record_counts = [10000, 0, 25000, -500, 5000, 0, 15000]

valid_counts = list(
    filter(lambda count: count > 0, record_counts)
)

rejected_counts = list(
    filter(lambda count: count <= 0, record_counts)
)

print("Original counts:", record_counts)
print("Valid counts:", valid_counts)
print("Rejected counts:", rejected_counts)
print("Total entries:", len(record_counts))
print("Valid entries:", len(valid_counts))
print("Rejected entries:", len(rejected_counts))
print("Total valid records:", sum(valid_counts))

# 15. Safe Functions

def calculate_safe_metrics(total_records, failed_records):

    if type(total_records) is not int or type(failed_records) is not int:
        return None, None, "INVALID DATA TYPE"

    if total_records < 0 or failed_records < 0:
        return None, None, "NEGATIVE RECORD COUNT"

    if failed_records > total_records:
        return None, None, "INVALID FAILED COUNT"

    if total_records == 0:
        return 0, None, "EMPTY SOURCE"

    successful_records = total_records - failed_records
    failure_percentage = (failed_records / total_records) * 100

    return successful_records, failure_percentage, "VALID"


test_cases = [
    (25000, 500),
    (0, 0),
    (10000, 15000),
    (-500, 0),
    ("25000", 500)
]

for total, failed in test_cases:

    successful, failure_rate, status = calculate_safe_metrics(total, failed)

    print("Total records:", total)
    print("Failed records:", failed)
    print("Successful records:", successful)
    print("Failure percentage:", failure_rate)
    print("Validation status:", status)
    print("--------------------")

# 16. Docstrings and Type Hints

def reconcile_records(source_count: int, target_count: int) -> int:
    """Return the difference between source and target record counts."""

    difference = source_count - target_count

    return difference


record_difference = reconcile_records(25000, 24500)

print("Record difference:", record_difference)
print("Function documentation:", reconcile_records.__doc__)

# 17. RetailOps360 Pipeline Health Monitor

def validate_counts(total, failed):
    """Validate pipeline record counts."""

    if type(total) is not int or type(failed) is not int:
        return False

    return total >= 0 and 0 <= failed <= total


def get_pipeline_status(total, failed, threshold=5.0):
    """Determine pipeline health status."""

    if not validate_counts(total, failed):
        return "ERROR"

    if total == 0:
        return "EMPTY"

    failure_percentage = (failed / total) * 100

    if failure_percentage == 0:
        return "SUCCESS"

    elif failure_percentage <= threshold:
        return "WARNING"

    else:
        return "CRITICAL"


def monitor_pipelines(pipelines):
    """Monitor multiple pipelines and summarize results."""

    status_counts = {}

    for pipeline in pipelines:
        name = pipeline["name"]
        total = pipeline["total"]
        failed = pipeline["failed"]

        status = get_pipeline_status(total, failed)

        status_counts[status] = status_counts.get(status, 0) + 1

        print(name, ":", status)

    return status_counts


pipeline_data = [
    {"name": "Customers", "total": 10000, "failed": 0},
    {"name": "Orders", "total": 25000, "failed": 500},
    {"name": "Payments", "total": 10000, "failed": 800},
    {"name": "Products", "total": 0, "failed": 0},
    {"name": "Inventory", "total": 5000, "failed": 6000},
    {"name": "Returns", "total": 10000, "failed": 500}
]

summary = monitor_pipelines(pipeline_data)

print("--------------------")
print("Total pipelines:", len(pipeline_data))

for status, count in summary.items():
    print(status, ":", count)
hyderabad_records = "7500"
chennai_records = "4500"

total_records = (hyderabad_records + chennai_records)

print("Total_records:", total_records)
print("Data type:", type(total_records))

###String to integer conversion

hyderabad_records = "7500"
chennai_records = "4500"

hyderaad_count = int(hyderabad_records)
chennai_count = int(chennai_records)

total_records = hyderaad_count + chennai_count

print("Total_records:", total_records)
print("Data type:", type(total_records))

###Own example

hyderabad_records = "8500"
chennai_orders = "6500"
bangalore_orders = "5000"

hyderabad_count = int(hyderabad_records)
chennai_count = int(chennai_orders)
bangalore_count = int(bangalore_orders)

total_records = hyderabad_count + chennai_count + bangalore_count

print("Total_records:", total_records)
print("Data type:", type(total_records))

###valueError example

chennai_orders = "N/A"

chennai_count = int(chennai_orders)

print("chennai_count:", chennai_count)

###Introduction to Error Handling

chennai_orders = "N/A"

try:
    chennai_count = int(chennai_orders)
except ValueError:
    chennai_count = None

    print("orginal value:", chennai_orders)
    print("converted value:", chennai_count)
    print("Data type:", type(chennai_count))

###Understanding try and except block

chennai_orders = "6500"

try:
    chennai_count = int(chennai_orders)
except ValueError:
    chennai_count = None

print("Converted value:", chennai_count)
print("Data type:", type(chennai_count))

###valueError vs TypeError

###1

chennai_orders = None

try: 
    chennai_count = int(chennai_orders)
except (ValueError, TypeError):
    chennai_count = None

print("Converted Value:", chennai_count)

###2

chennai_orders = "N/A"

try: 
    chennai_count = int(chennai_orders)
except (ValueError, TypeError):
    chennai_count = None

print("Converted Value:", chennai_count)

###3

chennai_orders = "6500"

try: 
    chennai_count = int(chennai_orders)
except (ValueError, TypeError):
    chennai_count = None

print("Converted Value:", chennai_count)

###4

chennai_orders = ""

try: 
    chennai_count = int(chennai_orders)
except (ValueError, TypeError):
    chennai_count = None

print("Converted Value:", chennai_count)

###My own example

product_id = 501
stock_quantity = "unknown"

try:
    converted_stock = int(stock_quantity)
except (ValueError, TypeError):
    converted_stock = None

print("Product ID:", product_id)
print("Original Stock:", stock_quantity)
print("converted stock:", converted_stock)
print("Data type:", type(converted_stock))

###My own example 2

branch_name = "Vijayawada"
customer_count = "Not Available"

try:
    converted_count = int(customer_count)
except (ValueError, TypeError):
    converted_count = None

print("Branch Name:", branch_name)
print("Original Count:", customer_count)
print("Converted Count:", converted_count)
print("Data type:", type(converted_count))

###float conversion

extraction_time = "12.5"
transformation_time = "20.25"
loading_time = "7.75"

extraction_seconds = float(extraction_time)
transformation_seconds = float(transformation_time)
loading_seconds = float(loading_time)

total_execution_time = (extraction_seconds + transformation_seconds + loading_seconds)

print("Total execution time:", total_execution_time)
print("Data type:", type(total_execution_time))

###float conversion own example

customer_file = "125.50"
order_file = "250.75"
products_file = "100.25"

customer_file_mb = float(customer_file)
order_file_mb = float(order_file)
products_file_mb = float(products_file)

total_file_size_mb = (customer_file_mb + order_file_mb + products_file_mb)

print("Total file size (mb):", total_file_size_mb)
print("Data type:", type(total_file_size_mb))

###str() conversion

batch_id = 105

batch_id_text = str(batch_id)

file_name = "customers_" + batch_id_text + ".csv"

print("File name:", file_name)
print("Data type:", type(file_name))

###str() conversion own example

branch_name = "Vijayawada"
batch_id = 205

batch_id_text = str(batch_id)

file_name = "orders_" + branch_name + "_" + batch_id_text + ".csv"

print("File name:", file_name)
print("Data type:", type(file_name))

###bool() conversion

failed_records = "0"

failed_count = int(failed_records)

has_failed_records = bool(failed_count)

print("Orginal value:", failed_records)
print("Converted count:", failed_count)
print("Has failed records:", has_failed_records)

###bool() conversion own example

rejected_records = "250"

rejected_count = int(rejected_records)

has_rejected_records = bool(rejected_count)

print("Orginal value:", rejected_records)
print("Converted count:", rejected_count)
print("Has rejected records:", has_rejected_records)

###String Boolean configuration Handling

pipeline_enabled = "False"

cleaned_value = pipeline_enabled.strip().lower()

is_enabled = cleaned_value == "true"

print("Orginal value:", pipeline_enabled)
print("Cleaned value:", cleaned_value)
print("Pipeline enabled:", is_enabled)
print("Data type:", type(is_enabled))

###Final Mixed Practical

pipeline_name = "Customer_Ingestion"
batch_id = 305
total_records = "25000"
failed_records = "500"
execution_time = "45.75"
pipeline_enabled = " TRUE "

total_records_count = int(total_records)
failed_records_count = int(failed_records)
successful_records = total_records_count - failed_records_count
execution_time_seconds = float(execution_time)
cleaned_value = pipeline_enabled.strip().lower()
is_enabled = cleaned_value == "true"
has_failed_records = bool(failed_records_count)
batch_id_text = str(batch_id)
file_name = "customers_" + batch_id_text + ".csv"

print("Pipeline Name:", pipeline_name)
print("Total Records:", total_records_count)
print("Failed Records:", failed_records_count)
print("Successful Records:", successful_records)
print("Execution Time:", execution_time_seconds, "seconds")
print("Pipeline Enabled:", is_enabled)
print("Has Failed Records:", has_failed_records)
print("File Name:", file_name)



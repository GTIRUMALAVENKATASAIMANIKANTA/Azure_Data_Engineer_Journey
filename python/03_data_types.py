###integer data type example

total_records = 10000
failed_records = 250

successful_records = total_records - failed_records

print("Total records:", total_records)
print("Failed records:", failed_records)
print("Successful records:", successful_records)

print("Total records type:", type(total_records))
print("Failed records type:", type(failed_records))
print("Successful records type:", type(successful_records))

##float data type example

extraction_time = 12.5
transformation_time = 20.25
loading_time = 7.75

total_execution_time = (extraction_time + transformation_time + loading_time)

print("Total execution time:", total_execution_time, "seconds")
print("Data type:", type(total_execution_time))

###string data type example

pipeline_name = "customer_ingestion"
environment = "DEV"
pipeline_status = "SUCCESS"

print("Pipeline Name:", pipeline_name)
print("Environment:", environment)
print("Pipeline Status:", pipeline_status)
print("Data type:", type(pipeline_status))

###boolean data type example


file_exists = True
data_valid = True
has_duplicates = False

print("File exists:", file_exists)
print("Data is valid:", data_valid)
print("Has duplicates:", has_duplicates)
print("Data type:", type(data_valid))


###None data type example

customer_id = 102
customer_name = "suresh"
customer_city = None

print("customer_id:", customer_id)
print("customer_name:", customer_name)
print("customer_city:", customer_city)
print("Data type:", type(customer_city))

###is None data type example
customer_id = 102
customer_city = None

is_city_missing = customer_city is None

print("customer ID:", customer_id)
print("City missing:", is_city_missing)
print("Data type:", type(is_city_missing))


CUSTOMER_ID = 105
CUSTOMER_NAME = "RAVI"
CUSTOMER_EMAIL = "ravi@example.com"

is_CUSTOMER_EMAIL_missing = CUSTOMER_EMAIL is None

print("CUSTOMER_ID:", CUSTOMER_ID)
print("CUSTOMER_NAME:", CUSTOMER_NAME)
print("CUSTOMER_EMAIL missing:", is_CUSTOMER_EMAIL_missing)
print("Data type:", type(is_CUSTOMER_EMAIL_missing))

###Detecting None & Empty Strings

customer_email = ""

is_email_missing = (customer_email  is None or customer_email == "")

print("Email_missing:", is_email_missing)

###Whitespace Handling Using Strip()

customer_email = "   "

cleaned_email = customer_email.strip()

is_email_missing = cleaned_email == ""

print("Email missing:", is_email_missing)

###Combined Check for None and Empty Strings

###1 

customer_email = ""

is_email_missing = ( customer_email is None or customer_email.strip() == "" )

print("Email missing:", is_email_missing)

###2
customer_email = "   "

is_email_missing = ( customer_email is None or customer_email.strip() == "" )

print("Email missing:", is_email_missing)

###3

customer_email = None

is_email_missing = ( customer_email is None or customer_email.strip() == "" )

print("Email missing:", is_email_missing)

###4

customer_email = "ravi@example.com"

is_email_missing = ( customer_email is None or customer_email.strip() == "" )

print("Email missing:", is_email_missing)

###My own example

customer_id = 108
customer_mobile = "   "

is_customer_mobile_missing = ( customer_mobile is None or customer_mobile.strip() == "" )

print("customer_id:", customer_id)
print("customer_mobile_missing:", is_customer_mobile_missing)
print("data type:", type(is_customer_mobile_missing))

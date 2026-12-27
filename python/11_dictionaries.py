# 1. Python Dictionaries

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad",
    "status": "Active"
}

total_fields = len(customer)

print("Customer details:", customer)
print("Total fields:", total_fields)
print("Data type:", type(customer))

# 2. Accessing Dictionary Values

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad",
    "status": "Active"
}

customer_id = customer["customer_id"]
customer_name = customer["customer_name"]
customer_city = customer["city"]
customer_status = customer["status"]

print("Customer ID:", customer_id)
print("Customer name:", customer_name)
print("Customer city:", customer_city)
print("Customer status:", customer_status)

# 3. Dictionary Get Method

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad"
}

customer_name = customer.get("customer_name")
customer_email = customer.get("email")
customer_status = customer.get("status", "Unknown")

print("Customer name:", customer_name)
print("Customer email:", customer_email)
print("Customer status:", customer_status)

# 4. Adding and Updating Dictionary Values

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad"
}

print("Original customer:", customer)

customer["city"] = "Vijayawada"

customer["email"] = "ravi@example.com"

print("Updated customer:", customer)
print("Total fields:", len(customer))

# 5. Dictionary Update Method

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "status": "Pending"
}

processing_details = {
    "status": "Success",
    "batch_id": 205,
    "environment": "DEV"
}

customer.update(processing_details)

print("Updated customer:", customer)
print("Total fields:", len(customer))

# 6. Dictionary Keys, Values and Items

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad"
}

customer_keys = customer.keys()
customer_values = customer.values()
customer_items = customer.items()

print("Keys:", customer_keys)
print("Values:", customer_values)
print("Items:", customer_items)

# 7. Removing Dictionary Fields

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad",
    "mobile": "9876543210",
    "internal_notes": "Verified"
}

removed_mobile = customer.pop("mobile")

del customer["internal_notes"]

print("Updated customer:", customer)
print("Mobile field available:", "mobile" in customer)
print("Total fields:", len(customer))

# 8. Nested Dictionary

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "address": {
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500001"
    }
}

customer_id = customer["customer_id"]
customer_city = customer["address"]["city"]
customer_state = customer["address"]["state"]
customer_pincode = customer["address"]["pincode"]

print("Customer ID:", customer_id)
print("City:", customer_city)
print("State:", customer_state)
print("Pincode:", customer_pincode)

# 9. List of Dictionaries

customers = [
    {"customer_id": 101, "name": "Ravi", "city": "Hyderabad"},
    {"customer_id": 102, "name": "Suresh", "city": "Vijayawada"},
    {"customer_id": 103, "name": "Kiran", "city": "Chennai"}
]

total_customers = len(customers)

first_customer = customers[0]

second_customer_name = customers[1]["name"]

third_customer_city = customers[2]["city"]

print("Total customers:", total_customers)
print("First customer:", first_customer)
print("Second customer name:", second_customer_name)
print("Third customer city:", third_customer_city)

# 10. List of Dictionaries

customers = [
    {"customer_id": 101, "name": "Ravi", "city": "Hyderabad"},
    {"customer_id": 102, "name": "Suresh", "city": "Vijayawada"},
    {"customer_id": 103, "name": "Kiran", "city": "Chennai"}
]

total_customers = len(customers)

first_customer = customers[0]

second_customer_name = customers[1]["name"]

third_customer_city = customers[2]["city"]

print("Total customers:", total_customers)
print("First customer:", first_customer)
print("Second customer name:", second_customer_name)
print("Third customer city:", third_customer_city)

# 11. Mandatory Field Validation

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad"
}

required_fields = {"customer_id", "customer_name", "email"}

received_fields = set(customer.keys())

missing_fields = required_fields.difference(received_fields)

print("Missing fields:", missing_fields)
print("Missing field count:", len(missing_fields))

if missing_fields:
    print("ERROR: Mandatory fields missing")
else:
    print("SUCCESS: Validation passed")

# 12. Missing and NULL Value Validation

customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "email": None
}

customer_email = customer.get("email")

is_email_missing = (
    customer_email is None
    or customer_email.strip() == ""
)

print("Email key available:", "email" in customer)
print("Email missing:", is_email_missing)

if is_email_missing:
    print("ERROR: Customer email missing")
else:
    print("SUCCESS: Email available")

# 13. Dictionary Copy

raw_customer = {
    "customer_id": 101,
    "customer_name": "   ravi   ",
    "city": "HYDERABAD"
}

cleaned_customer = raw_customer.copy()

cleaned_customer["customer_name"] = (
    cleaned_customer["customer_name"].strip().title()
)

cleaned_customer["city"] = cleaned_customer["city"].title()

print("Raw customer:", raw_customer)
print("Cleaned customer:", cleaned_customer)

# 1. Final Dictionary Production Practical

raw_customer = {
    "customer_id": 101,
    "customer_name": "   ravi   ",
    "email": "   RAVI@EXAMPLE.COM   ",
    "city": "HYDERABAD"
}

required_fields = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}

received_fields = set(raw_customer.keys())

missing_fields = required_fields.difference(received_fields)

if missing_fields:
    print("ERROR: Mandatory fields missing:", missing_fields)

else:
    customer_email = raw_customer.get("email")

    if customer_email is None or customer_email.strip() == "":
        print("ERROR: Customer email missing")

    else:
        cleaned_customer = raw_customer.copy()

        cleaned_customer["customer_name"] = (
            cleaned_customer["customer_name"].strip().title()
        )

        cleaned_customer["email"] = customer_email.strip().lower()

        cleaned_customer["city"] = cleaned_customer["city"].strip().title()

        processing_details = {
            "batch_id": 305,
            "environment": "DEV",
            "status": "SUCCESS"
        }

        cleaned_customer.update(processing_details)

        print("Cleaned customer:", cleaned_customer)
        print("SUCCESS: Record ready for ingestion")

print("Validation completed")

# 1.1 Final Dictionary Production Practical Missing Mandatory Field

raw_customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "city": "Hyderabad"
}

required_fields = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}

received_fields = set(raw_customer.keys())

missing_fields = required_fields.difference(received_fields)

if missing_fields:
    print("ERROR: Mandatory fields missing:", missing_fields)

else:
    customer_email = raw_customer.get("email")

    if customer_email is None or customer_email.strip() == "":
        print("ERROR: Customer email missing")

    else:
        cleaned_customer = raw_customer.copy()

        cleaned_customer["customer_name"] = (
            cleaned_customer["customer_name"].strip().title()
        )

        cleaned_customer["email"] = customer_email.strip().lower()

        cleaned_customer["city"] = cleaned_customer["city"].strip().title()

        processing_details = {
            "batch_id": 305,
            "environment": "DEV",
            "status": "SUCCESS"
        }

        cleaned_customer.update(processing_details)

        print("Cleaned customer:", cleaned_customer)
        print("SUCCESS: Record ready for ingestion")

print("Validation completed")

# 1.2 Final Dictionary Production Practical Null Email Value

raw_customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "email": None,
    "city": "Hyderabad"
}

required_fields = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}

received_fields = set(raw_customer.keys())

missing_fields = required_fields.difference(received_fields)

if missing_fields:
    print("ERROR: Mandatory fields missing:", missing_fields)

else:
    customer_email = raw_customer.get("email")

    if customer_email is None or customer_email.strip() == "":
        print("ERROR: Customer email missing")

    else:
        cleaned_customer = raw_customer.copy()

        cleaned_customer["customer_name"] = (
            cleaned_customer["customer_name"].strip().title()
        )

        cleaned_customer["email"] = customer_email.strip().lower()

        cleaned_customer["city"] = cleaned_customer["city"].strip().title()

        processing_details = {
            "batch_id": 305,
            "environment": "DEV",
            "status": "SUCCESS"
        }

        cleaned_customer.update(processing_details)

        print("Cleaned customer:", cleaned_customer)
        print("SUCCESS: Record ready for ingestion")

print("Validation completed")

# 1.3 Final Dictionary Production Practical Blank Email

raw_customer = {
    "customer_id": 101,
    "customer_name": "Ravi",
    "email": "   ",
    "city": "Hyderabad"
}

required_fields = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}

received_fields = set(raw_customer.keys())

missing_fields = required_fields.difference(received_fields)

if missing_fields:
    print("ERROR: Mandatory fields missing:", missing_fields)

else:
    customer_email = raw_customer.get("email")

    if customer_email is None or customer_email.strip() == "":
        print("ERROR: Customer email missing")

    else:
        cleaned_customer = raw_customer.copy()

        cleaned_customer["customer_name"] = (
            cleaned_customer["customer_name"].strip().title()
        )

        cleaned_customer["email"] = customer_email.strip().lower()

        cleaned_customer["city"] = cleaned_customer["city"].strip().title()

        processing_details = {
            "batch_id": 305,
            "environment": "DEV",
            "status": "SUCCESS"
        }

        cleaned_customer.update(processing_details)

        print("Cleaned customer:", cleaned_customer)
        print("SUCCESS: Record ready for ingestion")

print("Validation completed")
# 1. Python Sets

customer_ids = {101, 102, 103, 101, 104, 102}

total_customers = len(customer_ids)

print("Unique customer IDs:", customer_ids)
print("Total unique customers:", total_customers)
print("Data type:", type(customer_ids))

# 2. Duplicate Record Identification

customer_ids = [101, 102, 103, 101, 104, 102]

unique_ids = set(customer_ids)

total_records = len(customer_ids)
unique_records = len(unique_ids)
duplicate_records = total_records - unique_records

print("Original IDs:", customer_ids)
print("Unique IDs:", unique_ids)
print("Total records:", total_records)
print("Unique records:", unique_records)
print("Duplicate records:", duplicate_records)

# 3. Add and Update Methods

customer_ids = {101, 102, 103}

customer_ids.add(104)

print("After adding:", customer_ids)

new_customer_ids = [104, 105, 106, 107]

customer_ids.update(new_customer_ids)

print("After updating:", customer_ids)
print("Total unique customers:", len(customer_ids))

# 4. Remove and Discard Methods

active_customers = {101, 102, 103, 104, 105}

active_customers.remove(103)

print("After removal:", active_customers)

active_customers.discard(999)

print("After discard:", active_customers)
print("Total active customers:", len(active_customers))

# 5. Union Method

hyderabad_customers = {101, 102, 103, 104}
vijayawada_customers = {103, 104, 105, 106}

all_customers = hyderabad_customers.union(vijayawada_customers)

total_customers = len(all_customers)

print("Hyderabad customers:", hyderabad_customers)
print("Vijayawada customers:", vijayawada_customers)
print("All unique customers:", all_customers)
print("Total unique customers:", total_customers)

# 6. Intersection Method

hyderabad_customers = {101, 102, 103, 104}
vijayawada_customers = {103, 104, 105, 106}

common_customers = hyderabad_customers.intersection(vijayawada_customers)

total_common = len(common_customers)

print("Common customers:", common_customers)
print("Total common customers:", total_common)

# 7. Source to Target Reconciliation

source_ids = {101, 102, 103, 104, 105, 106}

target_ids = {101, 102, 104, 106}

missing_ids = source_ids.difference(target_ids)

missing_count = len(missing_ids)

print("Source records:", len(source_ids))
print("Target records:", len(target_ids))
print("Missing IDs:", missing_ids)
print("Missing count:", missing_count)

# 8. Symmetric Difference

source_ids = {101, 102, 103, 104, 105}

target_ids = {101, 102, 104, 105, 106}

mismatched_ids = source_ids.symmetric_difference(target_ids)

print("Source count:", len(source_ids))
print("Target count:", len(target_ids))
print("Mismatched IDs:", mismatched_ids)
print("Mismatch count:", len(mismatched_ids))

# 9. Mandatory Column Validation

required_columns = {"customer_id", "customer_name", "email"}

received_columns = {"customer_id", "customer_name", "email", "city"}

all_columns_available = required_columns.issubset(received_columns)

has_required_columns = received_columns.issuperset(required_columns)

missing_columns = required_columns.difference(received_columns)

print("All columns available:", all_columns_available)
print("Has required columns:", has_required_columns)
print("Missing columns:", missing_columns)

if all_columns_available:
    print("Schema validation passed")
else:
    print("ERROR: Mandatory columns missing")

# 10. Overlapping Records Validation

processed_ids = {101, 102, 103, 104}

incoming_ids = {104, 105, 106, 107}

no_overlap = processed_ids.isdisjoint(incoming_ids)

overlapping_ids = processed_ids.intersection(incoming_ids)

print("No overlap:", no_overlap)
print("Overlapping IDs:", overlapping_ids)

if no_overlap:
    print("No previously processed IDs")
else:
    print("Warning: Previously processed IDs detected")

# 1. Final Sets Production Practical

source_records = [101, 102, 103, 104, 105, 106]

target_records = [101, 102, 103, 104, 105, 106]

source_ids = set(source_records)
target_ids = set(target_records)

source_duplicates = len(source_records) - len(source_ids)
target_duplicates = len(target_records) - len(target_ids)

missing_ids = source_ids.difference(target_ids)
extra_ids = target_ids.difference(source_ids)

matched_ids = source_ids.intersection(target_ids)

print("Source count:", len(source_records))
print("Target count:", len(target_records))
print("Source duplicates:", source_duplicates)
print("Target duplicates:", target_duplicates)
print("Missing IDs:", missing_ids)
print("Extra IDs:", extra_ids)
print("Matched IDs:", matched_ids)

if not source_records:
    print("WARNING: Empty source")

elif source_duplicates > 0 or target_duplicates > 0:
    print("ERROR: Duplicate records detected")

elif missing_ids or extra_ids:
    print("ERROR: Data mismatch detected")

else:
    print("SUCCESS: ID reconciliation passed")

print("Validation completed")

# 1.1 Final Sets Production Practical Missing and Extra Records

source_records = [101, 102, 103, 104, 105, 106]

target_records = [101, 102, 104, 105, 106, 107]

source_ids = set(source_records)
target_ids = set(target_records)

source_duplicates = len(source_records) - len(source_ids)
target_duplicates = len(target_records) - len(target_ids)

missing_ids = source_ids.difference(target_ids)
extra_ids = target_ids.difference(source_ids)

matched_ids = source_ids.intersection(target_ids)

print("Source count:", len(source_records))
print("Target count:", len(target_records))
print("Source duplicates:", source_duplicates)
print("Target duplicates:", target_duplicates)
print("Missing IDs:", missing_ids)
print("Extra IDs:", extra_ids)
print("Matched IDs:", matched_ids)

if not source_records:
    print("WARNING: Empty source")

elif source_duplicates > 0 or target_duplicates > 0:
    print("ERROR: Duplicate records detected")

elif missing_ids or extra_ids:
    print("ERROR: Data mismatch detected")

else:
    print("SUCCESS: ID reconciliation passed")

print("Validation completed")

# 1.2 Final Sets Production Practical Duplicate Records Detection

source_records = [101, 102, 103, 104, 105, 106]

target_records = [101, 102, 103, 104, 105, 106, 106]

source_ids = set(source_records)
target_ids = set(target_records)

source_duplicates = len(source_records) - len(source_ids)
target_duplicates = len(target_records) - len(target_ids)

missing_ids = source_ids.difference(target_ids)
extra_ids = target_ids.difference(source_ids)

matched_ids = source_ids.intersection(target_ids)

print("Source count:", len(source_records))
print("Target count:", len(target_records))
print("Source duplicates:", source_duplicates)
print("Target duplicates:", target_duplicates)
print("Missing IDs:", missing_ids)
print("Extra IDs:", extra_ids)
print("Matched IDs:", matched_ids)

if not source_records:
    print("WARNING: Empty source")

elif source_duplicates > 0 or target_duplicates > 0:
    print("ERROR: Duplicate records detected")

elif missing_ids or extra_ids:
    print("ERROR: Data mismatch detected")

else:
    print("SUCCESS: ID reconciliation passed")

print("Validation completed")

# 1.3 Final Sets Production Practical Empty Source (Final Test)

source_records = []

target_records = []

source_ids = set(source_records)
target_ids = set(target_records)

source_duplicates = len(source_records) - len(source_ids)
target_duplicates = len(target_records) - len(target_ids)

missing_ids = source_ids.difference(target_ids)
extra_ids = target_ids.difference(source_ids)

matched_ids = source_ids.intersection(target_ids)

print("Source count:", len(source_records))
print("Target count:", len(target_records))
print("Source duplicates:", source_duplicates)
print("Target duplicates:", target_duplicates)
print("Missing IDs:", missing_ids)
print("Extra IDs:", extra_ids)
print("Matched IDs:", matched_ids)

if not source_records:
    print("WARNING: Empty source")

elif source_duplicates > 0 or target_duplicates > 0:
    print("ERROR: Duplicate records detected")

elif missing_ids or extra_ids:
    print("ERROR: Data mismatch detected")

else:
    print("SUCCESS: ID reconciliation passed")

print("Validation completed")


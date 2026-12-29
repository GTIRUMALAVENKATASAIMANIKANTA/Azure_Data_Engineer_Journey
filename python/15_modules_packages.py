# 1. Standard Library Modules

import math

total_records = 25500
batch_size = 5000

total_batches = math.ceil(total_records / batch_size)

print("Total records:", total_records)
print("Batch size:", batch_size)
print("Total batches required:", total_batches)

# 2. Different Import Methods

# Method 1: Import module
import statistics

# Method 2: Import specific function
from math import ceil

# Method 3: Import module with alias
import statistics as stats

# Method 4: Import function with alias
from math import floor as round_down


daily_records = [10000, 15000, 20000, 25000]

average_records = statistics.mean(daily_records)
middle_records = stats.median(daily_records)

total_batches = ceil(25500 / 5000)
complete_batches = round_down(25500 / 5000)

print("Average records:", average_records)
print("Median records:", middle_records)
print("Total batches:", total_batches)
print("Complete batches:", complete_batches)

# 3. Custom Modules

from validation_utils import validate_record_count, reconcile_counts

source_records = 25000
target_records = 24500

is_valid = validate_record_count(source_records)

difference = reconcile_counts(source_records, target_records)

print("Valid source count:", is_valid)
print("Record difference:", difference)
print("Records matched:", difference == 0)

# 4. Packages

from retail_utils.calculations import (
    calculate_successful,
    calculate_failure_rate
)

successful_records = calculate_successful(25000, 500)

failure_rate = calculate_failure_rate(25000, 500)

print("Successful records:", successful_records)
print("Failure percentage:", failure_rate, "%")


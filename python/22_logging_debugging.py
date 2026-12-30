# 1. Logging Levels

import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s",
    force=True
)

logging.debug("Checking source file")

logging.info("Customer pipeline started")

logging.warning("Duplicate records detected")

logging.error("Order ingestion failed")

logging.critical("Critical data platform failure")

# 2. Log Level Filtering

import logging
import sys

logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s: %(message)s",
    stream=sys.stdout,
    force=True
)

logging.debug("Checking source file")

logging.info("Pipeline started")

logging.warning("Duplicate records detected")

logging.error("Pipeline failed")

# 3. Log Formatting

import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout,
    force=True
)

logger = logging.getLogger("customer_ingestion")

logger.info("Pipeline started")

logger.info("Total records: %s", 25000)

logger.warning("Failed records: %s", 500)

logger.info("Pipeline completed")

# 4. File and Console Logging

import logging
import sys
from pathlib import Path

folder = Path("logs/p23_practice")
folder.mkdir(parents=True, exist_ok=True)

log_file = folder / "pipeline.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ],
    force=True
)

logging.info("Pipeline started")
logging.info("Records received: 25000")
logging.warning("Duplicate records: 500")
logging.info("Pipeline completed")

print("Log file:", log_file)

# 5. Exception Logging

import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s | %(message)s",
    stream=sys.stdout,
    force=True
)

logger = logging.getLogger("order_ingestion")

record_count = "N/A"

try:
    converted_count = int(record_count)

    logger.info("Records: %s", converted_count)

except ValueError:
    logger.exception("Record count conversion failed")

logger.info("Validation attempt completed")

# 6. Debugging and Root Cause Analysis

import logging
import sys

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s | %(message)s",
    stream=sys.stdout,
    force=True
)

source_records = 25000
duplicate_records = 300
invalid_records = 200

expected_records = source_records - duplicate_records - invalid_records

target_records = 24000

difference = expected_records - target_records

logging.debug("Source records: %s", source_records)
logging.debug("Duplicates removed: %s", duplicate_records)
logging.debug("Invalid records removed: %s", invalid_records)

logging.info("Expected records: %s", expected_records)
logging.info("Actual target records: %s", target_records)

if difference != 0:
    logging.error("Reconciliation failed. Difference: %s", difference)
else:
    logging.info("Reconciliation successful")

# 7. Production Monitoring Practical

import logging
import sys
from pathlib import Path

folder = Path("logs/p23_practice")
folder.mkdir(parents=True, exist_ok=True)

log_file = folder / "batch_monitoring.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file, mode="w", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ],
    force=True
)

pipelines = [
    ("Customers", 10000, 250, 9750),
    ("Orders", 25000, 500, 24000),
    ("Payments", 15000, 0, 15000)
]

successful_pipelines = 0
failed_pipelines = 0

for name, source, rejected, target in pipelines:

    expected = source - rejected
    difference = expected - target

    logging.info(
        "%s | Expected: %s | Target: %s",
        name, expected, target
    )

    if difference == 0:
        successful_pipelines += 1
        logging.info("%s | SUCCESS", name)

    else:
        failed_pipelines += 1
        logging.error(
            "%s | Reconciliation failed | Difference: %s",
            name, difference
        )

if failed_pipelines > 0:
    batch_status = "BLOCKED"
else:
    batch_status = "SUCCESS"

logging.info("Batch status: %s", batch_status)

print("--------------------")
print("Total pipelines:", len(pipelines))
print("Successful pipelines:", successful_pipelines)
print("Failed pipelines:", failed_pipelines)
print("Batch status:", batch_status)
print("Log file:", log_file)
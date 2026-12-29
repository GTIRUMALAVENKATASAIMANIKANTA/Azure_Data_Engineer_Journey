# 1. Date and Datetime

from datetime import date, datetime

current_date = date.today()
current_datetime = datetime.now()
batch_date = date(2026, 12, 29)

print("Current date:", current_date)
print("Current datetime:", current_datetime)
print("Batch date:", batch_date)

print("Date type:", type(current_date))
print("Datetime type:", type(current_datetime))

# 2. Extract Date and Time Components

from datetime import datetime

batch_time = datetime(2026, 12, 29, 15, 18, 39)

print("Year:", batch_time.year)
print("Month:", batch_time.month)
print("Day:", batch_time.day)
print("Hour:", batch_time.hour)
print("Minute:", batch_time.minute)
print("Second:", batch_time.second)

# 3. Date Formatting

from datetime import datetime

batch_date = datetime(2026, 12, 29)

formatted_date = batch_date.strftime("%Y-%m-%d")
file_date = batch_date.strftime("%Y%m%d")
folder_date = batch_date.strftime("%Y/%m/%d")

file_name = f"customers_{file_date}.csv"
folder_path = f"bronze/customers/{folder_date}/"

print("Formatted date:", formatted_date)
print("File name:", file_name)
print("Folder path:", folder_path)
print("Data type:", type(formatted_date))

# 4. Date Parsing

from datetime import datetime

raw_dates = ["29-12-2026", "25-12-2026", "31-02-2026"]

for raw_date in raw_dates:

    try:
        converted_date = datetime.strptime(raw_date, "%d-%m-%Y")

        standardized_date = converted_date.strftime("%Y-%m-%d")

        print("Original:", raw_date)
        print("Standardized:", standardized_date)

    except ValueError:
        print("ERROR: Invalid date:", raw_date)

    print("--------------------")

# 5. Date Arithmetic

from datetime import datetime, timedelta

batch_date = datetime(2026, 12, 29)

previous_date = batch_date - timedelta(days=1)
next_date = batch_date + timedelta(days=1)
backfill_date = batch_date - timedelta(days=7)

start_time = datetime(2026, 12, 29, 10, 0, 0)
end_time = datetime(2026, 12, 29, 10, 45, 30)

duration = end_time - start_time

print("Previous date:", previous_date.date())
print("Next date:", next_date.date())
print("Backfill date:", backfill_date.date())
print("Pipeline duration:", duration)
print("Duration in seconds:", duration.total_seconds())

# 6. Timezone Conversion

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

india_time = datetime(
    2026, 12, 29, 15, 30, 0,
    tzinfo=ZoneInfo("Asia/Kolkata")
)

utc_time = india_time.astimezone(timezone.utc)

print("India time:", india_time)
print("UTC time:", utc_time)
print("UTC timezone:", utc_time.tzinfo)

# 7. Incremental Load Watermark

from datetime import datetime

last_watermark = datetime(2026, 12, 28, 10, 0)
current_watermark = datetime(2026, 12, 29, 10, 0)

source_records = [
    {"id": 101, "updated_at": "2026-12-28 09:00:00"},
    {"id": 102, "updated_at": "2026-12-28 12:00:00"},
    {"id": 103, "updated_at": "2026-12-29 09:00:00"},
    {"id": 104, "updated_at": "2026-12-29 11:00:00"}
]

incremental_records = []

for record in source_records:

    updated_at = datetime.strptime(
        record["updated_at"],
        "%Y-%m-%d %H:%M:%S"
    )

    if last_watermark < updated_at <= current_watermark:
        incremental_records.append(record["id"])

print("Last watermark:", last_watermark)
print("Current watermark:", current_watermark)
print("Incremental IDs:", incremental_records)
print("Total incremental records:", len(incremental_records))

# 8. Incremental Load Validation

from datetime import datetime, timezone

last_watermark = datetime(
    2026, 12, 28, 10, 0, tzinfo=timezone.utc
)

current_watermark = datetime(
    2026, 12, 29, 10, 0, tzinfo=timezone.utc
)

records = [
    {"id": 101, "updated_at": "2026-12-28T15:30:00+05:30"},
    {"id": 102, "updated_at": "2026-12-28T18:00:00+05:30"},
    {"id": 103, "updated_at": "2026-12-29T15:30:00+05:30"},
    {"id": 104, "updated_at": "2026-12-29T10:01:00+00:00"},
    {"id": 105, "updated_at": "2026-02-31T10:00:00+00:00"}
]

incremental_ids = []
rejected_ids = []

for record in records:

    try:
        updated_at = datetime.fromisoformat(record["updated_at"])

        if updated_at.tzinfo is None:
            raise ValueError("Timezone missing")

        updated_at_utc = updated_at.astimezone(timezone.utc)

        if last_watermark < updated_at_utc <= current_watermark:
            incremental_ids.append(record["id"])

    except ValueError:
        rejected_ids.append(record["id"])

folder_path = current_watermark.strftime(
    "bronze/customers/%Y/%m/%d/"
)

print("Incremental IDs:", incremental_ids)
print("Rejected IDs:", rejected_ids)
print("Incremental count:", len(incremental_ids))
print("Destination:", folder_path)

if rejected_ids:
    print("Batch status: BLOCKED")
    print("Watermark unchanged:", last_watermark)
else:
    print("Batch status: READY FOR LOADING")
    
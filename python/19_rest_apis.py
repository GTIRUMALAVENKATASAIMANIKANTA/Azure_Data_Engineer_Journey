# 1. GET Request

import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url, timeout=30)

response.raise_for_status()

data = response.json()

print("Status code:", response.status_code)
print("Post ID:", data["id"])
print("User ID:", data["userId"])
print("Data type:", type(data))

# 2. Fetch Multiple Records

import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url, timeout=30)
response.raise_for_status()

records = response.json()

print("Status code:", response.status_code)
print("Total records:", len(records))
print("Data type:", type(records))

for record in records[:3]:
    print("Post ID:", record["id"],
          "| User ID:", record["userId"])

# 3. Query Parameters

import requests

url = "https://jsonplaceholder.typicode.com/posts"

parameters = {
    "userId": 2
}

response = requests.get(url, params=parameters, timeout=30)
response.raise_for_status()

records = response.json()

print("Request URL:", response.url)
print("Total records:", len(records))

for record in records[:3]:
    print("Post ID:", record["id"],
          "| User ID:", record["userId"])

print("Filter validation:",
      all(record["userId"] == 2 for record in records))

# 4. HTTP Error Handling

import requests

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/99999"
]

for url in urls:

    try:
        response = requests.get(url, timeout=30)

        print("Status code:", response.status_code)

        response.raise_for_status()

        print("Data received successfully")

    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e.response.status_code)

    except requests.exceptions.RequestException:
        print("Connection or request error")

    print("--------------------")

# 5. API Headers

import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

headers = {
    "Accept": "application/json"
}

response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

print("Status code:", response.status_code)
print("Requested format:", headers["Accept"])
print("JSON response:",
      "application/json" in response.headers.get("Content-Type", ""))

# 6. API Pagination

import requests

url = "https://jsonplaceholder.typicode.com/posts"

page_size = 4
all_records = []
seen_ids = set()

for offset in range(0, 40, page_size):

    parameters = {
        "userId": 2,
        "_start": offset,
        "_limit": page_size
    }

    response = requests.get(url, params=parameters, timeout=30)
    response.raise_for_status()

    records = response.json()

    if len(records) > page_size:
        raise ValueError("API pagination limit not respected")

    for record in records:
        if record["id"] in seen_ids:
            raise ValueError("Duplicate record received")

        seen_ids.add(record["id"])
        all_records.append(record)

    print("Offset:", offset, "| Records received:", len(records))

    if len(records) < page_size:
        break

else:
    raise RuntimeError("Pagination limit reached")

print("Total fetched records:", len(all_records))

# 7. API Retry Configuration

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

retry_config = Retry(
    total=2,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

with requests.Session() as session:

    session.mount(
        "https://",
        HTTPAdapter(max_retries=retry_config)
    )

    response = session.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=(5, 30)
    )

    response.raise_for_status()

    print("Status code:", response.status_code)
    print("Post ID:", response.json()["id"])
    print("Retries used:", len(response.raw.retries.history))

# 8. POST Request

import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "RetailOps360 Batch Report",
    "body": "Customer ingestion completed",
    "userId": 1
}

response = requests.post(url, json=payload, timeout=30)
response.raise_for_status()

data = response.json()

print("Status code:", response.status_code)
print("Response ID:", data["id"])
print("Title:", data["title"])

# 9. REST API ETL Pipeline

import requests
import json
from pathlib import Path
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

folder = Path("logs/p20_practice")
folder.mkdir(parents=True, exist_ok=True)

url = "https://jsonplaceholder.typicode.com/posts"

all_records = []

retry_config = Retry(
    total=2,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

# Extract

with requests.Session() as session:

    session.mount("https://", HTTPAdapter(max_retries=retry_config))

    for offset in range(0, 40, 4):

        response = session.get(
            url,
            params={
                "userId": 2,
                "_start": offset,
                "_limit": 4
            },
            timeout=(5, 30)
        )

        response.raise_for_status()

        records = response.json()

        if not isinstance(records, list) or len(records) > 4:
            raise ValueError("Unexpected API response")

        all_records.extend(records)

        if len(records) < 4:
            break

    else:
        raise RuntimeError("Pagination limit exceeded")

# Transform and validate

valid_records = []
rejected_records = []
seen_ids = set()

for record in all_records:

    post_id = record.get("id")

    if type(post_id) is not int or record.get("userId") != 2:
        rejected_records.append(record)

    elif post_id in seen_ids:
        rejected_records.append(record)

    else:
        seen_ids.add(post_id)
        valid_records.append(record)

# Load

with open(folder / "raw_posts.json", "w", encoding="utf-8") as file:
    json.dump(all_records, file, indent=4)

with open(folder / "valid_posts.json", "w", encoding="utf-8") as file:
    json.dump(valid_records, file, indent=4)

with open(folder / "rejected_posts.json", "w", encoding="utf-8") as file:
    json.dump(rejected_records, file, indent=4)

# Reconciliation

print("Source records:", len(all_records))
print("Valid records:", len(valid_records))
print("Rejected records:", len(rejected_records))

print("Count reconciliation:",
      len(all_records) == len(valid_records) + len(rejected_records))

print("Expected IDs matched:", seen_ids == set(range(11, 21)))

print("Output folder:", folder)

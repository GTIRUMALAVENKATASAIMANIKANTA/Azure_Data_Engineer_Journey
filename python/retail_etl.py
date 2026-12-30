import pandas as pd
import json
from pathlib import Path


def create_sources(base_folder):

    raw_folder = base_folder / "raw"
    raw_folder.mkdir(parents=True, exist_ok=True)

    customers = pd.DataFrame({
        "customer_id": [101, 102, 103],
        "name": [" Ravi ", "SURESH", "Kiran"],
        "city": ["hyderabad", "CHENNAI", "vijayawada"]
    })

    orders = [
        {"order_id": 501, "customer_id": 101, "amount": "1500", "quantity": 2, "order_date": "2026-12-30"},
        {"order_id": 502, "customer_id": 102, "amount": "2500", "quantity": 1, "order_date": "2026-12-30"},
        {"order_id": 503, "customer_id": 101, "amount": "N/A", "quantity": 1, "order_date": "2026-12-30"},
        {"order_id": 504, "customer_id": 103, "amount": "3000", "quantity": 1, "order_date": "2026-02-30"},
        {"order_id": 505, "customer_id": 104, "amount": "1000", "quantity": 2, "order_date": "2026-12-30"},
        {"order_id": 506, "customer_id": 103, "amount": "4000", "quantity": 1, "order_date": "2026-12-30"},
        {"order_id": 506, "customer_id": 103, "amount": "4200", "quantity": 1, "order_date": "2026-12-30"},
        {"order_id": 507, "customer_id": 103, "amount": "2000", "quantity": 3, "order_date": "2026-12-30"}
    ]

    customer_file = raw_folder / "customers.csv"
    order_file = raw_folder / "orders.json"

    customers.to_csv(customer_file, index=False)

    with open(order_file, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=4)

    print("Source customers:", len(customers))
    print("Source orders:", len(orders))

    return customer_file, order_file

def extract_sources(customer_file, order_file):

    customers = pd.read_csv(customer_file)

    with open(order_file, "r", encoding="utf-8") as file:
        orders = pd.DataFrame(json.load(file))

    required_customer_columns = {
        "customer_id", "name", "city"
    }

    required_order_columns = {
        "order_id", "customer_id",
        "amount", "quantity", "order_date"
    }

    missing_customer_columns = (
        required_customer_columns - set(customers.columns)
    )

    missing_order_columns = (
        required_order_columns - set(orders.columns)
    )

    if missing_customer_columns or missing_order_columns:
        raise ValueError("Source schema validation failed")

    print("Customer columns:", customers.columns.tolist())
    print("Order columns:", orders.columns.tolist())
    print("Required columns validation: PASSED")

    return customers, orders

def transform_data(customers, orders):

    customers = customers.copy()
    orders = orders.copy()

    customers["name"] = customers["name"].str.strip().str.title()

    customers["city"] = customers["city"].str.strip().str.upper()

    orders["amount_numeric"] = pd.to_numeric(
        orders["amount"],
        errors="coerce"
    )

    orders["parsed_date"] = pd.to_datetime(
        orders["order_date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    print("Cleaned customers:")
    print(customers)

    print("Transformed orders:")
    print(orders[
        ["order_id", "amount_numeric", "parsed_date"]
    ].to_string(index=False))

    return customers, orders

def validate_orders(orders):

    orders = orders.copy()

    invalid_amount = (
        orders["amount_numeric"].isna() |
        (orders["amount_numeric"] <= 0)
    )

    invalid_date = orders["parsed_date"].isna()

    duplicate_ids = orders.duplicated(
        subset=["order_id"],
        keep=False
    )

    invalid_quantity = (
        orders["quantity"].isna() |
        (orders["quantity"] < 1)
    )

    orders["rejection_reason"] = ""

    orders.loc[invalid_amount, "rejection_reason"] = "Invalid amount"

    orders.loc[invalid_date, "rejection_reason"] = "Invalid date"

    orders.loc[invalid_quantity, "rejection_reason"] = "Invalid quantity"

    orders.loc[duplicate_ids, "rejection_reason"] = "Duplicate order ID"

    rejected_condition = orders["rejection_reason"] != ""

    valid_orders = orders[~rejected_condition].copy()

    rejected_orders = orders[rejected_condition].copy()

    print("Rejected orders:")
    print(rejected_orders[["order_id", "rejection_reason"]])

    print("Valid orders:", len(valid_orders))
    print("Rejected orders:", len(rejected_orders))

    return valid_orders, rejected_orders

def enrich_orders(customers, valid_orders, rejected_orders):

    if customers["customer_id"].isna().any():
        raise ValueError("Missing customer ID in master data")

    merged = pd.merge(
        valid_orders,
        customers,
        on="customer_id",
        how="left",
        validate="many_to_one",
        indicator=True
    )

    matched_condition = merged["_merge"] == "both"

    unmatched_condition = merged["_merge"] == "left_only"

    final_orders = merged[matched_condition].copy()

    final_orders = final_orders.drop(columns=["_merge"])

    unmatched_orders = merged.loc[
        unmatched_condition,
        valid_orders.columns
    ].copy()

    unmatched_orders["rejection_reason"] = "Customer not found"

    all_rejected = pd.concat(
        [rejected_orders, unmatched_orders],
        ignore_index=True
    )

    print("Final valid orders:")
    print(final_orders[["order_id", "customer_id", "name", "city"]])

    print("Final valid count:", len(final_orders))
    print("Final rejected count:", len(all_rejected))

    return final_orders, all_rejected

def load_results(base_folder, source_orders,
                 final_orders, rejected_orders):

    from collections import Counter

    output_folder = base_folder / "staging"
    output_folder.mkdir(parents=True, exist_ok=True)

    valid_file = output_folder / "valid_orders.parquet"
    rejected_file = output_folder / "rejected_orders.csv"

    output_df = final_orders[[
        "order_id", "customer_id", "name", "city",
        "amount_numeric", "quantity", "parsed_date"
    ]].reset_index(drop=True)

    output_df.to_parquet(
        valid_file,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

    rejected_orders.to_csv(rejected_file, index=False)

    # Read back
    target = pd.read_parquet(valid_file)
    rejected_target = pd.read_csv(rejected_file)

    count_match = (
        len(source_orders) ==
        len(target) + len(rejected_target)
    )

    source_ids = Counter(source_orders["order_id"])

    output_ids = (
        Counter(target["order_id"]) +
        Counter(rejected_target["order_id"])
    )

    ids_match = source_ids == output_ids

    data_match = output_df.equals(target)

    if not (count_match and ids_match and data_match):
        raise ValueError("Output reconciliation failed")

    summary = {
        "source_records": len(source_orders),
        "valid_records": len(target),
        "rejected_records": len(rejected_target),
        "total_valid_amount": float(target["amount_numeric"].sum()),
        "count_match": count_match,
        "ids_match": ids_match,
        "data_match": data_match
    }

    print("ETL summary:", summary)

    return summary

def run_pipeline(base_folder, customer_file, order_file):

    import logging

    logger = logging.getLogger("retailops_etl")

    audit_file = base_folder / "audit_summary.json"

    try:
        logger.info("ETL pipeline started")

        customers, orders = extract_sources(
            customer_file, order_file
        )

        customers, orders = transform_data(customers, orders)

        valid, rejected = validate_orders(orders)

        final, rejected = enrich_orders(
            customers, valid, rejected
        )

        summary = load_results(
            base_folder, orders, final, rejected
        )

        summary["pipeline_status"] = "STAGING_COMPLETED"

        if summary["rejected_records"] > 0:
            summary["quality_gate"] = "BLOCKED"
            logger.warning("Production publishing blocked")
        else:
            summary["quality_gate"] = "PASSED"

        with open(audit_file, "w", encoding="utf-8") as file:
            json.dump(summary, file, indent=4)

        logger.info("Local staging completed")

        return summary

    except Exception:
        logger.exception("ETL execution failed")

        with open(audit_file, "w", encoding="utf-8") as file:
            json.dump({
                "pipeline_status": "FAILED",
                "quality_gate": "BLOCKED"
            }, file, indent=4)

        raise
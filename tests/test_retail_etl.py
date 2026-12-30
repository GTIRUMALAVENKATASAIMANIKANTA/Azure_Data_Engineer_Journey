import json
import pandas as pd
import pytest

from python.retail_etl import create_sources, run_pipeline


def test_etl_mixed_batch(tmp_path):

    customers, orders = create_sources(tmp_path)

    summary = run_pipeline(tmp_path, customers, orders)

    assert summary["source_records"] == 8
    assert summary["valid_records"] == 3
    assert summary["rejected_records"] == 5
    assert summary["total_valid_amount"] == 6000
    assert summary["count_match"]
    assert summary["ids_match"]
    assert summary["data_match"]
    assert summary["quality_gate"] == "BLOCKED"

    target = pd.read_parquet(
        tmp_path / "staging/valid_orders.parquet"
    )

    assert sorted(target["order_id"].tolist()) == [501, 502, 507]

    audit = json.loads(
        (tmp_path / "audit_summary.json").read_text()
    )

    assert audit == summary


def test_etl_clean_batch(tmp_path):

    customers, orders = create_sources(tmp_path)

    records = json.loads(orders.read_text())

    clean_orders = [
        row for row in records
        if row["order_id"] in [501, 502, 507]
    ]

    orders.write_text(json.dumps(clean_orders))

    summary = run_pipeline(tmp_path, customers, orders)

    assert summary["valid_records"] == 3
    assert summary["rejected_records"] == 0
    assert summary["quality_gate"] == "PASSED"


def test_etl_missing_schema(tmp_path):

    customers, orders = create_sources(tmp_path)

    df = pd.read_csv(customers)
    df = df.drop(columns=["city"])
    df.to_csv(customers, index=False)

    with pytest.raises(ValueError):
        run_pipeline(tmp_path, customers, orders)

    audit = json.loads(
        (tmp_path / "audit_summary.json").read_text()
    )

    assert audit["pipeline_status"] == "FAILED"


def test_etl_rerun(tmp_path):

    customers, orders = create_sources(tmp_path)

    first_summary = run_pipeline(tmp_path, customers, orders)

    second_summary = run_pipeline(tmp_path, customers, orders)

    assert first_summary == second_summary

    target = pd.read_parquet(
        tmp_path / "staging/valid_orders.parquet"
    )

    assert len(target) == 3
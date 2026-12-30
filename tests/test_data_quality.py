import pytest

from python.quality_utils import calculate_valid_records


def test_normal_records():
    assert calculate_valid_records(10000, 500) == 9500


def test_empty_source():
    assert calculate_valid_records(0, 0) == 0


def test_no_rejections():
    assert calculate_valid_records(10000, 0) == 10000


def test_all_rejected():
    assert calculate_valid_records(500, 500) == 0


def test_invalid_records():
    with pytest.raises(ValueError):
        calculate_valid_records(10000, 15000)

import pandas as pd

from python.quality_utils import reconcile_order_ids


def test_csv_integration(tmp_path):

    source = pd.DataFrame({
        "order_id": [501, 502, 503],
        "amount": [1500, -500, 2500]
    })

    source_file = tmp_path / "source.csv"
    target_file = tmp_path / "target.csv"

    source.to_csv(source_file, index=False)

    df = pd.read_csv(source_file)

    valid_df = df[df["amount"] > 0]

    valid_df.to_csv(target_file, index=False)

    target = pd.read_csv(target_file)

    assert len(target) == calculate_valid_records(3, 1)
    assert reconcile_order_ids([501, 503], target["order_id"].tolist())


def test_regression_id_mismatch():

    source_ids = [501, 502, 503]
    target_ids = [501, 502, 504]

    assert reconcile_order_ids(source_ids, target_ids) is False
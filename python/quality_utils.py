def calculate_valid_records(total, rejected):

    if total < 0 or rejected < 0 or rejected > total:
        raise ValueError("Invalid record counts")

    return total - rejected

def reconcile_order_ids(source_ids, target_ids):

    source_unique = set(source_ids)
    target_unique = set(target_ids)

    return (
        len(source_ids) == len(target_ids)
        and len(source_ids) == len(source_unique)
        and len(target_ids) == len(target_unique)
        and source_unique == target_unique
    )
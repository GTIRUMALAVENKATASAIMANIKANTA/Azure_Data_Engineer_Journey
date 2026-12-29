# 15.3 Reusable validation utilities

def validate_record_count(record_count):
    return type(record_count) is int and record_count > 0


def reconcile_counts(source_count, target_count):
    return source_count - target_count

# 15.5

if __name__ == "__main__":
    print("Running validation module directly")
    print("Test result:", validate_record_count(25000))

    
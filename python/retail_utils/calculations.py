def calculate_successful(total, failed):
    return total - failed


def calculate_failure_rate(total, failed):
    if total == 0:
        return None

    return (failed / total) * 100


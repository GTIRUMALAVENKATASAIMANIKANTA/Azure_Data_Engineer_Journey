import logging
import sys
from pathlib import Path

from retail_etl import create_sources, run_pipeline


def main():

    base_folder = Path("logs/p25_practice")
    base_folder.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(
                base_folder / "etl.log",
                mode="w",
                encoding="utf-8"
            ),
            logging.StreamHandler(sys.stdout)
        ],
        force=True
    )

    customer_file, order_file = create_sources(base_folder)

    summary = run_pipeline(
        base_folder, customer_file, order_file
    )

    print("Pipeline status:", summary["pipeline_status"])
    print("Quality gate:", summary["quality_gate"])


if __name__ == "__main__":
    main()
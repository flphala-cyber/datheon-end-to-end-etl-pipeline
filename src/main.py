
import logging

from scraper import scrape_books
from transformer import transform_books
from database_loader import load_books


def run_pipeline(max_pages: int = 3) -> None:
    """Execute the complete end-to-end ETL pipeline."""

    logging.info("Starting ETL pipeline...")

    # 1. Extract
    raw_books = scrape_books(max_pages=max_pages)
    logging.info("Extracted %s records.", len(raw_books))

    # 2. Transform
    clean_books = transform_books(raw_books)
    logging.info("Transformed %s records.", len(clean_books))

    # 3. Load
    loaded_records = load_books(clean_books)
    logging.info("Processed %s records for database loading.", loaded_records)

    logging.info("ETL pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline(max_pages=3)

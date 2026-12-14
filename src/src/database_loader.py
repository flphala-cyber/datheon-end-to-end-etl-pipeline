
import logging
import sqlite3
from pathlib import Path

import pandas as pd


def load_books(
    df: pd.DataFrame,
    database_path: str = "data/etl_warehouse.db"
) -> int:
    """Load transformed books into SQLite using UPSERT."""

    if df.empty:
        logging.warning("No records available for database loading.")
        return 0

    db_path = Path(database_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    create_table_sql = """
    CREATE TABLE IF NOT EXISTS books (
        product_id TEXT PRIMARY KEY,
        product_url TEXT NOT NULL,
        title TEXT NOT NULL,
        price REAL NOT NULL,
        rating INTEGER NOT NULL,
        source_page INTEGER NOT NULL
    );
    """

    upsert_sql = """
    INSERT INTO books (
        product_id,
        product_url,
        title,
        price,
        rating,
        source_page
    )
    VALUES (?, ?, ?, ?, ?, ?)
    ON CONFLICT(product_id) DO UPDATE SET
        product_url = excluded.product_url,
        title = excluded.title,
        price = excluded.price,
        rating = excluded.rating,
        source_page = excluded.source_page;
    """

    records = [
        (
            row.product_id,
            row.product_url,
            row.title,
            float(row.price),
            int(row.rating),
            int(row.source_page)
        )
        for row in df.itertuples(index=False)
    ]

    with sqlite3.connect(db_path) as connection:
        connection.execute(create_table_sql)
        connection.executemany(upsert_sql, records)

    logging.info("Database load completed: %s records processed.", len(records))

    return len(records)

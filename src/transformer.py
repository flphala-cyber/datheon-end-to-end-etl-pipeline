
import logging
import pandas as pd

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def transform_books(books: list[dict]) -> pd.DataFrame:
    """Clean, standardise and validate scraped book records."""

    if not books:
        logging.warning("No records received for transformation.")
        return pd.DataFrame()

    df = pd.DataFrame(books)

    required_columns = [
        "product_id",
        "product_url",
        "title",
        "price",
        "rating",
        "source_page"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Clean text fields
    for column in ["product_id", "product_url", "title"]:
        df[column] = df[column].astype("string").str.strip()

    # Convert prices such as £51.77 into numeric values
    df["price"] = (
        df["price"]
        .astype(str)
        .str.replace("£", "", regex=False)
        .str.replace("Â", "", regex=False)
        .str.strip()
    )

    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Convert ratings into numeric values
    df["rating"] = df["rating"].map(RATING_MAP)

    # Convert source page into an integer
    df["source_page"] = pd.to_numeric(
        df["source_page"],
        errors="coerce"
    )

    # Remove invalid records
    df = df.dropna(
        subset=[
            "product_id",
            "product_url",
            "title",
            "price",
            "rating",
            "source_page"
        ]
    )

    # Remove duplicate products
    df = df.drop_duplicates(
        subset=["product_id"],
        keep="last"
    )

    df["source_page"] = df["source_page"].astype(int)
    df["rating"] = df["rating"].astype(int)

    df = df.reset_index(drop=True)

    logging.info("Records after transformation: %s", len(df))

    return df

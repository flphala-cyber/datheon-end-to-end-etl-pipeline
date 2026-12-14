
import pandas as pd
import pytest

from src.transformer import transform_books


@pytest.fixture
def sample_books():
    return [
        {
            "product_id": "book-001",
            "product_url": "https://example.com/book-001",
            "title": "  Test Book One  ",
            "price": "£25.99",
            "rating": "Five",
            "source_page": 1
        },
        {
            "product_id": "book-002",
            "product_url": "https://example.com/book-002",
            "title": "Test Book Two",
            "price": "£10.50",
            "rating": "Three",
            "source_page": 1
        }
    ]


def test_transforms_book_records(sample_books):
    result = transform_books(sample_books)

    assert len(result) == 2
    assert result.loc[0, "title"] == "Test Book One"
    assert result.loc[0, "price"] == pytest.approx(25.99)
    assert result.loc[0, "rating"] == 5


def test_removes_duplicate_products(sample_books):
    duplicate = sample_books + [sample_books[0]]

    result = transform_books(duplicate)

    assert len(result) == 2
    assert result["product_id"].is_unique


def test_empty_input_returns_empty_dataframe():
    result = transform_books([])

    assert isinstance(result, pd.DataFrame)
    assert result.empty

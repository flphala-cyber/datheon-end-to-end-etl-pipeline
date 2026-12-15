
from unittest.mock import Mock, patch

from src.scraper import scrape_books


SAMPLE_HTML = """
<article class="product_pod">
    <p class="star-rating Five"></p>
    <h3>
        <a href="../../../test-book_1000/index.html"
           title="Test Book">Test Book</a>
    </h3>
    <div class="product_price">
        <p class="price_color">£25.99</p>
    </div>
</article>
"""


@patch("src.scraper.time.sleep")
@patch("src.scraper.requests.Session")
def test_scrapes_book_records(mock_session, mock_sleep):
    response = Mock()
    response.text = SAMPLE_HTML
    response.raise_for_status.return_value = None

    mock_session.return_value.get.return_value = response

    books = scrape_books(max_pages=1)

    assert len(books) == 1
    assert books[0]["title"] == "Test Book"
    assert books[0]["price"] == "£25.99"
    assert books[0]["rating"] == "Five"
    assert books[0]["source_page"] == 1
    assert books[0]["product_id"] == books[0]["product_url"]
    assert books[0]["product_url"].endswith(
        "/test-book_1000/index.html"
    )

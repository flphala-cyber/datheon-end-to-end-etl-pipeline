
import logging
import time
from typing import Any
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def scrape_books(max_pages: int = 3) -> list[dict[str, Any]]:
    """Extract book records with unique product identifiers."""

    books = []
    session = requests.Session()

    for page in range(1, max_pages + 1):
        url = BASE_URL.format(page)

        try:
            response = session.get(url, timeout=20)
            response.raise_for_status()
        except requests.RequestException as error:
            logging.error("Page %s failed: %s", page, error)
            raise

        soup = BeautifulSoup(response.text, "html.parser")
        articles = soup.select("article.product_pod")

        if not articles:
            logging.warning("No books found on page %s", page)
            break

        for article in articles:
            link = article.h3.a

            title = link.get("title", "").strip()
            product_url = urljoin(url, link.get("href", ""))

            price_text = article.select_one(
                ".price_color"
            ).get_text(strip=True)

            rating_class = article.select_one(
                ".star-rating"
            ).get("class", [])

            rating = next(
                (word for word in rating_class if word != "star-rating"),
                None
            )

            books.append({
                "product_id": product_url,
                "product_url": product_url,
                "title": title,
                "price": price_text,
                "rating": rating,
                "source_page": page
            })

        logging.info(
            "Page %s: extracted %s books",
            page,
            len(articles)
        )

        time.sleep(1)

    logging.info("Total books extracted: %s", len(books))

    return books

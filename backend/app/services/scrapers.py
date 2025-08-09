from typing import List

from ..models.product import Product


def get_top_products(platform: str, category: str) -> List[Product]:
    """Return top products for a platform/category.

    This is a placeholder interface. Real scraping implementation will be added
    in subsequent tasks using HTTP clients and parsers while respecting
    robots.txt and site policies.
    """
    raise NotImplementedError("Scraper implementation is not yet provided")



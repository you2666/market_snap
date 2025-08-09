from typing import Dict, List

from .celery_app import celery_app
from ..config import get_products_file_path
from ..models.product import Product
from ..services.scrapers import get_top_products
from ..services.storage import upsert_product


@celery_app.task(name="scrape_top_products")
def scrape_top_products(platform: str, category: str) -> Dict[str, int]:
    """Scrape top products and persist them. Returns counts.

    Returns
    -------
    dict: {"total": N, "inserted_or_updated": N}
    """
    products: List[Product] = get_top_products(platform=platform, category=category)
    file_path = get_products_file_path()

    count = 0
    for item in products:
        # Ensure instance type
        product = item if isinstance(item, Product) else Product(**item)  # type: ignore[arg-type]
        upsert_product(file_path, product)
        count += 1

    return {"total": count, "inserted_or_updated": count}



import importlib
import json
import os
from pathlib import Path

import pytest


def _setup_env(products_file: Path):
    os.environ["PRODUCTS_FILE"] = str(products_file)
    os.environ["CELERY_TASK_ALWAYS_EAGER"] = "1"


@pytest.fixture()
def sample_products():
    return [
        {
            "id": "p1",
            "name": "A",
            "price": 10.0,
            "features": ["f1"],
            "total_reviews": 5,
        },
        {
            "id": "p2",
            "name": "B",
            "price": 20.0,
            "features": ["f2"],
            "total_reviews": 8,
        },
    ]


def test_scrape_task_persists_products(tmp_path, monkeypatch, sample_products):
    products_file = tmp_path / "products.json"
    _setup_env(products_file)

    # Monkeypatch scraper to return deterministic data
    from backend.app.services import scrapers  # type: ignore

    def fake_get_top_products(platform: str, category: str):
        from backend.app.models.product import Product  # type: ignore

        return [Product(**p) for p in sample_products]

    monkeypatch.setattr(scrapers, "get_top_products", fake_get_top_products)

    # Import task and execute in eager mode
    from backend.app.tasks import scrape  # type: ignore

    importlib.reload(scrape)
    res = scrape.scrape_top_products.delay("coupang", "mask").get()
    assert res["total"] == 2

    # Validate file content
    data = json.loads(products_file.read_text("utf-8"))
    assert len(data) == 2
    assert {row["id"] for row in data} == {"p1", "p2"}



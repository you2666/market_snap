import importlib
import json
from pathlib import Path

from fastapi.testclient import TestClient


def _load_app_with_products_file(file_path: Path):
    import os
    os.environ["PRODUCTS_FILE"] = str(file_path)
    # Import within function to respect fresh env var
    from backend.app import main  # type: ignore

    importlib.reload(main)
    return main.app


def test_get_products_initially_empty(tmp_path):
    products_file = tmp_path / "products.json"
    app = _load_app_with_products_file(products_file)
    client = TestClient(app)

    res = client.get("/api/products")
    assert res.status_code == 200
    assert res.json() == []


def test_post_then_get_products(tmp_path):
    products_file = tmp_path / "products.json"
    app = _load_app_with_products_file(products_file)
    client = TestClient(app)

    new_product = {
        "id": "p1",
        "name": "Sample Product",
        "price": 19.99,
        "features": ["lightweight", "durable"],
        "total_reviews": 42,
    }

    res_post = client.post("/api/products", json=new_product)
    assert res_post.status_code == 200
    body = res_post.json()
    assert isinstance(body, list)
    assert len(body) == 1
    assert body[0]["id"] == "p1"

    # Validate persisted file content
    persisted = json.loads(products_file.read_text("utf-8"))
    assert persisted[0]["id"] == "p1"

    # Upsert (update) same id
    updated = dict(new_product)
    updated["price"] = 29.99
    res_post2 = client.post("/api/products", json=updated)
    assert res_post2.status_code == 200
    body2 = res_post2.json()
    assert len(body2) == 1
    assert body2[0]["price"] == 29.99

    # GET reflects update
    res_get = client.get("/api/products")
    assert res_get.status_code == 200
    assert res_get.json()[0]["price"] == 29.99



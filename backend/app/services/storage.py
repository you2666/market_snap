from __future__ import annotations

import json
import tempfile
from pathlib import Path
from typing import List

from ..models.product import Product


def _ensure_parent_directory(file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)


def load_products(file_path: Path) -> List[Product]:
    """Load products from JSON file. Returns empty list when file is missing/empty.
    """
    if not file_path.exists():
        return []

    try:
        content = file_path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        return [Product(**item) for item in data]
    except Exception:
        # Fail fast to caller; upstream should convert to proper HTTP error
        raise


def save_products(file_path: Path, products: List[Product]) -> None:
    """Persist products to JSON file atomically."""
    _ensure_parent_directory(file_path)
    serialized = [p.model_dump() for p in products]

    # Atomic write: write to temp file then replace
    with tempfile.NamedTemporaryFile("w", delete=False, dir=str(file_path.parent), encoding="utf-8") as tmp:
        json.dump(serialized, tmp, ensure_ascii=False, indent=2)
        tmp_path = Path(tmp.name)

    tmp_path.replace(file_path)


def upsert_product(file_path: Path, new_product: Product) -> List[Product]:
    """Insert or update a product by id, then persist and return full list."""
    products = load_products(file_path)
    replaced = False
    updated: List[Product] = []

    for product in products:
        if product.id == new_product.id:
            updated.append(new_product)
            replaced = True
        else:
            updated.append(product)

    if not replaced:
        updated.append(new_product)

    save_products(file_path, updated)
    return updated



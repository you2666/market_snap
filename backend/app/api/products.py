from typing import List

from fastapi import APIRouter, HTTPException

from ..config import get_products_file_path
from ..utils.cache import cache_get_json, cache_set_json
from ..models.product import Product
from ..services.storage import load_products, upsert_product


router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("", response_model=List[Product], responses={500: {"description": "Server Error"}})
async def get_products() -> List[Product]:
    try:
        cache_key = "products:all"
        cached = cache_get_json(cache_key)
        if isinstance(cached, list):
            return [Product(**item) for item in cached]

        products = load_products(get_products_file_path())
        cache_set_json(cache_key, [p.model_dump() for p in products])
        return products
    except Exception:
        raise HTTPException(status_code=500, detail={"code": "PRODUCTS_LOAD_FAILED", "message": "Failed to load products"})


@router.post("", response_model=List[Product], responses={500: {"description": "Server Error"}})
async def create_or_update_product(product: Product) -> List[Product]:
    try:
        products = upsert_product(get_products_file_path(), product)
        # Invalidate cache
        cache_set_json("products:all", [p.model_dump() for p in products])
        return products
    except Exception:
        raise HTTPException(status_code=500, detail={"code": "PRODUCTS_SAVE_FAILED", "message": "Failed to save product"})



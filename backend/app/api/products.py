from typing import List

from fastapi import APIRouter, HTTPException

from ..config import get_products_file_path
from ..models.product import Product
from ..services.storage import load_products, upsert_product


router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("", response_model=List[Product])
async def get_products() -> List[Product]:
    try:
        return load_products(get_products_file_path())
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to load products")


@router.post("", response_model=List[Product])
async def create_or_update_product(product: Product) -> List[Product]:
    try:
        return upsert_product(get_products_file_path(), product)
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to save product")



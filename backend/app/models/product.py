from typing import List

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    name: str
    price: float
    features: List[str] = Field(default_factory=list)
    total_reviews: int = 0


class Product(ProductBase):
    id: str



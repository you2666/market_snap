from typing import Any, Dict, List
import hashlib

from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException

from ..services.nlp import ReviewAnalyzer
from .error_models import ErrorResponse
from ..utils.cache import cache_get_json, cache_set_json


class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, description="Review text to analyze")


class AnalyzeResponse(BaseModel):
    sentiment: Dict[str, Any]
    keywords: List[str]
    summary: str


router = APIRouter(prefix="/api/analyze-review", tags=["analysis"])
analyzer = ReviewAnalyzer()


@router.post("", response_model=AnalyzeResponse, responses={500: {"model": ErrorResponse}})
async def analyze_review(req: AnalyzeRequest) -> AnalyzeResponse:
    try:
        key = "analyze:" + hashlib.sha256(req.text.encode("utf-8")).hexdigest()
        cached = cache_get_json(key)
        if isinstance(cached, dict):
            return AnalyzeResponse(**cached)

        result = analyzer.analyze(req.text)
        cache_set_json(key, result)
        return AnalyzeResponse(**result)  # type: ignore[arg-type]
    except Exception:
        raise HTTPException(status_code=500, detail={"code": "ANALYZE_FAILED", "message": "Failed to analyze review"})



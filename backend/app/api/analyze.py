from typing import Any, Dict, List

from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException

from ..services.nlp import ReviewAnalyzer
from .error_models import ErrorResponse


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
        result = analyzer.analyze(req.text)
        return AnalyzeResponse(**result)  # type: ignore[arg-type]
    except Exception:
        raise HTTPException(status_code=500, detail={"code": "ANALYZE_FAILED", "message": "Failed to analyze review"})



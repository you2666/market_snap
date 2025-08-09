from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class SentimentResult:
    label: str
    score: float


class ReviewAnalyzer:
    """Analyze review text for sentiment, keywords, and summary.

    Uses transformers pipelines when available; otherwise falls back to
    lightweight heuristics to keep the system operational without heavy deps.
    """

    def __init__(self) -> None:
        self._sentiment_pipeline = None
        self._summarization_pipeline = None
        self._attempt_load_transformers()

    def _attempt_load_transformers(self) -> None:
        try:
            from transformers import pipeline  # type: ignore

            # Lazy-load small default pipelines; actual models can be tuned later
            self._sentiment_pipeline = pipeline("sentiment-analysis")
            # Summarization models typically require longer downloads; keep lazy
            self._summarization_pipeline = pipeline("summarization")
        except Exception:
            # Transformers/torch not installed or model download blocked.
            self._sentiment_pipeline = None
            self._summarization_pipeline = None

    def analyze_sentiment(self, text: str) -> SentimentResult:
        if not text.strip():
            return SentimentResult(label="NEUTRAL", score=0.0)

        if self._sentiment_pipeline is not None:
            try:
                result = self._sentiment_pipeline(text[:2000])[0]  # limit length
                label = str(result.get("label", "NEUTRAL")).upper()
                score = float(result.get("score", 0.0))
                return SentimentResult(label=label, score=score)
            except Exception:
                # Fall back to heuristic
                pass

        # Heuristic fallback: very simple lexicon count
        positive_words = {"good", "great", "love", "excellent", "amazing", "best", "satisfied"}
        negative_words = {"bad", "poor", "hate", "terrible", "awful", "worst", "disappointed"}

        tokens = [t.strip(".,!?;:").lower() for t in text.split()]
        pos = sum(1 for t in tokens if t in positive_words)
        neg = sum(1 for t in tokens if t in negative_words)

        if pos > neg:
            return SentimentResult(label="POSITIVE", score=min(1.0, 0.5 + (pos - neg) * 0.1))
        if neg > pos:
            return SentimentResult(label="NEGATIVE", score=min(1.0, 0.5 + (neg - pos) * 0.1))
        return SentimentResult(label="NEUTRAL", score=0.5)

    def extract_keywords(self, text: str, max_keywords: int = 8) -> List[str]:
        if not text.strip():
            return []
        # Very simple frequency-based keyword extraction as fallback
        import re
        from collections import Counter

        tokens = [t.lower() for t in re.findall(r"[A-Za-z가-힣0-9]+", text)]
        stop = {"the", "is", "are", "and", "a", "an", "it", "to", "i", "you", "of", "in", "on", "for"}
        candidates = [t for t in tokens if t not in stop and len(t) > 2]
        freq = Counter(candidates)
        return [w for w, _ in freq.most_common(max_keywords)]

    def summarize(self, text: str, max_length: int = 60) -> str:
        if not text.strip():
            return ""
        if self._summarization_pipeline is not None:
            try:
                summary = self._summarization_pipeline(text[:2000], max_length=max_length, min_length=max(10, max_length // 3), do_sample=False)
                return str(summary[0]["summary_text"]).strip()
            except Exception:
                pass
        # Fallback: return first sentence up to approximately max_length
        import re

        sentences = re.split(r"(?<=[.!?])\s+", text.strip())
        if not sentences:
            return text[:max_length]
        first = sentences[0]
        return first if len(first) <= max_length else first[: max_length - 1] + "…"

    def analyze(self, text: str) -> Dict[str, object]:
        sentiment = self.analyze_sentiment(text)
        keywords = self.extract_keywords(text)
        summary = self.summarize(text)
        return {
            "sentiment": {"label": sentiment.label, "score": sentiment.score},
            "keywords": keywords,
            "summary": summary,
        }



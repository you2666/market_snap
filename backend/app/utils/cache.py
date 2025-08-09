from __future__ import annotations

import json
import os
from typing import Any, Optional


try:
    import redis
except Exception:  # pragma: no cover - optional dependency handling
    redis = None  # type: ignore


DEFAULT_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", str(6 * 60 * 60)))  # 6 hours


def get_redis_client() -> Optional["redis.Redis"]:
    url = os.getenv("REDIS_URL") or os.getenv("CACHE_REDIS_URL")
    if not url or redis is None:  # redis lib not installed or URL not provided
        return None
    try:
        return redis.from_url(url)  # type: ignore[attr-defined]
    except Exception:
        return None


def cache_get_json(key: str) -> Optional[Any]:
    client = get_redis_client()
    if client is None:
        return None
    try:
        raw = client.get(key)
        if not raw:
            return None
        return json.loads(raw)
    except Exception:
        return None


def cache_set_json(key: str, value: Any, ttl_seconds: Optional[int] = None) -> None:
    client = get_redis_client()
    if client is None:
        return
    try:
        payload = json.dumps(value, ensure_ascii=False)
        client.setex(key, ttl_seconds or DEFAULT_TTL_SECONDS, payload)
    except Exception:
        return



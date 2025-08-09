from fastapi.testclient import TestClient


def _client():
    from backend.app.main import app  # type: ignore

    return TestClient(app)


def test_analyze_review_basic():
    client = _client()
    res = client.post("/api/analyze-review", json={"text": "I love this product. It is excellent and amazing!"})
    assert res.status_code == 200
    body = res.json()
    assert "sentiment" in body and "keywords" in body and "summary" in body
    assert body["sentiment"]["label"] in {"POSITIVE", "NEGATIVE", "NEUTRAL"}
    assert isinstance(body["keywords"], list)
    assert isinstance(body["summary"], str)


def test_analyze_review_validation():
    client = _client()
    res = client.post("/api/analyze-review", json={"text": ""})
    assert res.status_code == 422



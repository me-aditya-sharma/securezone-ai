"""
Owner: Siddid / Palak.
Run: pytest backend/tests/test_health.py
Requires a running Postgres instance matching DATABASE_URL in .env.
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"

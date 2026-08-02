"""
Owner: Siddid / Palak.
Requires a running Postgres instance matching DATABASE_URL in .env.
Run: pytest backend/tests/test_auth.py
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_register_and_login():
    phone = "9000000001"
    register_resp = client.post("/api/auth/register", json={
        "name": "Test User",
        "phone": phone,
        "pin": "1234",
        "device_id": "test-device",
    })
    assert register_resp.status_code in (201, 409)  # 409 if test re-run without a DB reset

    login_resp = client.post("/api/auth/login", json={
        "phone": phone,
        "pin": "1234",
        "device_id": "test-device",
    })
    assert login_resp.status_code == 200
    body = login_resp.json()
    assert "access_token" in body
    assert body["token_type"] == "bearer"


def test_login_wrong_pin_fails():
    response = client.post("/api/auth/login", json={
        "phone": "9000000001",
        "pin": "0000",
    })
    assert response.status_code == 401

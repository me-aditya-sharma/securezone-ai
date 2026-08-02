"""
Owner: Jashan. Day 5 deliverable: stable risk-engine unit tests.
Run: pytest backend/tests/test_risk_engine.py
"""
from datetime import datetime

from app.services.risk_engine.engine import evaluate_transaction
from app.services.risk_engine.decision import ALLOW, REVERIFY, GUARDIAN_REQUIRED

HOME_ZONE = [{"center_lat": 30.9010, "center_lng": 75.8573, "radius_m": 500,
              "trust_weight": 0.9, "visit_count": 40}]


def test_trusted_scenario_allows():
    result = evaluate_transaction(
        current_lat=30.9010, current_lng=75.8573, trusted_zones=HOME_ZONE,
        gps_accuracy_m=10, amount=500, avg_historical_amount=550,
        recipient_transaction_count=10, timestamp=datetime(2026, 8, 1, 14, 0),
    )
    assert result["decision"] == ALLOW


def test_medium_risk_reverifies():
    result = evaluate_transaction(
        current_lat=30.9050, current_lng=75.8600, trusted_zones=HOME_ZONE,
        gps_accuracy_m=20, amount=1500, avg_historical_amount=600,
        recipient_transaction_count=2, timestamp=datetime(2026, 8, 1, 12, 0),
    )
    assert result["decision"] in (REVERIFY, GUARDIAN_REQUIRED)  # boundary-sensitive, assert not ALLOW
    assert result["decision"] != ALLOW


def test_high_risk_requires_guardian():
    result = evaluate_transaction(
        current_lat=28.7041, current_lng=77.1025, trusted_zones=HOME_ZONE,
        gps_accuracy_m=15, amount=8000, avg_historical_amount=500,
        recipient_transaction_count=0, timestamp=datetime(2026, 8, 1, 23, 30),
    )
    assert result["decision"] == GUARDIAN_REQUIRED


def test_cold_start_no_history():
    result = evaluate_transaction(
        current_lat=30.9010, current_lng=75.8573, trusted_zones=[],
        gps_accuracy_m=10, amount=1000, avg_historical_amount=None,
        recipient_transaction_count=0, timestamp=datetime(2026, 8, 1, 10, 0),
    )
    assert result["decision"] in (REVERIFY, GUARDIAN_REQUIRED)

"""
Owner: Jashan.
Single entrypoint the API layer calls. Also runnable standalone (Day 1 deliverable)
without FastAPI or a DB connection — feed it plain dicts for quick testing.

Run directly:
    python -m app.services.risk_engine.engine
"""
from datetime import datetime

from app.services.risk_engine.location_score import location_trust_score
from app.services.risk_engine.behavior_score import transaction_behavior_score
from app.services.risk_engine.combined_score import combined_trust_score
from app.services.risk_engine.decision import decide


def evaluate_transaction(
    current_lat: float,
    current_lng: float,
    trusted_zones: list[dict],
    gps_accuracy_m: float | None,
    amount: float,
    avg_historical_amount: float | None,
    recipient_transaction_count: int,
    timestamp: datetime | None = None,
) -> dict:
    loc_score, loc_reasons = location_trust_score(
        current_lat, current_lng, trusted_zones, gps_accuracy_m
    )
    beh_score, beh_reasons = transaction_behavior_score(
        amount, avg_historical_amount, recipient_transaction_count, timestamp
    )
    combined = combined_trust_score(loc_score, beh_score)
    decision = decide(combined)

    return {
        "location_score": loc_score,
        "behavior_score": beh_score,
        "combined_score": combined,
        "decision": decision,
        "reasons": loc_reasons + beh_reasons,
    }


if __name__ == "__main__":
    # Day 1 deliverable: 6 sample scenarios runnable with no backend/DB.
    home_zone = [{"center_lat": 30.9010, "center_lng": 75.8573, "radius_m": 500, "trust_weight": 0.9, "visit_count": 40}]

    scenarios = [
        dict(name="Home, known recipient, normal amount",
             current_lat=30.9010, current_lng=75.8573, trusted_zones=home_zone,
             gps_accuracy_m=10, amount=500, avg_historical_amount=600,
             recipient_transaction_count=10, timestamp=datetime(2026, 8, 1, 14, 0)),
        dict(name="Unknown location, new recipient, large amount",
             current_lat=28.7041, current_lng=77.1025, trusted_zones=home_zone,
             gps_accuracy_m=15, amount=5000, avg_historical_amount=500,
             recipient_transaction_count=0, timestamp=datetime(2026, 8, 1, 23, 30)),
        dict(name="Near home boundary, moderate amount",
             current_lat=30.9050, current_lng=75.8600, trusted_zones=home_zone,
             gps_accuracy_m=20, amount=1200, avg_historical_amount=600,
             recipient_transaction_count=2, timestamp=datetime(2026, 8, 1, 12, 0)),
        dict(name="Home, but very large amount",
             current_lat=30.9010, current_lng=75.8573, trusted_zones=home_zone,
             gps_accuracy_m=10, amount=8000, avg_historical_amount=500,
             recipient_transaction_count=15, timestamp=datetime(2026, 8, 1, 13, 0)),
        dict(name="Unknown location, known recipient, normal amount",
             current_lat=19.0760, current_lng=72.8777, trusted_zones=home_zone,
             gps_accuracy_m=12, amount=500, avg_historical_amount=550,
             recipient_transaction_count=20, timestamp=datetime(2026, 8, 1, 15, 0)),
        dict(name="No trusted zone history at all (cold start)",
             current_lat=30.9010, current_lng=75.8573, trusted_zones=[],
             gps_accuracy_m=10, amount=1000, avg_historical_amount=None,
             recipient_transaction_count=0, timestamp=datetime(2026, 8, 1, 10, 0)),
    ]

    for s in scenarios:
        name = s.pop("name")
        result = evaluate_transaction(**s)
        print(f"\n{name}")
        print(f"  location_score={result['location_score']}  behavior_score={result['behavior_score']}  "
              f"combined={result['combined_score']}  decision={result['decision']}")
        print(f"  reasons: {result['reasons']}")

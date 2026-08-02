"""
Owner: Jashan.
Computes a 0-1 location trust score from a user's known trusted zones.

Inputs it needs from the DB (fetched by the API layer, not here, to keep
this module testable standalone):
  - current lat/lng
  - list of the user's TrustedZone rows
  - GPS accuracy in meters

Returns (score, reasons) so the decision layer and the Flutter UI can both
explain *why* a score came out the way it did.
"""
from app.services.risk_engine.distance import haversine_distance_m


def location_trust_score(
    current_lat: float,
    current_lng: float,
    trusted_zones: list[dict],  # each: {center_lat, center_lng, radius_m, trust_weight, visit_count}
    gps_accuracy_m: float | None = None,
) -> tuple[float, list[str]]:
    reasons: list[str] = []

    if not trusted_zones:
        reasons.append("no trusted zone history yet")
        return 0.1, reasons

    nearest_zone = None
    nearest_distance = float("inf")

    for zone in trusted_zones:
        dist = haversine_distance_m(
            current_lat, current_lng, zone["center_lat"], zone["center_lng"]
        )
        if dist < nearest_distance:
            nearest_distance = dist
            nearest_zone = zone

    if nearest_zone is None:
        reasons.append("unknown location")
        return 0.1, reasons

    if nearest_distance <= nearest_zone["radius_m"]:
        score = min(1.0, 0.5 + nearest_zone["trust_weight"] * 0.5)
        reasons.append(f"inside known zone (visited {nearest_zone.get('visit_count', 0)} times)")
    else:
        # Linear decay outside the zone radius, floors at 0.1
        overflow = nearest_distance - nearest_zone["radius_m"]
        decay = max(0.1, 0.5 - (overflow / 2000))
        score = decay
        reasons.append("unknown location")

    # GPS accuracy penalty — unreliable signal shouldn't get full trust
    if gps_accuracy_m is not None and gps_accuracy_m > 100:
        score *= 0.85
        reasons.append("low GPS accuracy")

    return round(min(max(score, 0.0), 1.0), 3), reasons

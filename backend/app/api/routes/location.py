"""
Owner: Siddid (endpoints) + Raghav (consumes / validates against real GPS behavior).
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.models.location_history import LocationHistory
from app.models.trusted_zone import TrustedZone
from app.schemas.location import LocationUpdateRequest, LocationUpdateResponse, TrustedZoneOut
from app.services.risk_engine.distance import haversine_distance_m

router = APIRouter()


@router.post("/api/location/update", response_model=LocationUpdateResponse)
def update_location(payload: LocationUpdateRequest, db: Session = Depends(get_db)):
    # Always store the raw ping for history
    db.add(LocationHistory(
        user_id=payload.user_id,
        lat=payload.lat,
        lng=payload.lng,
        accuracy_m=payload.accuracy_m,
    ))

    # Check against existing trusted zones (Raghav's clustering logic — simplified version)
    zones = db.query(TrustedZone).filter(TrustedZone.user_id == payload.user_id).all()

    matched_zone = None
    for zone in zones:
        dist = haversine_distance_m(payload.lat, payload.lng, zone.center_lat, zone.center_lng)
        if dist <= zone.radius_m:
            matched_zone = zone
            break

    if matched_zone:
        matched_zone.visit_count += 1
        matched_zone.trust_weight = min(1.0, matched_zone.trust_weight + 0.02)
        db.commit()
        db.refresh(matched_zone)
        return LocationUpdateResponse(
            stored=True, zone_id=matched_zone.id, zone_label=matched_zone.label, is_known_zone=True
        )

    # No matching zone — create a new one with visit_count = 1
    new_zone = TrustedZone(
        user_id=payload.user_id,
        label=None,
        center_lat=payload.lat,
        center_lng=payload.lng,
        radius_m=settings.TRUST_ZONE_RADIUS_M,
        visit_count=1,
        trust_weight=0.1,
    )
    db.add(new_zone)
    db.commit()
    db.refresh(new_zone)

    return LocationUpdateResponse(stored=True, zone_id=new_zone.id, zone_label=None, is_known_zone=False)


@router.get("/api/zones/{user_id}", response_model=list[TrustedZoneOut])
def get_zones(user_id: int, db: Session = Depends(get_db)):
    zones = db.query(TrustedZone).filter(TrustedZone.user_id == user_id).all()
    return zones

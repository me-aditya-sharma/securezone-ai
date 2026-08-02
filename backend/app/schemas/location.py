from datetime import datetime
from pydantic import BaseModel


class LocationUpdateRequest(BaseModel):
    user_id: int
    lat: float
    lng: float
    accuracy_m: float | None = None


class LocationUpdateResponse(BaseModel):
    stored: bool
    zone_id: int | None = None
    zone_label: str | None = None
    is_known_zone: bool


class TrustedZoneOut(BaseModel):
    id: int
    label: str | None
    center_lat: float
    center_lng: float
    radius_m: float
    visit_count: int
    trust_weight: float
    last_visited: datetime | None

    class Config:
        from_attributes = True

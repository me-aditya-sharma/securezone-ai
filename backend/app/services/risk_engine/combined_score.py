"""
Owner: Jashan.
Fuses location + behavior scores into a single combined score.
Weights are configurable via app.core.config.settings, not hardcoded here,
so they're defensible/tunable without a redeploy of this module.
"""
from app.core.config import settings


def combined_trust_score(location_score: float, behavior_score: float) -> float:
    combined = (
        settings.LOCATION_WEIGHT * location_score
        + settings.BEHAVIOR_WEIGHT * behavior_score
    )
    return round(combined, 3)

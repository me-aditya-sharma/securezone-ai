"""
Owner: Jashan.
Final decision gate. Values here MUST match docs/API_CONTRACT.md exactly —
Aditya's and Mannat's Flutter code switch on these exact strings.
"""
from app.core.config import settings

ALLOW = "ALLOW"
REVERIFY = "REVERIFY"
GUARDIAN_REQUIRED = "GUARDIAN_REQUIRED"


def decide(combined_score: float) -> str:
    if combined_score > settings.RISK_ALLOW_THRESHOLD:
        return ALLOW
    if combined_score >= settings.RISK_REVERIFY_THRESHOLD:
        return REVERIFY
    return GUARDIAN_REQUIRED

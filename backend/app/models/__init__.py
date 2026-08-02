"""
Import all models here so Base.metadata is aware of every table
when create_all() or Alembic autogenerate runs.
"""
from app.models.user import User
from app.models.guardian import Guardian
from app.models.trusted_zone import TrustedZone
from app.models.location_history import LocationHistory
from app.models.recipient import Recipient
from app.models.transaction import Transaction
from app.models.guardian_request import GuardianRequest

__all__ = [
    "User",
    "Guardian",
    "TrustedZone",
    "LocationHistory",
    "Recipient",
    "Transaction",
    "GuardianRequest",
]

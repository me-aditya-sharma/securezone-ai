"""
This is the most important contract file in the backend.
Aditya (Flutter security UI) and Mannat (Flutter send-money UI) both consume
TransactionInitiateResponse directly. If you change a field name here,
update docs/API_CONTRACT.md and message the team before merging.
"""
from pydantic import BaseModel


class TransactionInitiateRequest(BaseModel):
    user_id: int
    recipient: str
    amount: float
    lat: float
    lng: float


class TransactionInitiateResponse(BaseModel):
    transaction_id: int
    location_score: float
    behavior_score: float
    combined_score: float
    decision: str  # "ALLOW" | "REVERIFY" | "GUARDIAN_REQUIRED"
    reasons: list[str]
    status: str  # "completed" | "pending_reverify" | "pending_guardian"


class TransactionStatusResponse(BaseModel):
    transaction_id: int
    status: str  # "pending" | "approved" | "denied" | "completed" | "failed"
    decision: str
    combined_score: float

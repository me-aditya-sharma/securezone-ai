from datetime import datetime
from pydantic import BaseModel


class GuardianRespondRequest(BaseModel):
    guardian_request_id: int
    action: str  # "approve" | "deny"


class GuardianRespondResponse(BaseModel):
    guardian_request_id: int
    transaction_id: int
    status: str  # "approved" | "denied"
    responded_at: datetime

"""
Owner: Siddid (endpoint) + Aditya (FCM trigger + Flutter guardian screen consuming this).
Day 4 deliverable — the two-way-blocking piece of the week. Pair-test this live with Aditya.
"""
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.guardian_request import GuardianRequest
from app.models.transaction import Transaction
from app.schemas.guardian import GuardianRespondRequest, GuardianRespondResponse
from app.services.fcm_service import send_guardian_push  # Aditya implements the real send logic

router = APIRouter()


@router.post("/api/guardian/respond", response_model=GuardianRespondResponse)
def guardian_respond(payload: GuardianRespondRequest, db: Session = Depends(get_db)):
    if payload.action not in ("approve", "deny"):
        raise HTTPException(status_code=400, detail="action must be 'approve' or 'deny'")

    gr = db.query(GuardianRequest).filter(GuardianRequest.id == payload.guardian_request_id).first()
    if not gr:
        raise HTTPException(status_code=404, detail="Guardian request not found")

    if gr.status != "pending":
        raise HTTPException(status_code=409, detail=f"Guardian request already {gr.status}")

    gr.status = "approved" if payload.action == "approve" else "denied"
    gr.responded_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(gr)

    txn = db.query(Transaction).filter(Transaction.id == gr.transaction_id).first()
    if txn:
        txn.status = "completed" if gr.status == "approved" else "denied"
        db.commit()

    return GuardianRespondResponse(
        guardian_request_id=gr.id,
        transaction_id=gr.transaction_id,
        status=gr.status,
        responded_at=gr.responded_at,
    )


def trigger_guardian_request(db: Session, transaction_id: int, guardian_id: int) -> GuardianRequest:
    """
    Called internally when a transaction resolves to GUARDIAN_REQUIRED.
    Creates the pending request row and fires the FCM push via Aditya's service.
    """
    gr = GuardianRequest(transaction_id=transaction_id, guardian_id=guardian_id, status="pending")
    db.add(gr)
    db.commit()
    db.refresh(gr)

    send_guardian_push(guardian_id=guardian_id, transaction_id=transaction_id)
    return gr

"""
Owner: Siddid (endpoint) + Jashan (risk engine integration consumed here).
Day 3 deliverable. Day 3 gate must pass on this endpoint before Day 4 starts:
one trusted scenario -> ALLOW, one medium -> REVERIFY, one high-risk -> GUARDIAN_REQUIRED.
"""
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.transaction import Transaction
from app.models.trusted_zone import TrustedZone
from app.models.recipient import Recipient
from app.schemas.transaction import (
    TransactionInitiateRequest,
    TransactionInitiateResponse,
    TransactionStatusResponse,
)
from app.services.risk_engine.engine import evaluate_transaction
from app.services.risk_engine.decision import ALLOW, REVERIFY, GUARDIAN_REQUIRED

router = APIRouter()


@router.post("/api/transaction/initiate", response_model=TransactionInitiateResponse)
def initiate_transaction(payload: TransactionInitiateRequest, db: Session = Depends(get_db)):
    zones = db.query(TrustedZone).filter(TrustedZone.user_id == payload.user_id).all()
    zone_dicts = [
        {
            "center_lat": z.center_lat,
            "center_lng": z.center_lng,
            "radius_m": z.radius_m,
            "trust_weight": z.trust_weight,
            "visit_count": z.visit_count,
        }
        for z in zones
    ]

    avg_amount = (
        db.query(func.avg(Transaction.amount))
        .filter(Transaction.user_id == payload.user_id)
        .scalar()
    )

    recipient = (
        db.query(Recipient)
        .filter(Recipient.user_id == payload.user_id, Recipient.name_ref == payload.recipient)
        .first()
    )
    recipient_count = recipient.transaction_count if recipient else 0

    result = evaluate_transaction(
        current_lat=payload.lat,
        current_lng=payload.lng,
        trusted_zones=zone_dicts,
        gps_accuracy_m=None,
        amount=payload.amount,
        avg_historical_amount=avg_amount,
        recipient_transaction_count=recipient_count,
        timestamp=datetime.now(timezone.utc),
    )

    status_map = {
        ALLOW: "completed",
        REVERIFY: "pending_reverify",
        GUARDIAN_REQUIRED: "pending_guardian",
    }

    txn = Transaction(
        user_id=payload.user_id,
        recipient=payload.recipient,
        amount=payload.amount,
        lat=payload.lat,
        lng=payload.lng,
        location_score=result["location_score"],
        behavior_score=result["behavior_score"],
        combined_score=result["combined_score"],
        decision=result["decision"],
        status=status_map[result["decision"]],
    )
    db.add(txn)
    db.commit()
    db.refresh(txn)

    # Update / create recipient familiarity record
    if recipient:
        recipient.transaction_count += 1
        recipient.last_used = datetime.now(timezone.utc)
    else:
        db.add(Recipient(user_id=payload.user_id, name_ref=payload.recipient,
                          transaction_count=1, last_used=datetime.now(timezone.utc)))
    db.commit()

    return TransactionInitiateResponse(
        transaction_id=txn.id,
        location_score=result["location_score"],
        behavior_score=result["behavior_score"],
        combined_score=result["combined_score"],
        decision=result["decision"],
        reasons=result["reasons"],
        status=txn.status,
    )


@router.get("/api/transaction/{transaction_id}/status", response_model=TransactionStatusResponse)
def get_transaction_status(transaction_id: int, db: Session = Depends(get_db)):
    txn = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return TransactionStatusResponse(
        transaction_id=txn.id,
        status=txn.status,
        decision=txn.decision,
        combined_score=txn.combined_score,
    )

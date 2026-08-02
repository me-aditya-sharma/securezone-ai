"""
Owner: Siddid.
Minimal phone + PIN auth — appropriate for a hackathon demo, not a production
KYC flow. device_id is stored for basic device-binding (referenced in the
original spec's "device identification" security item).
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import hash_pin, verify_pin, create_access_token
from app.models.user import User
from app.schemas.auth import RegisterRequest, LoginRequest, TokenResponse

router = APIRouter(prefix="/api/auth")


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.phone == payload.phone).first()
    if existing:
        raise HTTPException(status_code=409, detail="Phone number already registered")

    user = User(
        name=payload.name,
        phone=payload.phone,
        device_id=payload.device_id,
        pin_hash=hash_pin(payload.pin),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token({"sub": str(user.id)})
    return TokenResponse(access_token=token, user_id=user.id)


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == payload.phone).first()
    if not user or not user.pin_hash or not verify_pin(payload.pin, user.pin_hash):
        raise HTTPException(status_code=401, detail="Invalid phone number or PIN")

    if payload.device_id and user.device_id != payload.device_id:
        # Device changed since registration — flag but don't block for hackathon scope.
        # A production version would trigger extra verification here.
        pass

    token = create_access_token({"sub": str(user.id)})
    return TokenResponse(access_token=token, user_id=user.id)

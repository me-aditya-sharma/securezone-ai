from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    recipient = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    location_score = Column(Float, nullable=True)
    behavior_score = Column(Float, nullable=True)
    combined_score = Column(Float, nullable=True)

    # ALLOW | REVERIFY | GUARDIAN_REQUIRED  -- see docs/API_CONTRACT.md for the exact enum
    decision = Column(String, nullable=True)

    # pending | approved | denied | completed | failed
    status = Column(String, nullable=False, default="pending")

    user = relationship("User", back_populates="transactions")
    guardian_requests = relationship("GuardianRequest", back_populates="transaction")

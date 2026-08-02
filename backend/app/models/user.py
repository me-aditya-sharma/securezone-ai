from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone = Column(String, unique=True, nullable=False, index=True)
    device_id = Column(String, nullable=True)
    pin_hash = Column(String, nullable=True)  # bcrypt hash, set on /api/auth/register
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    trusted_zones = relationship("TrustedZone", back_populates="user")
    location_history = relationship("LocationHistory", back_populates="user")
    transactions = relationship("Transaction", back_populates="user")
    guardians = relationship("Guardian", back_populates="user")
    recipients = relationship("Recipient", back_populates="user")

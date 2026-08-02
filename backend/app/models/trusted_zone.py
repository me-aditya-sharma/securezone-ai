from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class TrustedZone(Base):
    __tablename__ = "trusted_zones"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    label = Column(String, nullable=True)  # e.g. "Home", "College"
    center_lat = Column(Float, nullable=False)
    center_lng = Column(Float, nullable=False)
    radius_m = Column(Float, nullable=False, default=500.0)
    visit_count = Column(Integer, nullable=False, default=1)
    trust_weight = Column(Float, nullable=False, default=0.1)  # 0 to 1
    last_visited = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user = relationship("User", back_populates="trusted_zones")

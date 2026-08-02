"""
Owner: Palak.
Creates one demo user, one guardian, and a home trusted zone so the team has
consistent data to demo/test against. Extend with more synthetic scenarios
as described in docs/DEPENDENCY_PLAN.md (Day 2 seed-data task).

Run:
    python -m app.seed.seed_data
"""
from app.core.database import SessionLocal, Base, engine
from app.models.user import User
from app.models.guardian import Guardian
from app.models.trusted_zone import TrustedZone

# Demo "home" coordinates — swap for real device-tested coordinates (Raghav owns this data)
DEMO_HOME_LAT = 30.9010
DEMO_HOME_LNG = 75.8573


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    existing = db.query(User).filter(User.phone == "9999999999").first()
    if existing:
        print("Demo user already exists, skipping seed.")
        db.close()
        return

    user = User(name="Demo User", phone="9999999999", device_id="demo-device-001")
    db.add(user)
    db.commit()
    db.refresh(user)

    guardian = Guardian(user_id=user.id, name="Demo Guardian", phone="8888888888", fcm_token=None)
    db.add(guardian)

    home_zone = TrustedZone(
        user_id=user.id,
        label="Home",
        center_lat=DEMO_HOME_LAT,
        center_lng=DEMO_HOME_LNG,
        radius_m=500,
        visit_count=40,
        trust_weight=0.9,
    )
    db.add(home_zone)

    db.commit()
    print(f"Seeded demo user id={user.id}, guardian, and home trusted zone.")
    db.close()


if __name__ == "__main__":
    seed()

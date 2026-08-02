"""
Owner: Siddid / Palak.
Drops and recreates all tables, then re-seeds demo data.
Use before every demo run to guarantee a clean, predictable state.

Run:
    python -m app.seed.reset_db
"""
from app.core.database import Base, engine
from app.seed.seed_data import seed

# Import models so metadata knows about all tables before drop/create
import app.models  # noqa: F401


def reset():
    print("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    print("Recreating tables...")
    Base.metadata.create_all(bind=engine)
    print("Seeding demo data...")
    seed()
    print("Done.")


if __name__ == "__main__":
    reset()

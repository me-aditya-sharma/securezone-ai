from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health, location, transactions, guardians, auth

# Schema is now owned by Alembic migrations (see backend/alembic/).
# Run `alembic upgrade head` before starting the app for the first time.

app = FastAPI(title="SecureZone AI API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten before any real deployment
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["health"])
app.include_router(auth.router, tags=["auth"])
app.include_router(location.router, tags=["location"])
app.include_router(transactions.router, tags=["transactions"])
app.include_router(guardians.router, tags=["guardians"])


@app.get("/")
def root():
    return {"service": "SecureZone AI API", "status": "running"}

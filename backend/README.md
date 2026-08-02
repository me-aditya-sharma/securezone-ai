# SecureZone AI — Backend

FastAPI + PostgreSQL. Owner: **Siddid**. Risk engine owner: **Jashan**. FCM owner: **Aditya**.

## Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # edit if your local Postgres differs
```

## Start PostgreSQL (Docker)

```bash
docker compose up -d
```

Or point `DATABASE_URL` in `.env` at any Postgres instance you already have running.

## Seed demo data

```bash
python -m app.seed.seed_data
```

## Reset everything (clean slate before a demo run)

```bash
python -m app.seed.reset_db
```

## Run the API

```bash
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/health` — should return `{"status": "ok", "database": "ok"}`.
Interactive API docs: `http://localhost:8000/docs`.

## Run the risk engine standalone (no DB needed — Day 1 deliverable)

```bash
python -m app.services.risk_engine.engine
```

Prints 6 sample scenarios with their scores and decisions.

## Run tests

```bash
pytest
```

`test_risk_engine.py` runs without a DB. `test_health.py` needs Postgres running.

## Folder Guide

| Path | What's here |
|---|---|
| `app/core/` | Config + DB session setup |
| `app/models/` | SQLAlchemy tables (matches `docs/API_CONTRACT.md` schema) |
| `app/schemas/` | Pydantic request/response shapes — **the API contract** |
| `app/api/routes/` | Endpoint handlers |
| `app/services/risk_engine/` | Jashan's scoring modules — pure functions, no DB coupling |
| `app/services/fcm_service.py` | Aditya's push-notification module (Day 4) |
| `app/seed/` | Demo data + reset scripts (Palak) |
| `tests/` | Pytest suite |

## Endpoints (see `docs/API_CONTRACT.md` for full request/response shapes)

| Method | Route | Purpose |
|---|---|---|
| GET | `/health` | Backend + DB readiness |
| POST | `/api/location/update` | Store GPS ping, update zone familiarity |
| GET | `/api/zones/{user_id}` | Trusted zones for the map |
| POST | `/api/transaction/initiate` | Score + decide a transaction |
| GET | `/api/transaction/{id}/status` | Polling fallback while a guardian request is pending |
| POST | `/api/guardian/respond` | Approve/deny a guardian request |

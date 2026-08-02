# Architecture

## High-Level Flow

```
Flutter App
   │  (location ping + transaction request)
   v
FastAPI + Uvicorn
   │  <---> PostgreSQL  (users, trusted_zones, location_history, transactions,
   │                      recipients, guardian_requests, guardians)
   v
Risk Engine (app/services/risk_engine/)
   │  haversine distance -> location_score
   │  amount/recipient/time rules -> behavior_score
   │  weighted fusion -> combined_score
   │  threshold gate -> decision
   v
Decision: ALLOW (silent)  /  REVERIFY (in-app)  /  GUARDIAN_REQUIRED (FCM push)
```

## Why this stack

- **FastAPI**: async-ready, Pydantic gives free request/response validation and
  auto-generated docs at `/docs` — useful for a fast-moving 6-person team to
  cross-check the contract without reading code.
- **PostgreSQL**: relational integrity matters here (guardian_requests references
  transactions references users) — a hackathon-scale Mongo doc-store would work
  too, but Postgres + SQLAlchemy makes the relationships explicit and catches
  mistakes at write time.
- **Risk engine as pure functions**: `location_score`, `behavior_score`,
  `combined_score`, and `decide` take plain values in, return plain values out —
  no DB or FastAPI dependency. This is why Jashan could build and test it
  standalone on Day 1 before the backend existed, and why it has fast unit tests.

## Module Boundaries

| Module | Owns | Does NOT own |
|---|---|---|
| `app/models/` | Table structure | Business logic |
| `app/schemas/` | Request/response validation | DB access |
| `app/api/routes/` | HTTP glue — reads DB, calls services, returns response | Scoring logic |
| `app/services/risk_engine/` | Scoring + decision | DB access, HTTP |
| `app/services/fcm_service.py` | Push delivery | Deciding *when* to push (that's the route's job) |

Keeping the risk engine DB-free and HTTP-free is deliberate: it's the one module
most likely to be swapped for an ML model post-hackathon (see plan section 4.3),
so it shouldn't be entangled with infrastructure code.

## Known Simplifications (be upfront about these with judges)

- Radius-based zone clustering instead of DBSCAN — fine at hackathon scale, a
  real product would want proper clustering as visit history grows.
- Rule-based transaction scoring — same function signature, swappable for ML later.
- No real bank/UPI integration — a mock-banking layer simulates balance updates.
- Fusion weights (0.6/0.4) and thresholds (0.70/0.40) are configured constants,
  not learned — defensible as a starting baseline, not claimed as optimal.

# SecureZone AI

**Dynamic Trust Zones for APP (Authorised Push Payment) Fraud Prevention**
Smart India Hackathon | 6-member team

> Traditional banking asks — is this really the account holder?
> SecureZone AI asks — does this transaction fit this person's real financial life?

## Stack

| Layer | Technology |
|---|---|
| Frontend | Flutter (Material 3, Riverpod, Go Router) |
| Backend | Python + FastAPI |
| Database | PostgreSQL (SQLAlchemy + Pydantic) |
| Notifications | Firebase Cloud Messaging (FCM) |

## Core Flow

```
Flutter app -> FastAPI -> PostgreSQL (history) -> Risk Engine
   -> ALLOW / REVERIFY / GUARDIAN_REQUIRED -> app -> guardian approval when required
```

## Repo Layout

```
securezone-ai/
├── backend/          FastAPI service — see backend/README.md
├── flutter_app/       Flutter client — see flutter_app/README.md
├── docs/              API contract, architecture, demo script, setup guide
└── .github/           Issue/PR templates, CI stub
```

## Team Ownership

| Member | Owns |
|---|---|
| Siddid | FastAPI backend + PostgreSQL + final integration |
| Aditya | Intervention/security UI + Guardian flow + Firebase (FCM) |
| Jashan | Trust/risk engine + scoring rules |
| Raghav | GPS/location + trusted-zone logic + map |
| Mannat | Flutter core app: consent, dashboard, send money, API integration |
| Palak | Testing + seed/demo data + documentation + bug tracking |

Full day-by-day plan and dependency chain: see `docs/DEPENDENCY_PLAN.md`.

## Quick Start

1. **Backend** — see [`backend/README.md`](backend/README.md)
2. **Flutter app** — see [`flutter_app/README.md`](flutter_app/README.md)
3. **API contract (read before writing any integration code)** — see [`docs/API_CONTRACT.md`](docs/API_CONTRACT.md)

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for branch naming, commit conventions, and PR flow.

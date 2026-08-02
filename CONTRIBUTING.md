# Contributing Guide

## Branch Naming

```
<owner>/<day-number>-<short-description>
```

Examples:
- `siddid/day1-fastapi-setup`
- `aditya/day4-guardian-fcm`
- `jashan/day2-risk-scoring`

## Commit Convention

Prefix commits with the milestone area, mirroring the roadmap:

```
setup: initial FastAPI project structure
db: add trusted_zones and transactions models
risk-engine: implement haversine + location score
api: POST /api/transaction/initiate
flutter-ui: send money screen
guardian: FCM push + approval screen
fix: guardian duplicate response bug
test: risk engine boundary tests
docs: update API contract
```

## Before You Push

- [ ] Code runs locally without errors
- [ ] No secrets committed (`.env`, `google-services.json`, service account keys)
- [ ] If you changed an API request/response shape, update `docs/API_CONTRACT.md` first and notify the team
- [ ] If you touched the risk engine thresholds, notify Aditya + Mannat (they consume the decision output directly)

## Pull Requests

- One PR per day-task where possible (keeps review small and matches the daily checkpoints)
- Tag the person who owns the dependent piece as reviewer (e.g. Aditya tags Siddid on transaction-endpoint PRs)
- Day 3 and Day 4 PRs should not be merged until the relevant checkpoint in `docs/DEPENDENCY_PLAN.md` passes

## Day 3 Gate (do not skip)

One trusted scenario → `ALLOW`. One medium scenario → `REVERIFY`. One high-risk scenario → `GUARDIAN_REQUIRED`.
All three must pass before any Day 4 branch is merged.

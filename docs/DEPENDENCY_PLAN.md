# 7-Day Dependency Plan

Condensed, in-repo version. Full formatted version: see the PDF shared separately
with the team (`SecureZone_AI_Team_Dependency_Plan.pdf`).

## Team

| Member | Owns |
|---|---|
| Siddid | FastAPI backend + PostgreSQL + final integration |
| Aditya | Intervention/security UI + Guardian flow + Firebase (FCM) |
| Jashan | Trust/risk engine + scoring rules |
| Raghav | GPS/location + trusted-zone logic + map |
| Mannat | Flutter core app: consent, dashboard, send money, API integration |
| Palak | Testing + seed/demo data + documentation + bug tracking |

## Critical Path

```
Siddid (DB + models live)
   -> Jashan (risk engine exists, standalone)
   -> Siddid (/api/transaction/initiate wired)
   -> Jashan (risk engine integrated into FastAPI)
   -> GATE: Day 3 three-scenario checkpoint (ALLOW / REVERIFY / GUARDIAN_REQUIRED)
   -> Siddid + Aditya (guardian endpoints <-> FCM screen, two-way, Day 4)
   -> Palak (validates the full end-to-end loop)
```

If the Day 3 gate slips, push Day 4 back rather than testing guardian approval
against an unverified transaction engine.

## Day-by-Day (see root README + individual member READMEs for task detail)

| Day | Focus | Hard dependency introduced |
|---|---|---|
| 1 | Foundation — everything runs, fully parallel | None |
| 2 | Database + trusted zones | Raghav blocked on Siddid's `/api/location/update` |
| 3 | Full integration | Everyone blocked on Siddid's `/api/transaction/initiate`. **Gate: 3-scenario check must pass.** |
| 4 | Guardian + security | Two-way: Siddid ⟷ Aditya (guardian endpoints + FCM) |
| 5 | Stabilize | Feature freeze at end of day |
| 6 | Test + fix | No new features, P0/P1 only |
| 7 | Final stable build | Only fix blockers |

## Two Recommended Additions

1. **Shared known-issues list from Day 3 onward** — in addition to Palak's tracker, prevents Days 5-6 rediscovering the same bugs.
2. **Live end-of-day syncs on Days 2, 3, and 4** — the three days with hard cross-person dependencies. Every other day is safely async.

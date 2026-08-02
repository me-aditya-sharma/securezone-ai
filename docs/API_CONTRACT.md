# API Contract

**Read this before writing any integration code.** These shapes are the single source
of truth shared by `backend/app/schemas/`, `flutter_app/lib/models/`, and every
screen that consumes a decision. If you change a field name, update it here first
and message the team — Day 3 and Day 4 both fail silently on mismatches like
`guardianId` vs `guardian_id`.

Naming convention: **snake_case** everywhere (matches FastAPI/PostgreSQL), including
in Flutter's JSON parsing.

---

## GET /health

**Response**
```json
{
  "status": "ok",
  "database": "ok"
}
```

---

## POST /api/location/update

**Request**
```json
{
  "user_id": 1,
  "lat": 30.9010,
  "lng": 75.8573,
  "accuracy_m": 12.5
}
```

**Response**
```json
{
  "stored": true,
  "zone_id": 3,
  "zone_label": "Home",
  "is_known_zone": true
}
```

---

## GET /api/zones/{user_id}

**Response**
```json
[
  {
    "id": 3,
    "label": "Home",
    "center_lat": 30.9010,
    "center_lng": 75.8573,
    "radius_m": 500,
    "visit_count": 40,
    "trust_weight": 0.9,
    "last_visited": "2026-08-01T09:30:00Z"
  }
]
```

---

## POST /api/transaction/initiate

**Request**
```json
{
  "user_id": 1,
  "recipient": "rohan@upi",
  "amount": 5000,
  "lat": 28.7041,
  "lng": 77.1025
}
```

**Response**
```json
{
  "transaction_id": 42,
  "location_score": 0.14,
  "behavior_score": 0.2,
  "combined_score": 0.14,
  "decision": "GUARDIAN_REQUIRED",
  "reasons": [
    "unknown location",
    "unusual amount (much higher than usual)",
    "new recipient"
  ],
  "status": "pending_guardian"
}
```

**`decision` enum — exact strings, case-sensitive:**
| Value | Meaning |
|---|---|
| `ALLOW` | combined_score > 0.70 |
| `REVERIFY` | 0.40 <= combined_score <= 0.70 |
| `GUARDIAN_REQUIRED` | combined_score < 0.40 |

**`status` enum:**
`completed` \| `pending_reverify` \| `pending_guardian` \| `approved` \| `denied` \| `failed`

---

## GET /api/transaction/{id}/status

Used for polling fallback while a guardian request is pending (FCM delivery isn't guaranteed instant).

**Response**
```json
{
  "transaction_id": 42,
  "status": "pending",
  "decision": "GUARDIAN_REQUIRED",
  "combined_score": 0.14
}
```

---

## POST /api/guardian/respond

**Request**
```json
{
  "guardian_request_id": 7,
  "action": "approve"
}
```
`action` must be exactly `"approve"` or `"deny"`.

**Response**
```json
{
  "guardian_request_id": 7,
  "transaction_id": 42,
  "status": "approved",
  "responded_at": "2026-08-01T09:35:12Z"
}
```

---

## Baseline Scoring Logic (Jashan owns tuning, keep this in sync with backend/.env.example)

```
combined_score = (LOCATION_WEIGHT * location_score) + (BEHAVIOR_WEIGHT * behavior_score)
                = (0.6 * location_score) + (0.4 * behavior_score)

score > 0.70            -> ALLOW
0.40 <= score <= 0.70   -> REVERIFY
score < 0.40            -> GUARDIAN_REQUIRED
```

Trust zone radius default: `500m` (`TRUST_ZONE_RADIUS_M` in `.env`).

If a judge or teammate asks why these numbers: they're config-driven, not hardcoded
in logic, specifically so they can be tuned/defended without a code change.

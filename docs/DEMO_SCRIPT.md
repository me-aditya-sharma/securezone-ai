# Demo Script

## Setup before judges arrive

1. `python -m app.seed.reset_db` — clean, predictable state
2. Backend running with logs visible on screen (terminal window open, not minimized)
3. Two devices/emulators ready: one "user", one "guardian"
4. Both signed in / pointed at the same seeded demo user

## The core proof point: same transaction, two outcomes

1. **Send ₹5000 to a known recipient from the seeded Home location.**
   → Should return `ALLOW` instantly. No PIN re-entry, no guardian step. Show the
   backend log line printing the score in real time.

2. **Send the same ₹5000 to the same recipient, but from an unfamiliar location**
   (switch emulator location, or physically move with a real device).
   → Should return `GUARDIAN_REQUIRED`. Show the Intervention screen appearing,
   then tap "Ask my guardian."

3. **Switch to the guardian device.** Push notification arrives:
   "Rohan ₹5000 bhejna chahta hai, ek anjaan location se — Approve / Deny."
   Tap **Approve**. Switch back to the user device — transaction completes.

## Talking points while demoing

- "We're using live GPS, not a recorded video — watch the location change in real time."
- "The backend log on the right shows the actual score being calculated as we speak, not a black box."
- "This trust-zone history is seeded synthetic data for the demo — a real deployment learns it from weeks of actual GPS pings."
- "Same ₹5000, same recipient — the only thing that changed was location, and that's the whole point."

## If asked for a code walkthrough

Have `backend/app/services/risk_engine/engine.py` open and ready — it's the
single file that ties location score + behavior score + fusion + decision
together, and it's runnable standalone:

```bash
python -m app.services.risk_engine.engine
```

## Honesty checkpoints (say these proactively, don't wait to be asked)

- No real bank/UPI integration — this is a mock-banking layer.
- Radius-based clustering, not full DBSCAN — a deliberate hackathon-scope simplification.
- Rule-based transaction scoring — a real deployment would train an ML model on this same interface.
- Fusion weights and thresholds are configured starting points, not tuned/validated on real data.

## Fallback if FCM is delayed or fails live

Fall back to the polling `/api/transaction/{id}/status` endpoint and refresh
the guardian screen manually — mention this fallback exists by design, it's
not an improvisation.

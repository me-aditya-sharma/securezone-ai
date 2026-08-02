# SecureZone AI — Flutter App

Owner: **Mannat** (core app) + **Aditya** (security/intervention/guardian screens) + **Raghav** (location/map).

## Setup

```bash
cd flutter_app
flutter pub get
```

## Configure environment

```bash
cp .env.example .env
```

- `API_BASE_URL` — point at the backend. **Android emulator**: `http://10.0.2.2:8000` (not `localhost`).
- `GOOGLE_MAPS_API_KEY` — required for the Trusted Zones Map screen. Get one from Google Cloud Console with the Maps SDK enabled, add billing (required even for free tier).
- Firebase — download `google-services.json` (Android) / `GoogleService-Info.plist` (iOS) from the Firebase console and place them per Firebase's standard setup docs. **Never commit these files** — already gitignored.

## Run

```bash
flutter run
```

For the guardian-approval demo flow, run on **two devices/emulators simultaneously**:

```bash
flutter run -d <device_id_1>   # "user" device
flutter run -d <device_id_2>   # "guardian" device
```

## Folder Guide

| Path | What's here |
|---|---|
| `lib/config/` | Theme, router, API constants — **decision string constants must match the backend exactly** |
| `lib/models/` | JSON-serializable data classes mirroring backend Pydantic schemas |
| `lib/services/` | Low-level wrappers: API client (Dio), location, FCM, biometric |
| `lib/repositories/` | Screens call these, never Dio directly — one repository per backend resource |
| `lib/providers/` | Riverpod providers wiring services/repositories for screens to consume |
| `lib/screens/` | The 6 screens from the implementation plan, one folder each |
| `lib/widgets/` | Shared/reusable widgets (buttons, cards, loading states) — add as needed |

## Screens (matches the implementation plan)

| Screen | Route | Owner |
|---|---|---|
| Splash | `/` | Mannat |
| Onboarding / Consent | `/onboarding` | Mannat |
| Dashboard | `/dashboard` | Mannat |
| Trusted Zones Map | `/trusted-zones` | Raghav |
| Send Money | `/send-money` | Mannat |
| Intervention (hero screen) | `/intervention` | Aditya |
| Guardian Approval | `/guardian-approval` | Aditya |

## Known TODOs (search the codebase for `TODO`)

Every screen and service file has explicit `TODO` comments tagged with an owner and the day they're due, matching `docs/DEPENDENCY_PLAN.md`. Search for `TODO (YourName` to find your open items.

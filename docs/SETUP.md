# Setup Guide

Full setup for a fresh clone. Individual READMEs (`backend/README.md`,
`flutter_app/README.md`) have more detail — this is the fast path.

## Prerequisites

- Python 3.11+
- Flutter SDK (stable channel)
- Docker (for local Postgres) — or any Postgres instance
- A Google Cloud project with Maps SDK enabled + billing (for the map screen)
- A Firebase project (for FCM — guardian push notifications)

## 1. Clone and set up the backend

```bash
git clone <repo-url>
cd securezone-ai/backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d
python -m app.seed.seed_data
uvicorn app.main:app --reload
```

Confirm: `http://localhost:8000/health` returns `{"status": "ok", "database": "ok"}`.

## 2. Set up the Flutter app

```bash
cd ../flutter_app
flutter pub get
cp .env.example .env
```

Edit `.env`:
- `API_BASE_URL=http://10.0.2.2:8000` (Android emulator) or your machine's LAN IP for a physical device
- `GOOGLE_MAPS_API_KEY=<your key>`

## 3. Firebase setup (do this on Day 1, not Day 4 — it has setup friction)

1. Create a Firebase project at console.firebase.google.com
2. Add an Android app (and iOS app if needed) with your package name
3. Download `google-services.json` → place in `flutter_app/android/app/`
4. Download the service account JSON for the backend (Project Settings → Service Accounts → Generate new private key) → save locally, set `FIREBASE_CREDENTIALS_PATH` in `backend/.env`
5. **Do not commit either file** — both are gitignored already
6. Smoke-test: send a test push from the Firebase console to confirm the app receives it, before building any guardian-flow logic on top

## 4. Google Maps setup

1. Google Cloud Console → enable "Maps SDK for Android" (and iOS if needed)
2. Enable billing on the project (required even within free-tier usage)
3. Create an API key, restrict it to your app's package name / bundle ID
4. Add the key to `flutter_app/.env` and to the native Android/iOS config per the `google_maps_flutter` plugin's setup docs

## 5. Run everything

Terminal 1:
```bash
cd backend && uvicorn app.main:app --reload
```

Terminal 2:
```bash
cd flutter_app && flutter run
```

For the guardian demo, run a second `flutter run -d <device_2>` for the guardian device.

## 6. Reset before every demo run

```bash
cd backend && python -m app.seed.reset_db
```

Guarantees a clean, predictable state — the same demo user and trusted-zone history every time.

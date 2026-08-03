# CLAUDE.md — SecureZone AI Development & Environment Guide

---

## 1. Project Overview & Philosophy

* **Project Name:** SecureZone AI
* **Version:** 3.0
* **Core Shift:** Traditional banking asks *"Is this really the account holder?"*. SecureZone AI asks *"Does this transaction fit this person's real financial life?"*.
* **Target Objective:** Prevent Authorized Push Payment (APP) fraud by scoring transactions using learned continuous location geography, signal confidence levels, and transaction patterns rather than relying solely on static identity checks.

---

## 2. Technical Stack & Architecture Summary

* **Backend Framework:** Python 3.11+ using FastAPI
* **Database & ORM:** PostgreSQL running via Docker, managed with SQLAlchemy ORM and Alembic migrations
* **Authentication:** JWT authentication with device binding
* **Mobile Frontend:** Flutter application
* **Core Logic:** Risk Engine evaluating continuous trusted zones, travel recognition, multi-signal location confidence, and transaction shape

---

## 3. Local Environment & Setup Commands

Run these standard commands to initialize and run the backend locally:

### Initial Setup Sequence
* Clone repository: `git clone <your-github-repo-url>`
* Navigate to backend: `cd securezone-ai/backend`
* Create virtual environment: `python -m venv .venv`
* Activate virtual environment:
  * Windows (PowerShell/CMD): `.venv\Scripts\activate`
  * Linux / macOS: `source .venv/bin/activate`
* Install dependencies: `pip install -r requirements.txt`
* Copy environment configuration: `cp .env.example .env`

### Database & Server Commands
* Start PostgreSQL database: `docker compose up -d`
* Run database migrations: `alembic upgrade head`
* Seed initial demo data: `python -m app.seed.seed_data`
* Start local dev server: `uvicorn app.main:app --reload`

### Verification Endpoints
* Health Check: `http://localhost:8000/health`
* Interactive API Documentation: `http://localhost:8000/docs`

---

## 4. Key Components & Code Directory Map

* `app/main.py`: FastAPI entrypoint and application setup
* `app/services/risk_engine/`: Core risk scoring and decision algorithms
* `app/models/`: SQLAlchemy database models (Users, Transactions, Trusted Zones, Guardians, etc.)
* `app/seed/seed_data.py`: Data seeding script for demo setup
* `alembic/`: Database migration scripts
* `flutter_app/lib/screens/`: Flutter mobile interface screens

---

## 5. Core System Rules & Development Guidelines

### Risk Engine Principles
1. **Fit over Coordinate:** Never evaluate raw coordinates in isolation; check against learned user geography and history.
2. **Signal Confidence:** Combine GPS, device binding, and local Bluetooth proximity signals into an explicit confidence value.
3. **Intervention Strategy:** Always pause transactions for step-up verification (Biometrics or Trusted Guardian) rather than issuing opaque silent blocks.
4. **Data Privacy:** Never persist raw continuous GPS tracks. Store only derived, encrypted trust-zone memberships and confidence scores in compliance with India's DPDP Act.

### Coding Standards
* Write async-first handlers in FastAPI where applicable.
* Maintain clean database migrations using Alembic for schema modifications.
* Ensure clear, human-readable risk reasonings for security interventions.
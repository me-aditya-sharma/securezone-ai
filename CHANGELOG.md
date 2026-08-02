# Changelog

## [Unreleased]

### Added
- Initial FastAPI backend scaffold — models, schemas, routes, risk engine
- Flutter app scaffold — 6 screens, routing, service/repository layers
- JWT authentication (register/login) with bcrypt-hashed PINs
- Alembic migrations replacing `create_all()`
- Postman collection covering all endpoints
- CI workflows for backend (pytest) and Flutter (analyze + test)

### Known Limitations (see docs/ARCHITECTURE.md for full list)
- No real bank/UPI integration — mock-banking layer only
- Radius-based zone clustering, not full DBSCAN
- Rule-based transaction scoring, not ML — same interface, swappable later
- Fusion weights (0.6/0.4) and thresholds (0.70/0.40) are starting configs, not tuned on real data

"""
App-wide settings, loaded from environment variables (.env).
Owner: Siddid. If you add a new setting, also add it to .env.example.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Database
    DATABASE_URL: str = "postgresql://securezone_user:securezone_pass@localhost:5432/securezone_db"

    # App
    APP_ENV: str = "development"
    APP_DEBUG: bool = True

    # Firebase
    FIREBASE_CREDENTIALS_PATH: str = "./firebase-service-account.json"

    # JWT — generate a real secret with: python -c "import secrets; print(secrets.token_hex(32))"
    JWT_SECRET_KEY: str = "change-me-before-any-real-deployment"

    # Risk engine baseline (Jashan owns tuning — keep in sync with docs/API_CONTRACT.md)
    RISK_ALLOW_THRESHOLD: float = 0.70
    RISK_REVERIFY_THRESHOLD: float = 0.40
    LOCATION_WEIGHT: float = 0.6
    BEHAVIOR_WEIGHT: float = 0.4
    TRUST_ZONE_RADIUS_M: float = 500.0


settings = Settings()

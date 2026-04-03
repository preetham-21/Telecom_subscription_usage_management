import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


def _to_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _split_origins(value: str) -> list[str]:
    if not value:
        return [
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ]
    return [origin.strip() for origin in value.split(",") if origin.strip()]


@dataclass
class Settings:
    PROJECT_NAME: str = "Telecom Subscription Management System"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "supersecret")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DB_NAME: str = os.getenv("DB_NAME", "telecom_db")
    USE_IN_MEMORY_DB: bool = _to_bool(os.getenv("USE_IN_MEMORY_DB"), default=False)
    SEED_SAMPLE_DATA: bool = _to_bool(os.getenv("SEED_SAMPLE_DATA"), default=True)
    ALLOWED_ORIGINS: list[str] = field(
        default_factory=lambda: _split_origins(os.getenv("ALLOWED_ORIGINS", ""))
    )


settings = Settings()

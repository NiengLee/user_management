from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings) :
    PROJECT_ROOT: Path = Path(__file__).resolve().parent
    # Application settings
    ENVIRONMENT: str = "DEVELOPMENT"
    API_VERSION: str = "v0.0.0"
    APP_NAME: str = "User management"
    API_DESCRIPTION: str = "User CRUD management and login operations"
    DEBUG_MODE: bool = True
    LOGS_PATH: str = "logs/"

    # Elasticsearch settings
    # ES_HOST_PROD: str
    # ES_USERNAME_PROD: str
    # ES_PASSWORD_PROD: str
    # ES_HOST_DEV: str
    # ES_USERNAME_DEV: str
    # ES_PASSWORD_DEV: str
    # ES_CERTS: str

    # Elasticsearch indices
    USERS_INDEX: str

    # Stripe settings
    STRIPE_SECRET_KEY: str
    STRIPE_WEBHOOK_SECRET: str

    # API key secret
    API_KEY_SECRET: str

    # JWT settings
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    JWT_EXPIRATION_HOURS: int
    JWT_EXPIRATION_HOURS_FOR_NOTIFICATOR: int


    @property
    def db_path_sqlite(self) -> Path:
        db_dir = self.PROJECT_ROOT / "db"
        db_dir.mkdir(parents=True, exist_ok=True)
        return db_dir / "local_cache.db"

    model_config = SettingsConfigDict(
        env_file='.env',
        extra='ignore',
        case_sensitive=True
    )


env = Config()

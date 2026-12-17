from functools import lru_cache
from typing import Literal
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    PROJECT_NAME: str = "Tecnicos Unidos"
    ENVIRONMENT: Literal["development","production"] = "development"
    DOMAIN: str = "localhost"
    API_DOMAIN: str = "localhost"
    FRONTEND_URL: str = "http://localhost:5173"
    POSTGRES_USER: str = "tecnicos"
    POSTGRES_PASSWORD: str = "tecnicos"
    POSTGRES_DB: str = "tecnicos_unidos"
    POSTGRES_HOST: str = "db"
    POSTGRES_PORT: int = 5432
    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: str = ""
    CLAMAV_HOST: str = "clamav"
    CLAMAV_PORT: int = 3310
    SECRET_KEY: str = "change-me"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    JWT_ALGORITHM: str = "HS256"
    ARGON2_TIME_COST: int = 3
    ARGON2_MEMORY_COST: int = 65536
    ARGON2_PARALLELISM: int = 4
    MAX_LOGIN_ATTEMPTS: int = 5
    LOCKOUT_MINUTES: int = 15
    RATE_LIMIT_LOGIN: str = "10/minute"
    RATE_LIMIT_REGISTER: str = "5/minute"
    RATE_LIMIT_UPLOAD: str = "20/hour"
    CORS_ORIGINS: list[str] = Field(default_factory=lambda: ["http://localhost:5173"])
    STORAGE_ROOT: str = "/storage/tecnicos-unidos"
    MAX_FILE_SIZE_MB: int = 2048
    MAX_FILES_PER_RESOURCE: int = 1
    MAX_USER_STORAGE_GB: int = 10
    ALLOWED_EXTENSIONS: list[str] = Field(default_factory=lambda: ["zip","rar","7z","iso","exe","msi","pdf","mp4","mkv","doc","docx","txt","bat","ps1","sh","img","bin","apk","tar","gz"])
    CHUNK_THRESHOLD_MB: int = 100
    ADMIN_NAME: str = "Administrador"
    ADMIN_EMAIL: str = "admin@example.com"
    ADMIN_PASSWORD: str = "change-me-admin"
    SMTP_ENABLED: bool = False
    SMTP_HOST: str = "smtp.example.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM: str = "noreply@example.com"
    SMTP_TLS: bool = True
    EMAIL_VERIFICATION_REQUIRED: bool = False
    BACKUP_RETENTION_DAYS: int = 30

    @field_validator("CORS_ORIGINS","ALLOWED_EXTENSIONS", mode="before")
    @classmethod
    def _parse_list(cls, v):
        if isinstance(v, str):
            import json
            v = v.strip()
            return json.loads(v) if v.startswith("[") else [i.strip() for i in v.split(",") if i.strip()]
        return v

    @property
    def database_url(self) -> str:
        return f"postgresql+psycopg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    @property
    def max_file_size_bytes(self) -> int: return self.MAX_FILE_SIZE_MB * 1024 * 1024
    @property
    def max_user_storage_bytes(self) -> int: return self.MAX_USER_STORAGE_GB * 1024 * 1024 * 1024

@lru_cache
def get_settings() -> Settings: return Settings()
settings = get_settings()

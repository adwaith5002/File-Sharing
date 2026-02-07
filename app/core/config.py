import secrets
import os
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "SecureShare"
    API_V1_STR: str = "/api/v1"
    # WARNING: Change this in production!
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super_secret_development_key_42")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+pysqlite:///./sql_app.db")

    # Storage
    # Storage
    # Use absolute path to avoid CWD issues
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", os.path.join(os.getcwd(), "uploads"))
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

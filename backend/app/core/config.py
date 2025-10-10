from functools import lru_cache
import os
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    app_name: str = "AI Dev Platform"
    backend_cors_origins: List[str] = ["http://localhost:5173"]
    database_url: str = "sqlite:///./app.db"
    storage_root: str = "storage"
    debug: bool = True

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings(
        database_url=os.getenv("DATABASE_URL", "sqlite:///./app.db"),
        storage_root=os.getenv("STORAGE_ROOT", "storage"),
    )


settings = get_settings()

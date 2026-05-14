from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Real-time Misinformation Detection API"
    app_env: str = "development"
    groq_api_key: str | None = None
    groq_model: str = "llama-3.3-70b-versatile"
    frontend_url: str = "http://localhost:3000"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def cors_origins(self) -> list[str]:
        origins = {
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            self.frontend_url.rstrip("/"),
        }
        return [origin for origin in origins if origin]


@lru_cache
def get_settings() -> Settings:
    return Settings()

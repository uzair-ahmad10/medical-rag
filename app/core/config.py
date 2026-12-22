from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # LLM API keys
    gemini_api_key: str
    gemini_model_name: str
    embedding_model: str 

    # Vector DB
    qdrant_url: str
    qdrant_collection: str

    # Redis
    redis_url: str

    # App
    APP_ENV: str
    LOG_LEVEL: str
    API_PREFIX: str
    CORS_ORIGINS: str

    # Safety
    max_tokens: int
    retreival_top_k: int
    rerank_top_k: int

@lru_cache
def get_settings()-> Settings:
    return Settings()

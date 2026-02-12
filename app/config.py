from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

    app_env: str = "development"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection_name: str = "documents"
    vector_size: int = 384
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    similarity_threshold: float = 0.7
    top_k: int = 3
    max_context_chars: int = 1500
    llm_model: str = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    max_tokens: int = 200

    @property
    def is_production(self) -> bool:
        return self.app_env.lower() == "production"


@lru_cache
def get_settings() -> Settings:
    return Settings()

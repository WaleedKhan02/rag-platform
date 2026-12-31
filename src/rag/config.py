from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "rag-platform"
    environment: str = "dev"
    log_level: str = "INFO"

    qdrant_url: str = "http://qdrant:6333"
    qdrant_collection: str = "default"

    ollama_url: str = "http://ollama:11434"
    llm_model: str = "llama3.2:3b"


settings = Settings()

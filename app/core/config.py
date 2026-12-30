from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Fintech Support RAG Agent"
    environment: str = "development"
    debug: bool = True
    database_url: str = "postgresql://postgres:postgres@localhost:5532/support_rag"
    frontend_url: str = ""
    ollama_model: str = "qwen3:4b"
    ollama_host: str = "http://localhost:11434"

    free_ai_api_key: str = ""
    free_ai_base_url: str ="https://www.freeai.com/api/v1"
    free_ai_model: str = "auto/coding:free"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

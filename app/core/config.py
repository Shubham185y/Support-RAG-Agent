from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Fintech Support RAG Agent"
    environment: str = "development"
    debug: bool = True
    database_url: str = "postgresql://postgres:postgres@localhost:5532/support_rag"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

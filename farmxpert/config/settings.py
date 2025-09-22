from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = Field(default="FarmXpert API")
    app_env: str = Field(default="development")
    app_host: str = Field(default="0.0.0.0")
    app_port: int = Field(default=8000)

    log_level: str = Field(default="INFO")

    openai_api_key: str | None = None
    mistral_api_key: str | None = None
    gemini_api_key: str | None = None
    gemini_model: str = Field(default="models/gemini-1.5-flash")
    gemini_temperature: float = Field(default=0.4)  # Lower for faster, more consistent responses
    gemini_request_timeout: int = Field(default=20)  # Reduced timeout for faster failure detection
    gemini_max_output_tokens: int = Field(default=2048)  # Increased for better responses
    gemini_top_p: float = Field(default=0.8)  # Focus on most likely tokens
    gemini_top_k: int = Field(default=40)  # Limit vocabulary for speed

    database_url: str = Field(default="sqlite:///./farmxpert.db")
    redis_url: str = Field(default="redis://localhost:6379/0")
    static_data_dir: str = Field(default="data/static")
    
    # Authentication
    secret_key: str = Field(default="your-secret-key-change-in-production")
    access_token_expire_minutes: int = Field(default=30)
    refresh_token_expire_days: int = Field(default=7)

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


settings = Settings()  # Singleton settings instance


def get_settings() -> Settings:
    """Get the settings instance"""
    return settings


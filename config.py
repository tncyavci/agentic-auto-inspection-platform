import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Agentic Automotive Inspection Platform"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # AI & Model Settings
    DEFAULT_LLM_MODEL: str = "gpt-4o"
    VISION_MODEL: str = "gpt-4o-vision"
    CONFIDENCE_THRESHOLD_AUTO_APPROVE: float = 0.85
    
    # API & Webhook Settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    N8N_WEBHOOK_URL: str = "http://localhost:5678/webhook/automotive-listing"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

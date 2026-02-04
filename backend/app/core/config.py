from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""

    # App
    APP_NAME: str = "Vybekoderz Fix-It Pro"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # GitHub
    GITHUB_CLIENT_ID: Optional[str] = None
    GITHUB_CLIENT_SECRET: Optional[str] = None

    # AI Models (Gemini recommended - free tier, fast, cost-effective)
    # Get Gemini key from: https://aistudio.google.com/app/apikey
    GEMINI_API_KEY: Optional[str] = None

    # Alternative AI providers
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None

    # Neo4j
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"

    # Redis
    REDIS_URL: str = "redis://localhost:6379"

    # Prometheus
    PROMETHEUS_PATH: str = "/home/user/prometheus-clone"

    # CORS
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"

    @property
    def cors_origins_list(self) -> list[str]:
        """Convert CORS_ORIGINS string to list"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    @property
    def ai_provider(self) -> Optional[str]:
        """Get the configured AI provider (priority: Gemini > OpenAI > Anthropic)"""
        if self.GEMINI_API_KEY:
            return "gemini"
        elif self.OPENAI_API_KEY:
            return "openai"
        elif self.ANTHROPIC_API_KEY:
            return "anthropic"
        return None

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

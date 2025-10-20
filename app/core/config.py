from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    TIMEZONE: str
    LLM_PROVIDER: str
    PERPLEXITY_API_KEY: str
    PERPLEXITY_MODEL: str
    EMAIL_PROVIDER: str
    SENDGRID_API_KEY: str
    SENDER_EMAIL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

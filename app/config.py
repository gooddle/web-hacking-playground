from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str = "change-me-to-a-strong-random-secret-in-production"

    class Config:
        env_file = ".env"

settings = Settings()

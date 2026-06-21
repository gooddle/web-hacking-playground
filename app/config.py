from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str = "secret123"

    class Config:
        env_file = ".env"

settings = Settings()

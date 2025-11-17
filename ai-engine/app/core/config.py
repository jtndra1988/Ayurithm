from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Ayurithm AI Engine"
    API_PREFIX: str = "/api/v1"

    class Config:
        env_file = ".env"

settings = Settings()

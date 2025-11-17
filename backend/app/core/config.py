from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Ayurithm Backend"
    API_PREFIX: str = "/api/v1"
    BACKEND_CORS_ORIGINS: list[str] = ["*"]
    
    POSTGRES_HOST: str = "db"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "ayurithm"
    POSTGRES_USER: str = "ayurithm_user"
    POSTGRES_PASSWORD: str = "ayurithm_password"

    SECRET_KEY: str = "2fji467Aazl7tQgRt9TDD56C_IKXx4kaZUOXOalR8SiuFyajM-vw7jbUDEaIR8pjeGRGfKaCPf6-xHgMc_O3EQ"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()

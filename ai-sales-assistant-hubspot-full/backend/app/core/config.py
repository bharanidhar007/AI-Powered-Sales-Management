from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:postgres@db:5432/aisales"
    redis_url: str = "redis://redis:6379/0"
    openai_api_key: str = ""
    hubspot_client_id: str = ""
    hubspot_client_secret: str = ""
    hubspot_redirect_uri: str = "http://localhost:8000/api/hubspot/oauth/callback"
    jwt_secret: str = "supersecret"
    frontend_url: str = "http://localhost:3000"

    class Config:
        env_file = "../../.env"

settings = Settings()

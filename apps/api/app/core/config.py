from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    node_env: str = "development"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    database_url: str
    redis_url: str

    jwt_secret: str
    jwt_refresh_secret: str
    jwt_access_expire_minutes: int = 15
    jwt_refresh_expire_days: int = 7

    otp_ttl_seconds: int = 300
    otp_rate_limit_per_min: int = 3
    allowed_origins: str = "http://localhost:3000"

    s3_endpoint: str
    s3_region: str = "us-east-1"
    s3_bucket: str
    s3_access_key: str
    s3_secret_key: str
    s3_secure: bool = False

    aes_master_key_base64: str
    max_upload_bytes: int = 10 * 1024 * 1024
    document_retention_days: int = 30

    pan_provider_base_url: str
    pan_provider_api_key: str
    whatsapp_provider_base_url: str
    whatsapp_provider_api_key: str
    chatbot_provider: str = "mock"
    chatbot_api_key: str = "replace"


@lru_cache
def get_settings() -> Settings:
    return Settings()

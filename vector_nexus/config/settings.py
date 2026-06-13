from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    # Vector Robot Settings
    VECTOR_NAME: str = "Vector-A1B2"
    VECTOR_IP: str = "192.168.1.100"
    VECTOR_SERIAL: str = "00000000"
    VECTOR_CERT_PATH: str = "/path/to/cert"

    # Google ADK / Gemini Settings
    GOOGLE_API_KEY: str
    DEFAULT_MODEL: str = "gemini-1.5-flash"

    # Home Assistant
    HA_URL: Optional[str] = None
    HA_TOKEN: Optional[str] = None

    # Microsoft Graph
    MS_CLIENT_ID: Optional[str] = None
    MS_CLIENT_SECRET: Optional[str] = None
    MS_TENANT_ID: Optional[str] = None

    # iTop
    ITOP_URL: Optional[str] = None
    ITOP_USER: Optional[str] = None
    ITOP_PASSWORD: Optional[str] = None

    # Discord
    DISCORD_TOKEN: Optional[str] = None

    # App Settings
    LOG_LEVEL: str = "INFO"
    DEBUG: bool = False

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()

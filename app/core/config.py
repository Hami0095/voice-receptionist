import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="allow"
    )
    
    RESTAURANT_NAME: str = "Local Bistro"
    DATABASE_URL: str = "sqlite:///./data/receptionist.db"
    WHISPER_MODEL: str = "base"
    TTS_SERVICE: str = "edge-tts"
    NGROK_AUTH_TOKEN: Optional[str] = None
    USE_NGROK: bool = False

settings = Settings()

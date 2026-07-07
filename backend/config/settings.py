# backend/config/settings.py

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_NAME: str = "AI Voice Customer Agent"

    GROQ_API_KEY: str = ""
    VAPI_API_KEY: str = ""
    VAPI_ASSISTANT_ID: str = ""
    VAPI_PHONE_NUMBER_ID: str = ""
    PUBLIC_SERVER_URL: str = ""
    DEEPGRAM_API_KEY: str = ""
    ELEVENLABS_API_KEY: str = ""

    # Twilio SIP trunk (for India phone numbers via Vapi BYO SIP)
    TWILIO_SIP_DOMAIN: str = ""
    TWILIO_SIP_USERNAME: str = ""
    TWILIO_SIP_PASSWORD: str = ""
    TWILIO_PHONE_NUMBER: str = ""

    CHROMA_DB_PATH: str = "./vector_db/chroma_db"
    AUDIO_OUTPUT_DIR: Path = Path("./static/audio")

    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    ELEVENLABS_VOICE_ID: str = "21m00Tcm4TlvDq8ikWAM"
    VAPI_VOICE_PROVIDER: str = "vapi"
    VAPI_VOICE_ID: str = "Elliot"


settings = Settings()

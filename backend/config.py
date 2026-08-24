import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "DocInsight AI"
    DATABASE_URL: str = "sqlite:///./docinsight.db"
    UPLOAD_DIR: str = "uploads"
    GOOGLE_API_KEY: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()

# Adjust paths for read-only serverless environment (Vercel)
if os.environ.get("VERCEL") or os.environ.get("NOW_BUILDER"):
    settings.DATABASE_URL = "sqlite:////tmp/docinsight.db"
    settings.UPLOAD_DIR = "/tmp/uploads"


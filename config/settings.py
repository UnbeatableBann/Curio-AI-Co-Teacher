import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    GOOGLE_SEARCH_API_KEY : str
    GOOGLE_CX : str 
    GEMINI_API_KEY : str
    
    WAKEUP_WORD_PATH : str
    PICOVOICE_API_KEY : str

    FOLDER_PATH : str
    APPWRITE_API_KEY : str
    APPWRITE_PROJECT_ID : str
    APPWRITE_REGION : str
    APPWRITE_BUCKET_ID: str

    UNSPLASH_ACCESS_KEY: str
    
    model_config = SettingsConfigDict(env_file=f"{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/.env", extra="ignore")


settings= Settings()
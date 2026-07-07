from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    MODEL = os.getenv("MODEL")
    BASE_URL = os.getenv("OPENROUTER_BASE_URL")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

settings = Settings()
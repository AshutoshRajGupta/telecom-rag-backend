from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    PROJECT_NAME = "Telecom AI Assistant"
    VERSION = "1.0.0"

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

settings = Settings()
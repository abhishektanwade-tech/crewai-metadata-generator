import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    LLM_API_BASE = os.getenv("LLM_API_BASE", "http://localhost:11434/v1")
    LLM_MODEL = os.getenv("LLM_MODEL", "deepseek-r1:1.5b")
    LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.1"))

settings = Settings()

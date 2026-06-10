import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3:latest")
    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    KEYBERT_MODEL = os.getenv("KEYBERT_MODEL", "paraphrase-multilingual-MiniLM-L12-v2")
    MAX_KEYWORDS = int(os.getenv("MAX_KEYWORDS", "7"))
    MAX_DESCRIPTION_LENGTH = int(os.getenv("MAX_DESCRIPTION_LENGTH", "300"))
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
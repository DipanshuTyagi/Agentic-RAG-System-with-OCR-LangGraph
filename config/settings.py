import os
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# Vector DB
# -----------------------------
CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "docs"

# -----------------------------
# Embeddings
# -----------------------------
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# -----------------------------
# LLM selection
# -----------------------------
LLM_PROVIDER = "gemini"   # or "openai"
LLM_MODEL_NAME = "gemini-2.5-flash-lite"  # or gpt-4o-mini etc.
LLM_TIMEOUT = 30
LLM_MAX_RETRIES = 2

# -----------------------------
# Keys
# -----------------------------
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")



# -------------------------------------------------
# OCR configuration
# -------------------------------------------------
OCR_PROVIDER = "mock"  # "deepseek" | "mock"
MOCK_OCR_LOCATION = "mock"
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_OCR_ENDPOINT = os.getenv(
    "DEEPSEEK_OCR_ENDPOINT",
    "https://api.deepseek.com/ocr"
)

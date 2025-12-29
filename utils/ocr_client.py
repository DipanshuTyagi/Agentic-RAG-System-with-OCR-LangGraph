import os
from typing import Literal
from pathlib import Path

import requests

from config.settings import DEEPSEEK_API_KEY, DEEPSEEK_OCR_ENDPOINT


# -------------------------------------------------
# Helper for mock OCR
# -------------------------------------------------
def read_text_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks
# -------------------------------------------------
# Base OCR Interface
# -------------------------------------------------
class BaseOCR:
    def extract_text(self, file_path: str) -> str:
        raise NotImplementedError


# -------------------------------------------------
# DeepSeek OCR (real implementation placeholder)
# -------------------------------------------------
class DeepSeekOCR(BaseOCR):
    """
    DeepSeek OCR implementation.
    Uses HTTP API to extract text from documents.
    """

    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.endpoint = DEEPSEEK_OCR_ENDPOINT

        if not self.api_key:
            raise RuntimeError("DEEPSEEK_API_KEY not set in environment")

    def extract_text(self, file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        # ---- Prepare request ----
        headers = {
            "Authorization": f"Bearer {self.api_key}",
        }

        files = {
            "file": (path.name, path.open("rb"))
        }

        try:
            response = requests.post(
                self.endpoint,
                headers=headers,
                files=files,
                timeout=60
            )
            response.raise_for_status()
        except requests.RequestException as e:
            raise RuntimeError(f"DeepSeek OCR request failed: {e}")

        # ---- Parse response ----
        data = response.json()

        # Expected response example:
        # {
        #   "text": "extracted document text ..."
        # }
        text = data.get("text")

        if not text or not text.strip():
            raise RuntimeError("DeepSeek OCR returned empty text")

        return text.strip()


# -------------------------------------------------
# Mock OCR (TXT reader)
# -------------------------------------------------
class MockOCR(BaseOCR):
    """
    Mock OCR implementation.
    Reads extracted text from a .txt file.
    """

    def extract_text(self, file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if path.suffix.lower() != ".txt":
            raise ValueError(
                "Mock OCR expects a .txt file. "
                "Use DeepSeek OCR for PDFs or images."
            )

        return read_text_file(file_path)


# -------------------------------------------------
# OCR Factory
# -------------------------------------------------
class OCRFactory:
    @staticmethod
    def create(ocr_provider: Literal["deepseek", "mock"]) -> BaseOCR:
        ocr_provider = ocr_provider.lower()

        if ocr_provider == "deepseek":
            return DeepSeekOCR()

        if ocr_provider == "mock":
            return MockOCR()

        raise ValueError(f"Unsupported OCR provider: {ocr_provider}")

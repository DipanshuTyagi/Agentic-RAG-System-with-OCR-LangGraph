from typing import Literal

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

from config.settings import (
    GOOGLE_API_KEY,
    LLM_PROVIDER,
    OPENAI_API_KEY,
    LLM_MODEL_NAME,
    LLM_TIMEOUT,
    LLM_MAX_RETRIES,
)


# -------------------------------------------------
# Factory
# -------------------------------------------------
class LLMFactory:
    """
    Factory class to create LLM clients based on provider name.
    """

    @staticmethod
    def create(llm_model: Literal["gemini", "openai"]) :
        llm_model = llm_model.lower()

        if llm_model == "gemini":
            return LLMFactory._create_gemini()

        if llm_model == "openai":
            return LLMFactory._create_openai()

        raise ValueError(f"Unsupported LLM model: {llm_model}")

    # -----------------------------
    # Gemini
    # -----------------------------
    @staticmethod
    def _create_gemini():
        if not GOOGLE_API_KEY:
            raise RuntimeError("GOOGLE_API_KEY not set")

        return ChatGoogleGenerativeAI(
            model=LLM_MODEL_NAME,
            google_api_key=GOOGLE_API_KEY,
            timeout=LLM_TIMEOUT,
            max_retries=LLM_MAX_RETRIES,
        )

    # -----------------------------
    # OpenAI
    # -----------------------------
    @staticmethod
    def _create_openai():
        if not OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY not set")

        return ChatOpenAI(
            model=LLM_MODEL_NAME,
            api_key=OPENAI_API_KEY,
            timeout=LLM_TIMEOUT,
            max_retries=LLM_MAX_RETRIES,
        )


# -------------------------------------------------
# Default LLM (used by nodes)
# -------------------------------------------------
llm = LLMFactory.create(llm_model=LLM_PROVIDER)

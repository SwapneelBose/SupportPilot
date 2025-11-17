import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # Loads GEMINI_API_KEY from .env if present


class LLMClient:
    """
    Simple wrapper around Gemini via google-genai SDK.
    """
    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model_name = model_name
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise RuntimeError("❌ GEMINI_API_KEY environment variable is not set")

        self.client = genai.Client(api_key=api_key)

    def complete(self, prompt: str) -> str:
        result = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )
        return result.text or ""

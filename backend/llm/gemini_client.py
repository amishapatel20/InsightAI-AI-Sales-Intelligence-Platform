from google import genai
from google.genai import types

from backend.config import GEMINI_API_KEY, GEMINI_MODEL


class GeminiClient:
    """Handles communication with Google's current Gemini SDK."""

    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not found. Add it to the local .env file."
            )
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate(
        self,
        prompt: str,
        temperature: float = 0.3,
        max_tokens: int = 1024,
    ) -> str:
        """Generate a deterministic business response from Gemini."""
        try:
            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                ),
            )
        except Exception as error:
            raise RuntimeError(f"Gemini API Error: {error}") from error

        if not response.text:
            raise RuntimeError("Gemini generated no text.")
        return response.text.strip()

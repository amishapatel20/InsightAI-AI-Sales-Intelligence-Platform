import google.generativeai as genai

from backend.config import GEMINI_API_KEY, GEMINI_MODEL


class GeminiClient:
    """
    Handles all communication with Google's Gemini API.

    This class is responsible only for:
    - Initializing the Gemini model
    - Sending prompts
    - Returning AI responses

    It should NOT contain any business logic or prompt engineering.
    """

    def __init__(self):
        """
        Initialize the Gemini client.
        """

        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not found. Please check your .env file."
            )

        genai.configure(api_key=GEMINI_API_KEY)

        self.model = genai.GenerativeModel(
            model_name=GEMINI_MODEL
        )

    def generate(
        self,
        prompt: str,
        temperature: float = 0.3,
        max_tokens: int = 1024,
    ) -> str:
        """
        Generate a response from Gemini.

        Parameters
        ----------
        prompt : str
            Prompt sent to Gemini.

        temperature : float
            Controls randomness.
            Lower = more deterministic.
            Higher = more creative.

        max_tokens : int
            Maximum number of output tokens.

        Returns
        -------
        str
            AI-generated response.
        """

        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    "temperature": temperature,
                    "max_output_tokens": max_tokens,
                },
            )

            # Safety check
            if not response:
                raise RuntimeError("Gemini returned an empty response.")

            if not hasattr(response, "text") or not response.text:
                raise RuntimeError("Gemini generated no text.")

            return response.text.strip()

        except Exception as e:
            raise RuntimeError(
                f"Gemini API Error: {str(e)}"
            ) from e
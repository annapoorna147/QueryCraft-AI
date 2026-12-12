from functools import lru_cache
from pathlib import Path

from dotenv import dotenv_values
from google import genai


PROJECT_ROOT = Path(__file__).resolve().parents[4]
ENV_FILE = PROJECT_ROOT / ".env.docker"

GEMINI_MODEL = "gemini-3.8-flash"


@lru_cache(maxsize=1)
def get_gemini_client():
    """Create and cache the Gemini API client."""

    config = dotenv_values(ENV_FILE)
    api_key = config.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing from the project environment file."
        )

    return genai.Client(api_key=api_key)


def generate_text(prompt: str) -> str:
    """Generate text using the Gemini Developer API."""

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    client = get_gemini_client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()

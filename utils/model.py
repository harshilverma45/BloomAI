import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def get_model():
    """Load and return Gemini model."""

    load_dotenv()

    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0,
        request_timeout=60,
        retries=0,
    )

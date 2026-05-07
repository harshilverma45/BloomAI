import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def get_model():
    """Load and return Gemini model."""

    load_dotenv()

    return ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
    )
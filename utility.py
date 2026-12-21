from agents import OpenAIChatCompletionsModel
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv(override=True)

def get_model() -> OpenAIChatCompletionsModel:
    MODEL_NAME = "gemini-3.5-flash-lite"

    gemini_client = AsyncOpenAI(
        api_key=os.getenv("GOOGLE_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )

    return OpenAIChatCompletionsModel(
            model=MODEL_NAME,
            openai_client=gemini_client,  # <-- Inside the model wrapper
        )

from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel
from dotenv import load_dotenv

load_dotenv()
import os

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("BASE_URL")
weather_api_key = os.getenv("WEATHER_API_KEY")

client = AsyncOpenAI(
    api_key=api_key,
    base_url=base_url
)

MODEL = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client = client
)
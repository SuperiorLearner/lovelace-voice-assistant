from openai import OpenAI
import os

# Openrouter API
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Default AI model
MODEL = "mistralai/mistral-7b-instruct"

# News API
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
NEWS_API_URL = "https://newsapi.org/v2/top-headlines?country=us"

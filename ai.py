import os
from dotenv import load_dotenv
from anthropic import AsyncAnthropic

load_dotenv()
ai_api_key = os.getenv("AI_API_KEY")


ai_client = AsyncAnthropic(api_key=ai_api_key)


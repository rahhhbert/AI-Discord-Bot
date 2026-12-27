from anthropic import AsyncAnthropic
ai_api_key = os.getenv("AI_API_KEY")


ai_client = AsyncAnthropic(api_key=ai_api_key)
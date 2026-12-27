import os
import anthropic
import asyncio
from dotenv import load_dotenv
from anthropic import AsyncAnthropic

load_dotenv()
ai_api_key = os.getenv("AI_API_KEY")


ai_client = AsyncAnthropic(api_key=os.getenv("AI_API_KEY"))


async def ask_ai(text):
    message = await ai_client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": text}],
    )
    return "".join(block.text for block in message.content if block.type == "text")


if __name__ == "__main__":
    print(asyncio.run(ask_ai("Hello, Claude")))
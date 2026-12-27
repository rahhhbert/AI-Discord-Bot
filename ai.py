import os
import anthropic
import asyncio
from dotenv import load_dotenv
from anthropic import AsyncAnthropic

load_dotenv()
ai_api_key = os.getenv("AI_API_KEY")


ai_client = AsyncAnthropic(api_key=os.getenv("AI_API_KEY"))

# past prompts and replies, sent to Claude each time so it remembers
conversation = []


async def ask_ai(text):
    conversation.append({"role": "user", "content": text})

    message = await ai_client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        messages=conversation,
    )
    reply = "".join(block.text for block in message.content if block.type == "text")

    if reply:   # an empty reply in the list would make the next request fail
        conversation.append({"role": "assistant", "content": reply})
    return reply


if __name__ == "__main__":
    print(asyncio.run(ask_ai("Hello, Claude")))
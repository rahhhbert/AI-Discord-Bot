import os
import discord
from ai import ask_ai
from dotenv import load_dotenv

load_dotenv()
discord_api_key = os.getenv("DISCORD_TOKEN")



intents = discord.Intents.default()
intents.message_content = True   # lets you read message text

client = discord.Client(intents=intents)


# bot listents to "events" and functions run when seeked events are fulfilled.
@client.event
async def on_ready():            # runs once connected
    print(f"Logged in as {client.user}")

    
@client.event
async def on_message(message):
    if message.author == client.user:   # ignore the bot's own messages
        return
    if client.user in message.mentions:
        reply = await ask_ai(f"{message.author.name}: {message.content}")
        await message.reply(reply, mention_author=False)
        
client.run(discord_api_key)
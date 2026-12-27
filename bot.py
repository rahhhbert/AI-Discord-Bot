import os
import discord
from dotenv import load_dotenv

load_dotenv()
discord_api_key = os.getenv("DISCORD_TOKEN")


intents = discord.Intents.default()
intents.message_content = True   # lets you read message text

client = discord.Client(intents=intents)


@client.event
async def on_ready():            # runs once connected
    print(f"Logged in as {client.user}")
    
@client.event
async def on_message(message):
    if message.author == client.user:   # ignore the bot's own messages
        return
    if message.content == "ping":
        await message.channel.send("pong")
        
client.run(discord_api_key)
import os
import discord
from dotenv import load_dotenv

load_dotenv()
discord_api_key = os.getenv("DISCORD_TOKEN")
client.run(discord_api_key)

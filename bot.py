import os
from dotenv import load_dotenv

load_dotenv()
discord_api_key = os.getenv("DISCORD_TOKEN")

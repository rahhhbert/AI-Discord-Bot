import os
import discord
from admin import run_action
from ai import ask_ai, conversation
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
    if client.user in message.mentions or (message.guild and message.guild.self_role in message.role_mentions): # start talking by mentioning or @'ing her
        reply, actions = await ask_ai(f"{message.author.name}: {message.content}")
        if actions:
            for action in actions:
                result = await run_action(message, action.name, action.input)
                conversation.append({"role": "assistant", "content": result})
                await message.reply(result, mention_author=False)
        else:
            await message.reply(reply, mention_author=False)
        
    
                
client.run(discord_api_key)

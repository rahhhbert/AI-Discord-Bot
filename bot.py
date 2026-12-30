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

    
busy = set()
@client.event
async def on_message(message):
    if message.author == client.user:   # ignore the bot's own messages
        return
    if message.author.id in busy:
        return
    if client.user in message.mentions or (message.guild and message.guild.self_role in message.role_mentions): # start talking by mentioning or @'ing her
        reply, actions = await ask_ai(f"{message.author.name}: {message.content}")
        if actions:
            busy.add(message.author.id)          # before the for loop
            try: 
                for action in actions:
                    result = await run_action(client, message, action.name, action.input)
                    conversation.append({"role": "assistant", "content": result})
                    await message.reply(result, mention_author=False)
            finally:
                busy.discard(message.author.id)
        else:
            await message.reply(reply, mention_author=False)
        
    
                
client.run(discord_api_key)
import discord 
from ai import conversation


async def create_channel(client, message, name):
    if not message.author.guild_permissions.manage_channels:
        return "You lack the authority for that."
    await message.guild.create_text_channel(name)
    return f"I went and created the channel {name}."

async def delete_channel(client, message, name):
    if not message.author.guild_permissions.manage_channels:
        return "You lack the authority for that."
    channel = discord.utils.get(message.guild.text_channels, name=name)
    matches = []
    if channel is None:
        return f"I could not find a channel called {name}."
    for i in message.guild.text_channels:
        if i.name == name:
            matches.append(i)
    if len(matches) >= 2:
        question = f"I found {len(matches)} channels called {name}:"
        for count, i in enumerate(matches, start=1):
            question += f"\n{count}. {i.name} with the ID: ``{i.id}`` located in {i.category or "No Category"}.\n" 
        question += f"\nWhich one would you like to get deleted?"
        conversation.append({"role": "assistant", "content": question})
        sent = await message.reply(question)
        
        emojis = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
        for i, emoji in zip(matches, emojis):      # goes through both lists together
            await sent.add_reaction(emoji)
        
        def check(reaction, user):
            return user == message.author and reaction.message.id == sent.id and str(reaction.emoji) in emojis[:len(matches)] 
        try:
            reaction, user = await client.wait_for("reaction_add", check=check, timeout=30)
        except TimeoutError:
            return "Nothing has been done."
            
        channel = matches[emojis.index(str(reaction.emoji))]  
        
    await channel.delete()
    return f"Deleted the channel {name} : {channel.id} in {channel.category or "No Category"}."

ACTIONS = {
    "create_channel": create_channel ,
    "delete_channel": delete_channel ,
}

async def run_action(client, message,action,inputs):
    if action not in ACTIONS:
        return "That is not something I can do."
    return await ACTIONS[action](client, message, **inputs)
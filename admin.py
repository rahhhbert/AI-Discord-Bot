async def create_channel(message, name):
    if not message.author.guild_permissions.manage_channels:
        return "You lack the authority for that."
    await message.guild.create_text_channel(name)
    return f"Created the channel {name}."

ACTIONS = {
    "create_channel": create_channel
}

async def run_action(message,action,inputs):
    if action not in ACTIONS:
        return "That is not something I can do."
    return await ACTIONS[action](message, **inputs)
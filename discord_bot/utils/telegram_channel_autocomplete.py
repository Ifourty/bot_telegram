import discord
from core.services.database_service import fetch_db

async def telegram_channel_autocomplete(   
    interaction: discord.Interaction,
    current: str
):
    result = fetch_db(
        "SELECT NAME FROM listened_telegram_channel", ()
    )
    TELEGRAM_CHANNELS = []
    for row in result:
        TELEGRAM_CHANNELS.append(row["NAME"])
    return [
        discord.app_commands.Choice(name=ch, value=ch)
        for ch in TELEGRAM_CHANNELS
        if current.lower() in ch.lower()
    ][:25]

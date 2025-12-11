import discord
from dotenv import load_dotenv
import os

from core.entities.DiscordBot import DiscordBot


load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
GUILD_ID = 689223773324574758

intents = discord.Intents.default()
bot = DiscordBot(intents=intents, command_prefix="!", GUILD_ID=GUILD_ID)

async def run_discord_bot():
    await bot.start(DISCORD_TOKEN)

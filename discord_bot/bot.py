import discord
from dotenv import load_dotenv
import os

from core.entities.DiscordBot import DiscordBot


load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
# test server ID - if None will sync commands globally (can take up to 1 hour to appear)
TEST_GUILD_ID = 689223773324574758

intents = discord.Intents.default()
bot = DiscordBot(intents=intents, command_prefix="!", GUILD_ID=TEST_GUILD_ID)

async def run_discord_bot():
    await bot.start(DISCORD_TOKEN)

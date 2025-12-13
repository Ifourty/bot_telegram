import asyncio
from telegram_bot.bot import start_bot
from discord_bot.bot import run_discord_bot

async def main():
    
    await start_bot()
    await run_discord_bot()

if __name__ == "__main__":
    asyncio.run(main())
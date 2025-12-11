from telethon import TelegramClient, events
import asyncio
import dotenv

TEST_CHANNEL = "@Seele_WW_Leak"
API_KEY = dotenv.get_key("./.env", "TELEGRAM_API_ID")
API_HASH = dotenv.get_key("./.env", "TELEGRAM_API_HASH")

client = TelegramClient('scrapper_session', API_KEY, API_HASH)

async def start_bot():
    await client.start()
    print("Telegram Bot started...")

def get_client():
    return client
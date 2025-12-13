import json
from telethon.tl.types import InputMessagesFilterPhotos
from core.entities.Post import Post
import os
from telegram_bot.bot import get_client

async def get_last_messages(nb_post: int, channel_name: str):
    client = get_client()
    posts = []
    for i in range(nb_post):
        if(len(posts) != 0):
            last_id = posts[-1].id
        else :
            last_id = 0
        async for message in client.iter_messages(channel_name, limit=1, max_id=last_id):

            media_files = []

            if getattr(message, 'grouped_id', None):
                album_messages = []
                async for m in client.iter_messages(channel_name, limit=100):
                    if getattr(m, 'grouped_id', None) == message.grouped_id:
                        album_messages.append(m)
                album_messages.sort(key=lambda x: x.id)

                content = ""
                for m in album_messages:
                    if m.text:
                        content = m.text
                        break
                for m in album_messages:
                    if m.media:
                        file_path = await client.download_media(m.media, file="./downloads/")
                        media_files.append(file_path)

                posts.append(Post(album_messages[0].id, content, media_files))

            else:
                if message.media:
                    file_path = await client.download_media(message.media, file="./downloads/")
                    media_files.append(file_path)
                content = message.text or ""
                posts.append(Post(message.id, content, media_files if media_files else None))
    

    return posts

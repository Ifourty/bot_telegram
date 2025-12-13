import os
import discord

from core.services.telegram_service import get_last_messages
from discord_bot.utils.telegram_channel_autocomplete import telegram_channel_autocomplete

async def last_post_command(bot, guild_id: int):
    @bot.tree.command(
            name="last_post" + ("_test" if guild_id is not None else ""),
            description="Show last Telegram posts.",
            guild= discord.Object(id=guild_id) if guild_id is not None else None
            )
    @discord.app_commands.autocomplete(telegram_channel=telegram_channel_autocomplete)
    async def last_post(interaction: discord.Interaction, nb_posts: int, telegram_channel: str):
        print(f"Command /last_post invoked with nb_posts={nb_posts} and telegram_channel={telegram_channel}")
        channel = bot.get_channel(interaction.channel_id)
        await interaction.response.send_message("Fetching last posts...", ephemeral=True)
        try:
            posts = await get_last_messages(nb_posts, telegram_channel)
            for post in posts:
                content = f"Post ID: {post.id}\nContent: {post.content}"
                if post.file_paths:
                    files_to_send = [discord.File(fp) for fp in post.file_paths]
                    await channel.send(content=content, files=files_to_send)
                    for fp in post.file_paths:
                        try:
                            os.remove(fp)
                        except Exception as e:
                            print(f"Error deleting file {fp}: {e}")
                else:
                    await channel.send(content=content)
        except Exception as e:
            await channel.send(f"An error occurred: {e}")
            print(f"Error fetching last posts: {e}")
            return
            


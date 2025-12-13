import discord
from discord_bot.commands.last_post import last_post_command
from discord.ext import commands

class DiscordBot(commands.Bot):

    def __init__(self, GUILD_ID, **kwargs):
        super().__init__(**kwargs)
        self.GUILD_ID = GUILD_ID

    async def setup_hook(self):
        await last_post_command(self, self.GUILD_ID)
        
        try:
            print("Syncing commands...")
            # Sync commands to test server
            if(self.GUILD_ID is not None):
                synced = await self.tree.sync(guild=discord.Object(id=self.GUILD_ID))
                print(f"Synced {len(synced)} commands to guild {self.GUILD_ID}")
            # Sync global commands
            else:
                globalsynced = await self.tree.sync()
                print(f"Synced {len(globalsynced)} global commands")
        except Exception as e:
            print(f"Error syncing commands: {e}")

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("------")
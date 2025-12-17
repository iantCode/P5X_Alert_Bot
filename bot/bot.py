import discord
from discord.ext import commands
from forums.check_new_content import check_new_content

intents = discord.Intents.default()
intents.message_content = True
p5xbot = commands.Bot(command_prefix="!",intents=intents)

@p5xbot.event
async def on_ready():
    print("Bot is ready.")
    await p5xbot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="P5X Forums"))
    await p5xbot.tree.sync()
    await check_new_content()
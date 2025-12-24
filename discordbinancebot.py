import discord
from discord.ext import commands, tasks
import asyncio
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file

TOKEN = os.getenv("TOKEN")
CHANNEL_ID = 1453270097316679854  # your #general channel ID

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    await wait_until_next_hour()
    hourly_message.start()

async def wait_until_next_hour():
    now = datetime.now()
    next_hour = (now + timedelta(hours=1)).replace(minute=0, second=0, microsecond=0)
    wait_seconds = (next_hour - now).total_seconds()
    print(f"Waiting {int(wait_seconds)} seconds until next hour...")
    await asyncio.sleep(wait_seconds)

@tasks.loop(hours=1)
async def hourly_message():
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("/work")

bot.run(TOKEN)

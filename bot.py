import os
import asyncio
import discord
from discord.ext import commands
import model
import utils

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

lock = asyncio.Semaphore(1)

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def fix(ctx: commands.Context, repo: str, issue_id: str):
    issue = await utils.execute(["gh", "issue", "view", issue_id, "-R", repo])
    print(issue)
    async with lock:
        result = await model.invoke(issue)
    await ctx.send(result.content) # type: ignore

bot.run(DISCORD_TOKEN) # type: ignore
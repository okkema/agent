import os
import asyncio
import discord
from discord.ext import commands
import model
import utils

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
COMMAND_PREFIX = "!"

lock = asyncio.Semaphore(1)

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user or bot.user not in message.mentions:
        return
    content = message.content.replace(bot.user.mention, "").strip()
    if content.startswith(COMMAND_PREFIX):
        message.content = content
        await bot.process_commands(message)
    else:
        async with lock:
            result = await model.invoke(message.content)
        await message.reply(result.content)

@bot.command()
async def fix(ctx: commands.Context, repo: str, issue_id: str):
    issue = await utils.execute(["gh", "issue", "view", issue_id, "-R", repo])
    print(issue)
    async with lock:
        result = await model.invoke(issue)
    await ctx.send(result.content) # type: ignore

bot.run(DISCORD_TOKEN) # type: ignore
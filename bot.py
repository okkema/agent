import os
import asyncio
import discord
from discord.ext import commands
import model
import utils
from typing import AsyncGenerator

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
COMMAND_PREFIX = "!"
MAX_CHARACTERS = 1900

lock = asyncio.Semaphore(1)

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user or bot.user not in message.mentions:
        return
    content = message.content.replace(bot.user.mention, "").strip() # type: ignore
    if content.startswith(COMMAND_PREFIX):
        message.content = content
        await bot.process_commands(message)
    else:
        async with lock:
            await model.invoke(message.content)

@bot.command()
async def plan(ctx: commands.Context, *, msg: str):
    async with lock:
        message = await ctx.message.reply("Initializing plan...")
        await stream_buffer(message, utils.stream(["aider", "--message", msg, "--no-pretty", "--yes", "--dry-run"]))

@bot.command()
async def fix(ctx: commands.Context, repo: str, issue_id: str):
    response = await utils.execute(["gh", "issue", "view", issue_id, "-R", repo])
    await ctx.message.reply(response)

async def stream_buffer(message: discord.Message, generator: AsyncGenerator):
    buffer = []
    async for line in generator:
        buffer.append(line)
        await message.edit(content=message.content + "".join(buffer))

if __name__ == "__main__":
    bot.run(DISCORD_TOKEN) # type: ignore
import os
import discord
from discord.ext import commands
import model
import utils

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def fix(ctx: commands.Context, repo: str, issue: str):
    issue = await utils.execute(["gh", "issue", "view", issue, "-R", repo])
    print(issue)
    result = await model.invoke(issue)
    await ctx.send(result.content) # type: ignore

bot.run(DISCORD_TOKEN) # type: ignore
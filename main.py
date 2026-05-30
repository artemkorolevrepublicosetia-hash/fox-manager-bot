import discord
from discord.ext import commands
from datetime import timedelta
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot {bot.user.name} is ready.")

@bot.command()
async def ping(ctx):
    await ctx.send("Понг! (Если вы видите моё сообщение, значит я работаю без проблем).")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def mute(ctx, member: discord.Member, duration: int, *, reason: str = ""):
    try:
        await member.timeout(
            timedelta(minutes=duration),
            reason=reason
        )
        await ctx.send(
            f"Пользователь {member.mention} был замьючен на {duration} мин. по причине: {reason}!"
        )
    except discord.Forbidden:
        await ctx.send("Я не могу замьютить данного пользователя — недостаточно прав.")
    except discord.HTTPException as e:
        await ctx.send(f"Произошла ошибка: {e}")

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason: str = "Причина не указана"):
    try:
        await member.kick(reason=reason)
        await ctx.send(
            f"Пользователь {member.mention} был кикнут по причине: {reason}!"
        )
    except discord.Forbidden:
        await ctx.send("Я не могу кикнуть данного пользователя — недостаточно прав.")
    except discord.HTTPException as e:
        await ctx.send(f"Произошла ошибка: {e}")

bot.run(os.getenv("TOKEN"))
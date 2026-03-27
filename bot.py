import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", 0))

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree


@bot.event
async def on_ready():
    await tree.sync(guild=discord.Object(id=GUILD_ID) if GUILD_ID else None)
    print(f"Бот запущен: {bot.user} | Серверов: {len(bot.guilds)}")


@bot.event
async def on_member_join(member: discord.Member):
    channel = member.guild.system_channel
    if channel:
        embed = discord.Embed(
            title=f"Добро пожаловать, {member.display_name}!",
            description=f"Привет, {member.mention}! Рады видеть тебя на сервере **{member.guild.name}**.\n\nИспользуй `/help` чтобы узнать доступные команды.",
            color=discord.Color.green()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        await channel.send(embed=embed)


@tree.command(name="ping", description="Проверить задержку бота")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    await interaction.response.send_message(f"Понг! Задержка: **{latency} мс**")


@tree.command(name="info", description="Информация о боте")
async def info(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Информация о боте",
        description="Многофункциональный Discord-бот на Python",
        color=discord.Color.blue()
    )
    embed.add_field(name="Разработчик", value="naha11", inline=True)
    embed.add_field(name="Язык", value="Python (discord.py)", inline=True)
    embed.add_field(name="Версия", value="1.0.0", inline=True)
    embed.add_field(name="Функции", value="• Приветствие участников\n• Слэш-команды\n• Кастомизация под сервер", inline=False)
    embed.set_footer(text="Заказать бота: kwork.ru | naha11")
    await interaction.response.send_message(embed=embed)


@tree.command(name="help", description="Список всех команд")
async def help_cmd(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Команды бота",
        color=discord.Color.purple()
    )
    embed.add_field(name="/ping", value="Проверить задержку бота", inline=False)
    embed.add_field(name="/info", value="Информация о боте", inline=False)
    embed.add_field(name="/help", value="Список всех команд", inline=False)
    embed.set_footer(text="Нужен свой бот? Пишите на kwork.ru → naha11")
    await interaction.response.send_message(embed=embed, ephemeral=True)


bot.run(TOKEN)

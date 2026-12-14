import random
import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Você logou como {bot.user}')


@bot.command()
async def meme(ctx):
    X = random.randint(1, 10)

    if X == 1:
        pasta_aleatoria = "Jogos"
    elif X > 1 and X < 5:
        pasta_aleatoria = "Programação"
    else:
        pasta_aleatoria = "VidaReal"

    pastas = os.listdir(f"Images/{pasta_aleatoria}")
    meme_aleatorio = random.choice(pastas)

    with open(f"Images/{pasta_aleatoria}/{meme_aleatorio}", "rb") as f:
        picture = discord.File(f)

    await ctx.send(file=picture)

bot.run("Token do bot aqui!")

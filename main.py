import discord
from discord.ext import commands
import random

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
intents.members = True
# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix = '$', intents=intents)

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')
    
@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá, eu sou {bot.user}')

@bot.command()
async def kk(ctx, comp = 5):
    await ctx.send("k" * comp)

@bot.command()
async def pot(ctx, num:int, num2:int):
    await ctx.send(num ** num2)

@bot.command()
async def dado(ctx, dice: str, num = 0):
    try:
        rolls,limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send("Use formatação NdN")
        return
    
    result = ', '.join(str(random.randint(1,limit) + num) for r in range(rolls))
    await ctx.send(result)

bot.run("")

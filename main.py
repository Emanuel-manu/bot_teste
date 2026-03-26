import discord
from discord.ext import commands
import random as r
import os
import requests

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
intents.members = True
# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix = '!', intents=intents)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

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
        try:
            rolls,limit = map(int, dice.split('d'))
        except discord.ext.commands.errors.MissingRequiredArgument:
            rolls,limit = map(0, dice.split('d'))
    except Exception:
        await ctx.send("Use formatação NdN")
        return
    
    result = ', '.join(str(r.randint(1,limit) + num) for t in range(rolls))
    await ctx.send(result)

@bot.command()
async def meme(ctx):
    imagem = r.choice(os.listdir('images'))
    with open(f'images/{imagem}', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command('duck')
async def duck(ctx):
    '''Uma vez que chamamos o comando duck, o programa chama a função get_duck_image_url '''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command("ajuda")
async def ajuda(ctx):
    await ctx.send("Tenho os seguintes comandos:")
    await ctx.send("!hello")
    await ctx.send("!kk")
    await ctx.send("!dado")
    await ctx.send("!pot")
    await ctx.send("!meme")
    await ctx.send("!duck")
    await ctx.send("!reciclagem")
    await ctx.send("!lixo")

@bot.command()
async def lixo(ctx):
    await ctx.send("O lixo deve ser separado em reciclável, orgânico e não  reciclável")

@bot.command()
async def reciclagem(ctx, item: str):
    try:
        materia = item
    except Exception:
        await ctx.send("Use materiáis reciclaveis e não use acentos")
        return
    if materia == "plastico":
        await ctx.send("vassoura de garraf pet")
        with open (f'images/{materia}.png', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file = picture)
    elif materia == "vidro":
        await ctx.send("copo de vidro")
        with open (f'images/{materia}.png', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file = picture)
    elif materia == "metal":
        await ctx.send("telfone de lata")
        with open (f'images/{materia}.png', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file = picture)
    
bot.run("TOKEN")

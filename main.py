import discord
from discord.ext import commands
import random as r
import request

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
intents.members = True
# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix = '$', intents=intents)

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
        rolls,limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send("Use formatação NdN")
        return
    
    result = ', '.join(str(r.randint(1,limit) + num) for t in range(rolls))
    await ctx.send(result)

@bot.command()
async def meme(ctx):
    imagem = os.listdir('images')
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
    
bot.run("")

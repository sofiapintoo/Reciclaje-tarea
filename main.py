import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix= "/", intents=intents)
TOKEN = "MTQ1NzM5OTI0NzYxMDcwODA0MA.GzhEnC.5G6UAjBtgNCqOt0e2gIdnzdUKFhfiyAEtmZot8"

@bot.event
async def on_ready():
    print(f"Se ha iniciado el bot {bot.user}")

@bot.command()
async def reciclaje(ctx):
    await ctx.send("¡Hola! Yo te voy a ayudar a reciclar tus deshechos más facilmente. Solo dime que estás botando: comida, madera, plástico, cartón, metal o papel. Tu respuesta debe estar en todo minúsculas y si las tiene, sin tíldes.")

@bot.command()
async def madera(ctx):
    await ctx.send("Va al basurero orgánico si es madera natural, basurero de color marrón. Separarla ayuda a que vuelva a la tierra sin contaminar.")

@bot.command()
async def comida(ctx):
    await ctx.send("Va al basurero orgánico, de color marrón, donde puede transformarse en compost.")

@bot.command()
async def plastico(ctx):
    await ctx.send("Va al basurero de plásticos, de color verde. Separarlo bien reduce la contaminación.")

@bot.command()
async def cartón(ctx):
    await ctx.send("Va al basurero de papel/cartón, de color azul. Aplástalo y mantenlo limpio para que se recicle mejor.")

@bot.command()
async def metal(ctx):
    await ctx.send("Va al basurero de metales, de color amarillo. Reciclar metal ahorra mucha energía.")

@bot.command()
async def papel(ctx):
    await ctx.send("Va al basurero de papel, de color azul. Si está limpio, puede tener una segunda vida.")

bot.run(TOKEN)
import discord
import os
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')
@bot.command()
async def poluição(ctx):
    await ctx.send(
        "Temos varios tipos de poluição:"
        "*Poluição da agua"
        "*Poluição do ar"
        "*Poluição do solo"
        )

        

@bot.comand()
async def agua(ctx):
    await ctx.send(
        "Poluição da Água"
        "Acontece quando rios, lagos e mares recebem lixo, esgoto ou produtos químicos."
        "Consequências:"
        "*Morte de peixes e outros animais."
        "*Contaminação da água potável."
        "*Doenças na população."
        "Como evitar:"
        "*Não jogar lixo em rios."
        "*Tratar o esgoto."
        "*Reduzir o uso de produtos químicos."
        )
    
@bot.comand()
async def ar(ctx):
    await ctx.send(
        "*Poluição do Ar"
        "É causada principalmente pela fumaça de veículos, indústrias e queimadas."
        "Consequências:"
        "*Problemas respiratórios."
        "*Aquecimento global."
        "Como evitar:"
        "*Usar transporte público."
        "*Plantar árvores."
        "*Queimadas."
        )
@bot.comand()
async def solo(ctx):
    await ctx.send(
        "🌱 **Poluição do Solo**"
        "Ocorre pelo descarte incorreto de lixo, agrotóxicos e produtos químicos.\n\n"
        "Consequências:"
        "*Contaminação dos alimentos."
        "*Perda da fertilidade do solo."
        "*Contaminação dos lençóis freáticos."
        "Como evitar:"
        "*Separar o lixo para reciclagem."
        "*Descartar pilhas e eletrônicos em locais adequados."
        "*Reduzir o uso de agrotóxicos."
        )

@bot.command()
async def oi(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"Imagem salva em ./{attachment.filename}")
            await ctx.send(get_class("./keras_model.h5", "./labels.txt",f "./{attachment.filename"))
    else:
        await ctx.send("Você esqueceu de enviar a imagem :(")

bot.run("")
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Darky está vivo 💜"

def run():
  app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="darky!", intents=intents)

@bot.event
async def on_ready():
    print(f'¡MimiBot ya despertó y no pide fotos obligatorias! 💜')

@bot.command()
async def embed(ctx, titulo, descripcion, color, imagen=None):
    try:
        # Esto arregla el color por si se te olvida el 0x o el #
        color_limpio = color.replace("#", "")
        color_hex = int(color_limpio, 16)
        
        embed_final = discord.Embed(
            title=titulo,
            description=descripcion,
            color=color_hex
        )
        
        if imagen:
            embed_final.set_image(url=imagen)
            
        await ctx.send(embed=embed_final)
    except Exception as e:
        await ctx.send(f"Ija ke dice 💜🤣 Algo pusiste mal. Recuerda: mimi!embed \"titulo\" \"desc\" #color")
        print(f"Error: {e}")

keep_alive() # Esto despierta al bot en la nube

# PEGA TU TOKEN AQUÍ ABAJO
bot.run('MTQ5MTIzNjM1MTcwNDgzMDEyMg.GYtu59.rNkAi1WWZCPNXgw9--nvJbxvzRTWF7wwOPzhsk')
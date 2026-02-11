import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='$', intents=intents)

# Lets bot user know it's ready
@bot.event
async def on_ready():
    print(f"LFGGGGG, {bot.user.name}")

# DMs a new member to a discord server
@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server {member.name}")


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    # If a user says shit, deletes msg & mentions them and prints to not use word
    if "shit" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} Don't use that word.")

    # Allows bot to be able to process rest of commands - IMPORTANT, THIS IS NEEDED!
    await bot.process_commands(message)

# Will mention user & say hello if someone types $hello in that same channel
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
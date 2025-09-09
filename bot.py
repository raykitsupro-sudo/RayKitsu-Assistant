import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True  

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} est connecté et prêt !")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="🛬｜bienvenue")
    if channel:
        embed = discord.Embed(
            title="🎉 Bienvenue sur le serveur !",
            description=f"Salut {member.mention}, Bienvenue dans l'équipage ⛵",
            color=0x00ff00
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        await channel.send(embed=embed)

bot.run("MTQxNTAzOTQ4Mzg0OTYwOTI1Ng.GGbJhZ.tI_4VvX4O8yuWso30LUbmdVUFPZL9mZHZZJgXM")  # Remplace ici
import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
WELCOME_CHANNEL_ID = int(os.getenv('WELCOME_CHANNEL_ID'))

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)
gif_url = "https://c.tenor.com/Cm4nwm9bYU0AAAAd/tenor.gif"

@bot.event
async def on_ready():
    print(f'🤖 Bot 上線啦：{bot.user.name}')

@bot.event
async def on_member_join(member):
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel:
        servername = member.guild.name
        embed = discord.Embed(
            title="🎉 熱烈歡迎新朋友來到我們的大家庭！",
            description=(
                f"嗨嗨，{member.mention}！歡迎你加入\n"
                f"** {servername} ** 🎊\n"
                "希望你在這裡能玩得開心，聊得愉快！\n"
                "如果有什麼問題，請隨時詢問管理員！(⁎˃ᴗ˂⁎)"
            ),
            color=0x00ff00
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        embed.set_footer(text="伺服器管理團隊永遠支持你 💖")
        embed.timestamp = discord.utils.utcnow()
        embed.set_image(url=gif_url)
        await channel.send(embed=embed)

bot.run(TOKEN)
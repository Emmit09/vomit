import discord
from discord import app_commands
import os

class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def on_ready(self):
        await self.tree.sync()
        print(f"✅ Bot đã đăng nhập: {self.user}")

bot = MyBot()

# Lệnh /treo
@bot.tree.command(name="treo", description="Treo Ngôn Mess ✨")
async def treo(interaction: discord.Interaction):
    await interaction.response.send_message("🌟 Treo Ngôn Mess ✨")

# Lệnh /nhay
@bot.tree.command(name="nhay", description="Nhảy Mess zZ")
async def nhay(interaction: discord.Interaction):
    await interaction.response.send_message("💤 Nhảy Mess zZ")

# Lệnh /nhayicon
@bot.tree.command(name="nhayicon", description="Nhảy Icon Mess 🌸")
async def nhayicon(interaction: discord.Interaction):
    await interaction.response.send_message("🌸 Nhảy Icon Mess 🌿")

# Lệnh /nhaytag
@bot.tree.command(name="nhaytag", description="Nhảy Tag Mess 🍀")
async def nhaytag(interaction: discord.Interaction):
    await interaction.response.send_message("🍀 Nhảy Tag Mess")

# Lệnh /treoso
@bot.tree.command(name="treoso", description="Treo Số 🐇")
async def treoso(interaction: discord.Interaction):
    await interaction.response.send_message("🐇 Treo Số 🐇")

# Lệnh /helpme
@bot.tree.command(name="helpme", description="Danh sách lệnh của bot")
async def helpme(interaction: discord.Interaction):
    embed = discord.Embed(title="🤖 Danh sách lệnh", color=0x00ffcc)
    embed.add_field(name="/treo", value="🌟 Treo Ngôn Mess ✨", inline=False)
    embed.add_field(name="/nhay", value="💤 Nhảy Mess zZ", inline=False)
    embed.add_field(name="/nhayicon", value="🌸 Nhảy Icon Mess 🌿", inline=False)
    embed.add_field(name="/nhaytag", value="🍀 Nhảy Tag Mess", inline=False)
    embed.add_field(name="/treoso", value="🐇 Treo Số 🐇", inline=False)
    await interaction.response.send_message(embed=embed)

# Chạy bot
bot.run(os.environ["TOKEN"])

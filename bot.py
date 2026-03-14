import discord
from discord.ext import commands

TOKEN = "TON_TOKEN_BOT"
CHANNEL_ID = TON_ID_SALON

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


class CandidatureView(discord.ui.View):

    @discord.ui.button(label="Accepter", style=discord.ButtonStyle.green)
    async def accepter(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("✅ Candidature acceptée", ephemeral=True)

    @discord.ui.button(label="Refuser", style=discord.ButtonStyle.red)
    async def refuser(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("❌ Candidature refusée", ephemeral=True)


@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")


@bot.command()
async def test(ctx):
    embed = discord.Embed(
        title="📥 Nouvelle candidature - Team Yoru",
        description="Test candidature",
        color=0x5865F2
    )

    await ctx.send(embed=embed, view=CandidatureView())


bot.run(TOKEN)
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import discord.ui
from flask import Flask
from threading import Thread
import time

# Charger les variables d'environnement
load_dotenv()

# Configuration du bot
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix='!', intents=intents)

# URL de la bannière (remplacez par votre image)
BANNER_URL = os.getenv('BANNER_URL', 'https://i.imgur.com/pyzZ5Uv.jpeg')
TICKET_BANNER_URL = os.getenv('TICKET_BANNER_URL', 'https://i.imgur.com/R0L19i0.jpeg')
WELCOME_BANNER_URL = os.getenv('WELCOME_BANNER_URL', 'https://i.imgur.com/AQqg0dc.jpeg')

# Serveur Flask pour keep-alive (Replit)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot KYN est en ligne!"

def run_flask():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

@bot.event
async def on_ready():
    print(f'✅ Bot connecté en tant que {bot.user.name}')
    print(f'📊 ID: {bot.user.id}')
    print('🚀 Le bot est prêt!')

@bot.event
async def on_interaction(interaction):
    """Gère les interactions persistantes après redémarrage"""
    if interaction.type == discord.InteractionType.component:
        if interaction.data['custom_id'] == 'open_ticket_button':
            await handle_open_ticket(interaction)

async def handle_open_ticket(interaction):
    """Fonction pour ouvrir un ticket"""
    category = discord.utils.get(interaction.guild.categories, name="Tickets")
    if not category:
        category = await interaction.guild.create_category("Tickets")

    ticket_channel = await interaction.guild.create_text_channel(
        f"ticket-{interaction.user.name}",
        category=category,
        overwrites={
            interaction.guild.default_role: discord.PermissionOverwrite(read_messages=False),
            interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            interaction.guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
    )

    embed = discord.Embed(
        title="🎫 Ticket KYN",
        description=f"Bonjour {interaction.user.mention}! Merci de votre intérêt pour nos services de graphisme.",
        color=0x7289DA
    )
    embed.add_field(name="Demandé par", value=interaction.user.mention, inline=False)
    embed.add_field(name="Description", value="Merci de décrire votre demande ci-dessous (type de service, détails, etc.):", inline=False)
    embed.set_footer(text="Un membre de l'équipe KYN vous répondra bientôt!")
    embed.set_image(url=TICKET_BANNER_URL)

    await ticket_channel.send(embed=embed)
    
    await interaction.response.send_message(
        f"✅ Votre ticket a été créé! Allez dans {ticket_channel.mention}",
        ephemeral=True
    )

@bot.event
async def on_member_join(member):
    """Message de bienvenue pour les nouveaux membres"""
    # Chercher le salon "👋・bienvenue"
    welcome_channel = discord.utils.get(member.guild.channels, name="👋・bienvenue")
    
    if welcome_channel:
        embed = discord.Embed(
            title="👋 Bienvenue!",
            description=f"Bienvenue à toi : {member.mention} : si tu as des questions n'hésite pas à ouvrir un ticket dans le salon concerné !",
            color=0x7289DA
        )
        embed.set_image(url=WELCOME_BANNER_URL)
        
        await welcome_channel.send(embed=embed)

@bot.command(name='tarifs')
async def tarifs(ctx):
    """Affiche la liste des tarifs KYN"""
    embed = discord.Embed(
        title="💰 Tarifs KYN",
        description="Voici nos tarifs de graphisme:",
        color=0x7289DA
    )
    
    embed.add_field(
        name="🎨 Logo",
        value="25€ (min)",
        inline=True
    )
    
    embed.add_field(
        name="🖼️ Bannière",
        value="20€ (min)",
        inline=True
    )
    
    embed.add_field(
        name="⏳ Loading Screen",
        value="35€ (min)",
        inline=True
    )
    
    embed.add_field(
        name="📦 Inventaire HUD",
        value="30€ (min)",
        inline=True
    )
    
    embed.add_field(
        name="📄 Flyers",
        value="15€ (min)",
        inline=True
    )
    
    embed.add_field(
        name="🎭 Mascotte",
        value="35€ (min)",
        inline=True
    )
    
    embed.add_field(
        name="🎯 Direction Artistique",
        value="250€ (min)",
        inline=False
    )
    
    embed.add_field(
        name="📺 Stream Package",
        value="15€ (min)",
        inline=True
    )
    
    embed.set_footer(text="Contactez-nous pour plus d'informations!")
    embed.set_image(url=BANNER_URL)
    
    await ctx.send(embed=embed)

@bot.command(name='logo')
async def logo(ctx):
    """Affiche le tarif pour un Logo"""
    embed = discord.Embed(
        title="🎨 Logo",
        description="Prix: 25€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='banniere')
async def banniere(ctx):
    """Affiche le tarif pour une Bannière"""
    embed = discord.Embed(
        title="🖼️ Bannière",
        description="Prix: 20€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='loading')
async def loading(ctx):
    """Affiche le tarif pour un Loading Screen"""
    embed = discord.Embed(
        title="⏳ Loading Screen",
        description="Prix: 35€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='hud')
async def hud(ctx):
    """Affiche le tarif pour un Inventaire HUD"""
    embed = discord.Embed(
        title="📦 Inventaire HUD",
        description="Prix: 30€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='flyers')
async def flyers(ctx):
    """Affiche le tarif pour des Flyers"""
    embed = discord.Embed(
        title="📄 Flyers",
        description="Prix: 15€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='mascotte')
async def mascotte(ctx):
    """Affiche le tarif pour une Mascotte"""
    embed = discord.Embed(
        title="🎭 Mascotte",
        description="Prix: 35€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='da')
async def da(ctx):
    """Affiche le tarif pour une Direction Artistique"""
    embed = discord.Embed(
        title="🎯 Direction Atmosphérique",
        description="Prix: 250€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='stream')
async def stream(ctx):
    """Affiche le tarif pour un Stream Package"""
    embed = discord.Embed(
        title="📺 Stream Package",
        description="Prix: 15€ (min)",
        color=0x7289DA
    )
    embed.set_image(url=BANNER_URL)
    await ctx.send(embed=embed)

@bot.command(name='help')
async def help_command(ctx):
    """Affiche la liste des commandes disponibles"""
    embed = discord.Embed(
        title="📚 Commandes disponibles",
        description="Voici la liste des commandes du bot KYN:",
        color=0x7289DA
    )
    
    embed.add_field(name="!tarifs", value="Affiche tous les tarifs", inline=False)
    embed.add_field(name="!logo", value="Affiche le tarif Logo", inline=True)
    embed.add_field(name="!banniere", value="Affiche le tarif Bannière", inline=True)
    embed.add_field(name="!loading", value="Affiche le tarif Loading Screen", inline=True)
    embed.add_field(name="!hud", value="Affiche le tarif Inventaire HUD", inline=True)
    embed.add_field(name="!flyers", value="Affiche le tarif Flyers", inline=True)
    embed.add_field(name="!mascotte", value="Affiche le tarif Mascotte", inline=True)
    embed.add_field(name="!da", value="Affiche le tarif Direction Artistique", inline=True)
    embed.add_field(name="!stream", value="Affiche le tarif Stream Package", inline=True)
    embed.add_field(name="!ticket", value="Créer un ticket de demande", inline=False)
    
    embed.set_footer(text="Utilisez le préfixe ! avant chaque commande")
    embed.set_image(url=BANNER_URL)
    
    await ctx.send(embed=embed)

# Système de tickets
class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Ouvrir un ticket", style=discord.ButtonStyle.green, emoji="🎫", custom_id="open_ticket_button")
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        await handle_open_ticket(interaction)

@bot.command(name='ticket')
async def ticket(ctx):
    """Affiche le système de création de ticket"""
    embed = discord.Embed(
        title="🎫 Créer un Ticket",
        description="Cliquez sur le bouton ci-dessous pour ouvrir un ticket privé avec l'équipe KYN.",
        color=0x7289DA
    )
    embed.set_footer(text="KYN Graphisme - Création de tickets")
    embed.set_image(url=BANNER_URL)
    
    view = TicketView()
    await ctx.send(embed=embed, view=view)

# Lancer le bot
if __name__ == "__main__":
    # Démarrer Flask en arrière-plan pour keep-alive
    flask_thread = Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()
    
    token = os.getenv('DISCORD_TOKEN')
    if token:
        bot.run(token)
    else:
        print("❌ Erreur: Le token Discord n'est pas défini dans le fichier .env")

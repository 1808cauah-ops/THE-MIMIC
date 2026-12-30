"""Bot de lore do The Mimic (Roblox) para Discord.

Comandos:
  /perg livro:<1|2|3> tema:<lore>  -> responde com a lore resumida do livro
  !postar                          -> posta a lore conforme o nome do canal
                                      (controle / inveja / raiva)

O token vem SEMPRE da variável de ambiente DISCORD_TOKEN.
Nunca cole o token neste arquivo nem suba um .env pro GitHub.
"""

import os
import sys
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands

BASE_DIR = Path(__file__).resolve().parent
LORE_DIR = BASE_DIR / "lore"

# livro -> (nome exibido, arquivo de lore, cor do embed)
LIVROS = {
    1: ("Livro 1 — Controle", "controle.txt", 0x8B0000),
    2: ("Livro 2 — Ciúme (Inveja)", "inveja.txt", 0x2E8B57),
    3: ("Livro 3 — Raiva", "raiva.txt", 0xFF4500),
}

# palavra no nome do canal -> livro (pro !postar)
CANAIS = {
    "controle": 1,
    "inveja": 2,
    "ciume": 2,
    "ciúme": 2,
    "raiva": 3,
}

EMBED_LIMITE = 4000  # limite seguro pra descrição de embed (máx. 4096)


def carregar_lore(livro: int) -> str:
    _, arquivo, _ = LIVROS[livro]
    caminho = LORE_DIR / arquivo
    try:
        return caminho.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return "Lore não encontrada (arquivo faltando no servidor)."


def dividir_texto(texto: str, limite: int = EMBED_LIMITE) -> list[str]:
    """Quebra o texto em pedaços que cabem num embed, sem cortar no meio
    de um parágrafo quando dá pra evitar."""
    if len(texto) <= limite:
        return [texto]
    pedacos: list[str] = []
    atual = ""
    for paragrafo in texto.split("\n\n"):
        candidato = f"{atual}\n\n{paragrafo}" if atual else paragrafo
        if len(candidato) <= limite:
            atual = candidato
            continue
        if atual:
            pedacos.append(atual)
        # parágrafo sozinho maior que o limite: corta na marra
        while len(paragrafo) > limite:
            pedacos.append(paragrafo[:limite])
            paragrafo = paragrafo[limite:]
        atual = paragrafo
    if atual:
        pedacos.append(atual)
    return pedacos


def embeds_da_lore(livro: int) -> list[discord.Embed]:
    nome, _, cor = LIVROS[livro]
    pedacos = dividir_texto(carregar_lore(livro))
    embeds = []
    for i, pedaco in enumerate(pedacos):
        titulo = nome if len(pedacos) == 1 else f"{nome} ({i + 1}/{len(pedacos)})"
        embeds.append(discord.Embed(title=titulo, description=pedaco, color=cor))
    return embeds


intents = discord.Intents.default()
intents.message_content = True  # necessário pro !postar; ligue no Developer Portal

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready() -> None:
    try:
        sincronizados = await bot.tree.sync()
        print(f"Bot online como {bot.user} — {len(sincronizados)} comando(s) slash sincronizado(s).")
    except Exception as erro:  # noqa: BLE001 - só registrar, bot continua de pé
        print(f"Bot online como {bot.user}, mas falhou ao sincronizar slash: {erro}")


@bot.tree.command(name="perg", description="Pergunta a lore de um livro do The Mimic")
@app_commands.describe(
    livro="Qual livro: 1 Controle, 2 Ciúme/Inveja, 3 Raiva",
    tema="O que você quer saber (por enquanto: lore)",
)
@app_commands.choices(
    livro=[
        app_commands.Choice(name="Livro 1 — Controle", value=1),
        app_commands.Choice(name="Livro 2 — Ciúme (Inveja)", value=2),
        app_commands.Choice(name="Livro 3 — Raiva", value=3),
    ],
    tema=[app_commands.Choice(name="lore", value="lore")],
)
async def perg(
    interaction: discord.Interaction,
    livro: app_commands.Choice[int],
    tema: app_commands.Choice[str],
) -> None:
    embeds = embeds_da_lore(livro.value)
    await interaction.response.send_message(embed=embeds[0])
    for embed in embeds[1:]:
        await interaction.followup.send(embed=embed)


@bot.command(name="postar")
async def postar(ctx: commands.Context) -> None:
    """Posta a lore do livro conforme o nome do canal atual."""
    nome_canal = getattr(ctx.channel, "name", "").lower()
    livro = next((n for palavra, n in CANAIS.items() if palavra in nome_canal), None)
    if livro is None:
        await ctx.send(
            "Não achei o livro deste canal. Renomeia o canal pra conter "
            "**controle**, **inveja** ou **raiva** e manda `!postar` de novo."
        )
        return
    for embed in embeds_da_lore(livro):
        await ctx.send(embed=embed)


def main() -> None:
    token = os.environ.get("DISCORD_TOKEN", "").strip()
    if not token:
        print(
            "ERRO: variável de ambiente DISCORD_TOKEN não definida.\n"
            "Na Railway: serviço -> Variables -> New Variable -> DISCORD_TOKEN.\n"
            "Local: export DISCORD_TOKEN=seu_token (nunca cole o token no código).",
            file=sys.stderr,
        )
        raise SystemExit(1)
    bot.run(token)


if __name__ == "__main__":
    main()

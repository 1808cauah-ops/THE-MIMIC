# Bot de Lore — The Mimic

Bot de Discord em Python (discord.py) que conta a lore dos livros do
**The Mimic** (Roblox): Livro 1 Controle, Livro 2 Ciúme/Inveja e Livro 3 Raiva.

## Comandos

- `/perg livro:1 tema:lore` — responde com a lore resumida do livro escolhido
  (1 Controle, 2 Ciúme/Inveja, 3 Raiva).
- `!postar` — posta a lore conforme o nome do canal: se o canal contém
  **controle**, **inveja** ou **raiva** no nome, ele posta a lore daquele livro.
  Ideal pra fixar a lore nos canais e depois trancar o canal.

## Deploy na Railway (bot sempre online)

1. Cria uma conta em [railway.com](https://railway.com) e conecta teu GitHub.
2. **New Project → Deploy from GitHub repo** e escolhe este repositório.
3. Abre o serviço criado → aba **Variables** → **New Variable**:
   - Nome: `DISCORD_TOKEN`
   - Valor: o token do teu bot (pega em discord.com/developers → teu app → Bot)
4. A Railway instala o `requirements.txt` e roda `python bot.py` sozinha
   (já tá configurado no `railway.json` e no `Procfile`).
5. Nos logs do serviço deve aparecer `Bot online como ...`. Aí é só testar
   `/perg` no teu servidor.

> ⚠️ **Nunca** cole o token no código nem suba um arquivo `.env` pro GitHub.
> O token vive só na variável `DISCORD_TOKEN` da Railway. Se o token vazar
> (print, vídeo, conversa), reseta ele em discord.com/developers → Bot →
> **Reset Token** e troca o valor da variável.

## Pré-requisitos no Discord

Em [discord.com/developers](https://discord.com/developers) → teu app → **Bot**:

- Liga o **Message Content Intent** (necessário pro comando `!postar`).
- Convida o bot pro servidor com permissão de ver canais, enviar mensagens
  e usar comandos de barra (slash commands).

## Rodar local (teste)

```bash
pip install -r requirements.txt
export DISCORD_TOKEN=seu_token_aqui
python bot.py
```

No Termux é o mesmo esquema — mas lembra: rodando no celular, o bot só fica
online enquanto o Termux tiver aberto. Na Railway ele fica 24h.

## Estrutura

- `bot.py` — o bot inteiro
- `lore/controle.txt`, `lore/inveja.txt`, `lore/raiva.txt` — textos da lore
  (edita esses arquivos pra mudar o que o bot responde)
- `requirements.txt` — dependências
- `railway.json` / `Procfile` — comando de start pra hospedagem

# Migração para o Windows

Projetos, skills e agentes do Claude que estavam no computador Linux, prontos para
recriar no Windows.

## O que tem aqui

| Pasta | O que é |
|---|---|
| `projetos/agencia-sites` | Agência de sites com agentes do Claude, template Angular e o cliente de teste (fictício) Padaria Pão Dourado |
| `projetos/vs` | Vídeo sobre Vênus feito com Remotion (o MP4 final não vem junto: gere de novo com `npx remotion render`) |
| `claude/skills` | Skills pessoais: reels, vídeos animados, vídeos de ciência 3D, find-skills, web-design-guidelines |
| `claude/agents` | Agentes pessoais: pesquisa e reels |
| `PLANO-TRADE.md` | Plano do novo sistema de day trade simulado (mini-índice, MetaTrader 5) |

Ficaram de fora de propósito:

- `node_modules` e pastas de build: se reinstalam com `npm install`.
- As gravações de voz da skill `reels` (`claude/skills/reels/voz`): são dados pessoais. Copie à mão.
- O projeto `vice-wire`: já tem repositório próprio (`leonardorcardozo/vicecity-news-brasil`).
- O ComfyUI e os modelos dele.

## Como instalar no Windows

1. Instale o Claude (app) e entre na sua conta.
2. Baixe este repositório: `git clone https://github.com/leonardorcardozo/migracao-windows.git`
   (ou use "Code → Download ZIP" no GitHub).
3. No PowerShell, dentro da pasta: `.\instalar-windows.ps1`
   Se o Windows bloquear o script: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e rode de novo.
4. Clone também o vice-wire: `git clone https://github.com/leonardorcardozo/vicecity-news-brasil.git`

## Diferenças do Linux para lembrar

- A skill `reels` chama ambientes Python em `~/.venvs/...`. No Windows, crie com
  `python -m venv %USERPROFILE%\.venvs\whisper` e troque `bin/python` por `Scripts\python.exe`.
- Caminhos com `~/.claude/skills/...` viram `%USERPROFILE%\.claude\skills\...`.
- `agencia-sites/.claude/settings.json` cita `sudo`, que não existe no Windows: pode ignorar.

# Agência de sites com agentes do Claude Code

Você passa um briefing curto; os agentes fazem estratégia, textos, design, código, SEO e QA, e só param para pedir sua aprovação em 3 pontos.

## Pré-requisitos
Node.js 22+ e npm, Java 21 + Maven (só para clientes com backend), Docker (opcional), Netlify CLI e/ou Wrangler, Claude Code, MCPs `chrome-devtools` (usado pelo QA) e 21st/shadcn (referências do designer).

## Passo a passo

1. **Abra o Claude Code nesta pasta** (`cd ~/agencia-sites && claude`).
2. **Crie o cliente:** `/novo-cliente Padaria Pão Dourado`. Ele cria `clientes/padaria-pao-dourado/` e faz as perguntas do briefing. Respostas curtas bastam.
3. **Rode o pipeline:** `/rodar padaria-pao-dourado`. Estratégia → textos → design.
4. 🛑 **Ponto de controle 1:** leia `entregas/estrategia.md`, `textos.md` e `design.md`. Responda "aprovado" ou diga o que ajustar.
5. O fluxo segue sozinho: frontend (e backend, se preciso) → SEO → QA, com idas e vindas de correção (até 3 rodadas; se não resolver, fica **Bloqueado** e você é avisado). Depois gera o **preview**.
6. 🛑 **Ponto de controle 2:** revise o preview e peça ajustes com `/ajuste padaria-pao-dourado "trocar o botão para verde"`. Cada ajuste passa pelo agente certo e pelo QA.
7. **Publicar:** `/publicar padaria-pao-dourado`.
8. 🛑 **Ponto de controle 3:** antes de produção, `git push` ou domínio, ele lista exatamente o que fará e espera seu "sim".

Acompanhe quando quiser com `/status <slug>`.

## Comandos
| Comando | O que faz |
|---|---|
| `/novo-cliente <nome>` | cria a pasta do cliente e faz o briefing |
| `/rodar <slug>` | roda o pipeline a partir de onde o quadro parou |
| `/status <slug>` | resumo do quadro |
| `/ajuste <slug> <pedido>` | encaminha o ajuste ao agente certo e passa pelo QA |
| `/publicar <slug>` | preview e, com confirmação, produção |

## Agentes de apoio
Além do pipeline, existem `tech-lead`, `ux-ui`, `design-grafico`, `marketing`, `vendas` e `atendimento`. Peça direto, por exemplo: "use o agente marketing para o cliente padaria-pao-dourado" ou "use o agente vendas para montar uma proposta". Veja a tabela no `CLAUDE.md`.

## Estrutura
```
.claude/agents/     15 agentes     .claude/commands/   5 comandos     .claude/settings.json permissões
templates/          briefing.md, quadro.md, angular-base/
clientes/<slug>/    briefing.md, quadro.md, entregas/, site/, api/
```
Veja `CLAUDE.md` para regras, convenções e padrão de commits.

## Como os agentes se comunicam
Subagentes não conversam entre si. A sessão principal age como **orquestrador** e passa o bastão; a "memória" é o `quadro.md` e os arquivos em `entregas/`. Para começar uma sessão já no papel de orquestrador: `claude --agent orquestrador`.

## Permissões (`.claude/settings.json`)
- **Liberado:** npm, ng, mvn, git add/commit/status/diff/log, leitura/escrita na pasta, MCPs de QA/design, preview (`netlify deploy --dir`).
- **Pede confirmação:** `git push`, `netlify deploy --prod`, `wrangler deploy`/`wrangler pages deploy`, `rm -rf`, `sudo`, `git reset --hard`; acesso fora da pasta usa o prompt padrão do Claude Code.
- **Bloqueado:** ler `.env` e chaves SSH/AWS.

## Backend
Só quando a estratégia disser `Backend: sim`. A API sobe com `docker compose up` e publica a porta apenas em `127.0.0.1`. Segredos via variáveis de ambiente (`.env.example` versionado, `.env` não).

## Personalizar
Edite os arquivos de `.claude/agents/` (um por agente) para mudar regras, modelo ou ferramentas. O template Angular fica em `templates/angular-base`: ajuste ali o que todo site deve ter.

---
description: Roda o agente de deploy (preview e, com sua confirmação, produção)
argument-hint: <slug>
---

Assuma o papel do **orquestrador** (leia `.claude/agents/orquestrador.md`). Cliente: **$ARGUMENTS**.

1. Leia o quadro e `entregas/relatorio-qa.md`. Se o QA não estiver **APROVADO**, pare e oriente `/rodar $ARGUMENTS`.
2. Acione o agente **deploy** para a **Fase 1** (configuração, variáveis, DNS e **preview**). Entregue ao usuário o link do preview (ponto de controle 2, se ainda não foi aprovado).
3. 🛑 **PONTO DE CONTROLE 3.** Antes de qualquer ação de produção, pergunte de forma explícita, listando **exatamente** o que será feito, por exemplo:
   - `netlify deploy --prod` do site `<slug>` (plataforma X) para o domínio Y;
   - `git push` do repositório `<remoto>` branch `<branch>`;
   - compra/registro de domínio (valor aproximado) ou qualquer custo.
   Espere um "sim" claro. Qualquer outra resposta = não executar.
4. Com o "sim", acione o **deploy** para a **Fase 2** executando só o que foi aprovado; confira a URL final e atualize o quadro e `entregas/deploy.md`.
5. Informe o resultado e as pendências (DNS, Search Console, etc.).

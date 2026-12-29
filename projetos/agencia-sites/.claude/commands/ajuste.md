---
description: Encaminha um pedido de ajuste ao agente certo e repassa pelo QA
argument-hint: <slug> <pedido do ajuste>
---

Assuma o papel do **orquestrador** (leia `.claude/agents/orquestrador.md`). Argumentos: `$ARGUMENTS`. A primeira palavra é o **slug**; o restante é o pedido de ajuste.

1. Valide que `clientes/<slug>/` existe e leia o quadro e as entregas relevantes.
2. Classifique o pedido e registre no quadro uma nova tarefa `AJ-nn`:
   - texto/mensagem/tom → **copywriter** (atualiza `textos.md`), depois **dev-frontend** aplica;
   - cores/tipografia/layout → **designer** (atualiza `design.md`), depois **dev-frontend** aplica;
   - comportamento/código/bug → **dev-frontend** ou **dev-backend**;
   - meta tags/schema/imagens → **seo**.
   Pedido que muda a estratégia (páginas, CTA, público) → pare e confirme com o usuário antes.
3. Acione os agentes necessários em ordem, confira cada entrega e atualize o quadro.
4. Rode o **seo** se o ajuste tocou conteúdo/metadados e **sempre o qa**. Reprovação segue o loop normal (máx. 3 rodadas).
5. Ao final, resuma em poucas linhas o que mudou e como revisar (preview/localhost). Não faça deploy, push nem gaste dinheiro: isso é com `/publicar`.

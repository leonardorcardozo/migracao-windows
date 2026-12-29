---
description: Resumo do quadro de um cliente
argument-hint: <slug>
allowed-tools: Read, Glob, Grep
---

Leia `clientes/$ARGUMENTS/quadro.md` (e liste os arquivos de `clientes/$ARGUMENTS/entregas/`). Se não existir, diga isso e sugira `/novo-cliente`.

Responda em PT-BR, em no máximo ~15 linhas:
- **Etapa atual**, rodadas dev↔QA e se há algo aguardando aprovação.
- Contagem por coluna (A fazer / Em andamento / Em revisão / Feito / Bloqueado) e a lista curta de Em andamento, Em revisão e Bloqueado.
- As 3 últimas passagens de bastão do histórico.
- **Próximo passo** recomendado (ex.: `/rodar <slug>`, ou "aguardando sua aprovação do PC1").

Não altere nenhum arquivo.

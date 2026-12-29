---
description: Executa o pipeline completo de um cliente a partir da etapa em que o quadro parou
argument-hint: <slug>
---

Assuma o papel do **orquestrador**: leia `.claude/agents/orquestrador.md` e siga-o à risca (você é a sessão principal, então é você quem aciona os subagentes com o Agent tool).

Cliente: **$ARGUMENTS** (slug). Pasta: `clientes/$ARGUMENTS/`.

1. Verifique que `clientes/$ARGUMENTS/briefing.md` e `quadro.md` existem; senão, oriente a usar `/novo-cliente`.
2. Leia briefing, quadro e entregas. Identifique a primeira tarefa não concluída (respeitando "Aguardando aprovação" e tarefas Bloqueadas).
3. Execute o pipeline em sequência a partir dela, acionando cada agente, conferindo a entrega, atualizando o quadro e passando o bastão.
4. **Pare e pergunte somente** nos pontos de controle: PC1 (estratégia+textos+design), PC2 (preview após QA aprovado) e PC3 (produção/git push/domínio/gastos). Se a resposta ao PC1 for "aprovado", registre no quadro e siga sem nova pergunta até o PC2.
5. Resolva sozinho as idas e vindas dev↔QA (máx. 3 rodadas; depois, Bloqueado e aviso).
6. Ao parar, mostre o estado do quadro e o que acontece depois da resposta do usuário.

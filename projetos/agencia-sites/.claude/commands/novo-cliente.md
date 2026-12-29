---
description: Cria a pasta de um novo cliente a partir dos templates e conduz as perguntas do briefing
argument-hint: <nome do cliente>
---

Novo cliente: **$ARGUMENTS**

1. Se `$ARGUMENTS` estiver vazio, pergunte o nome do cliente e pare.
2. Gere o **slug** (minúsculas, sem acentos, espaços → hífen, só `a-z0-9-`). Se `clientes/<slug>/` já existir, avise e pare.
3. Crie `clientes/<slug>/` com `entregas/` e copie `templates/briefing.md` → `briefing.md` e `templates/quadro.md` → `quadro.md`, substituindo `{{NOME}}` e `{{SLUG}}`. (O projeto Angular é criado depois pelo dev-frontend a partir de `templates/angular-base`.)
4. Faça as **perguntas do briefing** ao usuário numa única mensagem curta e numerada (ramo, cidade, tipo de entrega, objetivo, público, diferenciais, serviços/produtos e preços, contatos como WhatsApp/endereço/horário, redes sociais, referências, identidade existente, imagens disponíveis, se precisa de backend, domínio, prazo). Diga que respostas curtas bastam e que "não sei" é aceito.
5. Quando o usuário responder, preencha `briefing.md` fielmente (sem inventar nada) e confirme com o resumo.
6. Termine dizendo: `Próximo passo: /rodar <slug>`.

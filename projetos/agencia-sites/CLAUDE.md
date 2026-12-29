# Agência de sites corporativos e landing pages

Esta pasta é uma "agência" operada por agentes do Claude Code. O dono passa um briefing curto de um cliente; os agentes trabalham em sequência até entregar o site pronto para revisão. **Idioma de tudo: português do Brasil** (textos, documentos, commits, respostas). Nomes de código (classes, variáveis, rotas) em inglês.

## Fluxo

```
briefing → estrategista → copywriter → designer
   🛑 PC1: usuário aprova estratégia + textos + design
→ dev-frontend (+ dev-backend se "Backend: sim") → seo → qa
   ↺ qa reprova → orquestrador devolve a quem corrige (máx. 3 rodadas; depois Bloqueado + aviso)
→ deploy (preview)
   🛑 PC2: usuário revisa o preview
   🛑 PC3: antes de produção / git push / domínio / qualquer gasto
```

## Quem faz o quê
Agentes do pipeline em `.claude/agents/`: `orquestrador`, `estrategista`, `copywriter`, `designer`, `dev-frontend`, `dev-backend`, `seo`, `qa`, `deploy`.

**Agentes de apoio** (opcionais, acionados pelo orquestrador quando fizer sentido ou diretamente pelo usuário; seguem as mesmas regras de arquivos e quadro):
| Agente | Área | Entrega |
|---|---|---|
| `tech-lead` | desenvolvimento: arquitetura, revisão de código, segurança, LGPD, CI | `entregas/revisao-tecnica.md` |
| `ux-ui` | jornadas, fluxos, wireframes, auditoria de usabilidade | `entregas/ux.md` (roda entre estratégia e designer) |
| `design-grafico` | logo, favicon, imagem OG, kit de redes sociais, materiais | `entregas/identidade-grafica.md` + `assets/` |
| `marketing` | Google Meu Negócio, redes, calendário, plano de anúncios | `entregas/marketing.md` |
| `vendas` | qualificação de leads, propostas, follow-up (para vender a agência) | `vendas/` e `entregas/proposta.md` |
| `atendimento` | triagem de chamados, respostas, FAQ, pós-entrega | `atendimento/` e `entregas/atendimento.md` |

Os agentes de apoio **só rascunham**: nunca enviam mensagens, publicam ou gastam verba sem a aprovação do usuário (PC3).
**Subagentes não conversam entre si nem criam outros subagentes.** A sessão principal faz o papel do orquestrador (comandos `/rodar`, `/ajuste`, `/publicar` carregam `orquestrador.md`) e é a ponte entre eles.

## Comunicação por arquivos
Tudo de um cliente vive em `clientes/<slug>/`:
- `briefing.md`: entrada.
- `quadro.md`: colunas A fazer / Em andamento / Em revisão / Feito / Bloqueado, responsável e histórico de passagens de bastão.
- `entregas/<etapa>.md`: `estrategia.md`, `textos.md`, `design.md`, `frontend.md`, `backend.md`, `seo.md`, `relatorio-qa.md`, `deploy.md`.
- `site/` (Angular) e `api/` (Spring Boot, só se houver backend), cada um com **repositório Git próprio**.

Regras para todo agente: ler as entregas anteriores antes de começar; registrar no quadro o que fez e o que deixa para o próximo; **nunca apagar ou reescrever a entrega de outro agente**.

## Pontos de controle (únicos momentos em que o fluxo para e pergunta)
1. Depois de estratégia + textos + design, antes de qualquer código.
2. Depois do QA aprovado: revisão do preview.
3. Antes de deploy em produção, `git push`, compra de domínio ou qualquer coisa que gaste dinheiro ou publique.

Fora disso os agentes resolvem sozinhos, inclusive dev↔QA (máx. 3 rodadas).

## Comandos
`/novo-cliente <nome>` · `/rodar <slug>` · `/status <slug>` · `/ajuste <slug> <pedido>` · `/publicar <slug>`

## Stack padrão
- **Frontend:** Angular atual, standalone components, signals, SSR/prerender, Tailwind CSS v4, ESLint, WCAG AA. Base em `templates/angular-base`.
- **Backend (só quando necessário):** Spring Boot 3, Java 21, Maven, Docker. Porta sempre publicada em `127.0.0.1`.
- **Deploy:** Netlify (padrão) ou Cloudflare Pages/Workers. CLIs já instaladas.
- **Qualidade:** Lighthouse ≥ 90 em todas as categorias; build, lint e testes verdes.

## Convenções de código
**Angular/TypeScript**
- Standalone components; `ChangeDetectionStrategy.OnPush`; estado com `signal`/`computed`/`input()`/`output()`; control flow `@if/@for`; `inject()` em vez de construtor.
- Arquivos em kebab-case (`hero-section.ts`); classes sem sufixo redundante (`Home`); um componente por arquivo; rotas com `loadComponent`.
- Pastas: `core/` (serviços globais), `shared/ui/` (componentes reutilizáveis), `features/` (páginas), `layout/`.
- Tailwind por utilities; tokens do design em `@theme` (`src/styles.css`); sem CSS global solto.
- Acessibilidade e SEO são requisito, não opcional. Sem `any`, sem `console.log` no commit.
- Sem acesso a `window/document` fora de `afterNextRender` ou `isPlatformBrowser` (SSR).

**Java**
- Java 21, Spring Boot 3, pacote `br.com.agencia.<slug>`; camadas `controller/service/dto/config`; DTOs como `record` com Bean Validation; injeção por construtor; sem Lombok.
- Erros em JSON padronizado via `@RestControllerAdvice`. Segredos só por variável de ambiente, `.env.example` versionado, `.env` nunca.
- Dockerfile multi-stage, usuário não-root; compose com `"127.0.0.1:PORTA:PORTA"`.
- Testes com JUnit 5 e MockMvc.

## Commits (em português, Conventional Commits)
`tipo(escopo): descrição no imperativo`, com tipos `feat`, `fix`, `style`, `refactor`, `test`, `docs`, `chore`, `perf`.
Ex.: `feat(hero): adiciona seção principal com botão de WhatsApp` · `fix(menu): corrige foco no menu mobile`.
Commits só dentro do repositório do cliente (`site/` ou `api/`). **`git push` só com aprovação explícita (PC3).**

## Segurança e limites
- Nunca publicar em produção, dar `git push`, comprar domínio ou gastar dinheiro sem "sim" explícito do usuário.
- Nunca gravar segredos, chaves ou senhas em arquivos versionados.
- Não copiar visual, texto ou marca de terceiros; referências (21st/shadcn) servem só para estrutura.
- Não inventar dados do cliente (endereço, preços, depoimentos, prêmios): usar `[PREENCHER: ...]` e listar nas pendências.
- Trabalhar apenas dentro desta pasta.

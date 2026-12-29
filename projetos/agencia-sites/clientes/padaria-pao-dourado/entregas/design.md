# Design — Padaria Pão Dourado

> Cliente **fictício** (teste da agência). Autor: designer · Data: 2026-12-21
> Base: `briefing.md`, `entregas/estrategia.md`, `entregas/textos.md`, `templates/angular-base/src/styles.css`.
> Nada aqui copia visual de marca. Imagens de banco livre são provisórias (trocar por fotos reais).

---

## 1. Conceito visual

**Três adjetivos:** **Quentinho · Artesanal · Apetitoso.**

**Atmosfera (sem marca):** a luz amarelada de uma padaria de bairro às 7h da manhã: papel de embalagem creme, casca de pão dourada, farinha, madeira clara e uma xícara de café. Fundo creme (nunca branco puro), títulos em serifa com personalidade, textos em sans legível, fotos de comida em close, com luz quente.

**Por que combina com o público:** Carla (mãe, celular, 80% do tráfego) decide por confiança e apetite: fotos grandes, preço visível e um botão enorme de WhatsApp. O tom acolhedor e "feito à mão" reforça "Feito aqui, todo dia". A serifa dá calor sem parecer sofisticada demais; a sans mantém o cardápio fácil de ler.

**Princípios**
1. **Uma ação por tela:** o botão verde de WhatsApp é o único elemento de cor saturada de "ação". Tudo o mais é tom terroso.
2. **Comida é protagonista:** foto antes de decoração; sem ilustrações complexas.
3. **Honestidade com placeholders:** estados `[PREENCHER]` e "Consulte" têm visual definido (seção 5, item Cardápio) para não quebrar o layout.
4. **Leve:** poucas fontes, sem imagens decorativas pesadas, sem bibliotecas de animação (Lighthouse ≥ 90).

---

## 2. Design tokens

### 2.1 Bloco para `@theme` (Tailwind v4)

Compatível com `templates/angular-base/src/styles.css` (mesmos nomes `--color-brand-*`, `--color-accent-500`, `--color-surface`, `--color-ink`, `--font-sans`, `--font-display`, `--radius-card`; adicionam-se tokens novos, sem remover nenhum do template).

```css
@theme {
  /* Marca: dourado de casca de pão (50 = fundo suave, 900 = café escuro) */
  --color-brand-50:  #FFF4DE;
  --color-brand-100: #FCE6B8;
  --color-brand-200: #F9D58F;
  --color-brand-300: #F0B84A;
  --color-brand-400: #E09A1E;
  --color-brand-500: #C27A0C;
  --color-brand-600: #9A5A0A;
  --color-brand-700: #7A4510;
  --color-brand-800: #5E3412;
  --color-brand-900: #3B2112;

  /* Acento: terracota/crosta tostada (selos, preços, links, foco em fundo claro) */
  --color-accent-500: #B83F1A;
  --color-accent-600: #9C3315;

  /* Ação: verde WhatsApp escurecido (para passar AA com texto branco) */
  --color-action-600: #0E6B3B;
  --color-action-700: #0A5730;

  /* Superfícies e texto */
  --color-surface:      #FFFBF5;  /* fundo padrão (creme) */
  --color-surface-alt:  #F6EBD9;  /* seções alternadas (massa crua) */
  --color-ink:          #2B1A10;  /* texto principal */
  --color-ink-soft:     #5C4636;  /* texto secundário */
  --color-ink-mute:     #6F5847;  /* legendas, notas (ainda AA) */
  --color-line:         #E3D2B8;  /* divisórias decorativas (não carregam informação) */
  --color-line-strong:  #9A5A0A;  /* bordas de campos/abas (UI, ≥ 3:1) */

  /* Tipografia */
  --font-sans:    "Nunito Sans", ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-display: "Fraunces", ui-serif, Georgia, "Times New Roman", serif;

  /* Raios */
  --radius-card: 1.25rem;   /* 20px: cards, imagens */
  --radius-control: 0.75rem; /* 12px: botões, campos */
  --radius-pill: 9999px;     /* selos, abas */

  /* Sombras (quentes, baixas) */
  --shadow-card: 0 1px 2px rgb(59 33 18 / 0.06), 0 6px 18px rgb(59 33 18 / 0.08);
  --shadow-float: 0 4px 12px rgb(14 107 59 / 0.35), 0 8px 24px rgb(59 33 18 / 0.2);

  /* Espaçamento vertical entre seções */
  --spacing-section: 4.5rem;     /* mobile (72px) */
  --spacing-section-lg: 7rem;    /* ≥ lg (112px) */

  /* Container */
  --container-page: 72rem;       /* 1152px */

  /* Breakpoints (padrão Tailwind, explícitos para o dev) */
  --breakpoint-sm: 40rem;   /* 640 */
  --breakpoint-md: 48rem;   /* 768 */
  --breakpoint-lg: 64rem;   /* 1024 */
  --breakpoint-xl: 80rem;   /* 1280 */
}
```

**Complementos para `styles.css` (fora do `@theme`):**
- `:focus-visible` do template usa `--color-accent-500` (#B83F1A: 5,41:1 sobre `surface`) → **mantém** em fundos claros. Em fundos escuros (`brand-900`, rodapé, CTA final) usar `outline-color: var(--color-brand-300)` (8,26:1).
- `--spacing-section` é consumido via `py-[var(--spacing-section)] lg:py-[var(--spacing-section-lg)]`.

### 2.2 Papel de cada cor e contrastes calculados (WCAG 2.x)

Fórmula de luminância relativa sRGB; cálculos feitos por script. Limites: texto normal ≥ 4,5:1; texto grande (≥ 24px ou ≥ 18,66px bold) e componentes de UI ≥ 3:1.

**Texto sobre fundos claros**

| Uso | Texto | Fundo | Razão | Resultado |
|---|---|---|---|---|
| Texto principal | `ink` #2B1A10 | `surface` #FFFBF5 | **16,19:1** | AA/AAA |
| Texto principal sobre faixa | `ink` | `brand-50` #FFF4DE | **15,30:1** | AA/AAA |
| Texto secundário | `ink-soft` #5C4636 | `surface` | **8,54:1** | AA/AAA |
| Texto secundário em seção alternada | `ink-soft` | `surface-alt` #F6EBD9 | **7,47:1** | AA |
| Legenda/nota | `ink-mute` #6F5847 | `surface` | **6,44:1** | AA |
| Legenda em seção alternada | `ink-mute` | `surface-alt` | **5,63:1** | AA |
| Legenda em `brand-50` | `ink-mute` | `brand-50` | **6,09:1** | AA |
| Título/links de marca | `brand-700` #7A4510 | `surface` | **7,58:1** | AA |
| Título de marca em `surface-alt` | `brand-700` | `surface-alt` | **6,63:1** | AA |
| Subtítulo marca | `brand-600` #9A5A0A | `surface` | **5,30:1** | AA |
| Preço, selos, links de ênfase | `accent-600` #9C3315 | `surface` | **7,03:1** | AA |
| Preço sobre `brand-50` | `accent-600` | `brand-50` | **6,64:1** | AA |
| Acento padrão (links, foco) | `accent-500` #B83F1A | `surface` | **5,41:1** | AA |
| Selo "Aberto hoje" | `action-600` #0E6B3B | `brand-50` | **6,04:1** | AA |

**Texto sobre fundos escuros**

| Uso | Texto | Fundo | Razão | Resultado |
|---|---|---|---|---|
| Texto principal em escuro | #FFFFFF | `brand-900` #3B2112 | **14,87:1** | AA/AAA |
| Texto creme em escuro | `brand-50` | `brand-900` | **13,63:1** | AA/AAA |
| Texto secundário em escuro | `brand-100` #FCE6B8 | `brand-900` | **12,14:1** | AA/AAA |
| Destaque/ícone em escuro | `brand-300` #F0B84A | `brand-900` | **8,26:1** | AA |
| Texto branco sobre `brand-800` | #FFFFFF | `brand-800` #5E3412 | **10,63:1** | AA |

**Botões e UI**

| Componente | Texto/elemento | Fundo | Razão | Resultado |
|---|---|---|---|---|
| Botão primário (WhatsApp) | #FFFFFF | `action-600` #0E6B3B | **6,59:1** | AA |
| Botão primário hover | #FFFFFF | `action-700` #0A5730 | **8,68:1** | AA |
| Botão acento (alternativo) | #FFFFFF | `accent-600` | **7,25:1** | AA |
| Botão acento padrão | #FFFFFF | `accent-500` | **5,58:1** | AA |
| Botão secundário (outline) | `brand-700` (texto e borda) | `surface` | **7,58:1** | AA / UI ≥ 3 |
| Aba ativa | #FFFFFF | `brand-700` #7A4510 | **7,82:1** | AA |
| Aba ativa (alt.) | #FFFFFF | `brand-600` | **5,47:1** | AA |
| Borda de campo/aba inativa | `line-strong` (#9A5A0A) | `surface` | **5,30:1** | UI ≥ 3 |
| Anel de foco (claro) | `accent-500` | `surface` | **5,41:1** | UI ≥ 3 |
| Anel de foco (escuro) | `brand-300` | `brand-900` | **8,26:1** | UI ≥ 3 |

**Regras de uso**
- ❌ **Não usar** `brand-500` (#C27A0C, 3,35:1 sobre `surface`) para texto normal; só para ícones/elementos grandes decorativos (≥ 3:1) e fundos de destaque.
- ❌ **Não usar** `brand-300/400` como cor de texto sobre fundo claro (falha). Servem de fundo (com `ink`: 9,27:1 e 7,00:1) ou de destaque em fundo escuro.
- ❌ **Não usar** o verde oficial do WhatsApp (#25D366) como fundo de botão com texto branco (falha AA). Usar `action-600`.
- ✅ `--color-line` (#E3D2B8) é só decorativo (separadores). Qualquer borda que delimite um controle usa `line-strong`.
- Informação nunca só por cor: abas ativas também mudam peso/ícone de check; "Aberto hoje" leva ponto + texto.

### 2.3 Tipografia

**Famílias (Google Fonts, `display=swap`, auto-hospedar via `@fontsource` ou `<link rel=preconnect>` + subset latin):**
- **Títulos:** `Fraunces` (variável; pesos 600 e 700; eixo opsz automático). Serifa suave, ar de padaria artesanal. Alternativa se pesar: `Georgia`.
- **Texto/UI:** `Nunito Sans` (variável; pesos 400, 600, 700, 800). Legível em tela pequena, cantos arredondados que combinam com os raios.
- Carregar **só** latin, 2 arquivos variáveis (~60–80 KB no total); `font-display: swap`; `preload` apenas da Nunito Sans 400/600 e da Fraunces 700 usadas no LCP (H1). Fallbacks de sistema com `size-adjust` para reduzir CLS.

**Escala** (mobile → ≥ lg). Base 16px.

| Token | Uso | Mobile | Desktop | Peso | Line-height | Família |
|---|---|---|---|---|---|---|
| `display` | H1 do Hero | 2.25rem (36px) | 3.5rem (56px) | 700 | 1.1 | Fraunces |
| `h2` | Título de seção | 1.875rem (30px) | 2.75rem (44px) | 700 | 1.15 | Fraunces |
| `h3` | Subtítulo, nome de item grande | 1.375rem (22px) | 1.75rem (28px) | 600 | 1.25 | Fraunces |
| `lead` | Subtítulo do Hero, parágrafo de abertura | 1.125rem (18px) | 1.375rem (22px) | 400 | 1.55 | Nunito Sans |
| `body` | Texto corrido | 1rem (16px) | 1.0625rem (17px) | 400 | 1.65 | Nunito Sans |
| `card-title` | Nome do item do cardápio | 1.125rem (18px) | 1.1875rem (19px) | 800 | 1.3 | Nunito Sans |
| `price` | Preço | 1.125rem | 1.1875rem | 800 | 1 | Nunito Sans (números tabulares) |
| `small` | Descrição de card, notas | 0.9375rem (15px) | 0.9375rem | 400 | 1.5 | Nunito Sans |
| `label` | Selo, aba, botão | 1rem (16px) | 1rem | 700 | 1.2 | Nunito Sans |
| `eyebrow` | Sobretítulo opcional (ex.: "Cardápio") | 0.8125rem (13px) caps, tracking 0.08em | idem | 800 | 1.2 | Nunito Sans |

Regras: nenhum texto de leitura < 15px (rótulos legais/rodapé ≥ 14px, 4,5:1); linha de leitura ≤ 65 caracteres (`max-w-prose`/`max-w-[60ch]`); títulos com `text-balance`; `font-variant-numeric: tabular-nums` nos preços; sem itálico longo; sem texto justificado.
Use `clamp()` se preferir fluidez: `h2: clamp(1.875rem, 1.4rem + 2vw, 2.75rem)`; `display: clamp(2.25rem, 1.6rem + 3vw, 3.5rem)`.

### 2.4 Espaçamento e grid

- **Container:** `max-w-[var(--container-page)]` (1152px), `mx-auto`, padding lateral `px-5` (20px) mobile, `px-8` (32px) ≥ md, `px-10` ≥ xl.
- **Escala base:** múltiplos de 4px (Tailwind padrão). Espaço entre elementos de um bloco: 12/16/24px. Entre título da seção e conteúdo: 32px mobile, 48px desktop.
- **Ritmo entre seções:** `--spacing-section` (72px) no mobile, `--spacing-section-lg` (112px) em ≥ lg (padding vertical por seção). Alternar fundos para marcar o ritmo: `surface` → `brand-50` (faixa) → `surface` → `surface-alt` → `surface` → ... (ver seção 5).
- **Grid:** 4 colunas no mobile (gap 16px), 8 em md (gap 24px), 12 em lg+ (gap 32px). Cards do cardápio: 1 col (< sm), 2 col (sm–lg), 3 col (≥ lg).
- **Breakpoints:** sm 640 · md 768 · lg 1024 · xl 1280. Desenhar mobile primeiro (360 px de largura mínima), testar 360, 390, 768, 1024, 1440.

### 2.5 Raios, sombras, bordas e estados

- **Raios:** cards e imagens `--radius-card` (20px); botões/campos `--radius-control` (12px); selos e abas `--radius-pill`. Imagem do Hero: 28px em desktop (`rounded-[1.75rem]`).
- **Sombras:** `--shadow-card` em cards em repouso (muito sutil); `--shadow-float` só no botão flutuante. Sem sombras pesadas nem glassmorphism.
- **Bordas:** cards: 1px `line` (#E3D2B8) + sombra; controles: 2px (`line-strong` ou cor do botão); separadores: 1px `line`.
- **Estados (todos os interativos):**

| Estado | Regra |
|---|---|
| Repouso | conforme componente |
| Hover (só `@media (hover:hover)`) | botão primário → `action-700`; secundário → fundo `brand-50`; card → `translateY(-2px)` + sombra um nível acima; link → sublinhado espesso |
| Foco visível | `outline: 3px solid accent-500; outline-offset: 2px` (global, no template); em fundo escuro `brand-300`. Nunca `outline: none` sem substituto |
| Ativo/pressionado | `scale(0.98)` + cor 700 |
| Desabilitado | `opacity: .55` + `cursor: not-allowed` + `aria-disabled`; não usar para texto informativo (contraste de componentes desabilitados é isento, mas mantemos legível) |
| Carregando (mapa) | placeholder `surface-alt` com texto "Carregar mapa" |

- **Movimento:** transições 150–200 ms (`ease-out`) em cor/transform; entrada de seção opcional (fade + 12px de translate, 400 ms) via `IntersectionObserver` simples; **tudo desligado com `@media (prefers-reduced-motion: reduce)`** (sem translate, sem scroll suave, sem hover transform).

---

## 3. Estilo de imagens

- **Fonte:** enquanto não houver fotos reais, banco livre (Unsplash/Pexels, licença livre, comercial permitida); registrar autor e URL em `entregas/frontend.md` e creditar no rodapé (texto já previsto em `textos.md`). **Recomendação forte:** fotos reais da loja antes da produção.
- **Direção de arte:** luz natural quente, close em textura (casca, miolo, cobertura), fundo de madeira clara, linho ou bancada de inox sem marcas visíveis; sem pessoas reconhecíveis em destaque; sem logos/embalagens de terceiros. Evitar filtros saturados; ajustar levemente temperatura (+5 a +10 quente) para coerência.
- **Proporções (usar `aspect-*` para evitar CLS):**

| Onde | Proporção | Tamanho de origem | Obs. |
|---|---|---|---|
| Hero | 4:5 mobile (retrato) / 5:6 desktop | 1200×1500 | `object-cover`, foco no centro |
| Card do cardápio | 4:3 | 640×480 | `object-cover` |
| Encomenda: bolo e kit | 4:3 (mobile) / 1:1 (≥ lg) | 960×960 | |
| Sobre | 4:5 | 960×1200 | |
| Mapa estático | 16:9 | 1200×675 | |
| OG | 1200×630 | PNG/JPG | responsabilidade do SEO / design gráfico |

- **Formato e peso:** AVIF com fallback WebP (via `<picture>` ou `NgOptimizedImage` + `srcset`); **peso máx. 120 KB por foto de card, 200 KB para Hero e imagens grandes**; Hero com `fetchpriority="high"` e `priority` (LCP), as demais `loading="lazy"` e `decoding="async"`; `width`/`height` sempre declarados.
- **Tratamento:** bordas `--radius-card`; sem moldura; sobre foto de Hero, **nunca** texto por cima (texto fica ao lado/abaixo), o que garante contraste sem overlay. Quando a foto vier com fundo muito claro, adicionar `outline: 1px solid var(--color-line)` em `outline-offset: -1px`.
- **`alt`:** descritivo, em pt-BR, conforme `textos.md` (cada item já tem alt). Ícones decorativos `alt=""`/`aria-hidden="true"`. Foto-placeholder gerada pelo dev (sem foto ainda): bloco `surface-alt` com ícone de pão em SVG e `role="img"` + `aria-label` igual ao alt.
- **Ícones:** SVG inline, traço 2px, 24px, cor `currentColor` (conjunto sugerido: Lucide, licença ISC: `wheat`, `croissant`, `cake`, `clock`, `map-pin`, `phone`, `menu`, `x`, `check`, `chevron-down`). Ícone do WhatsApp: glifo SVG próprio simplificado (balão com telefone), **sem usar o logotipo oficial colorido** (evita questão de marca).

---

## 4. Componentes base

### 4.1 Logo provisório (logotipo tipográfico)
Não há logo. Provisório em texto: **"Pão Dourado"** em Fraunces 700, `brand-800`, precedido de um glifo de espiga (SVG simples, `brand-400`, decorativo `aria-hidden`). Altura 28px mobile / 32px desktop. Em fundo escuro: texto `brand-50` e glifo `brand-300`. O `design-grafico` pode substituir depois sem mudar o layout (reservar caixa de 160×40).

### 4.2 Botões
Altura mínima **48px** (alvo ≥ 44px), padding `px-6`, `--radius-control`, texto `label` 16px/700, ícone 20px à esquerda (gap 8px), transição de cor. Largura: `w-full` no mobile quando em coluna; `w-auto` ≥ sm.

| Variante | Fundo | Texto | Borda | Uso |
|---|---|---|---|---|
| **Primário (WhatsApp)** | `action-600` | #FFF (6,59:1) | — | Todos os "Pedir pelo WhatsApp", "Encomendar…" |
| **Secundário (outline)** | transparente | `brand-700` (7,58:1) | 2px `brand-700` | "Como chegar" |
| **Terciário (link)** | — | `accent-600` sublinhado 2px | — | "Ver o cardápio", "Fale com a gente" |
| **Primário em fundo escuro** | `brand-300` | `brand-900` (8,26:1) | — | CTA final e rodapé se o fundo for `brand-900` (alternativa ao verde; ver seção 5.10) |
| **Pedir (card)** | `brand-50` | `action-600`/`accent-600` | 2px `action-600` | Botão compacto no card (altura 44px) |
| **Compacto (header)** | `action-600` | #FFF | — | altura 44px, `px-5` |

Estados: ver 2.5. Texto nunca quebra em 2 linhas no desktop; no mobile pode (`min-h-12`, `py-3`, `text-center`).
Emoji: **nenhum** no botão (o ícone SVG basta).

### 4.3 Card de item do cardápio
Estrutura (de cima para baixo): foto 4:3 (radius superior) → corpo com `p-4` → nome (`card-title`, `ink`) → descrição (`small`, `ink-soft`, até 3 linhas) → linha final com **preço** (`price`, `accent-600`) à esquerda e botão **Pedir** (4.2 "Pedir (card)") à direita.
Fundo `#FFFFFF`, borda 1px `line`, `--radius-card`, `--shadow-card`. O card inteiro **não** é link (só o botão Pedir é focável), para evitar alvo duplo. Altura uniforme na grade (`h-full flex flex-col`, linha de preço `mt-auto`).
Variantes:
- **Sem preço (`R$ [PREENCHER]`):** mostrar "Consulte" em `ink-mute`, peso 700.
- **"A partir de":** prefixo `small` `ink-mute` + preço.
- **Sem foto:** bloco `surface-alt` 4:3 com ícone de pão (seção 3, item `alt`), nunca card sem bloco de imagem (mantém grade).

### 4.4 Abas de categoria (cardápio)
Padrão WAI-ARIA Tabs (`role="tablist"` com `aria-label="Categorias do cardápio"`, `role="tab"` + `aria-selected`/`aria-controls`, `role="tabpanel"`; setas ←/→ movem, Home/End vão ao primeiro/último, Tab entra no painel).
Visual: pílulas de 48px de altura, `px-5`; inativa = fundo `surface`, texto `brand-700`, borda 2px `line-strong`; ativa = fundo `brand-700`, texto #FFF (7,82:1), borda `brand-700`, ícone de check de 16px à esquerda (não só cor). Mobile: lista rolável horizontalmente (`overflow-x-auto`, `snap-x`, sem barra visível), com a aba ativa sempre trazida para a área visível (`scrollIntoView({inline:'center'})` fora de `prefers-reduced-motion` ou com `behavior:'auto'`) e gradiente lateral sutil nas bordas indicando rolagem. Desktop: pílulas centralizadas, em linha.

### 4.5 Selo "Aberto hoje"
Pílula `brand-50` + borda 1px `brand-200`, ponto de 8px `action-600` (texto é o que informa; o ponto é decorativo, `aria-hidden`), texto `label` `action-600` (6,04:1). Variante fechado: ponto `ink-mute`, texto `ink-soft`. Atualizado em `afterNextRender` (relógio do navegador; SSR renderiza versão neutra "Confira nosso horário" se não souber o horário); `aria-live="off"`.

### 4.6 Tabela de tamanhos (encomendas)
Tabela semântica `<table>` com `<caption class="sr-only">`, 3 colunas (Tamanho | Rende | A partir de). Cabeçalho `brand-800` com texto `brand-50`, linhas zebradas `surface`/`brand-50`, preço `accent-600` 800. Em < 480px, vira lista de cartões empilhados com `<dl>` (rótulo à esquerda em `ink-mute`, valor à direita) mantendo semântica de leitura. Linha vazia `[PREENCHER]` exibe "A combinar" em `ink-mute`.

### 4.7 Campo de formulário
**Não há formulário** na landing (Backend: não). Padrão reservado, caso apareça: altura 48px, borda 2px `line-strong`, raio 12px, rótulo visível acima (nunca só placeholder), foco com anel de 3px `accent-500`, erro em `accent-600` + ícone + texto (não só cor), `aria-describedby` para a mensagem.

### 4.8 Header e menu mobile
- **Desktop (≥ lg):** barra fixa (`sticky top-0`), altura 72px, fundo `surface` com 92% de opacidade + `backdrop-blur-sm` (fallback sólido) e borda inferior 1px `line` que aparece ao rolar (> 8px). Esquerda logo; centro menu (Cardápio · Encomendas · Sobre · Visite-nos) em 16px/700 `ink`, hover/ativo com sublinhado 3px `brand-400` (item ativo por `IntersectionObserver` + `aria-current="location"`); direita botão primário compacto.
- **Mobile:** altura 64px. Esquerda logo; direita **botão de ícone do WhatsApp** (44×44, fundo `action-600`, ícone branco, `aria-label` "Pedir pelo WhatsApp") e **hambúrguer** (44×44, borda 2px `line-strong`, `aria-label` "Abrir menu", `aria-expanded`, `aria-controls`).
- **Menu aberto:** painel que desliza de cima (ou `<dialog>`), fundo `surface`, ocupa a largura toda sob o header; links em 20px/700, cada um com altura 56px e divisor `line`; botão "Pedir pelo WhatsApp" em largura total ao fim; botão fecha ("Fechar menu") com `Esc`; foco preso dentro do painel enquanto aberto, volta ao botão ao fechar; `body` sem rolagem. Fechar ao clicar em link.
- **Link "Pular para o conteúdo"** é o primeiro elemento focável (classe `.skip-link` do template), visível ao receber foco.
- `scroll-margin-top: 80px` nas seções (`scroll-mt-20`) para o header fixo não cobrir o título.

### 4.9 Botão flutuante de WhatsApp (só mobile, < lg)
Círculo **56×56px** (alvo > 44px), fundo `action-600`, ícone branco 28px, `--shadow-float`, `position: fixed; right: 16px; bottom: calc(16px + env(safe-area-inset-bottom))`, `z-index: 40`. `aria-label="Pedir pelo WhatsApp"`. Regras para **não cobrir conteúdo**: (a) aparece só **depois** do Hero (quando o CTA do Hero sai da tela, via `IntersectionObserver`), (b) some quando a seção **CTA final** e o rodapé estão visíveis (já têm botão próprio), (c) `padding-bottom` extra de 88px no rodapé e em seções com botões ao fim para nunca esconder links, (d) sem texto no mobile (só ícone) para ocupar pouco espaço. Animação de entrada: fade + translate 8px (200 ms), desligada em `prefers-reduced-motion`. Evento `whatsapp_click` com `location: floating`.

### 4.10 Rodapé
Fundo `brand-900`, texto `brand-50`/`brand-100`, links sublinhados ao hover, foco `brand-300`. Estrutura detalhada em 5.11.

### 4.11 Link externo
Ícone "abrir em nova aba" (12px) após o texto, `aria-hidden`; texto oculto "(abre em nova aba)" em `sr-only`; `rel="noopener noreferrer"`.

---

## 5. Layout de cada seção da Home

Ordem e IDs conforme `estrategia.md`/`textos.md`. Fundos: cada seção em `<section>` com `aria-labelledby` apontando para o H2. Todas usam o container da seção 2.4 e o ritmo da seção 2.4.

Visão geral de fundos:
`header` surface → `#inicio` surface → faixa de diferenciais `brand-50` → `#cardapio` surface → `#encomendas` surface-alt → `#sobre` surface → prova social `brand-50` (se existir) → `#visite` surface → FAQ surface-alt → CTA final `brand-900` → rodapé rodapé `brand-900` (com borda superior 1px `brand-700`).

### 5.1 Header fixo
Ver 4.8. Hierarquia: logo > botão WhatsApp > menu. Sem mudança de altura ao rolar (evita CLS).

### 5.2 Hero (`#inicio`)
Fundo `surface`; detalhe decorativo discreto: mancha circular `brand-100` (opacidade 60%) atrás da foto, `aria-hidden`, sem peso extra (CSS puro).
- **Desktop (≥ lg):** grade 12 col: texto em 7 col à esquerda, foto em 5 col à direita (4:5, raio 28px). Alinhamento à esquerda. Ordem vertical do texto: selo "Aberto hoje" → **H1** (`display`, `brand-900`, máx. 12 palavras) → subtítulo `lead` (`ink-soft`, máx. 52ch) → linha de apoio `small` `ink-mute` (fornadas) → botões lado a lado (primário + secundário, gap 16px) → opcional microlinha de confiança (ícone `clock` + "Retire sem fila"). Padding vertical: 96px topo (abaixo do header) / 112px base. Altura da seção ≈ 640–720px: o CTA sempre acima da dobra em 1366×768.
- **Mobile:** coluna única. Ordem: selo → H1 → subtítulo → botões (**empilhados, largura total**, primário primeiro) → linha de apoio → **foto** (4:5, `w-full`, raio 20px) abaixo. Foto abaixo dos botões garante CTA acima da dobra em 360×640; a foto é LCP, com `fetchpriority="high"`. Padding vertical 32px topo / 56px base.
- **Interação:** nenhuma animação de entrada além de fade do selo (opcional). Sem carrossel, sem vídeo.
- **Estado do selo:** ver 4.5.

### 5.3 Faixa de diferenciais
Fundo `brand-50`, padding vertical 40px (mobile) / 56px (desktop), sem H2 visível (usar `<h2 class="sr-only">Por que a Pão Dourado</h2>`).
- **Desktop:** 3 colunas iguais, separadas por divisor vertical 1px `line`; cada item: ícone em círculo 48px (`brand-100` com ícone `brand-800`), título (`card-title`, `ink`), frase `small` `ink-soft`; alinhamento à esquerda ao lado do ícone (ícone à esquerda, texto à direita, gap 16px).
- **Mobile:** 3 itens empilhados, mesma disposição horizontal ícone+texto, separados por linha horizontal 1px `line`. Sem carrossel.
- Textos com `[PREENCHER]` exibem normalmente; o dev renderiza o placeholder como texto comum até a troca (mas o QA sinaliza antes da produção).

### 5.4 Cardápio (`#cardapio`)
Fundo `surface`.
- **Cabeçalho:** H2 `h2` `brand-900` + parágrafo `body` `ink-soft` (máx. 60ch). Alinhado à esquerda no mobile e desktop (a landing é conversacional, não centralizada).
- **Abas:** componente 4.4, logo abaixo do parágrafo (margem 24px/32px).
- **Painel:** grade de cards (4.3). **Decisão:** com 4 itens por categoria (catálogo base): 1 coluna (< 640), 2 colunas (≥ 640, ficando 2×2) e 4 colunas (≥ 1280, `xl`). Se o cliente passar a 6 itens por categoria: 1 / 2 / 3 colunas (3 a partir de `lg`). Gap 16px (mobile) / 24px (desktop).
- **Troca de aba:** conteúdo troca sem recarregar, com fade rápido de 150 ms (desligado com reduced-motion); só o painel ativo está no DOM acessível (`hidden` nos demais; SSR renderiza todos, e o prerender mantém o texto indexável). Foco permanece na aba.
- **Nota** (`small`, `ink-mute`, ícone de informação): "Cardápio sujeito à disponibilidade da fornada…" logo abaixo da grade.
- **Rodapé da seção:** card-faixa `brand-50` com borda 1px `brand-200`, padding 24px: texto de apoio ("Não achou o que procura?…") + botão primário "Pedir pelo WhatsApp" (largura total no mobile; à direita no desktop, texto à esquerda).
- **Estados:** erro de dados → bloco `surface-alt` com texto "Não conseguimos carregar o cardápio agora. Peça pelo WhatsApp." + botão primário. Item sem preço: "Consulte".
- **Eventos:** `menu_tab_change` (categoria).

### 5.5 Encomendas (`#encomendas`)
Fundo `surface-alt`, alta densidade informativa, mas com hierarquia clara.
- **Cabeçalho:** H2 (a keyword "Bolo de aniversário em Indaiatuba…") + parágrafo.
- **Desktop (lg):** 2 colunas (7/5). **Esquerda:** H3 "Como encomendar" com os **3 passos** em lista ordenada (`<ol>`), cada passo: número em círculo 40px `brand-700`/#FFF (7,82:1) + título em 800 + texto `small`; conectados por linha vertical tracejada `line-strong` (decorativa). Abaixo, H3 "Tamanhos e valores" com a tabela (4.6), lista de sabores e nota, e botão primário **Encomendar meu bolo**. **Direita:** foto do bolo (1:1, raio 20px), sticky no topo (`lg:sticky lg:top-24`).
- **Depois:** bloco do **kit café da manhã** em card largo `#FFFFFF` (borda `line`, `shadow-card`): foto 4:3 à esquerda (5 col) + texto à direita (7 col): H3, descrição, "A partir de R$ …" (`price`), botão **Encomendar kit café da manhã** (primário). Marcado visualmente como "Suposição de produto" **apenas no documento**, nunca no site (no site só o texto do copy).
- **Mobile:** coluna única, ordem: H2 → parágrafo → foto do bolo (4:3) → H3 passos (lista vertical) → H3 tamanhos (tabela vira cartões) → botão (largura total) → card do kit (foto no topo, texto abaixo, botão largura total).
- **Interação:** nenhuma animação; passos são estáticos (sem acordeão).

### 5.6 Sobre (`#sobre`)
Fundo `surface`.
- **Desktop:** 2 colunas (5/7): foto 4:5 à esquerda (raio 20px, ligeiramente rotacionada **0°**: sem rotação, evita borrão), texto à direita: H2, 3 parágrafos (`body`, máx. 60ch, espaçamento 16px), link terciário **Ver o cardápio**. Um destaque tipográfico opcional: citação curta do 1º parágrafo em Fraunces 600 22px `brand-700`, só se o cliente aprovar um texto real (não inventar).
- **Mobile:** foto 4:5 em cima (full width, raio 20px), texto embaixo; link terciário ao fim com altura de toque 44px.
- Fotos de mãos/massa devem priorizar o processo; se vier foto da equipe, manter proporção e `object-position` no rosto.

### 5.7 Prova social (opcional; ocultar se não houver depoimentos reais)
Fundo `brand-50`. **Regra de renderização:** a seção só existe no DOM se houver ≥ 1 depoimento sem `[PREENCHER]`; sem dados, nem H2 nem âncora aparecem (e o menu não a lista, mesmo porque ela não está no menu).
- **Desktop:** H2 à esquerda; nota do Google (estrelas decorativas + texto "X,X de 5…") em `price`; 3 cartões de depoimento lado a lado (`#FFFFFF`, borda `line`, raio 20px, padding 24px): aspas grandes decorativas em `brand-300` (aria-hidden), texto `body` `ink`, rodapé `small` `ink-soft` "Nome, bairro". Link terciário "Ver avaliações no Google" abaixo.
- **Mobile:** cartões empilhados (sem carrossel, para acessibilidade e leveza).
- Semântica: `<blockquote>` + `<footer>`/`<cite>`; estrelas com `aria-hidden` e o valor da nota escrito em texto.
- Estado com 1–2 depoimentos: grade centraliza os existentes (`justify-center`).

### 5.8 Visite-nos (`#visite`)
Fundo `surface`.
- **Desktop:** 2 colunas (5/7). **Esquerda** (informações em `<dl>` com ícones de 24px `brand-700`): endereço, horário (tabela/`<dl>` por faixa de dias, linha de hoje em destaque `brand-50` + peso 700 via `afterNextRender`), pagamento, entrega, telefone (`tel:`), todos em `body`; abaixo, botões: primário **Pedir pelo WhatsApp** + secundário **Como chegar**, lado a lado. **Direita:** mapa 16:9/4:3 (raio 20px).
- **Mapa (leve e privado):** por padrão **imagem estática** (WebP, `[PREENCHER]`) com botão central "Carregar mapa" (secundário, sobre faixa `#FFFFFF` 90%) que, ao clique, troca pelo `<iframe loading="lazy" title="Mapa com a localização da Padaria Pão Dourado em Indaiatuba">`; assim nenhum dado vai ao Google antes do consentimento (coerente com `/privacidade`) e o Lighthouse não sofre. Sem imagem estática ainda: bloco `surface-alt` com ícone `map-pin`, endereço e botão "Como chegar".
- **Mobile:** ordem: H2 → informações → botões (empilhados, largura total) → mapa (16:9).
- Horário e endereço são texto real (não imagem), para SEO e `Bakery` schema.

### 5.9 FAQ
Fundo `surface-alt`.
- **Estrutura:** H2 à esquerda (desktop, 4 col) com link "Outra dúvida? Fale com a gente pelo WhatsApp" (terciário) abaixo; à direita (8 col) lista de **5 perguntas em acordeão** (`<details>/<summary>` nativo ou botões com `aria-expanded`). Mobile: tudo em coluna, H2 → acordeão → link.
- **Item:** `#FFFFFF`, borda 1px `line`, raio 16px, gap 12px entre itens; cabeçalho com altura mín. 56px, `card-title`, chevron 24px à direita que gira 180° (sem animação em reduced-motion); conteúdo `body` `ink-soft` com padding 16px/20px. Foco no summary com anel de 3px. Só um aberto por vez **não** é obrigatório (permitir vários).
- **Interação:** `faq_open` ao abrir. Todo o texto fica no DOM (SEO/`FAQPage`).

### 5.10 CTA final
Fundo `brand-900`, texto `brand-50` (13,63:1), alinhamento **centralizado** (única seção centralizada; isso marca o fechamento). Decoração: padrão sutil de grãos/espigas em `brand-800` com opacidade 40% (SVG inline leve, `aria-hidden`), sem peso.
- Conteúdo: H2 (`h2`, `brand-50`) → parágrafo `lead` (`brand-100`, 12,14:1, máx. 48ch) → botão primário grande (altura 56px, `px-8`). **Cor do botão nesta seção:** `brand-300` com texto `brand-900` (8,26:1) para se destacar do fundo escuro (o verde `action-600` tem só 2,26:1 contra `brand-900`, abaixo do mínimo de 3:1 para limites de UI; por isso a troca). Foco neste botão: `outline-color: #FFFFFF` (14,87:1 sobre `brand-900`), para não se confundir com o próprio fundo `brand-300`.
- Mobile: mesmo layout; botão em largura total; padding vertical 64px.
- Aqui o botão flutuante some (4.9).

### 5.11 Rodapé
Fundo `brand-900` com borda superior 1px `brand-700`, texto `brand-100` (12,14:1), padding 56px/32px.
- **Desktop:** 4 colunas: (1) logo (versão clara) + descrição curta + redes (ícones 44px, `aria-label` conforme textos); (2) Contato (WhatsApp, e-mail se houver, endereço); (3) Horário; (4) Links (Cardápio · Encomendas · Visite-nos · Política de privacidade). Abaixo, faixa separada por 1px `brand-700`: © / CNPJ / crédito das fotos em `small` (14px, `brand-100`).
- **Mobile:** empilhado na ordem: logo+descrição → contato → horário → links → redes → legal. Links de rodapé com altura de toque ≥ 44px (padding vertical 10px).
- Links em `brand-100` com sublinhado; foco em `brand-300`. Elementos sem dado (`[PREENCHER]`, rede inexistente) são omitidos pelo dev conforme `textos.md`.

### 5.12 Páginas complementares (para o dev)
- **`/privacidade`:** coluna única `max-w-prose`, fundo `surface`, H1 `h2`-escala, H2 `h3`-escala, listas com marcadores `brand-500`, header e rodapé iguais; botão "Voltar para a página inicial" terciário no topo e no fim.
- **404:** centralizada; H1 `display`; parágrafo; botão primário (verde) "Voltar para o início" e secundário (outline) "Pedir pelo WhatsApp", conforme `textos.md`, mais o link "Ver o cardápio". Ilustração opcional decorativa (pão estilizado em SVG, 160px, `alt=""`).

---

## 6. Acessibilidade (resumo para implementação)

- **Meta:** WCAG 2.2 AA. Contrastes: tabela 2.2 (todos passam; usar apenas as combinações listadas).
- **Foco:** anel 3px (`accent-500`; `brand-300` ou branco em fundo escuro), `outline-offset: 2px`; ordem de foco = ordem visual; nada com `tabindex > 0`; foco nunca preso, exceto no menu mobile aberto (com `Esc` e retorno do foco). Foco não pode ficar atrás do header fixo (`scroll-padding-top: 5rem` no `html`).
- **Alvos de toque:** ≥ **44×44px** para tudo (botões 48px; ícones 44px; links de rodapé 44px de altura; aba 48px). Espaçamento mínimo de 8px entre alvos vizinhos (inclusive botão flutuante vs. conteúdo).
- **Landmarks e ordem de leitura:** `<header>` (com `<nav aria-label="Principal">`), `<main id="conteudo">` (alvo do skip link), `<section aria-labelledby>` por seção, `<footer>` com `<nav aria-label="Rodapé">`. Um único H1 (Hero); H2 por seção; H3 apenas dentro de Encomendas; sem pular níveis. Ordem do DOM = ordem visual (a foto do Hero vem depois do texto no DOM, mesmo que fique à direita).
- **Idioma/semântica:** `lang="pt-BR"`; `<table>` para a tabela de tamanhos; `<dl>` para informações de contato e horário; `<ol>` nos passos; `<blockquote>` nos depoimentos.
- **Teclado:** abas com setas; acordeão com Enter/Espaço; menu com `Esc`; nenhum conteúdo só no hover.
- **Leitores de tela:** textos `aria-label` e "(abre em nova aba)" conforme `textos.md`; ícones decorativos `aria-hidden="true"`; selo "Aberto hoje" e botão flutuante sem `aria-live` agressivo; mapa com `title`.
- **Movimento:** `prefers-reduced-motion: reduce` desliga scroll suave (já no template), fade/translate de entrada, hover com `transform`, giro do chevron e animação do botão flutuante. Nada pisca, nada auto-rola, nenhum carrossel automático.
- **Zoom/responsivo:** funcionar até 200% de zoom e 320px de largura sem rolagem horizontal (exceto a faixa de abas, que rola de propósito); texto em `rem`; sem `maximum-scale`/`user-scalable=no`.
- **Cor:** informação nunca só por cor (aba ativa com check, selo com texto, erro com ícone + texto).
- **Imagens:** `alt` conforme `textos.md`; sem texto dentro de imagens.

---

## 7. Referências consultadas (MCP)

Usadas **só para estrutura/comportamento**; nenhum visual copiado.
- **21st (`find`, consulta "bakery menu section with category tabs and product cards")** — sites retornados: `buttercms.com/07-section`, `planetscale.com/04-section`, `www.productboard.com/10-section`, `www.gitbook.com/03-section`, `velt.dev/18-section`, `payloadcms.com/03-section`. Nenhum é de padaria nem serve visualmente. Aproveitado apenas o padrão de **abas em linha acima de um painel de conteúdo** (item 4.4). Nenhum código foi copiado.
- **shadcn (`search_items_in_registries`, "tabs")** — `@shadcn/tabs` e `@shadcn/tabs-demo`: usados só como confirmação do padrão ARIA de abas (roles/teclado). Não é dependência: o dev implementa em Angular com signals.
- Itens sem consulta (cards, acordeão de FAQ, rodapé): estruturas triviais definidas por HTML semântico (`<details>`/`<dl>`).

---

## 8. Pendências e observações para o dev-frontend / orquestrador

1. **Fotos:** banco livre provisório (listar autor/URL ao usar); trocar por fotos reais antes de produção.
2. **Logo:** provisório tipográfico (4.1); `design-grafico` pode entregar SVG/favicon/OG depois (não bloqueia).
3. **Fontes:** confirmar self-hosting (`@fontsource-variable/fraunces`, `@fontsource-variable/nunito-sans`) para evitar chamada ao Google Fonts (privacidade/LGPD e desempenho).
4. **Placeholders:** o design cobre estados `Consulte`, `A combinar` e seção de prova social oculta; **nenhum dado foi inventado**.
5. **Seção de cardápio:** a grade responde ao número real de itens (4–6 por categoria); ver decisão de colunas em 5.4.
6. **Mapa:** imagem estática + "Carregar mapa" (5.8); o link "Como chegar" depende de `[PREENCHER: link do Maps]`.
7. **Botão no CTA final:** usa `brand-300`/`brand-900` (e não o verde) por contraste; é a única exceção à regra "WhatsApp = verde".
8. **Contraste (reprovados, evitar):** `brand-500` para texto (3,35:1), `brand-300/400` para texto em fundo claro, verde #25D366 com branco, `accent-500` em fundo escuro (2,67:1 com `brand-900`), `action-600` sobre `brand-900` (2,26:1) e `brand-700` sobre `brand-900` (1,90:1).

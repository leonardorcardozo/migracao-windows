# Estratégia — Padaria Pão Dourado

> Cliente **fictício** (teste da agência). Dados de contato são exemplos. Tudo que não veio no briefing está marcado como **Suposição** ou `[PREENCHER: ...]`.
> Autor: estrategista · Data: 2026-12-21

---

## 1. Resumo do negócio e objetivo do site

A Padaria Pão Dourado é uma padaria e confeitaria artesanal em Indaiatuba-SP. Vende pães, salgados, bolos, doces e cafés no balcão e aceita encomendas, principalmente de bolos e kits de café da manhã.

**Entrega:** landing page de página única, feita para converter.

**Objetivo principal (mensurável):** gerar pedidos e encomendas pelo WhatsApp.
- **Meta:** chegar a **≥ 8% de cliques no WhatsApp por sessão** (evento `whatsapp_click` ÷ sessões) nos 60 dias depois do lançamento. **Suposição:** é um benchmark para landing page local com um único CTA. Revisar depois de 30 dias de dados.

## 2. Público-alvo

### Persona 1: Carla, 38 anos, mãe que organiza a casa (principal)
- **Quem:** mora em Indaiatuba, tem filhos em idade escolar e trabalha em horário comercial.
- **Dor:** quer pão fresco e café da manhã bom sem perder tempo. Para aniversários e festas da família, precisa de um bolo confiável e não quer surpresa no dia.
- **O que decide a compra:** confiança (fotos reais, avaliações), prazo de encomenda claro, preço visível ou faixa de preço, facilidade de pedir (WhatsApp) e localização ou entrega perto de casa.
- **Dispositivo:** celular (≥ 80%, **Suposição**).
- **De onde chega:** busca no Google/Maps ("padaria perto de mim", "bolo de aniversário Indaiatuba"), Instagram e indicação em grupo de WhatsApp do condomínio ou bairro.

### Persona 2: Rafael, 30 anos, profissional/morador de condomínio (secundária)
- **Quem:** casal jovem ou pessoa que trabalha em home office em Indaiatuba.
- **Dor:** quer um café da manhã especial no fim de semana ou um mimo (cesta/kit) para presentear, com retirada rápida.
- **O que decide a compra:** qualidade artesanal (fermentação natural, ingredientes), visual dos produtos e rapidez na resposta.
- **Dispositivo:** celular.
- **De onde chega:** Google Maps, Instagram e iFood/99Food (compara com apps de delivery).

## 3. Proposta de valor

> **"Pão quentinho e bolos feitos à mão todo dia em Indaiatuba: peça pelo WhatsApp e retire sem fila."**

**3 diferenciais (todos Suposição; o cliente precisa confirmar e comprovar):**
1. **Fornadas ao longo do dia** (ex.: 6h, 11h e 16h). Prova: mostrar os horários das fornadas no site. `[PREENCHER: horários reais das fornadas]`
2. **Produção artesanal na própria loja** (massa feita na casa, sem pré-mistura congelada). Prova: foto da produção/bancada e nome do padeiro ou confeiteiro. `[PREENCHER: confirmar processo e nome]`
3. **Encomenda de bolos com prazo claro** (ex.: pedido com 48 h de antecedência e confirmação pelo WhatsApp). Prova: passo a passo da encomenda na página. `[PREENCHER: prazo mínimo real]`

> Evitar diferenciais vagos ("o melhor pão da cidade") sem prova. Não citar prêmios ou depoimentos que não existam.

## 4. Tom de voz

**Acolhedor · Simples · Apetitoso**

| Dizer | Não dizer |
|---|---|
| "Saiu fornada agora. Garanta o seu pão francês quentinho." | "Oferecemos produtos de panificação de alta qualidade." |
| "Encomende o bolo do aniversário com 2 dias de antecedência, e a gente confirma tudo pelo WhatsApp." | "Solicite seu orçamento através de nossos canais de atendimento." |
| "Feito aqui, todo dia." | "O melhor e mais premiado da região!" (sem prova) |

Use frases curtas, segunda pessoa ("você") e verbos de ação. Sem gírias forçadas e sem excesso de emoji (no máximo 1 no botão, se o design aceitar).

## 5. CTAs

### CTA principal: pedir/encomendar pelo WhatsApp
- **Ação:** abrir conversa no WhatsApp com mensagem pré-preenchida.
- **Texto do botão:** "Pedir pelo WhatsApp" (variação na seção de bolos: "Encomendar meu bolo").
- **Destino (geral):** `https://wa.me/5519999990000?text=Ol%C3%A1%2C%20Padaria%20P%C3%A3o%20Dourado!%20Vim%20pelo%20site%20e%20quero%20fazer%20um%20pedido.`
  - Mensagem: "Olá, Padaria Pão Dourado! Vim pelo site e quero fazer um pedido."
- **Destino (encomenda de bolo):** mensagem: "Olá! Vim pelo site e quero encomendar um bolo. Data: __ · Sabor: __ · Tamanho: __"
- **Destino (item do cardápio):** cada card pode ter um link "Pedir" com a mensagem "Olá! Vim pelo site e quero pedir: <nome do item>."
- **Onde aparece:** header (botão compacto), Hero, Cardápio (por item + no fim da seção), Encomendas, CTA final e **botão flutuante fixo no mobile** (canto inferior direito, não pode cobrir conteúdo).

### CTA secundário: como chegar (Google Maps)
- **Texto:** "Como chegar"
- **Destino:** link do Google Maps da loja. `[PREENCHER: endereço / link do Maps]`
- **Onde aparece:** Hero (botão secundário, estilo outline), seção Visite-nos e rodapé.

## 6. Arquitetura de páginas

| Página | Slug | URL | Objetivo |
|---|---|---|---|
| Home (landing) | `home` | `/` | Converter visita em conversa no WhatsApp |
| Política de privacidade | `privacidade` | `/privacidade` | LGPD/analytics (página simples de texto, `noindex` opcional) |
| 404 | — | `/**` | Levar de volta à home e ao WhatsApp |

### Seções da Home, em ordem (âncoras para o menu)

1. **Header fixo:** logo, menu âncora (Cardápio · Encomendas · Sobre · Visite-nos) e botão "Pedir pelo WhatsApp". No mobile: logo + hambúrguer + ícone do WhatsApp.
2. **Hero (`#inicio`):** mostrar em 3 segundos o que é, onde fica e como pedir.
   - Conteúdo: H1 com a palavra-chave principal (ex.: "Padaria artesanal em Indaiatuba"), subtítulo com a proposta de valor, CTA principal + CTA secundário, selo "Aberto hoje até [PREENCHER]h" e uma foto de pães/bolo (destaque).
3. **Faixa de diferenciais:** 3 ícones + frase curta (fornadas do dia, feito na casa, encomenda fácil).
4. **Cardápio (`#cardapio`):** mostrar variedade e preço para reduzir dúvidas.
   - Abas ou filtros por categoria: **Pães · Salgados · Bolos e doces · Cafés**.
   - **6 itens em destaque por categoria** (até 24 no total; mínimo 4 por categoria), cada um com nome, descrição curta (≤ 90 caracteres), preço `[PREENCHER: R$]`, foto e link "Pedir".
   - Nota: "Cardápio sujeito à disponibilidade da fornada."
5. **Encomendas de bolos e kits (`#encomendas`):** converter quem tem ocasião (aniversário, café da manhã de presente).
   - 3 passos: escolha sabor e tamanho → envie a data pelo WhatsApp → retire ou receba.
   - Tabela de tamanhos/faixas `[PREENCHER: tamanhos, rendimento, preço a partir de]`, prazo mínimo `[PREENCHER]` e CTA "Encomendar meu bolo".
   - Kit café da manhã (Suposição de produto): descrição e preço `[PREENCHER]`.
6. **Sobre (`#sobre`):** criar confiança e humanizar.
   - 2–3 parágrafos curtos sobre a história e o processo, foto da equipe ou da produção e o nome do padeiro `[PREENCHER]`. Nada inventado: o copywriter escreve com placeholders.
7. **Prova social:** 3 depoimentos `[PREENCHER: depoimentos reais com nome e bairro / nota do Google]`. Se não houver, **ocultar a seção** (não inventar).
8. **Visite-nos (`#visite`):** mostrar como chegar.
   - Endereço, horário por dia da semana, mapa (embed com carregamento lazy ou imagem estática + link), formas de pagamento e se faz entrega e onde (bairros/taxa) `[PREENCHER]`.
9. **FAQ curto (4–5 perguntas):** tirar objeções e ganhar SEO de cauda longa.
   - Com quantos dias encomendar bolo? Fazem entrega? Têm opções sem lactose ou sem glúten? Aceitam Pix/cartão? Abrem domingo?
10. **CTA final:** "Bateu fome? Peça agora pelo WhatsApp" + botão.
11. **Rodapé:** nome, endereço, telefone/WhatsApp, horário, redes `[PREENCHER]`, link de privacidade e CNPJ `[PREENCHER]`.

## 7. Palavras-chave

> Volumes não medidos (sem ferramenta paga). Prioridade definida por intenção e relevância local. **Suposição.**

| Tipo | Palavra-chave | Intenção | Onde entra |
|---|---|---|---|
| Principal | padaria em Indaiatuba | Local/transacional | `<title>`, H1 do Hero, meta description |
| Secundária | padaria artesanal Indaiatuba | Local/transacional | H1/subtítulo, Sobre |
| Secundária | bolo de aniversário Indaiatuba | Transacional | H2 de Encomendas |
| Secundária | encomenda de bolo Indaiatuba | Transacional | Encomendas, FAQ |
| Secundária | café da manhã Indaiatuba | Local | Cardápio (Cafés), kit café da manhã |
| Cauda longa | padaria aberta domingo Indaiatuba | Local/navegacional | Visite-nos (horário), FAQ |
| Cauda longa | pão de fermentação natural Indaiatuba | Transacional | Cardápio (Pães), se o cliente confirmar |
| Cauda longa | padaria perto de mim / padaria no [PREENCHER: bairro] Indaiatuba | Local | Visite-nos, schema `Bakery` |
| Cauda longa | kit café da manhã para presente Indaiatuba | Transacional | Encomendas |
| Cauda longa | bolo sem lactose Indaiatuba | Transacional | FAQ (só se oferecer) |

**Notas para o SEO:** schema.org `Bakery` (LocalBusiness) com endereço, horário, telefone, `priceRange` e `menu`; `FAQPage` para o FAQ. O Google Business Profile é o canal nº 1 desse público. Recomendar ao cliente que crie ou otimize o perfil (fora do escopo do site).

## 8. Conteúdos e imagens necessários

**O cliente precisa fornecer (`[PREENCHER]`):**
- Endereço completo, bairro, link do Google Maps e horário de funcionamento por dia.
- Lista do cardápio: nomes, descrições e preços (mínimo 4 itens por categoria).
- Encomendas: sabores, tamanhos, rendimento, preço a partir de e prazo mínimo.
- Se faz entrega, para onde vai e quanto custa; formas de pagamento.
- História curta da padaria e nome do padeiro ou confeiteiro.
- Depoimentos reais ou nota no Google; links das redes sociais; CNPJ.
- Logo (se não houver, o designer cria um logotipo tipográfico provisório).

**Banco de imagens livre (Unsplash/Pexels, licença livre), enquanto não houver fotos reais:**
- Hero: pães artesanais na bancada, luz quente.
- Cardápio: pão francês, pão de fermentação natural, coxinha/salgados, bolo confeitado, sonho/doces, xícara de café.
- Encomendas: bolo de aniversário simples e elegante; cesta de café da manhã.
- Sobre: mãos sovando massa / forno.
- Todas em WebP/AVIF, com `alt` descritivo. Recomendação forte: trocar por **fotos reais** antes da produção, porque fotos reais aumentam a confiança.

## 9. Backend

**Backend: não**

O objetivo é conversa no WhatsApp, e o link `wa.me` com mensagem pré-preenchida resolve sem servidor. Não há formulário, login, pagamento online nem cardápio dinâmico. O cardápio fica em um arquivo de dados estático (ex.: `menu.ts`/JSON) no próprio frontend, fácil de atualizar. Isso evita custo e manutenção de API e mantém o site 100% estático (prerender), o que ajuda no Lighthouse.
*Reavaliar se o cliente pedir no futuro:* pedidos online com pagamento, painel para editar o cardápio ou formulário de encomenda com e-mail.

## 10. Métricas de sucesso e eventos

**KPIs:**
- Taxa de clique no WhatsApp por sessão ≥ 8% (meta principal).
- Cliques em "Como chegar".
- Lighthouse ≥ 90 nas 4 categorias; LCP < 2,5 s no mobile.
- Posição orgânica para "padaria em Indaiatuba" e "bolo de aniversário Indaiatuba" (acompanhar no Search Console).

**Eventos a rastrear** (GA4 ou Plausible/Cloudflare Web Analytics, que dispensam banner de cookies, **Suposição: preferir analytics sem cookies**):

| Evento | Quando | Parâmetros |
|---|---|---|
| `whatsapp_click` | Clique em qualquer link do WhatsApp | `location` (header, hero, menu_item, encomendas, cta_final, floating), `item_name` (quando for item do cardápio) |
| `directions_click` | Clique em "Como chegar" | `location` |
| `menu_tab_change` | Troca de categoria no cardápio | `category` |
| `phone_click` | Clique em `tel:` | `location` |
| `faq_open` | Abertura de pergunta do FAQ | `question` |
| `scroll_depth` | 50% / 90% | — |

## 11. Suposições e perguntas em aberto

**Suposições adotadas:**
1. Os 3 diferenciais (fornadas ao longo do dia, produção na casa, encomenda com prazo claro) são hipóteses típicas do ramo e precisam de confirmação.
2. A loja tem retirada no balcão; entrega própria ainda não está confirmada.
3. O kit café da manhã existe ou pode ser oferecido.
4. A maioria do público acessa pelo celular e chega pelo Google/Maps e Instagram.
5. Meta de 8% de cliques no WhatsApp por sessão.
6. Analytics sem cookies (sem banner de consentimento); haverá uma página de privacidade simples.
7. O número de WhatsApp (19) 99999-0000 é fictício e deve ser trocado antes da produção.

**Perguntas em aberto para o cliente:**
1. Endereço, bairro e horário (abre domingo/feriado?).
2. Faz entrega? Em quais bairros e com qual taxa?
3. Prazo mínimo para encomenda de bolo e tamanhos/preços.
4. Usa fermentação natural? Tem opções sem lactose ou sem glúten?
5. Tem fotos reais, logo e depoimentos/avaliações do Google?
6. Instagram e outras redes.
7. Domínio desejado (ex.: `paodourado.com.br`; a compra depende do PC3).

**Pesquisa rápida do segmento (referência, nada copiado):** em Indaiatuba, a concorrência online de bolos e confeitaria aparece mais em apps de delivery (99Food) e marketplaces de casamento do que em sites próprios, e vários concorrentes mostram faixa de preço e taxa de entrega. Isso indica uma oportunidade: um site próprio, rápido, com cardápio, preços e prazo de encomenda visíveis. Fontes: [Guia Mais: padarias em Indaiatuba](https://www.guiamais.com.br/indaiatuba-sp/lanches-e-salgados/padarias-e-confeitarias), [Yasmin Bolos Indaiatuba (99Food)](https://99app.com/99food/campinas/yasmin-bolos-indaiatuba/5764617634457586426/), [Amanda Frumi Confeitaria](https://www.casamentos.com.br/bolo-casamento/amanda-frumi-confeitaria--e380025), [Booleria Indaiatuba](https://www.casamentos.com.br/doces-casamento/booleria-indaiatuba--e376801).

---

**Para o copywriter:** escrever os textos de todas as seções da Home na ordem acima, mais as mensagens pré-preenchidas do WhatsApp, o FAQ, o title e a meta description, mantendo `[PREENCHER]` onde faltar dado. A seção de prova social deve ter placeholders e uma nota "ocultar se não houver depoimentos".

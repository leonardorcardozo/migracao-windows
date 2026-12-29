# Textos — Padaria Pão Dourado

> Cliente **fictício** (teste da agência). WhatsApp (19) 99999-0000 é exemplo.
> Autor: copywriter · Data: 2026-12-21 · Base: `briefing.md` + `entregas/estrategia.md`
> Convenções: `[PREENCHER: ...]` = dado que o cliente precisa fornecer. **(Suposição)** = hipótese a confirmar. Nenhum preço, endereço, depoimento ou prêmio foi inventado.

---

## 0. Links e mensagens do WhatsApp

Número: `5519999990000` (fictício, trocar antes da produção).
Base: `https://wa.me/5519999990000?text=<mensagem codificada>`

| ID | Onde usa | Mensagem (texto puro) | Link |
|---|---|---|---|
| `wa-geral` | Header, Hero, Cardápio (fim), CTA final, botão flutuante | Olá, Padaria Pão Dourado! Vim pelo site e quero fazer um pedido. | `https://wa.me/5519999990000?text=Ol%C3%A1%2C%20Padaria%20P%C3%A3o%20Dourado!%20Vim%20pelo%20site%20e%20quero%20fazer%20um%20pedido.` |
| `wa-bolo` | Encomendas (bolo) | Olá! Vim pelo site e quero encomendar um bolo. Data: __ · Sabor: __ · Tamanho: __ | `https://wa.me/5519999990000?text=Ol%C3%A1!%20Vim%20pelo%20site%20e%20quero%20encomendar%20um%20bolo.%20Data%3A%20__%20%C2%B7%20Sabor%3A%20__%20%C2%B7%20Tamanho%3A%20__` |
| `wa-kit` | Encomendas (kit café da manhã) | Olá! Vim pelo site e quero encomendar um kit café da manhã. Data: __ · Retirada ou entrega: __ | `https://wa.me/5519999990000?text=Ol%C3%A1!%20Vim%20pelo%20site%20e%20quero%20encomendar%20um%20kit%20caf%C3%A9%20da%20manh%C3%A3.%20Data%3A%20__%20%C2%B7%20Retirada%20ou%20entrega%3A%20__` |
| `wa-item` | Cada card do cardápio | Olá! Vim pelo site e quero pedir: `<nome do item>`. | `https://wa.me/5519999990000?text=Ol%C3%A1!%20Vim%20pelo%20site%20e%20quero%20pedir%3A%20<nome%20do%20item%20codificado>.` |
| `wa-duvida` | FAQ (link "Fale com a gente") | Olá! Vim pelo site e tenho uma dúvida. | `https://wa.me/5519999990000?text=Ol%C3%A1!%20Vim%20pelo%20site%20e%20tenho%20uma%20d%C3%BAvida.` |

Texto acessível dos links do WhatsApp (`aria-label`):
- Header/Hero/CTA final: "Pedir pelo WhatsApp (abre em nova aba)"
- Botão flutuante (só ícone): "Pedir pelo WhatsApp"
- Card do cardápio: "Pedir <nome do item> pelo WhatsApp"

---

## Página: Home (landing) (/)

**Meta title** (≤60): `Padaria em Indaiatuba | Pão Dourado – Pães e Bolos`
**Meta description** (≤155): `Padaria artesanal em Indaiatuba: pães quentinhos, bolos e café da manhã. Peça ou encomende pelo WhatsApp e retire sem fila.`
**Open Graph title:** `Padaria Pão Dourado – Padaria artesanal em Indaiatuba`
**Open Graph description:** `Pão quentinho e bolos feitos à mão todo dia. Peça pelo WhatsApp e retire sem fila.`

### Seção: header
- Logo (texto): Pão Dourado
- Menu: Cardápio (`#cardapio`) · Encomendas (`#encomendas`) · Sobre (`#sobre`) · Visite-nos (`#visite`)
- CTA desktop: **Pedir pelo WhatsApp** → `wa-geral`
- Mobile: botão de menu com `aria-label` "Abrir menu"; ícone do WhatsApp com `aria-label` "Pedir pelo WhatsApp".
- Link de pular navegação: "Pular para o conteúdo"
- Alt do logo (se imagem): "Pão Dourado, padaria e confeitaria artesanal"

### Seção: hero (`#inicio`)
- Selo: "Aberto hoje até [PREENCHER: horário de fechamento de hoje]h" (variante fechado: "Abrimos amanhã às [PREENCHER]h")
- **H1:** Padaria artesanal em Indaiatuba
- Subtítulo: Pão quentinho e bolos feitos à mão todo dia. Peça pelo WhatsApp e retire sem fila.
- Linha de apoio (pequena): Fornadas ao longo do dia: [PREENCHER: horários reais das fornadas] **(Suposição)**
- CTA principal: **Pedir pelo WhatsApp** → `wa-geral`
- CTA secundário: **Como chegar** → [PREENCHER: link do Google Maps]
- Alt da imagem: "Pães artesanais dourados sobre a bancada de uma padaria, com luz quente da manhã" *(foto de banco livre; trocar por foto real da loja)*

### Seção: diferenciais (faixa de 3 itens) — todos **(Suposição)**, confirmar com o cliente
1. **Fornadas ao longo do dia** — Pão saindo do forno em vários horários: [PREENCHER: horários das fornadas].
2. **Feito na casa** — A massa é preparada aqui, na nossa cozinha. [PREENCHER: confirmar processo]
3. **Encomenda fácil** — Combine sabor, tamanho e data pelo WhatsApp. Prazo: [PREENCHER: prazo mínimo].
- Ícones decorativos: `alt=""` (o título do item já descreve).

### Seção: cardápio (`#cardapio`)
- **H2:** Cardápio da Pão Dourado
- Parágrafo: Pães, salgados, bolos, doces e cafés para o seu café da manhã ou lanche da tarde em Indaiatuba. Escolha e peça pelo WhatsApp.
- Abas (rótulos): Pães · Salgados · Bolos e doces · Cafés
- Rótulo do grupo de abas (`aria-label`): "Categorias do cardápio"
- Estrutura de cada card: nome · descrição (≤90 caracteres) · preço · link **Pedir** → `wa-item`
- Preço em todos: `R$ [PREENCHER: preço]`
- **Todos os nomes e descrições abaixo são sugestão de itens típicos (Suposição).** O cliente confirma o que realmente vende; remover o que não existir.

**Aba Pães**
| Item | Descrição (≤90) | Preço | Alt da foto |
|---|---|---|---|
| Pão francês | Casquinha crocante e miolo macio, direto da fornada. | R$ [PREENCHER] / unidade ou kg | Pães franceses dourados recém-assados em uma cesta |
| Pão de fermentação natural | Massa de longa fermentação, casca firme e sabor marcante. [PREENCHER: confirmar se existe] | R$ [PREENCHER] | Pão de fermentação natural inteiro com cortes na casca |
| Pão de queijo | Quentinho, macio por dentro e com queijo de verdade. [PREENCHER: confirmar] | R$ [PREENCHER] | Pães de queijo dourados em uma assadeira |
| Pão doce | Macio e levemente doce, ótimo com café. [PREENCHER: confirmar sabores] | R$ [PREENCHER] | Pães doces enfileirados sobre a bancada |

**Aba Salgados**
| Item | Descrição (≤90) | Preço | Alt da foto |
|---|---|---|---|
| Coxinha | Massa macia e recheio generoso, frita na hora. [PREENCHER: confirmar recheio] | R$ [PREENCHER] | Coxinhas douradas em um prato |
| Pão de queijo recheado | Pão de queijo com recheio cremoso. [PREENCHER: confirmar sabores] | R$ [PREENCHER] | Pão de queijo cortado ao meio mostrando o recheio |
| Esfiha / empada | Salgado assado para o lanche. [PREENCHER: escolher item real e sabores] | R$ [PREENCHER] | Salgados assados dispostos em uma bandeja |
| Folhado de queijo e presunto | Massa folhada crocante com recheio quente. [PREENCHER: confirmar] | R$ [PREENCHER] | Folhados dourados com recheio de queijo |

**Aba Bolos e doces**
| Item | Descrição (≤90) | Preço | Alt da foto |
|---|---|---|---|
| Bolo caseiro (fatia) | Fatia de bolo do dia. [PREENCHER: sabores disponíveis] | R$ [PREENCHER] | Fatia de bolo caseiro em um prato com café ao lado |
| Bolo confeitado | Para aniversários e festas; veja a seção Encomendas. | A partir de R$ [PREENCHER] | Bolo de aniversário confeitado com cobertura lisa |
| Sonho | Massa fofinha com recheio cremoso. [PREENCHER: confirmar recheios] | R$ [PREENCHER] | Sonhos açucarados sobre uma travessa |
| Brigadeiro e doces finos | Doces para a sobremesa ou para a festa. [PREENCHER: confirmar itens] | R$ [PREENCHER] | Brigadeiros em forminhas dispostos em uma caixa |

**Aba Cafés**
| Item | Descrição (≤90) | Preço | Alt da foto |
|---|---|---|---|
| Café coado | Café fresco para acompanhar o pão quente. | R$ [PREENCHER] | Xícara de café coado ao lado de um pão |
| Café com leite | Cremoso e quentinho, do jeito de casa. | R$ [PREENCHER] | Xícara de café com leite sobre um pires |
| Cappuccino | [PREENCHER: confirmar se serve e descrição] | R$ [PREENCHER] | Cappuccino com espuma de leite em uma xícara |
| Chocolate quente | [PREENCHER: confirmar se serve e descrição] | R$ [PREENCHER] | Caneca de chocolate quente |

- Nota (sob as abas): Cardápio sujeito à disponibilidade da fornada. Preços e itens podem mudar. *(Se o cliente não tiver preços na entrega, exibir "Consulte" nos cards.)*
- CTA do fim da seção: **Pedir pelo WhatsApp** → `wa-geral`
- Texto de apoio do CTA: Não achou o que procura? Pergunte pelo WhatsApp.

### Seção: encomendas (`#encomendas`)
- **H2:** Bolo de aniversário em Indaiatuba, feito sob encomenda
- Parágrafo: Para aniversário, batizado ou um café da manhã especial, a gente prepara com carinho. É só combinar sabor, tamanho e data pelo WhatsApp, e a gente confirma tudo com você.
- **H3:** Como encomendar
  1. **Escolha sabor e tamanho.** Veja as opções abaixo ou pergunte pelo WhatsApp.
  2. **Envie a data.** Encomende com [PREENCHER: prazo mínimo, ex.: 2 dias] de antecedência. A gente confirma pelo WhatsApp.
  3. **Retire ou receba.** Retire na loja [PREENCHER: se faz entrega, onde e taxa].
- **H3:** Tamanhos e valores
  - Tabela: Tamanho | Rende | A partir de
    - [PREENCHER: tamanho 1] | [PREENCHER: nº de fatias] | R$ [PREENCHER]
    - [PREENCHER: tamanho 2] | [PREENCHER] | R$ [PREENCHER]
    - [PREENCHER: tamanho 3] | [PREENCHER] | R$ [PREENCHER]
  - Sabores: [PREENCHER: lista de sabores de massa, recheio e cobertura]
  - Nota: Valores finais confirmados no WhatsApp, conforme decoração e sabor.
- CTA: **Encomendar meu bolo** → `wa-bolo`
- **H3:** Kit café da manhã para presente **(Suposição de produto)**
  - Descrição: Uma caixa ou cesta com pães, frios, bolo e doces para presentear ou para o fim de semana em família. Conteúdo: [PREENCHER: o que vem no kit]. A partir de R$ [PREENCHER].
  - CTA: **Encomendar kit café da manhã** → `wa-kit`
- Alt das imagens:
  - Bolo: "Bolo de aniversário simples e elegante, com cobertura clara e decoração delicada"
  - Kit: "Cesta de café da manhã com pães, bolo, frutas e uma jarra de suco"

### Seção: sobre (`#sobre`)
- **H2:** Padaria artesanal em Indaiatuba, feita todo dia
- Parágrafo 1: A Pão Dourado nasceu para trazer para Indaiatuba o cheiro de pão saindo do forno. [PREENCHER: história real — quando abriu, quem começou, por quê]
- Parágrafo 2: Aqui a massa é feita na casa, com [PREENCHER: ingredientes e processo reais, ex.: fermentação, forno]. O resultado é pão com casca crocante, miolo macio e sabor de verdade. **(Suposição, confirmar)**
- Parágrafo 3: Por trás de cada fornada está [PREENCHER: nome do padeiro ou confeiteiro e cargo]. Venha conhecer e levar o café da manhã para casa.
- CTA (link de texto): **Ver o cardápio** → `#cardapio`
- Alt da imagem: "Mãos sovando massa de pão sobre a bancada da padaria" *(banco livre; trocar por foto da equipe ou da produção)*

### Seção: prova social — **ocultar a seção inteira se não houver depoimentos reais**
- **H2:** Quem já provou, recomenda
- Nota de avaliação: [PREENCHER: nota no Google, ex.: "X,X de 5 no Google, com N avaliações" — só com dado real]
- Depoimento 1: "[PREENCHER: depoimento real]" — [PREENCHER: nome], [PREENCHER: bairro]
- Depoimento 2: "[PREENCHER: depoimento real]" — [PREENCHER: nome], [PREENCHER: bairro]
- Depoimento 3: "[PREENCHER: depoimento real]" — [PREENCHER: nome], [PREENCHER: bairro]
- Link: **Ver avaliações no Google** → [PREENCHER: link do perfil do Google]

### Seção: visite-nos (`#visite`)
- **H2:** Visite a Pão Dourado em Indaiatuba
- Endereço: [PREENCHER: rua, número, bairro, Indaiatuba-SP, CEP]
- Horário de funcionamento:
  - Segunda a sexta: [PREENCHER]
  - Sábado: [PREENCHER]
  - Domingo e feriados: [PREENCHER: abre ou não]
- Pagamento: [PREENCHER: Pix, cartão de débito/crédito, dinheiro, vale-refeição]
- Entrega: [PREENCHER: faz entrega? Quais bairros e qual taxa? Se não faz: "Retirada no balcão, sem fila para quem pede antes."]
- Telefone/WhatsApp: (19) 99999-0000 → `tel:+5519999990000` **(fictício)**
- CTA principal: **Pedir pelo WhatsApp** → `wa-geral`
- CTA secundário: **Como chegar** → [PREENCHER: link do Google Maps]
- Mapa: título do iframe/imagem "Mapa com a localização da Padaria Pão Dourado em Indaiatuba" · alt da imagem estática: "Mapa mostrando a localização da Padaria Pão Dourado em Indaiatuba-SP"
- Texto de carregamento do mapa: "Carregar mapa"

### Seção: faq
- **H2:** Perguntas frequentes
- **Com quantos dias de antecedência devo encomendar um bolo?**
  Recomendamos [PREENCHER: prazo mínimo real, ex.: 2 dias]. Para datas como Natal e Dia das Mães, avise ainda antes. Mande a data pelo WhatsApp e a gente confirma se dá.
- **Vocês fazem entrega?**
  [PREENCHER: se sim — "Sim, entregamos em [bairros], com taxa de R$ X." Se não — "Hoje atendemos com retirada na loja, sem fila para quem pede antes pelo WhatsApp."]
- **Têm opções sem lactose ou sem glúten?**
  [PREENCHER: resposta real. Se não houver: "Ainda não temos opções sem lactose ou sem glúten. Fale com a gente pelo WhatsApp para saber o que dá para combinar."] *(Se não oferecer, manter a resposta honesta; não citar "bolo sem lactose" como produto.)*
- **Quais formas de pagamento vocês aceitam?**
  [PREENCHER: ex.: Pix, cartão de débito e crédito, dinheiro]
- **A padaria abre aos domingos?**
  [PREENCHER: ex.: "Sim, aos domingos abrimos das X às Yh." / "Não abrimos aos domingos."] Veja o horário completo em [Visite-nos](#visite).
- Link abaixo do FAQ: **Outra dúvida? Fale com a gente pelo WhatsApp** → `wa-duvida`
- (Para o SEO: o marcado `FAQPage` deve espelhar exatamente estas perguntas e respostas, só depois de preenchidas.)

### Seção: CTA final
- **H2:** Bateu fome? Peça agora pelo WhatsApp
- Parágrafo: Pão quentinho, bolo para a festa ou café da manhã de presente. Mande sua mensagem e a gente responde.
- CTA: **Pedir pelo WhatsApp** → `wa-geral`

### Seção: rodapé
- Nome: Padaria Pão Dourado
- Descrição curta: Padaria e confeitaria artesanal em Indaiatuba-SP.
- Endereço: [PREENCHER: endereço completo]
- Contato: WhatsApp (19) 99999-0000 → `wa-geral` · [PREENCHER: e-mail, se houver]
- Horário: [PREENCHER: resumo do horário]
- Redes sociais: Instagram [PREENCHER: @perfil + link] · Facebook [PREENCHER: se houver] *(omitir as que não existirem)*
  - `aria-label` dos ícones: "Instagram da Padaria Pão Dourado (abre em nova aba)"
- Links: Cardápio · Encomendas · Visite-nos · Política de privacidade (`/privacidade`)
- Legal: © 2026 Padaria Pão Dourado. Todos os direitos reservados. CNPJ [PREENCHER: CNPJ]
- Crédito de imagens (se usar banco livre): "Fotos: [PREENCHER: autor/Unsplash ou Pexels, conforme licença]" *(remover quando houver fotos reais)*

### Textos de interface (UI)
- Botão flutuante (mobile): ícone + `aria-label` "Pedir pelo WhatsApp"
- Link externo (leitor de tela): "(abre em nova aba)"
- Aba de categoria ativa: `aria-selected` + "Categoria <nome>"
- Menu mobile: "Abrir menu" / "Fechar menu"
- Cardápio vazio (erro de dados): "Não conseguimos carregar o cardápio agora. Peça pelo WhatsApp."
- **Formulários:** a landing não tem formulário (Backend: não). Não há mensagens de campo, erro ou sucesso. O "retorno" do pedido é a conversa no WhatsApp.

---

## Página: Política de privacidade (/privacidade)

**Meta title** (≤60): `Política de Privacidade | Padaria Pão Dourado`
**Meta description** (≤155): `Saiba quais dados o site da Padaria Pão Dourado coleta, para que usa e como você pode falar com a gente sobre a sua privacidade.`
*(Sugestão: `noindex`, conforme a estratégia.)*

- **H1:** Política de privacidade
- Linha de data: Última atualização: [PREENCHER: data da publicação]

> **Atenção:** modelo simples, sem validação jurídica. O cliente (ou advogado) deve revisar antes da produção.

### 1. Quem somos
Este site é da Padaria Pão Dourado, [PREENCHER: razão social], CNPJ [PREENCHER], com sede em [PREENCHER: endereço], Indaiatuba-SP. Para falar sobre privacidade, escreva para [PREENCHER: e-mail de contato] ou chame no WhatsApp (19) 99999-0000.

### 2. Quais dados coletamos
- **Dados de navegação, sem identificar você:** páginas visitadas, cliques em botões (como WhatsApp e "Como chegar"), tipo de aparelho e navegador. Usamos uma ferramenta de estatísticas [PREENCHER: nome da ferramenta, ex.: Plausible ou Cloudflare Web Analytics] que **não usa cookies** e não cria perfil individual. **(Suposição, conforme a estratégia; ajustar se o analytics mudar.)**
- **Dados que você envia pelo WhatsApp:** quando você clica em "Pedir pelo WhatsApp", abre uma conversa no aplicativo WhatsApp. O que você escrever lá vai para a padaria e é tratado pelo WhatsApp conforme a política dele.
- Este site **não tem formulários, login nem pagamento online**, e não pede seu nome, CPF ou cartão.

### 3. Para que usamos
- Entender como o site é usado e melhorar o cardápio e as páginas.
- Atender seu pedido ou encomenda quando você nos chama.

### 4. Cookies
O site não usa cookies de rastreamento ou publicidade. [PREENCHER: confirmar com o dev/SEO quando o analytics e o mapa forem definidos.]

### 5. Serviços de terceiros
- **WhatsApp (Meta):** abre fora do site, com a política própria.
- **Google Maps:** o mapa [PREENCHER: confirmar se é embed ou imagem estática] pode enviar dados ao Google quando você o carrega.
- **Hospedagem:** [PREENCHER: Netlify ou Cloudflare, conforme o deploy].

### 6. Com quem compartilhamos
Não vendemos seus dados. Compartilhamos só com os serviços acima, na medida necessária para o site funcionar.

### 7. Seus direitos (LGPD)
Pela Lei Geral de Proteção de Dados (Lei 13.709/2018), você pode pedir informação sobre seus dados, correção, exclusão e outras medidas. Escreva para [PREENCHER: e-mail de contato]. Respondemos em até [PREENCHER: prazo, ex.: 15 dias].

### 8. Mudanças nesta política
Podemos atualizar este texto. A data de atualização fica no topo da página.

- Link de volta: **Voltar para a página inicial** → `/`

---

## Página: 404 (/**)

**Meta title** (≤60): `Página não encontrada | Padaria Pão Dourado`
**Meta description** (≤155): `Não encontramos esta página. Volte para a Padaria Pão Dourado, veja o cardápio ou peça pelo WhatsApp.` *(Sugestão: `noindex`.)*

- **H1:** Página não encontrada
- Parágrafo: Essa página saiu do forno ou nunca existiu. Que tal voltar para o início ou pedir um pão quentinho?
- CTA principal: **Voltar para o início** → `/`
- CTA secundário: **Pedir pelo WhatsApp** → `wa-geral`
- Link de apoio: **Ver o cardápio** → `/#cardapio`
- Alt de ilustração (se houver): decorativa, `alt=""`.

---

## Pendências (`[PREENCHER]`)

**Contato e loja**
1. Endereço completo, bairro, CEP e link do Google Maps.
2. Horário por dia da semana (incluindo domingo e feriado) e horário de fechamento de hoje para o selo do Hero.
3. Horários reais das fornadas.
4. Telefone/WhatsApp real (o atual é fictício), e-mail de contato.
5. Instagram e outras redes (link e @).
6. Razão social e CNPJ.

**Cardápio**
7. Confirmar quais itens existem (a lista é sugestão), com descrição e **preço de cada um** (mínimo 4 por categoria; hoje 4).
8. Confirmar se há fermentação natural, pão de queijo, cappuccino, chocolate quente e recheios dos salgados.

**Encomendas**
9. Sabores, tamanhos, rendimento, preço "a partir de" e **prazo mínimo**.
10. Kit café da manhã: se existe, o que contém e o preço.
11. Entrega: se faz, bairros e taxa; formas de pagamento.

**Confiança**
12. História real da padaria e nome do padeiro/confeiteiro.
13. Confirmar os 3 diferenciais (fornadas, feito na casa, encomenda fácil).
14. Depoimentos reais (nome e bairro) ou nota do Google. Sem eles, **ocultar a seção de prova social**.
15. Opções sem lactose/sem glúten (resposta do FAQ).

**Imagens e legal**
16. Fotos reais (trocar as de banco livre) e logo; crédito das imagens livres.
17. Ferramenta de analytics e tipo de mapa para fechar a política de privacidade; revisão jurídica da página `/privacidade`; e-mail e prazo LGPD.
18. Domínio (afeta a URL canônica e as tags Open Graph).

## Suposições

1. Os 3 diferenciais e os itens do cardápio são hipóteses típicas do ramo (a estratégia já marca isso) e foram escritos de forma que possam ser removidos ou ajustados sem reescrever a seção.
2. Evitei qualquer promessa não confirmada ("o melhor", "premiado", tempo de casa, ingredientes específicos); onde a frase depende de fato, há `[PREENCHER]` na própria frase.
3. Retirada no balcão é o padrão; entrega só se o cliente confirmar.
4. Sem formulário no site: todas as interações terminam no WhatsApp ou em "Como chegar".
5. Analytics sem cookies, portanto sem banner de consentimento; a privacidade é uma página simples e precisa de revisão jurídica.
6. O H2 de Encomendas ("Bolo de aniversário em Indaiatuba, feito sob encomenda") e o H1 usam as palavras-chave da estratégia. "Café da manhã Indaiatuba" aparece em Cardápio/Cafés e Encomendas (kit); "padaria aberta domingo" entra no FAQ e na seção Visite-nos conforme o horário real.
7. Emoji: nenhum nos textos; se o designer quiser um no botão, usar no máximo 1.

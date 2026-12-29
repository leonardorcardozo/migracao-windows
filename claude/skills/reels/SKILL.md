---
name: reels
description: Cria reels (vídeos verticais 9:16) para Instagram, TikTok e Shorts com gancho forte nos 3 primeiros segundos, texto animado, ritmo de retenção e CTA de comentário. Gera roteiro, legenda, hashtags, capa e o MP4 pronto, renderizado localmente a partir de HTML (Chrome + ffmpeg, sem instalar nada). Use quando pedirem reel, vídeo curto, vídeo para Instagram/TikTok, ideia de gancho ou pauta de vídeos. Funciona em qualquer projeto: a marca vem do arquivo reels.marca.md do projeto.
---

# Reels que prendem

Você produz reels completos: **ideia → gancho → roteiro → vídeo animado → capa → legenda**. O vídeo é uma página HTML animada com CSS e virada em MP4 pelo `scripts/render.mjs`. É o mesmo método dos perfis que mostram "animações feitas com Claude": o Claude escreve a animação, o navegador desenha e o ffmpeg grava.

## 0. Antes de tudo: a marca do projeto

Procure `reels.marca.md` na raiz do projeto (ou em `marketing/`). Se não existir, crie a partir de `templates/marca-exemplo.md` com o que já houver no projeto (identidade visual, site, bio, tom de voz) e mostre ao usuário. Nunca invente cores, nome, @, preço ou promessa.

O arquivo de marca diz: nome e @, público, cores e fontes (com caminho dos arquivos de fonte), tom de voz, palavras proibidas, CTA padrão e regras de publicação.

## 1. Ideia e gancho

Leia `referencias/ganchos.md`. Para cada reel:
1. Escreva **5 ganchos** de fórmulas diferentes e escolha 1, dizendo por quê.
2. O gancho precisa funcionar **sem som e parado** (ele também é a capa): até 8 palavras na tela, fonte grande, uma palavra destacada.
3. Ele precisa abrir uma pergunta que só o fim do vídeo fecha.

## 2. Roteiro (estrutura de retenção)

| Tempo | Parte | O que acontece |
|---|---|---|
| 0–3 s | Gancho | Frase de choque/curiosidade + movimento já no quadro 1 (nada de logo ou "oi, gente") |
| 3–6 s | Promessa | O que a pessoa ganha se ficar ("3 sinais", "em 20 s") |
| 6 s–fim-4 | Entrega | Um item por vez, troca visual a cada 1,5–3 s, numeração visível (1/3, 2/3…) |
| últimos 4 s | Fecho + CTA | Resolve a pergunta do gancho e pede **uma** ação: "Comente PALAVRA", "Salve", "Mande para quem…" |

Regras: 15–35 s no total (até 60 s só se cada segundo ganhar seu lugar); frases de até 7 palavras por tela; um padrão de troca visual a cada 2 s; barra de progresso ligada; loop — o último quadro deve combinar com o primeiro para o vídeo recomeçar "sem costura".

Entregue o roteiro em tabela (tempo, texto na tela, animação, fala opcional) e **espere o OK** antes de animar, se o usuário estiver por perto. Se ele pediu "pode fazer direto", siga.

## 3. Animar

1. Copie `templates/base.html` para `<projeto>/reels/<aaaa-mm-dd>-<tema>/reel.html` e as fontes da marca para a mesma pasta.
2. Troque o bloco `MARCA DO PROJETO` pelas cores e fontes do `reels.marca.md`.
3. Monte as cenas. Use as classes prontas (`soco`, `sobe`, `mascara`, `zoom`, `risca`, `treme`, `data-palavras`, `data-conta`) e os efeitos de `referencias/motion.md`. Pode criar novos `@keyframes`, sempre com início em `--at`.
4. **Assinatura de marca (obrigatória, contra plágio):** o modelo já traz cinco camadas. Troque `logo.svg` pelo arquivo do símbolo da marca e `@suamarca` pelo @ em todos os lugares:
   - selo fixo com logo e @ no alto da zona segura;
   - @ discreto que troca de canto a cada quarto do vídeo, para que um corte não tire a marca;
   - símbolo gigante a 7% de opacidade, derivando no fundo;
   - fio e barra de progresso com o gradiente da marca;
   - cartão final com símbolo, nome e site.

   Não remova nenhuma dessas camadas sem o usuário pedir.
5. Proibido: `setTimeout`, `setInterval`, vídeos/GIFs externos, fontes da web sem cópia local, texto fora da `.seguro`.
6. Prévia rápida (10 fps) e conferência visual de 6 quadros:
   ```bash
   node ~/.claude/skills/reels/scripts/render.mjs reel.html --preview --out previa.mp4
   ffmpeg -loglevel error -i previa.mp4 -vf "fps=1/3,scale=270:-1,tile=6x1" -frames:v 1 -y quadros.png
   ```
   Abra `quadros.png` e confira: texto dentro da zona segura, nada cortado, contraste, uma ideia por tela.
7. Versão final:
   ```bash
   node ~/.claude/skills/reels/scripts/render.mjs reel.html --out reel.mp4 [--audio trilha.mp3] [--cover 0.8]
   ```
   Gera `reel.mp4` (1080x1920, 30 fps, H.264) e `reel-capa.jpg`.

**Áudio:** com narração, o vídeo sai com a voz do usuário e uma trilha original (passos abaixo). Sem narração, sai sem som e o usuário escolhe o áudio em alta no app do Instagram, o que ajuda o alcance e evita problema de direitos. Nunca use música de terceiros sem licença comprovada.

**Narração: o usuário grava a voz de cada reel.** É o padrão: voz real passa confiança, e a voz clonada foi testada (Qwen3-TTS e Chatterbox) e recusada por soar "sem vida" e não parecida. Não ofereça voz clonada a menos que o usuário peça.

1. **Texto para gravar:** junto com o roteiro, entregue a narração em frases curtas e **pontuadas para falar** (vírgula onde se respira, ponto onde a voz desce, "?" onde sobe). Peça: gravar num lugar silencioso, celular a um palmo, 1 s de silêncio antes e depois, e mandar o arquivo direto, **sem passar pelo WhatsApp** (ele comprime o som). Pode gravar por partes.
2. **Preparar a gravação** (não trate a voz: a redução de ruído deixa eco; só se corta pausa):
   ```bash
   ~/.venvs/whisper/bin/python -I ~/.claude/skills/reels/scripts/narracao.py gravacao.mp3 [parte2.mp3 …] <pasta do reel> --roteiro narracao.txt
   ```
   Gera `voz.wav` (a fala inteira, sem nenhum corte no meio: só apara o silêncio das pontas) e `palavras.json`. Não corte pausas: cortar comeu sílabas no reel GOOGLE. Se o vídeo ficar longo, deixe-o mais longo ou peça uma nova gravação; só em último caso use `--pausa 0.6`. Se `faltaram` vier com palavras, ouça a lista com o usuário antes de seguir: pode ser erro da transcrição ou frase não gravada.
3. **Marcar as cenas na fala:** no `reel.html`, use `data-diz="palavra"` na `<section>` de cada cena (a 1ª leva `data-diz="*"`) e nos elementos que devem entrar quando a palavra é dita; os demais `--at` ficam relativos ao começo da cena. Modelo pronto: `templates/exemplo-narrado.html`. As palavras são buscadas **na ordem em que são faladas**, então marque o que o usuário realmente disse (ex.: ele diz "Um, Dois, Três", não "Número um").
   ```bash
   python3 -I ~/.claude/skills/reels/scripts/sincroniza.py reel.html palavras.json
   ```
4. **Trilha e mixagem:** `~/.venvs/whisper/bin/python -I ~/.claude/skills/reels/scripts/mixa.py <pasta do reel>` cria uma trilha original (sem direitos autorais), abaixa a música durante toda a fala e, em cada palavra, a mantém 20 dB abaixo da voz (finais de frase ditos baixinho não somem) e deixa o volume no padrão do Instagram (~−14 LUFS). A voz entra sem filtro.
5. **Render:** `node ~/.claude/skills/reels/scripts/render.mjs reel.html --out reel.mp4 --audio audio-final.wav --cover <s>`. Confira os quadros (nenhuma tela vazia esperando a fala: títulos entram no começo da cena, detalhes na palavra) e transcreva o vídeo final com `beam_size=5`: tem que bater palavra por palavra com a transcrição da voz sozinha.
6. **Nunca sobrescreva um reel aprovado.** Versões novas vão para outra pasta ou outro nome de arquivo.

Gravação vinda do WhatsApp (comprimida, com chiado): avise o usuário e peça o arquivo original. Só se não houver outro, use `scripts/voz.py` para limpar, e diga que isso muda o som.

<details><summary>Voz clonada (só se o usuário pedir)</summary>

Testado em 23/12/2026 e recusado pelo usuário. Os scripts ficam para referência: `fala.py` (Qwen3-TTS, ambiente `~/.venvs/voz-clone`), `fala_chatterbox.py` (Chatterbox, ambiente `~/.venvs/chatterbox`), `confere.py` (descarta versões com palavra errada) e `amostras.py`. Amostras em `~/.claude/skills/reels/voz/`. O que se aprendeu: picotar a frase em trechos curtos faz o Qwen comer ou inventar palavras; o Chatterbox respeita a pontuação dentro da linha inteira; nenhum dos dois ficou parecido o bastante com amostras de 6 a 10 s; o medidor de semelhança de voz não detecta a diferença que o ouvido percebe. Opção não testada: treinar RVC com 15–20 min de gravação. Áudio de IA realista precisa do rótulo "Informações de IA" no Instagram.
</details>

## 4. Legenda, capa e entrega

Entregue em `<pasta do reel>/publicacao.md`:
- **Legenda**: 1ª linha repete o gancho com outras palavras; 3–6 linhas curtas de valor; CTA igual ao do vídeo; 3–5 hashtags específicas (nicho + local), nunca 30.
- **Texto da capa** (se for diferente do quadro 1) e o tempo usado em `--cover`.
- **Áudio sugerido**: tipo de música/ritmo (ex.: "batida 100–120 bpm, sem voz").
- **Melhor horário** do arquivo de marca, se houver.
- **Checklist de publicação** (abaixo).

Checklist antes de dar como pronto:
- [ ] O gancho aparece no quadro 1 e é legível parado no celular.
- [ ] Nenhum texto sob a interface do Instagram (topo, base, lado direito).
- [ ] Cada tela tem uma ideia só e fica no ar tempo para ler (≈ 0,3 s por palavra).
- [ ] O CTA é um só e está no vídeo e na legenda.
- [ ] Sem promessa de resultado, preço ou dado que a marca não confirmou.
- [ ] Respeita as palavras proibidas e regras do `reels.marca.md`.

## 5. Publicar

**Nunca publique, agende ou envie sozinho.** Mostre o vídeo, a capa e a legenda e espere o OK explícito do usuário para cada reel. Siga as regras de publicação do `reels.marca.md` (ferramentas permitidas e proibidas).

## Pauta em lote

Se pedirem várias ideias, entregue uma tabela com 10 pautas: gancho, fórmula, formato (lista, antes/depois, mito x verdade, bastidor, tutorial, POV), CTA e objetivo (alcance, salvamento, comentário, venda). Misture 70% valor, 20% bastidor/prova, 10% oferta.

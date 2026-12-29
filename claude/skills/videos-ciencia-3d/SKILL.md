---
name: videos-ciencia-3d
description: Cria Shorts/Reels/TikTok verticais (MP4) de curiosidade sobre BIOLOGIA e ASTRONOMIA no estilo trash/Adult Swim: o bicho (ou planeta) vira personagem 3D cartoon que fala em primeira pessoa, com olhos de desenho e boca sincronizada, voz PT-BR animada do CutPro, sonoplastia, filtro VHS e legenda Impact. Tudo feito com os apps ArtCraft (vectorcraft 3D, anicraft animação, soundcraft sonoplastia, effectcraft efeitos, filmcraft montagem). Use quando o usuário pedir vídeo de animal, parasita, corpo humano, planeta, espaço ou curiosidade científica, ou personagem com olhos e boca falando.
---

# Vídeos de ciência 3D (biologia + astronomia)

Referência de formato: Short "Ela criou o predador dos seus próprios filhos" (22,7 s, 9:16, 30 fps, ~10 blocos de legenda). Copie **formato e ritmo**, nunca o conteúdo: roteiro e cenas são originais.



## ESTILO TRASH / ADULT SWIM (versão atual preferida do usuário)

Vale por cima do estilo "foto real" abaixo: mesmo formato (personagem falando em 1ª pessoa, olhos + boca), mas com **estética de desenho tosco de madrugada de TV**: Aqua Teen, Squidbillies, Tim & Eric, Off the Air. Humor ácido e absurdo é o ponto; a ciência continua **verdadeira**.

**Visual**
- Animação **cutout low-fi**: personagens de peças recortadas (corpo, olho, boca, braço) que só deslizam, giram e esticam; traço vetorial grosso e propositalmente feio, cores chapadas "sujas", contorno tremido (boil de 2-3 frames), proporções erradas e **rostos exagerados**.
- Mistura intencional de **foto de banco de imagem/recorte tosco** com desenho (colagem), olhos de boneco grandes e desalinhados, boca de pizza-cortada abrindo e fechando seca.
- **Filtros de lixo:** VHS/CRT, ruído, chroma shift, scanlines, grão, compressão exagerada, glitch e "tracking" de fita, bordas de TV. Pode ficar 4:3 com tarja, ou 9:16 com moldura de TV velha.
- **Cortes secos e cursed:** zoom brusco no rosto (punch-in), freeze frame com texto enorme, cartela preta com Arial/Impact branca ("ANOS DEPOIS"), tela de erro/Windows 95, bleep na palavra feia.
- Paleta: fundo chapado berrante (verde-limão, magenta, amarelo ovo) ou foto saturada/estourada; sombras duras, nada de acabamento bonito.

**Humor / roteiro (1ª pessoa, ENERGIA ALTA)**
- Personagem **sem noção, cínico ou em crise** que explica o fato científico como se fosse a pior fofoca da vida dele. Ex.: o caracol parasitado: "Eu acordei, tava no topo de uma folha, com os olhos piscando em disco. Eu não pedi isso."
- Estrutura: gancho absurdo -> explicação rápida e correta -> escalada pior -> final seco/sem moral (ou anticlímax), 20-45 s.
- Interrupções: segundo personagem interrompe/insulta, narrador "da TV" com voz de comercial, anúncio falso de 3 s no meio ("Ligue já!").
- Humor negro e palavrão leve OK, estilo madrugada; **sem conteúdo sexual explícito, sem ataque a grupos de pessoas, sem imitar pessoa real ou personagem protegido**. Fato errado nunca: a piada vem da situação.

**VOZ DE CRIANÇA (pedido do usuário em 17/12/2026, modelo fofo + humor Adult Swim):** gere a voz com `voz_local.ps1 -Rate 1` e suba o tom sem acelerar: `ffmpeg -i raw.wav -af "asetrate=SR*1.42,aresample=SR,atempo=0.704,atempo=1.12,highpass=f=200,acompressor" crianca.wav` (SR = taxa do WAV, 22050). Contraste fofo-voz x conteúdo trash é a graça: fofo na voz, frases absurdas/sombrias.

**VOZ ATUAL (decisão do usuário em 17/12/2026): voz genérica LOCAL, gerada no próprio PC, sem CutPro.** Use `assets/voz_local.ps1` (Windows SAPI, `Microsoft Maria Desktop`, pt-BR, `-Rate 2` para ficar mais rápida) -> WAV. Não gaste créditos do CutPro com voz a menos que o usuário peça. A voz é mais robótica: compense com texto curto e exclamativo, pontuação forte (! ?), números por extenso, e efeito no soundcraft (pitch_shifter +2 a +4, lofi, compressor) para virar "voz de desenho". Se o usuário quiser voz melhor e ainda local: Piper TTS (pip, modelo pt_BR) exige baixar um modelo, peça autorização antes. As regras do CutPro abaixo valem só se o usuário voltar a pedir CutPro.

**Voz (CutPro):** caricata e **com energia**: indignado, em pânico, fofoqueiro empolgado, apresentador de infomercial, vilão dramático. **PROIBIDO** pedir "deadpan", "entediado", "cansado", "arrastado", "monótono" ou "sem emoção" na instrução da voz (o vídeo do polvo saiu desanimado por isso). O tédio, se houver, fica só na cara do personagem por 1-2 s, nunca na voz. Instrução no início do texto, ex.: "Fale em português do Brasil, rápido, empolgado e indignado, como um personagem de desenho de madrugada fofocando, com pausas cômicas e ênfase nas palavras-chave:". Depois de gerar: se durar mais que 1 s para cada ~2,5 palavras, acelerar com ffmpeg `atempo=1.12` (sem mudar o tom) ou regenerar. Cada personagem com voz diferente. Pós-processo opcional: leve distorção/lo-fi e "telefone".

**Som:** stings curtos e altos (erro de Windows, buzina, grito pixelado), silêncio de 0,3 s antes da piada, risada enlatada falsa, trilha de sintetizador barato.

**Legenda trash:** Impact/Arial Black branca com contorno preto grosso, **MAIÚSCULA**, tamanho grande, 1-3 palavras, tremendo levemente; palavra-chave em amarelo ou vermelho; pode "estourar" de tamanho na piada.

## PIPELINE 3D (atual): Blender + soundcraft + effectcraft + filmcraft

**O personagem é 3D de verdade (Blender), não 2D.** O usuário pediu animação 3D gratuita (17/12/2026). Blender 5.3.1 instalado via winget (GPL, grátis): `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"` (`BL`). Usa Eevee (Vulkan) sem janela. vectorcraft e anicraft ficam **só como alternativa 2D** (seção ARTCRAFT 2D abaixo).

| Etapa | Ferramenta | O que faz |
|---|---|---|
| 1. Voz | `assets/voz_local.ps1` (voz local) | WAV da fala; envelope de volume a 12 fps (RMS 0..1, JSON) |
| 2. Personagem 3D + animação + render | **Blender** `assets/blender_octopus.py` | polvo procedural toon com contorno, 8 tentáculos ondulando com ventosas, olhos googly, boca que abre pelo envelope; renderiza PNGs |
| 3. Sonoplastia + mix | **soundcraft** | voz com efeito, stings, final de sintetizador, normaliza (ver passo 3 abaixo) |
| 4. VHS | **effectcraft** | ruído + distorção tremida + vinheta |
| 5. Montagem | **filmcraft** | legendas Impact queimadas, export 1080x1920 |

**Blender (etapa 2)**
```
BL -b -P <skill>/assets/blender_octopus.py -- --env env.json --out C:/tmp/x/fr/f_ --fps 12 --frames 96 --body "#9b6bff" --bg "#18d3c4" --scale 100
```
`--only 10,41` renderiza só esses quadros (SEMPRE faça isso primeiro e olhe com Read). `--scale` é % de 1080x1920 (50 = teste, 100 = final). Testado: 2 quadros a 540x960 em ~8 s. Saída: `f_00001.png...` (alimenta o effectcraft como sequência). Para outro bicho/planeta: copie o script e troque a geometria mantendo materiais toon (`toon_mat`: Shader to RGB + Color Ramp constante), contorno por casco invertido (`outline`: Solidify com normais invertidas) e a animação por script por quadro (`animate(frame)`). Planeta = esfera + textura (Solar System Scope / NASA, ver "Onde buscar modelos"). Modelos prontos CC0 animados: Quaternius (glTF) importados com `bpy.ops.import_scene.gltf`. Dicas: cores em hex precisam virar linear (`hex2rgb` já faz); malha de membro precisa de faces no sentido correto senão o contorno some.

**Limites conhecidos:** PC com RTX 3050 e 16 GB de RAM, 24 GB livres. Eevee roda bem em 540x960; teste 1080x1920 antes de renderizar 300+ quadros. MCP oficial do Blender (Blender Lab) existe se for útil, mas o script Python direto é o caminho testado.

## ARTCRAFT 2D (alternativa: vectorcraft + anicraft; usar só se o usuário pedir 2D)

O vídeo é feito **com os apps ArtCraft**, um por etapa. ffmpeg só converte/mede áudio e junta nada que um app faça. Todos testados em 17/12/2026 neste PC, modo linha de comando (headless), em `C:\Users\leona\Downloads\ArtCraft\src\<app>\<app>-main\target\release\<app>-cli.exe` (abaixo `VC`, `AC`, `SC`, `EC`, `FC`). Pasta de trabalho: `C:\tmp\<tema>\` (uma subpasta por app). Nenhum app sobrescreve arquivo: apague antes ou use nome novo.

| Etapa | App | O que faz |
|---|---|---|
| 1. Personagem 3D | **vectorcraft** | formas 2D -> efeito 3D **Inflate** renderizado, contorno preto, PNG transparente; várias poses (t=0, 0.5, 1.0, 1.5 s) para os braços ondularem |
| 2. Animação + rosto | **anicraft** | importa a pose 3D do quadro, desenha olhos e boca sincronizada por cima, cenário, props; `render-seq` |
| 3. Sonoplastia + mix | **soundcraft** | voz com efeito, stings (bateria), "uó-uó-uó"/boing (sintetizador), normaliza e exporta WAV |
| 4. Visual trash | **effectcraft** | sequência de PNG -> Noise + Turbulent Displace animado + Vignette -> MP4 |
| 5. Montagem final | **filmcraft** | vídeo + mix, legendas Impact queimadas, export H.264 1080x1920 |

**1. vectorcraft (3D)**
```
python -I <skill>/assets/vectorcraft_3d.py octopus <t> C:/tmp/x/vc/pose<i>.json [corCorpo] [corTras]
VC run --commands C:/tmp/x/vc/pose<i>.json --export C:/tmp/x/vc/pose<i>.png --background transparent
```
Gera também `pose<i>_anchors.json` (posição dos olhos e da boca). Comandos usados: `path.create {d, closed}`, `paint.setFill`, `paint.setStroke`, `stroke.set {weight}`, `effect.apply {effect:"threeD.inflate", params:{volume, rotationX/Y/Z:0, render:{mode:"rendered",quality:"high",background:"transparent"}}}`. Para outro bicho: escreva a função de formas em `anicraft_shapes.py` (mesmas regras de anatomia) e reutilize `to_vectorcraft()`. Também há `threeD.extrude` e `threeD.revolve` (planeta/ovo = Revolve de um semicírculo).

**2. anicraft (animação)** — script JSON de `{cmd, params}`, rodado com `AC run base.anicraft script.json --save x.anicraft` e `AC render-seq x.anicraft --out-dir fr --from 1 --to N`. Camadas: fundo / `corpo3d` / `rosto`. Por quadro f: `timeline.goto`, `timeline.insert_blank_keyframe`, e na camada corpo `file.import {path: pose<(f//2)%4>.png, x:0, y:0, layer:"active"}`; no rosto `googly_eyes()` + `talking_mouth(nivel do envelope)` de `anicraft_shapes.py`. Envelope = RMS da voz a 12 fps (0..1). 12 fps é o padrão (cara de desenho barato).

**3. soundcraft (sonoplastia)** — sessão a 48 kHz, 120 bpm, **1920 ticks por segundo** (960 por semínima).
```
SC run --cmd 'file.import_audio={"path":"voz.wav","at":0}' --cmd 'track.new={"kind":"instrument","name":"stings","instrument":"drum_synth"}' --cmd 'track.new={"kind":"instrument","name":"boing","instrument":"subtractive_synth"}' --save s.scraft
SC run --in s.scraft --cmd 'midi.new_clip={"track":<id>,"start":0,"end":<amostras>}' ... --save s2.scraft
SC run --in s2.scraft --cmd 'event.midi_note={"clip":<id>,"pitch":36,"start_ticks":<s*1920>,"length_ticks":600,"velocity":127}' ... --cmd 'mix.insert={"track":<voz>,"plugin":"pitch_shifter","params":{"semitones":2}}' --cmd 'mix.insert={"track":<voz>,"plugin":"compressor"}' --cmd 'file.bounce_mix={"path":"mix.wav","normalize":true}'
```
Notas da Drum Synth: 36 bumbo, 38 caixa, 39 palma, 42 chimbal, 49 prato. Use bumbo+palma em toda troca de cena, caixa dupla na piada, prato no início, e no final 4 notas descendo no sintetizador (67,66,65,63; `lofi` bits 6 mix 60) = "uó-uó-uó-uóóó". Outros plugins: `lofi`, `saturator`, `ring_mod`, `plate_reverb`, `mod_delay`, `signal_generator`. Lista: `SC run --cmd engine.plugins`.

**4. effectcraft (VHS)**
```
EC run --commands steps.json      # comp.new {name:"vhs",width,height,frameRate:12,duration,open:true}; file.import {paths:[fr/frame_00001.png],sequence:true,frameRate:12,addToComp:true}; effect.apply ec.noise.noise; ec.distort.turbulentdisplace; ec.stylize.ccvignette; file.saveAs p.ecproj
EC set vhs '#1' effects/#1/amount 22 --project p.ecproj --save
EC set vhs '#1' effects/#2/amount 10 ... ; effects/#2/size 35 ; effects/#2/evolution 0 --expression "time*240" ; effects/#3/amount 70
EC render --comp vhs --out vhs.mp4 --format h264 --project p.ecproj
```
Ver caminhos dos parâmetros: `EC props vhs '#1' --flat --project p.ecproj`. Mais efeitos: `EC exec effect.list` (308; ex.: `ec.noise.addgrain`, `ec.stylize.posterize`, `ec.time.posterizetime`, `ec.vr.digitalglitch`). EffectCraft também tem `layer.newModel` (glTF/OBJ) e `layer.new3dPrimitive` (esfera = planeta).

**5. filmcraft (montagem)** — `FC run a.jsonl --save-as p.fcproj` e depois `FC run b.jsonl --project p.fcproj --save`, uma linha `{"id","params"}` por comando:
`file.newProject {name}` -> `file.import {paths:[vhs.mp4, mix.wav]}` (itens 1, 2) -> `file.newSequence {name, width, height, fps, video:2, audio:2}` -> `timeline.place {item:1, track:"V1", seconds:0, insert:false, audio:false}` -> `timeline.place {item:2, track:"A1", seconds:0, insert:false}` -> `captions.newTrack {format:"Subtitle"}` -> `captions.setStyle {track:"C1", font:"Impact", size:64, color:"#ffffff", anchor:"top", margin:0.12, outline:6, outlineColor:"#000000"}` -> `captions.add {track:"C1", text, seconds, durationSeconds}` (1-4 palavras, MAIÚSCULAS, cobrindo a frase inteira) -> `file.exportMedia {path:"final.mp4", format:"h264", width:1080, height:1920, burnCaptions:true, audio:true, wait:true}`.

**Conferir antes de entregar:** quadro de teste da pose 3D, 1 quadro do anicraft com rosto, níveis do mix (pico perto de 0 dB, stings audíveis), 3 quadros do MP4 final. Se um app falhar, diga qual e por quê; só use ffmpeg/Remotion no lugar com o "ok" do usuário.

**Compilados:** anicraft, vectorcraft, effectcraft, filmcraft, soundcraft. photocraft (recorte de foto real), texturecraft e materialcraft ainda não; compilar com `cargo build --release -p <app>-cli` na pasta extraída (script `C:\Users\leona\Downloads\ArtCraft\build-all.ps1`) quando o vídeo pedir foto real ou textura.

**Voz padrão (escolhida pelo usuário): CutPro `google/gemini-3.1-flash-tts`, voz `Algenib` (rouca, ~1 crédito por frase curta).** **Aprovação automática (autorizada pelo usuário em 17/12/2026) para geração de VOZ (`kind: speech`) no CutPro:** cotar com `quote_generation`, e se o total for de até 5 créditos, gerar direto com `create_generation` sem esperar "sim", informando depois o custo. Acima de 5 créditos, ou qualquer outro tipo (vídeo, imagem, música, avatar), cotar e esperar o "sim".

## Anatomia do personagem desenhado (anicraft): tem que parecer o bicho

Antes de desenhar, liste os **3-4 traços que fazem o bicho ser reconhecido** e desenhe todos. Se tirar o rosto e ainda não der para saber qual animal é, está errado. Renderize **1 quadro de teste** e olhe antes de gerar o vídeo inteiro.

- **Polvo:** manto em gota (mais alto que largo, não uma bola), olhos na parte de baixo do manto, **8 braços que saem em leque por baixo da cabeça**, afinando até a ponta, pontas enroladas, **ventosas** claras em fila, membrana entre as bases. Use `assets/anicraft_shapes.py` -> `octopus()`, `googly_eyes()`, `talking_mouth()` (referência pronta: `assets/polvo_referencia.png`).
- **Lula:** corpo comprido em torpedo com nadadeira triangular no topo, 8 braços curtos + 2 tentáculos longos. **Água-viva:** sino translúcido + fios finos e ondulados, sem ventosas.
- Outros bichos: escreva a lista de traços no plano (ex.: caracol = concha espiral + 2 pares de antenas com olho na ponta; carrapato = corpo oval achatado + 8 patas + cabeça pequena).

**Regras técnicas que causaram os tentáculos bugados:**
- Membro mole (tentáculo, braço, rabo) = **polígono fechado afinado** com preenchimento + contorno (`tentacle()`), **nunca** um traço grosso (`stroke_width` 30-50): traço grosso vira tubo/dedo, não afina e funde com os vizinhos.
- Ordem de desenho: membros de trás (cor mais escura) -> membrana/corpo -> membros da frente -> rosto.
- Movimento = **onda suave que corre pelo membro** (fase por braço, `t` em segundos). Ruído aleatório só no contorno (boil de 2-4 px), nunca na posição do membro inteiro.
- Pálpebra/sobrancelha = path curvo, nunca retângulo com contorno.
- `anicraft-cli run --save` e `render` recusam sobrescrever: apague o arquivo antes ou use nome novo.

## Briefing: o que o usuário pode dizer (e o que perguntar se faltar)

Se o pedido vier só com o tema ("vídeo do polvo"), use os padrões abaixo e **mostre um quadro de teste + o roteiro antes** de gerar o vídeo inteiro. Campos:
1. **Bicho/tema e fatos** (ou "escolha 3 fatos verdadeiros").
2. **Personalidade/emoção** do personagem (padrão: indignado e fofoqueiro, energia alta).
3. **Voz**: modelo + voz + tom (padrão: Gemini `Algenib`, "rápido, empolgado e indignado").
4. **Visual**: desenho anicraft trash (padrão) ou foto real recortada; cores; cenário.
5. **Duração** (padrão 25-35 s) e **final** (piada seca, loop ou pergunta).
6. **Referências**: link de vídeo para copiar ritmo/estilo.

## ESTILO PRINCIPAL: foto real + olhos + boca falando

Referência analisada: Short "Carcóis viram ZUMBIS" (73,8 s, 720x1280, 30 fps, ~40 trocas de palavra visíveis, narração PT-BR). É o estilo preferido do usuário; use-o por padrão.

**O que define o estilo**
- **Fundo = fotografia real** de natureza/macro (floresta desfocada, folhas, chão), com profundidade de campo e zoom lento (Ken Burns 3-6%). Sem cenário desenhado.
- **Personagem = foto real recortada** (PNG transparente) do animal, **com olhos de desenho colados** (olho "googly": esclera branca, contorno preto grosso, pupila preta com brilho) **e uma boca de desenho que abre e fecha falando**. Os olhos ficam exatamente sobre os olhos/pedúnculos reais; a boca sobre a boca real (ou onde ficaria). Contraste proposital: foto realista + elementos cartoon = humor e atenção.
- **Expressões:** olhos arregalados/pupilas pequenas = choque; pálpebra meio fechada = tédio (no máximo 1-2 s, nunca o vídeo todo); lágrima/baba/verde escorrendo = efeito do parasita ou doença; pupilas giram/vibram = "zumbi/hipnotizado".
- **Corte transversal (raio-X):** silhueta do animal em **preto chapado** com órgãos/tubos em **rosa** e conteúdo em bege (travelling lateral), usado para mostrar o que acontece por dentro. Feito em SVG/CSS, não em IA.
- **Lupa/microscópio:** círculo com borda preta grossa e ponteirinha apontando para o lugar, mostrando o objeto ampliado (ovos, células) com fundo claro granulado.
- **Macro interno:** textura real de tecido (pele rosada/laranja) como fundo e microorganismos/larvas desenhados em cartoon com olhinhos, no mesmo olho-googly.
- **Personagens secundários** (ave, parasita, larva): mesma regra, foto recortada ou desenho vetorial simples + olhos + boca.
- **Ritmo:** ~1 troca de plano a cada 1,5-2 s; alterna entre cena externa (foto), close no rosto, corte transversal e macro.
- **Legenda diferente do estilo 3D:** **uma palavra (ou 2) por vez**, minúscula, branca, extra-bold pequena com sombra leve, **no topo (~11% da altura)**, não no centro/baixo. Troca seca no ritmo da fala.
- **Marca d'água:** discreta no rodapé (arroba do usuário, se ele tiver); pergunte uma vez e guarde.

**Como fazer os personagens falantes (passo a passo)**
1. **Foto do animal:** use fotos livres (Wikimedia Commons, Pixabay, Pexels, Unsplash, iNaturalist com licença CC0/CC-BY); registre fonte e licença em `CREDITS.md`. Prefira foto lateral/frontal nítida, animal inteiro, fundo simples. Se o animal for difícil, use modelo 3D pronto (seção abaixo) e renderize um frame PNG.
2. **Recorte (remover fundo):** ferramenta `remove-background` do Canva (se conectado), ou `rembg` local (`python -m pip install rembg`), ou o recorte do CutPro (`list_models` kind `tool`/`image`, cote antes). Salve em `public/chars/<animal>.png`. Confira o recorte em um fundo verde: sem franjas nem partes comidas.
3. **Marcar os pontos:** abra o PNG (Read) e anote em frações da largura: centro e raio de cada olho, centro/tamanho/rotação da boca. Faça um still de teste e ajuste até os olhos "encaixarem".
4. **Componente:** copie `assets/TalkingCharacter.tsx` (nesta skill) para o projeto Remotion. Ele desenha os olhos (piscam a cada ~3 s, pupilas olham em volta ou para onde `look` mandar) e a boca (5 níveis de abertura com dentes e língua) **sincronizada ao volume da narração** via `useAudioData` + `visualizeAudio`. Se o personagem tem várias falas/voz, passe o trecho de áudio certo; sem áudio, ele "tagarela" sozinho.
5. **Mais de um personagem falando** (diálogo): gere uma faixa de áudio por personagem (voz diferente) e passe cada uma ao seu componente; quem não fala recebe `speaking={false}`.
6. **Teste:** `remotion still` de 3 instantes (boca fechada, meio aberta, aberta) e olhe os PNGs antes de renderizar o vídeo todo.

**REGRA DE OURO: o personagem é o objeto principal e fala em PRIMEIRA PESSOA.**
- O roteiro é escrito **na voz do personagem**: "Eu sou um caracol e algo está controlando meus olhos...", "Dentro de mim, os ovos viram larvas...", "Eu não sei por que estou subindo nessa folha!". Nunca narração em 3ª pessoa ("o caracol é infectado...") nem narrador off.
- **Quem fala está sempre na tela e em destaque:** personagem ocupando ~50-70% da largura do quadro, centralizado no terço superior/médio, olhos acima da legenda. Cortes para raio-X, lupa e macro mostram "o que acontece dentro de mim" e voltam logo ao rosto falando. Nenhum plano de mais de ~3 s sem o personagem ou algo que ele está comentando.
- **A boca mexe só quando há fala** e acompanha o volume da narração (componente `TalkingCharacter` com `audio`). Pausas na fala = boca fechada.
- **Reações em primeira pessoa:** olhos arregalados no susto, olhar para o lado ao "ver" o antagonista, pupilas giram quando "perde o controle".
- **Voz com personalidade** (CutPro): escolha voz e estilo que combinem com o personagem (caracol assustado = aguda, rápida, trêmula; sapo = grave e preguiçoso; planeta/estrela = solene ou irônico). Instrução de estilo no texto, ex.: "fale em primeira pessoa como um caracol assustado, voz aguda e rápida".
- **Vários personagens (ex.: caracol e pássaro):** cada um com sua voz e sua faixa; só quem fala move a boca. O protagonista continua sendo quem narra a história.
- **Astronomia também:** planeta/estrela/cometa ganham olhos e boca sobre a textura/foto real (Marte, Lua, Sol, buraco negro) e falam em 1ª pessoa ("Eu sou Vênus e giro ao contrário...").

## Regras que corrigem os problemas anteriores

1. **Personagens = fotos reais recortadas (estilo principal) ou modelos 3D prontos.** É proibido gerar o personagem principal com IA de imagem/vídeo (saía deformado). Para o estilo 3D, use um arquivo `.glb/.gltf` existente, renderizado no Remotion (`@remotion/three` + `useGLTF`/`useAnimations`). IA generativa só para fundos/texturas, e só se o usuário pedir.
2. **Voz = CutPro, modelo de qualidade**, escolhida por prévia (ver "Narração"). Nunca usar TTS local/robótico nem a voz padrão sem ouvir.
3. **Sem modelo adequado, mude o plano**, não improvise: troque o animal/objeto por um que exista em biblioteca, ou simplifique a cena (ex.: esfera com textura para planeta).

## Onde buscar modelos prontos

Procure com WebSearch/WebFetch, baixe o `.glb` para `<projeto>/public/models/` e registre fonte + licença em `CREDITS.md` (obrigatório). Prefira nesta ordem:

| Tema | Fonte | Licença |
|---|---|---|
| Animais (peixes, aves, mamíferos, répteis; vários já animados) | **Quaternius** (quaternius.com: "Ultimate Animated Animals", pacotes de peixes/animais) | CC0 |
| Animais/objetos low-poly diversos | **Poly Pizza** (poly.pizza) | CC0 ou CC-BY (filtrar) |
| Cenário (pedras, algas, árvores, terreno) | **Kenney** (kenney.nl) e Quaternius | CC0 |
| Planetas, luas, sondas, satélites, telescópios, asteroides | **NASA 3D Resources** (science.nasa.gov/3d-resources) | domínio público (checar cada item) |
| Texturas de planetas/Sol/Lua/Via Láctea para esferas | **Solar System Scope** (solarsystemscope.com/textures) | CC-BY 4.0 (creditar) |
| Corpo humano, células, órgãos, bactérias, DNA | **Sketchfab** (filtro "Downloadable" + CC0/CC-BY; exige login do usuário para baixar) ou NIH 3D (3d.nih.gov) | conferir cada modelo |

Critérios de escolha: formato GLB, < 15 MB, tem animação (idle/swim/walk) quando for animal, visual cartoon/low-poly coerente entre todos os modelos do vídeo (mesma fonte/pacote sempre que possível). Confira cada modelo abrindo um frame de teste antes de montar a cena. Se a licença exigir crédito, ponha-o na descrição sugerida.

**Biologia:** protagonista = animal animado do pacote; antagonista/figurantes do mesmo pacote; ovos/alimento = esferas/elipsoides simples com material brilhante (feitos em código, não precisam de download).
**Astronomia:** planetas = esfera + textura Solar System Scope; Sol com brilho (glow/bloom) e partículas; naves/sondas = modelos NASA; fundo = campo de estrelas procedural; escala/distância mostradas com travelling lateral e labels curtos só na legenda.

## Anatomia do vídeo (22-30 s)

1. **Gancho (0-3 s):** objeto/personagem principal em cena + frase que promete um absurdo.
2. **Complicação (3-10 s):** entra o antagonista/evento; 1 ação visível por frase.
3. **Reação (10-15 s):** protagonista reage; câmera dá zoom lento no rosto/objeto.
4. **Virada (15-19 s):** corte seco para **cenário de cor chapada saturada** (vermelho/rosa para perigo; azul-noite para espaço) + brilho desfocado + linhas de velocidade + shake de 6 frames. É o clímax/close.
5. **Fecho em loop (19-23 s):** volta ao cenário inicial; última frase "E começa tudo de novo." (ou equivalente); último quadro ≈ primeiro.

Ritmo: frases de 3-6 palavras, 1 mudança visual a cada ~1,5-2 s, nada parado. Fatos reais e verificados (WebSearch); se não confirmar, troque o tema.

## Visual

- Câmera lateral baixa em travelling suave; zoom nas reações; leve desfoque de profundidade; god rays e bolhas (biologia aquática) ou estrelas/poeira (astronomia).
- Cores: protagonista quente e saturado contra fundo frio; antagonista escuro; objeto-chave dourado/brilhante.
- Contorno estilo cel-shading: duplicar a malha com `side: BackSide` escalada +2% em preto (efeito outline) ou usar `MeshToonMaterial`.
- Sem logo, sem texto na tela além da legenda.

## Legenda

Sans-serif extra-bold (Montserrat ExtraBold/Poppins Black), branca, contorno preto ~7 px + sombra, centralizada a ~72% da altura, ~4,5% da largura por linha, blocos de 2-4 palavras com corte seco (pop opcional 6-8% em 3 frames), pontuação mantida. Tempos vêm da transcrição da própria narração (`remotion:remotion-captions`, ou `create_transcription` do CutPro).

## Narração (CutPro)

Modelos, do melhor custo/qualidade ao mais caro (preços em créditos por 1.000 caracteres; confirme com `list_models`, mudam):

| Modelo | Quando usar | ~Créditos/1k car. |
|---|---|---|
| `google/gemini-3.1-flash-tts` | **Padrão.** Muito natural em PT-BR, aceita instrução de estilo no texto ("fale animado, curioso, rápido"). | ~1,4 |
| `elevenlabs/eleven-4` | Voz mais "produzida"/emotiva, multilíngue (Adam, Alice, Bella, Bill, Brian...). | ~17 |
| `elevenlabs/v3` | Máxima expressividade (tags de emoção). | ~21 |

Um roteiro de 60-70 palavras (~400 caracteres) custa de 1 a 9 créditos: gaste com qualidade.

Procedimento:
1. `list_models` com `id` do modelo para ler as vozes e o `preview_url` de cada uma.
2. Mostre ao usuário 3-4 candidatas (links de prévia) e peça para escolher, **a menos que ele já tenha escolhido uma voz** (guarde a escolha para os próximos vídeos).
3. Antes de gerar: `quote_generation`, informe o custo e **espere o "sim"**.
4. `create_generation` com o roteiro. Para Gemini, prefixe a instrução de estilo: *"Narre em português do Brasil, tom curioso e animado, ritmo rápido, pausas curtas nas vírgulas:"* + texto.
5. Ouça/valide a duração (alvo 20-30 s). Se ficar arrastada ou robótica, regenere com outra voz ou modelo antes de montar o vídeo.
6. Música de fundo baixa (-22 dB) e SFX curtos (whoosh na transição, bolhas, plop); `create_generation` kind music/audio só com orçamento aprovado, ou use arquivos livres.

## Processo (em ordem)

1. **Tema + fato** (biologia ou astronomia) verificado; frase-síntese.
2. **Roteiro em 1ª pessoa, na voz do personagem principal** (55-70 palavras para 22-30 s; até ~180 para 60-70 s) no arco acima + tabela `tempo | fala do personagem | plano (rosto/raio-X/lupa) | câmera`.
3. **Mostre ao usuário o roteiro + 1 quadro de teste** (pose 3D do vectorcraft com rosto do anicraft) antes de gerar tudo.
4. **Narração** CutPro (seção "Voz", energia alta) -> WAV -> envelope RMS a 12 fps + tempos das frases.
5. **PIPELINE ARTCRAFT** (seção acima): vectorcraft (poses 3D) -> anicraft (animação + boca) -> soundcraft (sonoplastia + mix) -> effectcraft (VHS) -> filmcraft (legendas + export 1080x1920).
6. **Conferência com `/watch-video`** no MP4 final: bicho reconhecível, legenda inteira e legível, boca acompanha a voz, stings audíveis, mudança visual a cada ~2-3 s. Corrija e re-renderize.
7. **Entrega:** MP4 na pasta `C:\Users\leona\Downloads\ArtCraft\` + roteiro + título (gancho) e 2-3 hashtags (`#biologia #mundoanimal` / `#astronomia #espaco`). Remotion e foto real ficam só como alternativa, com "ok" do usuário.

## Regras

- O personagem principal sempre fala em 1ª pessoa e aparece em destaque; nada de narrador externo.
- Nunca postar/publicar sem pedido explícito. Créditos: voz até 5 créditos sai direto (aprovação automática); o resto, cotação e "sim".
- Não copiar personagens/falas do vídeo de referência nem de terceiros; respeitar e creditar licenças dos modelos.
- Se faltar ferramenta (Remotion, Node, acesso ao CutPro), diga qual e proponha o caminho alternativo.

# Efeitos de motion que tiram a cara de amador

Todos em CSS, com início em `style="--at:Xs"`. Classes já prontas no `base.html` estão marcadas com ✔.

| Efeito | O que é | Como fazer |
|---|---|---|
| Easing ✔ | O movimento acelera e freia como objeto real | Já é o padrão: `cubic-bezier(.2,.8,.2,1)`. Nunca use `linear` em entrada de texto |
| Soco ✔ (`soco`) | Texto entra grande e assenta | Para o gancho e números |
| Mask reveal ✔ (`mascara`) | Palavra surge de trás de uma linha | `clip-path: inset()` animado |
| Split text ✔ (`data-palavras`) | Palavra por palavra no ritmo da leitura | 0,10–0,15 s entre palavras |
| Marca-texto ✔ (`risca`) | Faixa colorida passa atrás da palavra | Para destacar 1 termo por tela |
| Tremida ✔ (`treme`) | Chacoalho curto de 0,35 s | Para "erro", "atenção", "não" |
| Contador ✔ (`data-conta`) | Número sobe até o valor | Só com números reais e confirmados |
| Grão ✔ (`.grao`) | Ruído leve por cima | Já ligado, opacidade 0,07 |
| Motion blur | Rastro de velocidade | `filter: blur(8px)` no meio do keyframe + translate grande |
| Pullback | Câmera colada num detalhe recua até revelar tudo | Contêiner com `transform: scale(3)` → `scale(1)` |
| Parallax | Camadas em velocidades diferentes | Fundo move 30%, texto 100% do mesmo `translate` |
| Match cut | A forma de uma cena continua na próxima | Termine a cena com um círculo/barra na mesma posição em que a próxima começa |
| Track matte | Texto vira janela para outra cena | `background-clip: text` com gradiente ou imagem animada |
| Wipe | Uma cena empurra a outra | Bloco de cor `translateX(-100%→100%)` cobrindo a troca de cena |
| Glitch | Corte picotado para marcar virada | 3–4 quadros com `clip-path` em faixas e `translateX` alternado |
| Glow | Brilho no que importa | `text-shadow: 0 0 40px var(--destaque)` |
| 3D | Profundidade | `perspective: 1200px` no pai + `rotateX/rotateY` no filho |

Regras: no máximo 2 efeitos "fortes" (glitch, tremida, wipe) por vídeo; um efeito por ideia; o movimento serve à leitura, não o contrário.

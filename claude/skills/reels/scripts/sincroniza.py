#!/usr/bin/env python3
"""Encaixa as cenas e as revelações do reel.html nas palavras da narração.

Uso:  python3 -I sincroniza.py reel.html palavras.json [--atraso 0.15] [--cauda 2.2]

Marque no HTML, com data-diz, a palavra falada que dispara cada coisa:
  <section class="cena" data-diz="foram">      a cena começa 0,25 s antes de "foram"
  <span class="soco" data-diz="outra">         o elemento entra quando "outra" é dita
  data-diz="google+0.2"                        com ajuste (+/- segundos)
  data-diz="*"                                 (só na 1ª cena) começa em 0
As palavras são procuradas EM ORDEM no texto: cada data-diz busca a partir da anterior, então
"numero" na 3ª, 4ª e 5ª cena acha a 1ª, a 2ª e a 3ª vez que "número" é dito. Acentos, pontuação e
maiúsculas não importam; números valem por extenso ("5" = "cinco").
Elementos SEM data-diz dentro de uma cena: escreva --at relativo ao começo da cena
(ex.: --at:0.4s = 0,4 s depois que a cena começa); valores negativos valem (o wipe usa -0.25).
O script guarda esse valor relativo em data-rel, então pode rodar de novo sem acumular.
Atualiza data-de/data-ate de cada cena, os --at e window.REEL.duration (fim da fala + --cauda).
--atraso: a voz entra este tanto depois do início do vídeo (use o mesmo no adelay da mixagem).
"""
import argparse, json, re, sys, unicodedata

p = argparse.ArgumentParser()
p.add_argument("html"); p.add_argument("palavras")
p.add_argument("--atraso", type=float, default=0.15); p.add_argument("--cauda", type=float, default=2.2)
p.add_argument("--antes", type=float, default=0.25, help="cena começa este tanto antes da palavra")
a = p.parse_args()

NUM = {"1": "um", "2": "dois", "3": "tres", "4": "quatro", "5": "cinco", "6": "seis", "7": "sete",
       "8": "oito", "9": "nove", "10": "dez"}
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9]", "", s); return NUM.get(s, s)

ws = json.load(open(a.palavras, encoding="utf-8"))
ws = [(norm(w), s + a.atraso, e + a.atraso) for w, s, e in ws if norm(w)]
pos = 0
def acha(alvo):
    global pos
    m = re.match(r"^(.*?)([+-]\d+(?:\.\d+)?)?$", alvo.strip()); chave, aj = norm(m.group(1)), float(m.group(2) or 0)
    for i in range(pos, len(ws)):
        if ws[i][0] == chave or (len(chave) >= 4 and ws[i][0].startswith(chave)):
            pos = i + 1; return round(ws[i][1] + aj, 2)
    sys.exit(f'palavra "{alvo}" não encontrada na fala depois da posição {pos} — confira o palavras.json')

src = open(a.html, encoding="utf-8").read()
head, body = src.split("<body>", 1)
corte = body.find("<script"); resto = body[corte:] if corte >= 0 else ""; body = body[:corte] if corte >= 0 else body  # só o HTML, não o JS
total = round(ws[-1][2] + a.cauda, 1)
TAG = re.compile(r"<(section|[a-z0-9]+)\b([^>]*)>", re.I)
out, inicio_cena, cenas, i = [], 0.0, [], 0
for m in TAG.finditer(body):
    out.append(body[i:m.start()]); i = m.end()
    tag, attrs = m.group(1), m.group(2)
    diz = re.search(r'data-diz="([^"]+)"', attrs)
    if tag.lower() == "section" and 'class="cena' in attrs:
        t = 0.0 if (diz and diz.group(1) == "*") or not cenas else (acha(diz.group(1)) - a.antes if diz else None)
        if t is None: sys.exit("toda cena depois da 1ª precisa de data-diz")
        inicio_cena = max(0.0, round(t, 2)); cenas.append(inicio_cena)
        attrs = re.sub(r'\sdata-(de|ate)="[^"]*"', "", attrs) + f' data-de="{inicio_cena}" data-ate="@ATE{len(cenas)}@"'
    else:
        st = re.search(r'style="([^"]*)"', attrs)
        if diz and diz.group(1) != "*":
            t = acha(diz.group(1))
            novo = (re.sub(r"--at:\s*-?[\d.]+s", f"--at:{t}s", st.group(1)) if st and "--at" in st.group(1)
                    else ((st.group(1) + ";") if st else "") + f"--at:{t}s")
            attrs = re.sub(r'\sstyle="[^"]*"', "", attrs) + f' style="{novo}"'
        elif st and "--at" in st.group(1):
            rel = re.search(r'data-rel="(-?[\d.]+)"', attrs)
            r = float(rel.group(1)) if rel else float(re.search(r"--at:\s*(-?[\d.]+)s", st.group(1)).group(1))
            novo = re.sub(r"--at:\s*-?[\d.]+s", f"--at:{round(max(0, inicio_cena + r), 2)}s", st.group(1))
            attrs = re.sub(r'\sstyle="[^"]*"', "", attrs) + f' style="{novo}"'
            if not rel: attrs += f' data-rel="{r}"'
    out.append(f"<{tag}{attrs}>")
out.append(body[i:]); body = "".join(out)
for k in range(len(cenas)):
    body = body.replace(f'data-ate="@ATE{k + 1}@"', f'data-ate="{cenas[k + 1] if k + 1 < len(cenas) else total}"')
body = body + resto
body = re.sub(r"window\.REEL = \{ duration: [\d.]+ \};", f"window.REEL = {{ duration: {total} }};", body)
open(a.html, "w", encoding="utf-8").write(head + "<body>" + body)
print(json.dumps({"cenas": cenas, "duracao": total}, ensure_ascii=False))

#!/usr/bin/env python3
"""Narração com a voz clonada usando o Chatterbox Multilingual (local, licença MIT, controle de emoção).

Uso (no ambiente ~/.venvs/chatterbox):
  ~/.venvs/chatterbox/bin/python -I fala_chatterbox.py roteiro.txt saida.wav [--emocao 0.7] [--candidatos 4]

Mesmo roteiro do fala.py: uma fala por linha, com [gancho]/[pergunta]/[lista]/[calma]/[animado]/
[cta]/[apresentacao] opcionais. Cada linha usa a amostra do tom (~/.claude/skills/reels/voz/<voz>-<tom>.wav).
--emocao (exaggeration): 0.5 é neutro; 0.7–0.9 deixa a fala mais expressiva.
--peso (cfg_weight): mais baixo = ritmo mais solto e natural (0.3 combina com emoção alta).
Grava todas as versões em <saida>.versoes/ com manifesto.json: confira com o confere.py.
O áudio sai com a marca d'água inaudível (Perth) que o Chatterbox põe em tudo que gera.
"""
import argparse, json, os, re, sys
import numpy as np
for _s in (sys.stdout, sys.stderr): _s.reconfigure(encoding="utf-8")  # acentos mesmo com locale C

p = argparse.ArgumentParser()
p.add_argument("roteiro"); p.add_argument("saida")
p.add_argument("--voz", default="leonardo")
p.add_argument("--emocao", type=float, default=0.7)
p.add_argument("--peso", type=float, default=0.3)
p.add_argument("--temperatura", type=float, default=0.8)
p.add_argument("--candidatos", type=int, default=4)
p.add_argument("--pausa", type=float, default=0.45, help="pausa entre linhas do roteiro")
a = p.parse_args()

PASTA = os.path.expanduser("~/.claude/skills/reels/voz")
TONS = ["gancho", "pergunta", "lista", "calma", "animado", "cta", "apresentacao"]

def amostra(tom):
    for nome in ([f"{a.voz}-{tom}"] if tom else []) + [f"{a.voz}-ref"]:
        arq = os.path.join(PASTA, nome + ".wav")
        if os.path.exists(arq): return arq, nome.split("-", 1)[1]
    sys.exit(f"falta a amostra {a.voz}-ref.wav em {PASTA}")

def tom_da_linha(l):
    m = re.match(r"\[(\w+)\]\s*(.*)", l)
    if m and m.group(1).lower() in TONS: return m.group(1).lower(), m.group(2)
    t = l.lower()
    if re.match(r"^(número |numero )?(um|dois|três|tres|quatro|cinco|\d+)[\s.:,]", t): return "lista", l
    if re.search(r"\b(comenta|comente|salva|salve|me manda|chama no)\b", t): return "cta", l
    if l.rstrip().endswith("?"): return "pergunta", l
    if l.rstrip().endswith("!"): return "animado", l
    return None, l

def vida(x, sr):
    hop, N = sr // 100, sr // 25; fr, en = [], []; lo, hi = sr // 320, sr // 70
    for k in range(0, len(x) - N, hop):
        w = x[k:k + N]; r = np.sqrt(np.mean(w ** 2))
        if r < 0.02: continue
        en.append(20 * np.log10(r)); c = np.fft.irfft(np.abs(np.fft.rfft(w, 2 * N)) ** 2)[:N]
        l = lo + int(np.argmax(c[lo:hi]))
        if c[l] > 0.45 * c[0]: fr.append(sr / l)
    if len(fr) < 10: return -1e9
    st = 12 * np.log2(np.array(fr) / np.median(fr)); st = st[np.abs(st) < 9]
    return (np.percentile(st, 90) - np.percentile(st, 10)) + 0.3 * (np.percentile(en, 90) - np.percentile(en, 10))

def apara(x, sr):
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(x[k:k + hop] ** 2)) for k in range(0, max(1, len(x) - hop), hop)])
    v = np.where(e > 0.02 * e.max())[0]
    return x if len(v) == 0 else x[max(0, v[0] * hop - hop * 3):min(len(x), (v[-1] + 1) * hop + hop * 6)]

falas = [tom_da_linha(l.strip()) for l in open(a.roteiro, encoding="utf-8") if l.strip()]
import torch, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
model = ChatterboxMultilingualTTS.from_pretrained(device="cuda" if torch.cuda.is_available() else "cpu")
sr = model.sr
CAND = a.saida + ".versoes"; os.makedirs(CAND, exist_ok=True)
manifesto, partes, usados = [], [], []
for i, (tom, texto) in enumerate(falas):
    ref, usado = amostra(tom)
    model.prepare_conditionals(ref, exaggeration=a.emocao)
    seg = max(0.8, len(texto) / 15); versoes, melhor, nota = [], None, -1e18
    for k in range(max(1, a.candidatos)):
        x = model.generate(texto, language_id="pt", exaggeration=a.emocao, cfg_weight=a.peso,
                           temperature=a.temperatura).squeeze(0).numpy().astype(np.float32)
        x = apara(x, sr); d = len(x) / sr
        n = vida(x, sr) if 0.5 * seg < d < 2.2 * seg else -1e9
        arq = os.path.join(CAND, f"{i:02d}-00-{k}.wav"); sf.write(arq, x, sr)
        versoes.append({"arquivo": arq, "vida": round(float(n), 2)})
        if n > nota: melhor, nota = x, n
        torch.cuda.empty_cache() if torch.cuda.is_available() else None
    ultima = i == len(falas) - 1
    manifesto.append({"texto": texto, "versoes": versoes, "pausa": 0 if ultima else a.pausa})
    partes += [melhor] + ([] if ultima else [np.zeros(int(a.pausa * sr), dtype=np.float32)])
    usados.append(usado); print(f"[{usado}] vida {nota:.1f} | {texto[:60]}", file=sys.stderr)
y = np.concatenate(partes); y = y / max(1e-6, np.abs(y).max()) * 0.89
sf.write(a.saida, y, sr)
json.dump({"sr": sr, "ritmo": 1.0, "trechos": manifesto}, open(os.path.join(CAND, "manifesto.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({"saida": a.saida, "falas": len(falas), "tons": usados, "segundos": round(len(y) / sr, 1)},
                 ensure_ascii=False))

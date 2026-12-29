#!/usr/bin/env python3
"""Prepara a narração gravada pelo usuário para o reel: sem filtro na voz, só corta as pausas longas.

Uso (no ambiente do Whisper):
  ~/.venvs/whisper/bin/python -I narracao.py gravacao.mp3 pasta_do_reel [--roteiro roteiro.txt] [--pausa 0.42]

Aceita vários arquivos (gravados por partes): eles são unidos na ordem dada, com 0,4 s entre eles.
Faz: 1) transcreve com tempo por palavra; 2) corta só dentro do silêncio, protegendo cada palavra
(scripts/pausas.py, só com --pausa > 0; o padrão é não cortar nada no meio da fala); 3) transcreve de novo a versão cortada. Grava na pasta do reel:
  voz.wav        a narração pronta (48 kHz, mono, sem tratamento)
  palavras.json  [[palavra, início, fim], ...] nos tempos de voz.wav — é o que o sincroniza.py usa
Se --roteiro for dado, compara o que foi dito com o roteiro e lista as palavras que faltaram.
Atenção: gravação vinda do WhatsApp é comprimida; nesse caso avise o usuário antes de tratar
(scripts/voz.py) — gravação limpa NÃO deve ser tratada (a redução de ruído deixa eco).
"""
import argparse, json, os, re, subprocess, sys, tempfile, unicodedata
import numpy as np
for _s in (sys.stdout, sys.stderr): _s.reconfigure(encoding="utf-8")

p = argparse.ArgumentParser()
p.add_argument("gravacoes", nargs="+"); p.add_argument("pasta")
p.add_argument("--roteiro")
p.add_argument("--pausa", type=float, default=0, help="0 (padrão) = não corta nada no meio da fala; >0 = encurta pausas maiores que isso")
a = p.parse_args()
AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(a.pasta, exist_ok=True)
tmp = tempfile.mkdtemp(prefix="narracao-")

def ler(arq, sr):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", arq, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32)

def grava(x, arq, sr=48000):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", arq],
                   input=x.astype(np.float32).tobytes(), check=True)

from faster_whisper import WhisperModel
wm = WhisperModel("small", device="cpu", compute_type="int8")
def transcreve(arq):
    segs, _ = wm.transcribe(ler(arq, 16000), language="pt", word_timestamps=True)
    return [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]

# 1. une as partes
partes = [ler(g, 48000) for g in a.gravacoes]
gap = np.zeros(int(0.4 * 48000), dtype=np.float32)
bruto = os.path.join(tmp, "bruto.wav")
grava(np.concatenate([x for parte in partes for x in (parte, gap)][:-1]), bruto)

# 2. palavras da gravação original, para proteger cada uma do corte
w1 = transcreve(bruto)
pal1 = os.path.join(tmp, "palavras-bruto.json"); json.dump(w1, open(pal1, "w", encoding="utf-8"), ensure_ascii=False)
voz = os.path.join(a.pasta, "voz.wav")
if a.pausa > 0:  # cortes podem comer pedaços de palavra: só use se o vídeo precisar ser mais curto
    r = subprocess.run([sys.executable, "-I", os.path.join(AQUI, "pausas.py"), bruto, voz, "--palavras", pal1,
                        "--pausa", str(a.pausa)], capture_output=True, text=True, check=True)
    cortes = r.stdout.strip()
else:  # padrão: a fala fica inteira; só apara o silêncio antes da 1ª e depois da última palavra
    x = ler(bruto, 48000); hop = 480
    e = np.array([20 * np.log10(np.sqrt(np.mean(x[k:k + hop] ** 2)) + 1e-10) for k in range(0, len(x) - hop, hop)])
    voz_on = np.where(e > np.percentile(e[e > -110], 10) + 15)[0]  # o Whisper às vezes marca a 1ª palavra em 0 s
    ini = max(0.0, voz_on[0] * hop / 48000 - 0.12); fim = min(len(x) / 48000, max(w1[-1][2], (voz_on[-1] + 1) * hop / 48000) + 0.35)
    grava(x[int(ini * 48000):int(fim * 48000)], voz); cortes = f"sem cortes na fala (só as pontas: {ini:.2f}s no começo)"

# 3. tempos finais
w2 = transcreve(voz)
json.dump(w2, open(os.path.join(a.pasta, "palavras.json"), "w", encoding="utf-8"), ensure_ascii=False)
rel = {"voz": voz, "palavras": os.path.join(a.pasta, "palavras.json"), "cortes": cortes,
       "segundos": round(len(ler(voz, 16000)) / 16000, 1), "dito": " ".join(w for w, _, _ in w2)}

if a.roteiro:
    def norm(s):
        s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
        num = {"1": "um", "2": "dois", "3": "tres", "4": "quatro", "5": "cinco", "10": "dez"}
        return [num.get(x, x) for x in re.findall(r"[a-z0-9]+", s)]
    alvo = norm(re.sub(r"\[\w+\]", "", open(a.roteiro, encoding="utf-8").read()))
    ouvido = set(norm(rel["dito"]))
    rel["faltaram"] = sorted({x for x in alvo if x not in ouvido})
print(json.dumps(rel, ensure_ascii=False, indent=1))

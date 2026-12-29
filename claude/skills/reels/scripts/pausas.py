#!/usr/bin/env python3
"""Encurta pausas longas de uma narração, cortando só dentro do silêncio (crossfade de 30 ms).

Uso (Python com numpy, ex.: ~/.venvs/whisper/bin/python):
  python pausas.py entrada.wav saida.wav [--pausa 0.42] [--inicio 0.12]
"""
import argparse, subprocess
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("entrada"); p.add_argument("saida")
p.add_argument("--pausa", type=float, default=0.42, help="duração máxima de uma pausa, em s")
p.add_argument("--inicio", type=float, default=0.12, help="silêncio mantido antes da 1ª palavra")
p.add_argument("--palavras", help="JSON [[palavra, início, fim], ...] da gravação ORIGINAL: protege cada palavra de corte")
a = p.parse_args()
SR = 48000
r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.entrada, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                   capture_output=True, check=True).stdout
x = np.frombuffer(r, dtype=np.float32).astype(np.float64)
hop = SR // 100
e = np.array([20 * np.log10(np.sqrt(np.mean(x[k:k + hop] ** 2)) + 1e-10) for k in range(0, len(x) - hop, hop)])
piso = np.percentile(e[e > -110], 10)
fala = e > piso + 14
f2 = fala.copy()
for i in np.where(fala)[0]:
    f2[max(0, i - 4):i + 9] = True          # 40 ms antes e 90 ms depois de cada trecho de voz
runs, i, n = [], 0, len(f2)
while i < n:
    if not f2[i]:
        j = i
        while j < n and not f2[j]:
            j += 1
        runs.append((i / 100, j / 100)); i = j
    else:
        i += 1
if a.palavras:
    import json
    for w, ws_, we in json.load(open(a.palavras)):   # palavra nunca é silêncio
        f2[max(0, int(ws_ * 100) - 12):int(we * 100) + 12] = True
    runs, i = [], 0
    while i < n:
        if not f2[i]:
            j = i
            while j < n and not f2[j]:
                j += 1
            runs.append((i / 100, j / 100)); i = j
        else:
            i += 1
cuts = []
total = len(x) / SR
for s, t in runs:
    if s < 0.02:
        cuts.append((0.0, max(0.0, t - a.inicio))); continue
    if t >= total - 0.02:
        cuts.append((min(total, s + 0.35), total)); continue
    if t - s > a.pausa + 0.06:
        m = s + a.pausa / 2
        cuts.append((m, m + (t - s - a.pausa)))
keep, last = [], 0.0
for s, t in cuts:
    if s > last: keep.append((last, s))
    last = t
if last < total: keep.append((last, total))
xf = int(0.03 * SR)
y = np.zeros(0)
for s, t in keep:
    seg = x[int(s * SR):int(t * SR)]
    if len(y) == 0 or len(seg) <= xf:
        y = np.concatenate([y, seg]); continue
    rr = np.linspace(0, 1, xf)
    y[-xf:] = y[-xf:] * (1 - rr) + seg[:xf] * rr
    y = np.concatenate([y, seg[xf:]])
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", a.saida],
               input=y.tobytes(), check=True)
print(f"{total:.1f}s -> {len(y) / SR:.1f}s, {len(cuts)} cortes em silêncio")

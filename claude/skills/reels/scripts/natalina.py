#!/usr/bin/env python3
"""Trilha natalina ORIGINAL (melodia própria, sem música de terceiros), sintetizada do zero.

Guizos, celesta, pad suave e baixo pizzicato, em Fá maior. Sem samples: não há direitos autorais.
Uso: ~/.venvs/whisper/bin/python -I natalina.py saida.wav [--segundos 32] [--bpm 108]
"""
import argparse, subprocess
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("saida"); p.add_argument("--segundos", type=float, default=32); p.add_argument("--bpm", type=float, default=108)
a = p.parse_args()
SR = 44100; N = int((a.segundos + 1) * SR); b = 60 / a.bpm
L = np.zeros(N); R = np.zeros(N); rnd = np.random.default_rng(12)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def put(t0, sig, g, pan=0.0):
    i = max(0, int(t0 * SR))
    if i >= N: return
    sig = sig[: N - i]
    L[i:i + len(sig)] += sig * g * np.cos((pan + 1) * np.pi / 4); R[i:i + len(sig)] += sig * g * np.sin((pan + 1) * np.pi / 4)

def celesta(m, dur):
    t = np.arange(int(dur * SR)) / SR; f = hz(m)
    s = np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*f*4.0*t)*np.exp(-t*9) + .15*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)
    return s * np.exp(-t * 2.6) * np.minimum(1, t / .004)

def pad(ms, dur):
    t = np.arange(int(dur * SR)) / SR; s = sum(np.sin(2*np.pi*hz(m)*t) + .3*np.sin(2*np.pi*hz(m)*1.003*t) for m in ms)
    env = np.minimum(1, t / .5) * np.minimum(1, (dur - t) / .6); return s * env / len(ms)

def baixo(m, dur):
    t = np.arange(int(dur * SR)) / SR; f = hz(m)
    return (np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*2*f*t)) * np.exp(-t * 5) * np.minimum(1, t / .003)

def guizo(dur=.09):
    n = int(dur * SR); x = rnd.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))                 # tira grave: chiado metálico
    t = np.arange(n) / SR; tons = sum(np.sin(2*np.pi*f*t + rnd.uniform(0, 6)) for f in (5200, 6900, 8300, 9700))
    return (x * .5 + tons * .35) * np.exp(-t * 45)

# Fá maior: F – Dm – Bb – C (I vi IV V), um acorde por compasso de 4 tempos
acordes = [(53, [65, 69, 72]), (50, [62, 65, 69]), (46, [58, 62, 65]), (48, [60, 64, 67])]
# melodia própria (graus em Fá), 8 colcheias por compasso; None = pausa
mel = [[77, None, 76, 74, 72, None, 74, None], [74, None, 72, 69, 72, None, None, None],
       [70, None, 72, 74, 77, None, 74, None], [76, 74, 72, None, 72, None, None, None]]
comp = 4 * b; t = 0.0; k = 0
while t < a.segundos + 1:
    bx, pd = acordes[k % 4]
    put(t, pad(pd, comp + .4), .10)
    for q in range(4): put(t + q * b, baixo(bx if q % 2 == 0 else bx + 7, b * .9), .22)
    if k >= 1:                                            # celesta entra no 2º compasso
        for i, m in enumerate(mel[k % 4]):
            if m: put(t + i * b / 2, celesta(m, 1.2), .16, pan=.25)
    for i in range(8):                                    # guizos em colcheias, acento no contratempo
        put(t + i * b / 2 + rnd.uniform(-.006, .006), guizo(), .09 if i % 2 else .05, pan=-.3)
    t += comp; k += 1

x = np.stack([L, R], 1)[: int(a.segundos * SR)]; x /= np.abs(x).max() + 1e-9; x *= .8
fade = int(1.5 * SR); x[-fade:] *= np.linspace(1, 0, fade)[:, None]
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", a.saida],
               input=x.astype(np.float32).tobytes(), check=True)
print(a.saida)

#!/usr/bin/env python3
"""Trilha de fundo original, estilo lounge/"música de elevador", sintetizada do zero.

Sem dependências (só a biblioteca padrão). Todo som é gerado aqui: não há sample
nem música de terceiros, então não há problema de direitos autorais.

Uso: python3 trilha.py saida.wav [--segundos 40] [--bpm 92] [--tom 0]
  --tom desloca a progressão em semitons (0 = Dó maior).
"""
import argparse, math, random, struct, wave

p = argparse.ArgumentParser()
p.add_argument("saida")
p.add_argument("--segundos", type=float, default=40)
p.add_argument("--bpm", type=float, default=92)
p.add_argument("--tom", type=int, default=0)
a = p.parse_args()

SR = 44100
N = int(a.segundos * SR)
beat = 60.0 / a.bpm
L = [0.0] * N
R = [0.0] * N
rnd = random.Random(7)

def hz(midi):
    return 440.0 * 2 ** ((midi + a.tom - 69) / 12)

def add(buf_l, buf_r, start, dur, fn, gain, pan=0.0):
    i0 = int(start * SR)
    n = int(dur * SR)
    gl, gr = gain * math.cos((pan + 1) * math.pi / 4), gain * math.sin((pan + 1) * math.pi / 4)
    for k in range(n):
        i = i0 + k
        if i >= N:
            break
        v = fn(k / SR)
        buf_l[i] += v * gl
        buf_r[i] += v * gr

def piano_eletrico(f, dur):
    # parciais com decaimentos diferentes + leve trêmolo: soa como um Rhodes suave
    def fn(t):
        env = math.exp(-t * 2.2) * min(1, t / 0.004)
        rel = 1 if t < dur - 0.08 else max(0, (dur - t) / 0.08)
        trem = 1 + 0.12 * math.sin(2 * math.pi * 4.5 * t)
        s = (math.sin(2 * math.pi * f * t)
             + 0.35 * math.sin(2 * math.pi * 2 * f * t) * math.exp(-t * 4)
             + 0.12 * math.sin(2 * math.pi * 3.01 * f * t) * math.exp(-t * 7)
             + 0.05 * math.sin(2 * math.pi * 7.02 * f * t) * math.exp(-t * 25))
        return s * env * rel * trem
    return fn

def baixo(f, dur):
    def fn(t):
        env = min(1, t / 0.01) * math.exp(-t * 1.6)
        rel = 1 if t < dur - 0.05 else max(0, (dur - t) / 0.05)
        s = math.sin(2 * math.pi * f * t) + 0.25 * math.sin(4 * math.pi * f * t)
        return math.tanh(1.3 * s) * env * rel
    return fn

def chocalho(dur, acento):
    last = [0.0]
    def fn(t):
        x = rnd.uniform(-1, 1)
        hp = x - last[0]          # passa-altas simples: tira o grave do ruído
        last[0] = x
        return hp * math.exp(-t * 38) * acento
    return fn

def aro(dur):
    def fn(t):
        return (math.sin(2 * math.pi * 1650 * t) * 0.6 + rnd.uniform(-1, 1) * 0.5) * math.exp(-t * 60)
    return fn

# Progressão (graus em Dó): Cmaj7 | Am9 | Dm9 | G13  e  Fmaj7 | Em7 | Dm9 | G7sus
acordes = [
    (48, [64, 67, 71, 74]),   # C   (E G B D)
    (45, [64, 67, 72, 71]),   # Am9 (E G C... B)
    (50, [65, 69, 72, 76]),   # Dm9 (F A C E)
    (43, [65, 69, 71, 76]),   # G13 (F A B E)
    (41, [64, 69, 72, 76]),   # Fmaj7 (E A C E)
    (40, [62, 67, 71, 74]),   # Em7 (D G B D)
    (50, [65, 69, 72, 76]),   # Dm9
    (43, [65, 67, 72, 74]),   # G7sus
]
bar = 4 * beat
t = 0.0
idx = 0
while t < a.segundos:
    raiz, vozes = acordes[idx % len(acordes)]
    # comping de bossa: 1, 2e, 4 (com leve humanização)
    for pos, d, g in [(0, 1.4, 0.9), (1.5, 1.0, 0.7), (3, 0.9, 0.75)]:
        for j, m in enumerate(vozes):
            jitter = rnd.uniform(0, 0.012) + j * 0.006
            add(L, R, t + pos * beat + jitter, d * beat, piano_eletrico(hz(m), d * beat), 0.055 * g, pan=-0.3 + j * 0.2)
    # baixo: 1 e 3e (raiz e quinta)
    add(L, R, t, 1.4 * beat, baixo(hz(raiz), 1.4 * beat), 0.22)
    add(L, R, t + 2.5 * beat, 1.3 * beat, baixo(hz(raiz + 7), 1.3 * beat), 0.18)
    # chocalho em colcheias, acento no contratempo
    for k in range(8):
        add(L, R, t + k * beat / 2, 0.12, chocalho(0.12, 1.0 if k % 2 else 0.55), 0.016, pan=0.35)
    # aro (rim) no padrão de bossa
    for pos in (0.5, 1.5 + 1.0, 3.5) if idx % 2 else (0.5, 2.0, 3.0):
        add(L, R, t + pos * beat, 0.08, aro(0.08), 0.03, pan=-0.2)
    t += bar
    idx += 1

# eco leve (dá "ar" de sala) e normalização
d = int(0.27 * SR)
for i in range(d, N):
    L[i] += 0.22 * R[i - d]
    R[i] += 0.22 * L[i - d]
pk = max(max(abs(x) for x in L), max(abs(x) for x in R)) or 1
g = 0.7 / pk
fade = int(1.5 * SR)
with wave.open(a.saida, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    frames = bytearray()
    for i in range(N):
        f = min(1, i / (0.3 * SR), (N - i) / fade)
        frames += struct.pack("<hh", int(L[i] * g * f * 32767), int(R[i] * g * f * 32767))
    w.writeframes(bytes(frames))
print(a.saida)

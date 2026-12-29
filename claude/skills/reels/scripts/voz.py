#!/usr/bin/env python3
"""Limpa uma gravação de voz: redução de ruído por perfil (spectral gating) sem portão duro.

Aprende o chiado no trecho mais silencioso da própria gravação e o reduz em todo o áudio,
com máscara suavizada no tempo e na frequência (evita o "som de lata" e os cortes bruscos).
Também devolve onde a fala começa e termina, para recortar sem pegar ruído de borda.

Precisa de numpy (use o Python do venv do Whisper: ~/.venvs/whisper/bin/python).

Uso: python voz.py entrada.wav saida.wav [--reducao 0.92] [--sensibilidade 1.6]
Saída extra (stdout, JSON): {"fala_inicio": s, "fala_fim": s, "ruido_antes_db": x, "ruido_depois_db": y}
"""
import argparse, json, subprocess, sys
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("entrada"); p.add_argument("saida")
p.add_argument("--reducao", type=float, default=0.92, help="0 a 1: quanto do ruído tirar (0.92 ≈ -22 dB)")
p.add_argument("--sensibilidade", type=float, default=1.6, help="desvios-padrão acima do ruído para contar como voz")
a = p.parse_args()

SR = 48000
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.entrada, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     check=True, capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
x = x - np.mean(x)

# Passa-altas simples a 80 Hz (tira ronco de fundo) — 2ª ordem, biquad.
def highpass(sig, fc=80.0):
    import math
    w0 = 2 * math.pi * fc / SR; q = 0.707; al = math.sin(w0) / (2 * q); c = math.cos(w0)
    b0, b1, b2 = (1 + c) / 2, -(1 + c), (1 + c) / 2; a0, a1, a2 = 1 + al, -2 * c, 1 - al
    b = np.array([b0, b1, b2]) / a0; aa = np.array([1, a1 / a0, a2 / a0])
    y = np.zeros_like(sig); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(sig):
        o = b[0] * v + b[1] * x1 + b[2] * x2 - aa[1] * y1 - aa[2] * y2
        x2, x1, y2, y1 = x1, v, y1, o; y[i] = o
    return y
x = highpass(x)

N, H = 2048, 512
win = np.hanning(N)
pad = np.concatenate([np.zeros(N), x, np.zeros(N)])
frames = 1 + (len(pad) - N) // H
S = np.stack([np.fft.rfft(pad[i * H:i * H + N] * win) for i in range(frames)])
mag = np.abs(S)
db = 20 * np.log10(mag + 1e-10)

# Perfil do ruído: os 15% de quadros com menos energia (pausas e bordas).
energia = db.mean(axis=1)
real = energia > -110            # ignora silêncio digital (bordas e início de arquivos do WhatsApp)
quietos = real & (energia <= np.percentile(energia[real], 15))
mu = np.median(db[quietos], axis=0); sd = db[quietos].std(axis=0)
limiar = mu + a.sensibilidade * sd

# Máscara suave (sigmoide) e suavizada: 5 bins de frequência x 7 quadros de tempo.
mask = 1 / (1 + np.exp(-(db - limiar) / 2.0))
def suaviza(m, kf=5, kt=7):
    from numpy.lib.stride_tricks import sliding_window_view as sw
    mp = np.pad(m, ((kt // 2, kt // 2), (kf // 2, kf // 2)), mode="edge")
    return sw(mp, (kt, kf)).mean(axis=(-1, -2))
mask = suaviza(mask)
ganho = 1 - a.reducao * (1 - mask)
Y = S * ganho

y = np.zeros(len(pad)); wsum = np.zeros(len(pad))
for i in range(frames):
    y[i * H:i * H + N] += np.fft.irfft(Y[i], n=N) * win
    wsum[i * H:i * H + N] += win ** 2
y = (y / np.maximum(wsum, 1e-8))[N:N + len(x)]

# Onde a fala começa/termina: energia do quadro bem acima do ruído.
fala = real & (energia > np.median(energia[quietos]) + 12)
idx = np.where(fala)[0]
t = lambda f: max(0.0, (f * H - N) / SR)
ini, fim = (t(idx[0]), t(idx[-1]) + N / SR) if len(idx) else (0.0, len(x) / SR)

def ruido_db(sig):
    hop = SR // 20
    e = [np.sqrt(np.mean(sig[k:k + hop] ** 2)) + 1e-10 for k in range(0, len(sig) - hop, hop)]
    return float(20 * np.log10(np.percentile(e, 10)))

pk = np.max(np.abs(y)) or 1
y = y / pk * 0.89
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", a.saida],
               input=y.astype(np.float64).tobytes(), check=True)
print(json.dumps({"fala_inicio": round(ini, 3), "fala_fim": round(min(fim, len(x) / SR), 3),
                  "ruido_antes_db": round(ruido_db(x / (np.max(np.abs(x)) or 1) * 0.89), 1),
                  "ruido_depois_db": round(ruido_db(y), 1)}))

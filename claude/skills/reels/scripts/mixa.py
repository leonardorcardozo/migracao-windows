#!/usr/bin/env python3
"""Mistura a narração com a trilha original (que abaixa sob a voz) e deixa no volume do Instagram.

Uso:  ~/.venvs/whisper/bin/python -I mixa.py pasta_do_reel [--trilha trilha.wav] [--atraso 0.15] [--musica 0.34]

Lê voz.wav e a duração em window.REEL.duration do reel.html. Sem --trilha, gera uma trilha
original com scripts/trilha.py (sem direitos autorais). Grava audio-final.wav na pasta.
A voz NÃO é tratada: só entra com --atraso segundos (o mesmo do sincroniza.py).
"""
import argparse, os, re, subprocess, sys

p = argparse.ArgumentParser()
p.add_argument("pasta"); p.add_argument("--trilha"); p.add_argument("--atraso", type=float, default=0.15)
p.add_argument("--musica", type=float, default=0.34, help="volume da música (0.34 foi o aprovado)")
p.add_argument("--bpm", type=int, default=92)
p.add_argument("--sob-voz", type=float, default=0.11, help="volume da música enquanto ele fala (com palavras.json)")
p.add_argument("--folga", type=float, default=20, help="dB que a música fica abaixo da voz dentro de cada palavra")
p.add_argument("--constante", type=float, help="música em volume FIXO, este tanto de dB abaixo da média da voz (sem abaixar quando ele fala)")
a = p.parse_args()
AQUI = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(a.pasta, "reel.html"), encoding="utf-8").read()
T = float(re.search(r"window\.REEL = \{ duration: ([\d.]+) \}", html).group(1))
trilha = a.trilha or os.path.join(a.pasta, "trilha.wav")
if not a.trilha:
    subprocess.run([sys.executable, "-I", os.path.join(AQUI, "trilha.py"), trilha, "--segundos", str(T),
                    "--bpm", str(a.bpm)], check=True, capture_output=True)
ms = int(a.atraso * 1000); fo = max(0, T - 1.5)
pal = os.path.join(a.pasta, "palavras.json")
if a.constante is not None:
    # Música em volume fixo (pedido do usuário): o nível é calculado para ficar --constante dB abaixo da voz.
    def med(arq):
        r = subprocess.run(["ffmpeg", "-i", arq, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
        return float(re.search(r"mean_volume: (-?[\d.]+) dB", r).group(1))
    gm = 10 ** ((med(os.path.join(a.pasta, "voz.wav")) - a.constante - med(trilha)) / 20)
    f = (f"[1:a]adelay={ms}:all=1,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo,aresample=48000[v];"
         f"[0:a]aresample=48000,atrim=0:{T},aformat=channel_layouts=stereo,volume={gm:.4f}[m];"
         f"[m][v]amix=inputs=2:normalize=0,afade=t=out:st={fo}:d=1.5,volume=2.0,alimiter=limit=0.89[out]")
elif os.path.exists(pal):
    # Música abaixada durante TODA a fala e, dentro de cada palavra, mantida pelo menos --folga dB abaixo da
    # voz naquele instante. O compressor por nível de voz deixava batidas da música cobrirem finais de frase
    # ditos mais baixo (ex.: "arruma"). Precisa de numpy: rode com ~/.venvs/whisper/bin/python.
    import json
    import numpy as np
    SR, H = 48000, 480
    def ler(arq):
        return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", arq, "-f", "f32le", "-ac", "1",
                             "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32)
    mus = ler(trilha)[:int(T * SR)]; mus = np.pad(mus, (0, max(0, int(T * SR) - len(mus))))
    voz = np.concatenate([np.zeros(int(a.atraso * SR), np.float32), ler(os.path.join(a.pasta, "voz.wav"))])
    voz = np.pad(voz, (0, max(0, len(mus) - len(voz))))[:len(mus)]
    n = len(mus) // H
    rms = lambda x: np.sqrt(np.mean(x[:n * H].reshape(n, H) ** 2, axis=1)) + 1e-6
    rv, rm = rms(voz), rms(mus); t = np.arange(n) * H / SR
    g = np.full(n, a.musica)
    ws = json.load(open(pal, encoding="utf-8")); i0 = ws[0][1] + a.atraso - 0.25; i1 = ws[-1][2] + a.atraso + 0.3
    g[(t >= i0) & (t < i1)] = a.sob_voz
    lim = 10 ** (-a.folga / 20)
    for _, ini, fim in ws:
        k = (t >= ini + a.atraso - 0.05) & (t < fim + a.atraso + 0.2)
        g[k] = np.minimum(g[k], np.maximum(0.015, rv[k] * lim / rm[k]))
    from numpy.lib.stride_tricks import sliding_window_view as jan
    g = jan(np.pad(g, 6, mode="edge"), 13).min(axis=1)              # segura a queda 60 ms antes e depois
    g = np.convolve(np.pad(g, 4, mode="edge"), np.ones(9) / 9, "valid")  # suaviza (sem estalo)
    ganho = np.interp(np.arange(len(mus)), np.arange(n) * H + H / 2, g).astype(np.float32)
    trilha_baixa = os.path.join(a.pasta, ".trilha-mixada.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    trilha_baixa], input=(mus * ganho).tobytes(), check=True)
    trilha = trilha_baixa
    f = (f"[1:a]adelay={ms}:all=1,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo,aresample=48000[v];"
         f"[0:a]aresample=48000,atrim=0:{T},aformat=channel_layouts=stereo[m];"
         f"[m][v]amix=inputs=2:normalize=0,afade=t=out:st={fo}:d=1.5,volume=2.0,alimiter=limit=0.89[out]")
else:
    f = (f"[1:a]adelay={ms}:all=1,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo,aresample=48000[v];"
         f"[0:a]aresample=48000,atrim=0:{T},volume={a.musica}[m];[v]asplit=2[vk][vo];"
         f"[m][vk]sidechaincompress=threshold=0.04:ratio=4:attack=80:release=650:makeup=1[md];"
         f"[md][vo]amix=inputs=2:normalize=0,afade=t=out:st={fo}:d=1.5,volume=2.0,alimiter=limit=0.89[out]")
out = os.path.join(a.pasta, "audio-final.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", trilha, "-i", os.path.join(a.pasta, "voz.wav"),
                "-filter_complex", f, "-map", "[out]", "-ar", "48000", out], check=True)
r = subprocess.run(["ffmpeg", "-i", out, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
if os.path.exists(os.path.join(a.pasta, ".trilha-mixada.wav")): os.remove(os.path.join(a.pasta, ".trilha-mixada.wav"))
print(f'{{"audio": "{out}", "segundos": {T}, "lufs": {lufs[-1] if lufs else "null"}}}')

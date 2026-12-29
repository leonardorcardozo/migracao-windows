#!/usr/bin/env python3
"""Confere cada versão gerada pelo fala.py com o Whisper e monta a narração só com versões corretas.

Uso (no ambiente do Whisper):
  ~/.venvs/whisper/bin/python -I confere.py narracao.wav.versoes saida.wav [--minimo 0.9]

Para cada trecho: transcreve todas as versões, descarta as que trocam, comem ou acrescentam
palavras (acerto < --minimo, ou palavras a mais), e entre as corretas fica com a mais expressiva
("vida"). Se nenhuma passar, usa a de melhor acerto e avisa. Junta com as pausas da pontuação.
"""
import argparse, json, os, re, subprocess, sys, unicodedata
import numpy as np
for _s in (sys.stdout, sys.stderr): _s.reconfigure(encoding="utf-8")  # acentos mesmo com locale C

p = argparse.ArgumentParser()
p.add_argument("pasta"); p.add_argument("saida"); p.add_argument("--minimo", type=float, default=0.9)
a = p.parse_args()
m = json.load(open(os.path.join(a.pasta, "manifesto.json"), encoding="utf-8"))
SR = m["sr"]

NUM = {"1": "um", "2": "dois", "3": "tres", "4": "quatro", "5": "cinco", "10": "dez"}
def palavras(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return [NUM.get(w, w) for w in re.findall(r"[a-z0-9]+", s)]

def ler(arq, sr):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", arq, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32)

from faster_whisper import WhisperModel
wm = WhisperModel("small", device="cpu", compute_type="int8")
partes, rel = [], []
for t in m["trechos"]:
    alvo = palavras(t["texto"]); melhores = []
    for v in t["versoes"]:
        segs, _ = wm.transcribe(ler(v["arquivo"], 16000), language="pt", initial_prompt=t["texto"])
        dito = " ".join(s.text for s in segs); ouvido = palavras(dito)
        acerto = sum(w in ouvido for w in alvo) / max(1, len(alvo))
        sobra = max(0, len(ouvido) - len(alvo))  # palavra a mais = vazamento da amostra
        ok = acerto >= a.minimo and sobra <= 1
        melhores.append((ok, v["vida"] if ok else acerto, v, dito.strip(), acerto))
    melhores.sort(key=lambda z: (z[0], z[1]), reverse=True)
    ok, _, v, dito, acerto = melhores[0]
    x = ler(v["arquivo"], SR)
    partes += [x, np.zeros(int(t["pausa"] * SR), dtype=np.float32)]
    rel.append({"texto": t["texto"], "ok": ok, "acerto": round(acerto, 2), "ouvido": dito,
                "versoes_corretas": sum(z[0] for z in melhores), "de": len(melhores)})
y = np.concatenate(partes); y = y / max(1e-6, np.abs(y).max()) * 0.89
af = ["-af", f"atempo={m['ritmo']}"] if abs(m.get("ritmo", 1) - 1) > 1e-3 else []
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *af, a.saida],
               input=y.astype(np.float32).tobytes(), check=True)
print(json.dumps(rel, ensure_ascii=False, indent=1))
falhas = [r["texto"] for r in rel if not r["ok"]]
print(json.dumps({"saida": a.saida, "trechos": len(rel), "sem_versao_correta": falhas}, ensure_ascii=False))

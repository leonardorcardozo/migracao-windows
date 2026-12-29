#!/usr/bin/env python3
"""Prepara as amostras de voz para o fala.py a partir das gravações 1..7 do roteiro de gravação.

Uso (no ambiente do Whisper):
  ~/.venvs/whisper/bin/python -I amostras.py PASTA_DAS_GRAVACOES [--voz leonardo] [--textos textos.json]

Para cada arquivo 1.* … 7.*: tira o silêncio das pontas (deixa 0,15 s), converte para 24 kHz mono,
confere com o Whisper se o que foi dito bate com o texto (>= 85% das palavras) e grava
~/.claude/skills/reels/voz/<voz>-<tom>.wav + .txt. Não trata a voz (sem filtro de ruído).
"""
import argparse, glob, json, os, re, subprocess, sys, unicodedata
import numpy as np
for _s in (sys.stdout, sys.stderr): _s.reconfigure(encoding="utf-8")  # acentos mesmo com locale C

TEXTOS = {
    1: ("gancho", "Seu paciente te procurou no Google ontem. E marcou com outra clínica. Sabe por quê? Em cinco segundos, ele decidiu que o seu consultório não parecia confiável."),
    2: ("pergunta", "Você já pesquisou o nome da sua clínica no Google? Aparecem fotos de verdade? As avaliações têm resposta? E o botão do WhatsApp, funciona no celular?"),
    3: ("lista", "Um: fotos reais da equipe. Dois: avaliações respondidas com cuidado. Três: um site rápido, que leva direto pro WhatsApp. Quatro: endereço e horário certinhos no mapa."),
    4: ("calma", "Funciona assim: a gente olha como a sua clínica aparece hoje, organiza o que está faltando e monta um site simples, bonito e rápido. Sem complicação, e você acompanha cada etapa do trabalho."),
    5: ("animado", "Olha que legal! Quando o perfil está completo, o paciente já chega confiando em você. Fica muito mais fácil marcar o horário assim, né?"),
    6: ("cta", "Quer o checklist com os dez itens? Comenta GOOGLE aqui embaixo, que eu te mando no Direct. E salva esse vídeo, pra não perder."),
    7: ("apresentacao", "Eu sou o Leonardo, da Flowbyte Studio. Trabalho com dentistas, arquitetos e engenheiros de Indaiatuba, Elias Fausto, Salto e Campinas. No Instagram, é arroba flowbyte ponto studio."),
}

p = argparse.ArgumentParser()
p.add_argument("pasta"); p.add_argument("--voz", default="leonardo"); p.add_argument("--textos")
a = p.parse_args()
textos = TEXTOS
if a.textos:
    textos = {int(k): tuple(v) for k, v in json.load(open(a.textos, encoding="utf-8")).items()}
dest = os.path.expanduser("~/.claude/skills/reels/voz"); os.makedirs(dest, exist_ok=True)

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("10", "dez").replace("5", "cinco")
    return re.findall(r"[a-z]+", s)

def ler(path, sr):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32)

from faster_whisper import WhisperModel
wm = WhisperModel("small", device="cpu", compute_type="int8")
rel = []
for n, (tom, texto) in sorted(textos.items()):
    achados = [f for f in glob.glob(os.path.join(a.pasta, f"{n}.*")) if not f.endswith(".txt")]
    if not achados:
        rel.append({"n": n, "tom": tom, "status": "falta o arquivo"}); continue
    x = ler(achados[0], 24000)
    hop = 240
    e = np.array([20 * np.log10(np.sqrt(np.mean(x[k:k + hop] ** 2)) + 1e-10) for k in range(0, len(x) - hop, hop)])
    voz = np.where(e > np.percentile(e[e > -110], 10) + 15)[0]
    ini = max(0, voz[0] * hop - 3600); fim = min(len(x), (voz[-1] + 1) * hop + 3600)
    y = x[ini:fim] / max(1e-6, np.abs(x[ini:fim]).max()) * 0.89
    segs, _ = wm.transcribe(ler(achados[0], 16000)[ini * 2 // 3:fim * 2 // 3], language="pt")
    dito = " ".join(s.text for s in segs)
    alvo, ouvido = norm(texto), set(norm(dito))
    acerto = sum(w in ouvido for w in alvo) / len(alvo)
    st = "ok" if acerto >= 0.85 else "conferir: o que foi dito não bate com o texto"
    if acerto >= 0.85:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", "24000", "-ac", "1", "-i", "-",
                        os.path.join(dest, f"{a.voz}-{tom}.wav")], input=y.astype(np.float32).tobytes(), check=True)
        open(os.path.join(dest, f"{a.voz}-{tom}.txt"), "w", encoding="utf-8").write(texto + "\n")
    rel.append({"n": n, "tom": tom, "segundos": round(len(y) / 24000, 1), "acerto": round(acerto, 2),
                "status": st, "ouvido": dito.strip()})
print(json.dumps(rel, ensure_ascii=False, indent=1))

#!/usr/bin/env python3
"""Narração com a voz clonada do usuário (Qwen3-TTS Base, local, Apache 2.0).

Uso (no ambiente ~/.venvs/voz-clone):
  ~/.venvs/voz-clone/bin/python -I fala.py roteiro.txt saida.wav [--voz leonardo] [--modelo 1.7B]

roteiro.txt: uma fala por linha. Cada linha usa a amostra de entonação certa:
  [gancho] / [pergunta] / [lista] / [calma] / [animado] / [cta] / [apresentacao] no começo da linha
  escolhe o tom. Sem marcador: "?" -> pergunta, "!" -> animado, "Um:/Dois:/1." -> lista,
  "comenta/comente/salva" -> cta; senão, a amostra padrão.
Amostras: ~/.claude/skills/reels/voz/<voz>-<tom>.wav + .txt (transcrição exata).
A amostra padrão é <voz>-ref.wav + <voz>-ref.txt. Tom sem amostra cai na padrão.
"""
import argparse, os, re, sys, json
import numpy as np
for _s in (sys.stdout, sys.stderr): _s.reconfigure(encoding="utf-8")  # acentos mesmo com locale C

p = argparse.ArgumentParser()
p.add_argument("roteiro"); p.add_argument("saida")
p.add_argument("--voz", default="leonardo")
p.add_argument("--modelo", default="1.7B", choices=["0.6B", "1.7B"])
p.add_argument("--pausa", type=float, default=0.15, help="pausa extra entre linhas do roteiro")
p.add_argument("--sem-frases", action="store_true", help="não quebrar a linha nas vírgulas e pontos")
p.add_argument("--candidatos", type=int, default=4, help="versões por fala; fica a mais expressiva")
p.add_argument("--temperatura", type=float, default=1.0, help="0.9 é o padrão do modelo; mais alto = fala mais solta")
p.add_argument("--ritmo", type=float, default=1.0, help="1.06 = 6%% mais rápido, sem mudar o tom")
a = p.parse_args()

PASTA = os.path.expanduser("~/.claude/skills/reels/voz")
TONS = ["gancho", "pergunta", "lista", "calma", "animado", "cta", "apresentacao"]

def amostra(tom):
    nome = f"{a.voz}-{tom}" if tom else f"{a.voz}-ref"
    wav, txt = os.path.join(PASTA, nome + ".wav"), os.path.join(PASTA, nome + ".txt")
    if os.path.exists(wav) and os.path.exists(txt):
        return wav, open(txt, encoding="utf-8").read().strip()
    return None

def tom_da_linha(l):
    m = re.match(r"\[(\w+)\]\s*(.*)", l)
    if m and m.group(1).lower() in TONS:
        return m.group(1).lower(), m.group(2)
    t = l.lower()
    if re.match(r"^(número |numero )?(um|dois|três|tres|quatro|cinco|\d+)[\s.:,]", t): return "lista", l
    if re.search(r"\b(comenta|comente|salva|salve|me manda|chama no)\b", t): return "cta", l
    if l.rstrip().endswith("?"): return "pergunta", l
    if l.rstrip().endswith("!"): return "animado", l
    return None, l

falas = [tom_da_linha(l.strip()) for l in open(a.roteiro, encoding="utf-8") if l.strip()]
if not falas:
    sys.exit("roteiro vazio")
if not amostra(None):
    sys.exit(f"falta a amostra padrão {a.voz}-ref.wav/.txt em {PASTA}")

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
import torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

cuda = torch.cuda.is_available()
model = Qwen3TTSModel.from_pretrained(
    f"Qwen/Qwen3-TTS-12Hz-{a.modelo}-Base",
    device_map="cuda:0" if cuda else "cpu",
    dtype=torch.bfloat16 if cuda else torch.float32,
    attn_implementation="sdpa",
)
prompts = {}
def prompt(tom):
    chave = tom if amostra(tom) else None
    if chave not in prompts:
        wav, txt = amostra(chave)
        prompts[chave] = model.create_voice_clone_prompt(ref_audio=wav, ref_text=txt, x_vector_only_mode=False)
    return prompts[chave], chave or "ref"

def vida(x, sr):
    """Quanto a fala varia: tom (semitons, p90-p10) + volume (dB), e se a duração é plausível."""
    hop, N = sr // 100, sr // 25
    fr, en = [], []
    lo, hi = sr // 320, sr // 70
    for k in range(0, len(x) - N, hop):
        w = x[k:k + N]; r = np.sqrt(np.mean(w ** 2))
        if r < 0.02: continue
        en.append(20 * np.log10(r))
        c = np.fft.irfft(np.abs(np.fft.rfft(w, 2 * N)) ** 2)[:N]
        l = lo + int(np.argmax(c[lo:hi]))
        if c[l] > 0.45 * c[0]: fr.append(sr / l)
    if len(fr) < 10: return -1e9
    st = 12 * np.log2(np.array(fr) / np.median(fr))
    st = st[np.abs(st) < 9]  # descarta erros de oitava
    return (np.percentile(st, 90) - np.percentile(st, 10)) + 0.3 * (np.percentile(en, 90) - np.percentile(en, 10))

PAUSA = {",": 0.22, ";": 0.3, ":": 0.32, ".": 0.45, "!": 0.45, "?": 0.5, "": 0.3}

def trechos(texto):
    """Quebra nas vírgulas e pontos: cada trecho ganha a própria curva de entonação."""
    if a.sem_frases: return [texto]
    ps = [t.strip() for t in re.findall(r"[^.,!?;:]+[.,!?;:]*", texto) if t.strip()]
    out = []
    for t in ps:  # trecho de 1 palavra se junta ao seguinte ("Mas, sabe..." fica inteiro)
        if out and len(out[-1].split()) < 2 and out[-1][-1] in ",":
            out[-1] = out[-1] + " " + t
        else:
            out.append(t)
    return out

def apara(x, sr):
    """Tira o silêncio que o modelo põe nas pontas, para a pausa ser só a da pontuação."""
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(x[k:k + hop] ** 2)) for k in range(0, max(1, len(x) - hop), hop)])
    v = np.where(e > 0.02 * e.max())[0]
    if len(v) == 0: return x
    return x[max(0, v[0] * hop - hop * 3):min(len(x), (v[-1] + 1) * hop + hop * 6)]

CAND = a.saida + ".versoes"; os.makedirs(CAND, exist_ok=True)
manifesto = []

def gera(texto, pr, chave):
    seg_esperado = max(0.6, len(texto) / 15)  # ~15 caracteres por segundo
    melhor, nota = None, -1e18
    versoes = []
    for _ in range(max(1, a.candidatos)):
        wavs, sr_ = model.generate_voice_clone(text=texto, language="Portuguese", voice_clone_prompt=pr,
                                               temperature=a.temperatura, subtalker_temperature=a.temperatura,
                                               max_new_tokens=int(seg_esperado * 2.2 * 12) + 24)  # 12 tokens/s
        x = np.asarray(wavs[0], dtype=np.float32)
        if cuda: torch.cuda.empty_cache()
        d = len(x) / sr_
        n = vida(x, sr_) if 0.5 * seg_esperado < d < 2.2 * seg_esperado else -1e9  # duração estranha = fala errada
        if n > nota: melhor, nota = x, n
        arq = os.path.join(CAND, f"{chave}-{len(versoes)}.wav"); sf.write(arq, apara(x, sr_), sr_)
        versoes.append({"arquivo": arq, "vida": round(float(n), 2)})
    return melhor, nota, sr_, versoes

partes, usados, notas, sr = [], [], [], None
for i, (tom, texto) in enumerate(falas):  # uma fala por vez: cabe nos 6 GB da RTX 3050
    pr, usado = prompt(tom)
    ts = trechos(texto); nl = []
    for j, t in enumerate(ts):
        x, n, sr, versoes = gera(t, pr, f"{i:02d}-{j:02d}")
        partes.append(apara(x, sr)); nl.append(round(float(n), 1))
        ultimo = j == len(ts) - 1
        pausa = PAUSA.get(t[-1] if t[-1] in PAUSA else "", 0.3) + (a.pausa if ultimo and i < len(falas) - 1 else 0)
        manifesto.append({"texto": t, "versoes": versoes, "pausa": 0 if (ultimo and i == len(falas) - 1) else round(pausa, 2)})
        if not (ultimo and i == len(falas) - 1):
            partes.append(np.zeros(int(pausa * sr), dtype=np.float32))
    usados.append(usado); notas.append(nl)
    print(f"[{usado}] {' | '.join(ts)}", file=sys.stderr)
y = np.concatenate(partes)
json.dump({"sr": sr, "ritmo": a.ritmo, "trechos": manifesto}, open(os.path.join(CAND, "manifesto.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
y = y / max(1e-6, np.abs(y).max()) * 0.89
sf.write(a.saida, y, sr)
if abs(a.ritmo - 1) > 1e-3:
    import subprocess, shutil
    tmp = a.saida + ".tmp.wav"; shutil.move(a.saida, tmp)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", f"atempo={a.ritmo}", a.saida], check=True)
    os.remove(tmp); y = y[:int(len(y) / a.ritmo)]
print(json.dumps({"saida": a.saida, "falas": len(falas), "tons": usados, "vida": notas, "segundos": round(len(y) / sr, 1),
                  "gpu": cuda}, ensure_ascii=False))

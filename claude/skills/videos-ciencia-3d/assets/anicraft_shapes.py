"""Formas prontas para o anicraft (draw.path), testadas.

Uso: import (sys.path.insert com a pasta assets) e cada função devolve uma lista
de passos {"cmd","params"} para o script do anicraft-cli run.

Regra: membros moles (tentáculo, braço, rabo, pescoço) são SEMPRE um polígono
fechado e afinado com preenchimento + contorno, nunca um traço grosso
(stroke_width grande), que vira "tubo/dedo" e funde com os vizinhos.
"""
import math


def P(d, fill, stroke="#000000", sw=7):
    return {"cmd": "draw.path", "params": {"d": d, "fill": fill, "stroke": stroke, "stroke_width": sw}}


def E(x, y, w, h, fill, stroke=None, sw=0):
    p = {"x": x, "y": y, "w": w, "h": h, "fill": fill}
    if stroke:
        p["stroke"] = stroke
        p["stroke_width"] = sw
    return {"cmd": "draw.ellipse", "params": p}


def _poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


def tentacle(bx, by, angle, length, w0, t, phase=0.0, wave=0.35, bend=0.0,
             curl=2.2, side=1, fill="#9b6bff", sucker="#ffd1ec", suckers=True, n=28):
    """Tentáculo afinado com ponta enrolada e ventosas.

    bx,by: base; angle: direção inicial em radianos (pi/2 = para baixo);
    length: comprimento; w0: largura na base; t: tempo em segundos;
    wave: amplitude da onda que corre pelo braço; bend: curvatura constante;
    curl: quanto a ponta enrola (radianos somados no último terço);
    side: +1/-1 lado da curva e das ventosas.
    """
    step = length / n
    x, y, th = bx, by, angle
    center = []
    for i in range(n + 1):
        s = i / n
        center.append((x, y, th, s))
        th = (angle + side * bend * s
              + wave * math.sin(t * 3.0 + phase - s * 4.0) * s
              + side * curl * max(0.0, s - 0.66) ** 1.6 * 4.5)
        x += math.cos(th) * step
        y += math.sin(th) * step
    left, right = [], []
    for x, y, th, s in center:
        w = max(2.5, w0 * (1 - s) ** 0.85)
        nx, ny = -math.sin(th), math.cos(th)
        left.append((x + nx * w / 2, y + ny * w / 2))
        right.append((x - nx * w / 2, y - ny * w / 2))
    steps = [P(_poly(left + right[::-1]), fill)]
    if suckers:
        for x, y, th, s in center[3:-4:2]:
            w = max(2.5, w0 * (1 - s) ** 0.85)
            r = w * 0.28
            nx, ny = -math.sin(th), math.cos(th)
            sx = x - side * nx * w * 0.30
            sy = y - side * ny * w * 0.30
            steps.append(E(sx - r, sy - r, 2 * r, 2 * r, sucker, "#000000", 3))
    return steps


def octopus(cx, cy, t, scale=1.0, body="#9b6bff", back="#6f45d6", sucker="#ffd1ec",
            arm_wave=0.35, mood="animado"):
    """Polvo cartoon reconhecível: manto em gota acima, 8 braços que saem em leque
    por baixo da cabeça, membrana entre as bases, ventosas, pontas enroladas.
    Devolve os passos SEM olhos e boca (esses vão em camadas próprias); retorna
    também o dicionário de âncoras {eyes:[(x,y,r)], mouth:(x,y)}.
    """
    S = scale
    steps = []
    # braços de trás (mais escuros), depois os da frente
    # (posição relativa, lado): lado +1 = braço da esquerda (curva para fora e para cima)
    back_arms = [(-2.6, 1), (-1.6, 1), (1.6, -1), (2.6, -1)]
    front_arms = [(-1.3, 1), (-0.45, 1), (0.45, -1), (1.3, -1)]
    for k, (a, sd) in enumerate(back_arms):
        ang = math.pi / 2 - a * 0.36
        steps += tentacle(cx + a * 40 * S, cy + 140 * S, ang, 290 * S, 48 * S, t,
                          phase=k * 1.3, wave=arm_wave, bend=0.6, side=sd, fill=back, sucker=sucker)
    # membrana (web) entre as bases
    wy = cy + 150 * S
    steps.append(P(f"M{cx - 160 * S} {wy} Q{cx - 150 * S} {wy + 110 * S} {cx - 85 * S} {wy + 95 * S} "
                   f"Q{cx - 40 * S} {wy + 125 * S} {cx} {wy + 105 * S} Q{cx + 40 * S} {wy + 125 * S} {cx + 85 * S} {wy + 95 * S} "
                   f"Q{cx + 150 * S} {wy + 110 * S} {cx + 160 * S} {wy} Z", body))
    for k, (a, sd) in enumerate(front_arms):
        ang = math.pi / 2 - a * 0.35
        steps += tentacle(cx + a * 48 * S, cy + 165 * S, ang, 360 * S, 58 * S, t,
                          phase=k * 1.7 + 0.5, wave=arm_wave, bend=0.45, side=sd, fill=body, sucker=sucker)
    # manto em gota (mais alto que largo, leve inclinação para trás)
    hw, hh = 165 * S, 210 * S
    d = (f"M{cx - hw} {cy + 120 * S} "
         f"C{cx - hw * 1.15} {cy - hh * 0.6} {cx - hw * 0.55} {cy - hh * 1.25} {cx + hw * 0.1} {cy - hh * 1.2} "
         f"C{cx + hw * 0.9} {cy - hh * 1.15} {cx + hw * 1.15} {cy - hh * 0.4} {cx + hw} {cy + 120 * S} "
         f"C{cx + hw * 0.7} {cy + 190 * S} {cx - hw * 0.7} {cy + 190 * S} {cx - hw} {cy + 120 * S} Z")
    steps.append(P(d, body, sw=8))
    # brilho
    steps.append(E(cx - 95 * S, cy - 180 * S, 55 * S, 85 * S, "#ffffff55"))
    anchors = {"eyes": [(cx - 62 * S, cy + 20 * S, 52 * S), (cx + 62 * S, cy + 20 * S, 52 * S)],
               "mouth": (cx, cy + 120 * S)}
    return steps, anchors


def googly_eyes(anchors, t, look=(0.0, 0.0), blink=False, angry=False):
    steps = []
    for i, (x, y, r) in enumerate(anchors["eyes"]):
        if blink:
            steps.append(P(f"M{x - r} {y} Q{x} {y + r * 0.5} {x + r} {y}", "none", sw=8))
            continue
        steps.append(E(x - r, y - r, 2 * r, 2 * r, "#ffffff", "#000000", 8))
        px = x + look[0] * r * 0.45 + math.sin(t * 2.3 + i) * r * 0.08
        py = y + look[1] * r * 0.45 + math.cos(t * 1.9 + i) * r * 0.08
        pr = r * 0.42
        steps.append(E(px - pr, py - pr, 2 * pr, 2 * pr, "#000000"))
        steps.append(E(px - pr * 0.45, py - pr * 0.55, pr * 0.5, pr * 0.5, "#ffffff"))
        if angry:
            s = -1 if i == 0 else 1
            steps.append(P(f"M{x - r * 1.1} {y - r * (1.0 + 0.35 * s)} L{x + r * 1.1} {y - r * (1.0 - 0.35 * s)}",
                           "none", sw=10))
    return steps


def talking_mouth(anchors, level):
    """level 0..1 (envelope do áudio). Boca larga e expressiva, com língua."""
    x, y = anchors["mouth"]
    o = 6 if level < 0.06 else (16 if level < 0.2 else (32 if level < 0.45 else 50))
    w = 70 + o * 0.6
    steps = [E(x - w / 2, y - o / 2, w, o + 8, "#2b0a14", "#000000", 6)]
    if o >= 32:
        steps.append(E(x - w * 0.28, y + o / 2 - 10, w * 0.56, 18, "#ff6f91"))
        steps.append({"cmd": "draw.rect", "params": {"x": x - w * 0.3, "y": y - o / 2 + 2, "w": w * 0.6, "h": 9,
                                                     "fill": "#ffffff"}})
    return steps

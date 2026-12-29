"""Converte as formas de anicraft_shapes.py em peças 3D no VectorCraft (efeito Inflate).

Uso:
  python -I vectorcraft_3d.py octopus <t_segundos> <saida_cmds.json> [cor_corpo] [cor_tras]
  vectorcraft-cli run --commands <saida_cmds.json> --export pose.png --background transparent --scale 2

Cada parte preenchida vira path.create + paint + effect.apply threeD.inflate (render
"rendered" high), e por cima um contorno preto do mesmo path (o Inflate de frente
mantém a silhueta, então o contorno cai certo). Ventosas viram elipses 2D.
Ordem de desenho = ordem das formas (trás -> frente). Palco 540x960 pt.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anicraft_shapes as A  # noqa: E402

INFLATE = {"volume": 70, "depth": 10, "rotationX": 0, "rotationY": 0, "rotationZ": 0,
           "lightIntensity": 85, "lightRotation": -40, "lightHeight": 55, "ambient": 75,
           "render": {"mode": "rendered", "quality": "high", "background": "transparent"}}


def to_vectorcraft(steps, outline=7):
    cmds = [{"command": "file.new", "params": {"width": 540, "height": 960}}]
    for s in steps:
        p = s["params"]
        if s["cmd"] == "draw.path" and p.get("fill") not in (None, "none") and len(p["fill"]) == 7:
            cmds.append({"command": "path.create", "params": {"d": p["d"], "closed": True}})
            cmds.append({"command": "paint.setFill", "params": {"color": p["fill"]}})
            cmds.append({"command": "paint.setStroke", "params": {"none": True}})
            cmds.append({"command": "effect.apply", "params": {"effect": "threeD.inflate", "params": INFLATE}})
            if outline:
                cmds.append({"command": "path.create", "params": {"d": p["d"], "closed": True}})
                cmds.append({"command": "paint.setFill", "params": {"none": True}})
                cmds.append({"command": "paint.setStroke", "params": {"color": "#000000"}})
                cmds.append({"command": "stroke.set", "params": {"weight": outline, "join": "round"}})
        elif s["cmd"] == "draw.ellipse" and p.get("fill") and len(p["fill"]) == 7 and p.get("stroke"):
            cmds.append({"command": "shape.ellipse",
                         "params": {"x": p["x"], "y": p["y"], "width": p["w"], "height": p["h"]}})
            cmds.append({"command": "paint.setFill", "params": {"color": p["fill"]}})
            cmds.append({"command": "paint.setStroke", "params": {"color": "#000000"}})
            cmds.append({"command": "stroke.set", "params": {"weight": 2}})
    return cmds


if __name__ == "__main__":
    kind, t, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    body = sys.argv[4] if len(sys.argv) > 4 else "#9b6bff"
    back = sys.argv[5] if len(sys.argv) > 5 else "#6f45d6"
    if kind != "octopus":
        raise SystemExit("só 'octopus' por enquanto; para outro bicho, escreva a função em anicraft_shapes.py")
    steps, anchors = A.octopus(270, 330, t, body=body, back=back)
    json.dump(to_vectorcraft(steps), open(out, "w"))
    json.dump(anchors, open(os.path.splitext(out)[0] + "_anchors.json", "w"))
    print(out)

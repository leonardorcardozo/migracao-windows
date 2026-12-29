"""Polvo de pelúcia (BlenderKit 'Octopus plush toy', CC0) falando, com boca por cima
e sobrancelhas que reagem à voz. Roda sobre o .blend baixado.

blender -b polvo.blend -P blender_plush.py -- --env env.json --out C:/tmp/x/f_ --fps 12 \
        --frames 96 --bg "#18d3c4" --scale 50 [--only 10,40]

env.json = lista 0..1 (RMS da voz por quadro, mesma taxa de --fps).
Ajuste fino da boca: --mx/--my/--mz (posição) e --ms (escala).
"""
import json
import math
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(n, d=None):
    return argv[argv.index(n) + 1] if n in argv else d


def lin(h):
    h = h.lstrip("#")
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1.0,)


FPS = int(arg("--fps", 12))
N = int(arg("--frames", 96))
OUT = arg("--out", "C:/tmp/pl/f_")
ENV = json.load(open(arg("--env"))) if arg("--env") else []
ONLY = [int(x) for x in arg("--only", "").split(",") if x]
MX, MY, MZ = float(arg("--mx", 0.0)), float(arg("--my", -0.093)), float(arg("--mz", 0.061))
MS = float(arg("--ms", 1.0))

sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(arg("--scale", 50))
sc.render.fps = FPS
sc.render.image_settings.file_format = "PNG"

# só uma cópia do polvo (a .007 duplica o pelo por cima da .006)
for o in bpy.data.objects:
    if o.name.startswith("cs_") or o.type in ("CAMERA", "LIGHT"):
        o.hide_render = True
for c in bpy.data.collections:
    if c.name.endswith(".007"):
        for o in c.all_objects:
            o.hide_render = True
            o.hide_viewport = True

rig = bpy.data.objects["rig"]
body = [o for o in bpy.data.objects if o.name.startswith("squid_low") and not o.hide_render]

# fundo + luz
sc.world = bpy.data.worlds.new("w")
sc.world.use_nodes = True
nt = sc.world.node_tree
nt.nodes.clear()
wout = nt.nodes.new("ShaderNodeOutputWorld")
bgc = nt.nodes.new("ShaderNodeBackground")  # o que a camera ve
bgc.inputs[0].default_value = lin(arg("--bg", "#18d3c4"))
bgl = nt.nodes.new("ShaderNodeBackground")  # luz branca suave que ilumina o polvo
bgl.inputs[0].default_value = (1, 0.97, 0.95, 1)
bgl.inputs[1].default_value = 1.6
lp = nt.nodes.new("ShaderNodeLightPath")
mx = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
nt.links.new(bgl.outputs[0], mx.inputs[1])
nt.links.new(bgc.outputs[0], mx.inputs[2])
nt.links.new(mx.outputs[0], wout.inputs[0])
sd = bpy.data.lights.new("sun", "SUN")
sd.energy = 5
so = bpy.data.objects.new("sun", sd)
so.rotation_euler = (math.radians(55), 0, math.radians(25))
sc.collection.objects.link(so)
fd = bpy.data.lights.new("fill", "AREA")
fd.energy = 0.6
fd.size = 0.5
fo = bpy.data.objects.new("fill", fd)
fo.location = (-0.3, -0.4, 0.2)
fo.rotation_euler = (math.radians(80), 0, math.radians(-30))
sc.collection.objects.link(fo)

# câmera
cd = bpy.data.cameras.new("cam")
cd.lens = 50
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
cam.rotation_euler = (math.radians(90), 0, 0)
sc.camera = cam


def flat(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = rgb
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


M_MOUTH = flat("mouth", lin("#3a0614"))
M_TONGUE = flat("tongue", lin("#ff6b8f"))
M_BLACK = flat("brow", (0.01, 0.01, 0.01, 1))
M_WHITE = flat("teeth", (1, 1, 1, 1))


def ell(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return o


mouth = ell("mouth", (MX, MY, MZ), (0.019, 0.004, 0.003), M_MOUTH)
tongue = ell("tongue", (MX, MY - 0.002, MZ - 0.006), (0.008, 0.002, 0.002), M_TONGUE)
teeth = ell("teeth", (MX, MY - 0.003, MZ + 0.006), (0.009, 0.0015, 0.0015), M_WHITE)
brows = [ell(f"brow{i}", (s * 0.043, MY + 0.004, 0.092), (0.018, 0.003, 0.003), M_BLACK) for i, s in enumerate((-1, 1))]

arms = [pb for pb in rig.pose.bones if pb.name.startswith("c_tail")]
root = rig.pose.bones["c_root.x"]
bend = rig.pose.bones["c_root_bend.x"]
for pb in arms + [root, bend]:
    pb.rotation_mode = "XYZ"


def animate(f):
    t = (f - 1) / FPS
    lvl = ENV[f - 1] if 0 < f <= len(ENV) else 0.0
    o = 0.003 + 0.016 * min(1.0, lvl * 1.7)
    mouth.scale = (0.019 * MS + 0.003 * lvl, 0.004, 0.6 * o * MS)
    tongue.scale = (0.008 * MS, 0.002, max(0.0004, o * 0.45))
    tongue.location.z = MZ - o * 0.55
    teeth.scale = (0.009 * MS, 0.0015, 0.0015 if o > 0.009 else 0.0)
    teeth.location.z = MZ + o * 0.7
    for i, b in enumerate(brows):
        side = -1 if i == 0 else 1
        b.location = (side * 0.043, MY + 0.004, 0.092 + 0.006 * lvl)
        b.rotation_euler = (0, -side * (0.4 - 0.45 * lvl), 0)
    # corpo: pulo e amassa com a voz, balanço lateral
    root.location.z = 0.004 * math.sin(t * 5.0) + 0.006 * lvl
    s = 1.0 - 0.05 * lvl
    root.scale = (1.0 + 0.04 * lvl, 1.0 + 0.04 * lvl, s)
    bend.rotation_euler = (0.06 * math.sin(t * 2.0), 0.10 * math.sin(t * 1.6), 0)
    for i, pb in enumerate(arms):
        pb.rotation_euler = (
            0.45 * math.sin(t * 6.0 + i * 0.9) * (0.6 + lvl),
            0.45 * math.sin(t * 5.0 + i * 1.3) * (0.6 + lvl),
            0,
        )
    # câmera: empurra devagar
    k = t / max(1e-6, N / FPS)
    cam.location = (0, -0.66 + 0.07 * k, 0.075)


frames = ONLY or list(range(1, N + 1))
for f in frames:
    animate(f)
    bpy.context.view_layer.update()
    sc.frame_set(f)
    sc.render.filepath = f"{OUT}{f:05d}.png"
    bpy.ops.render.render(write_still=True)
print("OK", len(frames))

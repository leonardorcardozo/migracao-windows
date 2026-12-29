"""Polvo 3D cartoon procedural no Blender (sem baixar modelo), com visual toon,
tentáculos ondulando, olhos googly e boca que abre pelo volume da voz.

Uso (sem janela):
  blender -b -P blender_octopus.py -- --env env.json --out C:/tmp/x/frames/f_ --fps 12 \
          --frames 96 --body "#9b6bff" --bg "#18d3c4" [--only 10,40]

env.json = lista de números 0..1 (RMS da voz por quadro a 12 fps).
--only: renderiza só esses quadros (teste rápido). Sem --only: todos, PNG numerados.
"""
import json
import math
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


def hex2rgb(h):
    h = h.lstrip("#")
    lin = lambda c: (c / 12.92) if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1.0,)


FPS = int(arg("--fps", 12))
N = int(arg("--frames", 96))
OUT = arg("--out", "C:/tmp/bl/f_")
BODY = hex2rgb(arg("--body", "#9b6bff"))
BG = hex2rgb(arg("--bg", "#18d3c4"))
ENV = json.load(open(arg("--env"))) if arg("--env") else []
ONLY = [int(x) for x in arg("--only", "").split(",") if x]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(arg("--scale", 50))
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, N
sc.render.film_transparent = False
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"
sc.world = bpy.data.worlds.new("w")
sc.world.use_nodes = True
sc.world.node_tree.nodes["Background"].inputs[0].default_value = BG
sc.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0


def toon_mat(name, color, bands=3, shade=0.62, grad=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1.0
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    ramp.color_ramp.interpolation = "CONSTANT"
    el = ramp.color_ramp.elements
    d0 = shade * 0.78
    el[0].position, el[0].color = 0.0, (d0, d0, d0, 1)
    el[1].position, el[1].color = 0.62, (1, 1, 1, 1)
    mid = el.new(0.3)
    mid.color = (shade, shade, shade, 1)
    diff.inputs[0].default_value = (1, 1, 1, 1)
    nt.links.new(diff.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], bw.inputs[0])
    nt.links.new(bw.outputs[0], ramp.inputs[0])
    mix.inputs[7].default_value = color
    nt.links.new(ramp.outputs[0], mix.inputs[6])
    em = nt.nodes.new("ShaderNodeEmission")
    last = mix.outputs[2]
    if grad:  # sombra perto da base: escurece onde z (mundo) e alto -> separa cabeca dos bracos
        z0, z1, dark = grad
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs[1].default_value = z0
        mr.inputs[2].default_value = z1
        mr.inputs[3].default_value = 0.0
        mr.inputs[4].default_value = 1.0
        mr.clamp = True
        g2 = nt.nodes.new("ShaderNodeMix")
        g2.data_type = "RGBA"
        g2.blend_type = "MULTIPLY"
        g2.inputs[7].default_value = (dark, dark, dark, 1)
        nt.links.new(geo.outputs[0], sep.inputs[0])
        nt.links.new(sep.outputs[2], mr.inputs[0])
        nt.links.new(mr.outputs[0], g2.inputs[0])
        nt.links.new(last, g2.inputs[6])
        last = g2.outputs[2]
    nt.links.new(last, em.inputs[0])
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def flat_mat(name, color):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = color
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def outline(obj, width=0.035):
    """Contorno preto por casco invertido."""
    om = flat_mat("outline_" + obj.name, (0, 0, 0, 1))
    om.use_backface_culling = True
    obj.data.materials.append(om)
    mod = obj.modifiers.new("outline", "SOLIDIFY")
    mod.thickness = -width
    mod.offset = 1
    mod.use_flip_normals = True
    mod.material_offset = len(obj.data.materials) - 1


M_BODY = toon_mat("body", BODY)
M_TENT = toon_mat("tent", tuple(c * 0.95 for c in BODY[:3]) + (1,), grad=(1.4, 0.2, 0.62))
M_BACK = toon_mat("back", tuple(c * 0.74 for c in BODY[:3]) + (1,), grad=(1.4, 0.2, 0.62))
M_WHITE = toon_mat("white", (1, 1, 1, 1), shade=0.85)
M_BLACK = flat_mat("black", (0.02, 0.02, 0.03, 1))
M_MOUTH = flat_mat("mouth", (0.17, 0.03, 0.08, 1))
M_TONGUE = flat_mat("tongue", (1.0, 0.42, 0.57, 1))
M_SUCK = toon_mat("suck", hex2rgb("#ffd1ec"), shade=0.7)


def add_sphere(name, loc, scale, mat, seg=48, do_outline=True):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    if do_outline:
        outline(o)
    return o


rig = bpy.data.objects.new('rig', None)
sc.collection.objects.link(rig)


def SWAY(t):
    return 0.36 * math.sin(t * 1.4)


# --- corpo: manto em gota (esfera esticada, ligeiramente inclinada para trás)
mantle = add_sphere("mantle", (0, 0, 1.55), (1.12, 1.02, 1.28), M_BODY, 64)
# --- olhos
EYE_L, EYE_R = Vector((-0.5, -0.9, 1.25)), Vector((0.5, -0.9, 1.25))
eyes, pupils = [], []
for i, p in enumerate((EYE_L, EYE_R)):
    e = add_sphere(f"eye{i}", p, (0.37, 0.16, 0.37), M_WHITE, 32)
    pu = add_sphere(f"pupil{i}", p + Vector((0, -0.14, 0)), (0.16, 0.05, 0.16), M_BLACK, 24, False)
    eyes.append(e)
    pupils.append(pu)
# --- boca (elipsoide escuro que cresce em Z) + língua
for _o in [mantle] + eyes + pupils:
    _o.parent = rig
mouth = add_sphere("mouth", (0, -0.9, 0.62), (0.22, 0.06, 0.04), M_MOUTH, 24)
tongue = add_sphere("tongue", (0, -0.93, 0.56), (0.12, 0.03, 0.03), M_TONGUE, 16, False)
mouth.parent = rig
tongue.parent = rig
brows = []
for i, p in enumerate((EYE_L, EYE_R)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=p + Vector((0, -0.12, 0.5)))
    b = bpy.context.object
    b.name = f"brow{i}"
    b.scale = (0.36, 0.07, 0.075)
    bpy.ops.object.shade_smooth()
    b.data.materials.append(M_BLACK)
    b.parent = rig
    brows.append(b)
bpy.ops.mesh.primitive_cube_add(location=(0, -0.95, 0.7))
teeth = bpy.context.object
teeth.name = "teeth"
teeth.data.materials.append(M_WHITE)
teeth.parent = rig

# --- tentáculos: anéis recalculados a cada quadro (onda corre pela ponta)
NT, NR, SEG = 8, 22, 12
tent = []
for k in range(NT):
    me = bpy.data.meshes.new(f"tent{k}")
    ob = bpy.data.objects.new(f"tent{k}", me)
    sc.collection.objects.link(ob)
    ob.data.materials.append(M_TENT if k >= 2 and k < 6 else M_BACK)
    tent.append(ob)
    me.from_pydata([(0, 0, 0)] * (NR * SEG + 1), [], [])
suck = []


def tent_path(k, t):
    """Centro e raio dos anéis do tentáculo k no tempo t (s)."""
    a = (k - (NT - 1) / 2) / ((NT - 1) / 2)  # -1..1
    base = Vector((a * 0.78, 0.15 * (1 - abs(a)), 0.85))
    ang = a * 0.75  # leque
    L = 3.1 + 0.35 * math.cos(k)
    pts = []
    x, y, z = base
    for i in range(NR + 1):
        s = i / NR
        wave = math.sin(t * 3.2 + k * 1.1 - s * 5.0) * 0.75 * s
        curl = (max(0.0, s - 0.7) ** 1.5) * 5.5 * (1 if a >= 0 else -1) * -1
        th = ang + wave + curl + (-a * 0.6 * s)
        r = 0.34 * (1 - s) ** 0.8 + 0.03
        pts.append((Vector((x, y, z)), r, th))
        step = L / NR
        x += math.sin(th) * step
        z -= math.cos(th) * step
        y += math.sin(t * 2.0 + k) * 0.02 + 0.07 * math.cos(k * 0.9 + t)
    sw = SWAY(t)
    cs, sn = math.cos(sw), math.sin(sw)
    pts = [(Vector((v.x * cs - v.y * sn, v.x * sn + v.y * cs, v.z)), r, th) for v, r, th in pts]
    return pts


def rebuild(t):
    for k, ob in enumerate(tent):
        pts = tent_path(k, t)
        verts = []
        for c, r, th in pts[:-1]:
            nx, nz = math.cos(th), math.sin(th)
            for j in range(SEG):
                ph = 2 * math.pi * j / SEG
                off_a = math.cos(ph) * r
                off_y = math.sin(ph) * r
                verts.append((c.x + nx * off_a, c.y + off_y, c.z + nz * off_a))
        c, r, th = pts[-1]
        verts.append((c.x, c.y, c.z))
        me = ob.data
        if len(me.polygons) == 0:
            faces = []
            for i in range(NR - 1):
                for j in range(SEG):
                    a0, a1 = i * SEG + j, i * SEG + (j + 1) % SEG
                    faces.append((a0 + SEG, a1 + SEG, a1, a0))
            tip = (NR) * SEG
            for j in range(SEG):
                faces.append((tip, (NR - 1) * SEG + (j + 1) % SEG, (NR - 1) * SEG + j))
            me.clear_geometry()
            me.from_pydata(verts, [], faces)
            me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
            if not ob.modifiers:
                outline(ob, 0.03)
        else:
            me.vertices.foreach_set("co", [c for v in verts for c in v])
            me.update()
        # ventosas ao longo da face da frente
        if k >= len(suck_by_t):
            suck_by_t.append([])
        for n in range(6):
            idx = 3 + n * 3
            if len(suck_by_t[k]) <= n:
                s = add_sphere(f"suck{k}_{n}", (0, 0, 0), (1, 1, 1), M_SUCK, 16, False)
                suck_by_t[k].append(s)
            c, r, th = pts[idx]
            s = suck_by_t[k][n]
            s.location = (c.x, c.y - r * 0.8, c.z)
            q = r * 0.5
            s.scale = (q, q * 0.4, q)


suck_by_t = []


def animate(frame):
    t = (frame - 1) / FPS
    rebuild(t)
    lvl = ENV[frame - 1] if 0 < frame <= len(ENV) else 0.0
    o = 0.04 + 0.34 * min(1.0, lvl * 1.6)
    mouth.scale = (0.22 + 0.06 * lvl, 0.06, o)
    tongue.scale = (0.12, 0.03, max(0.0, o * 0.45))
    tongue.location.z = 0.62 - o * 0.45
    for i, b in enumerate(brows):
        side = -1 if i == 0 else 1
        up = 0.46 + 0.16 * lvl
        b.location = (side * 0.5, -0.98, 1.25 + up)
        b.rotation_euler = (0, 0, side * (0.35 - 0.5 * lvl))
    teeth.scale = (0.17, 0.035, 0.04 if o > 0.15 else 0.0)
    teeth.location = (0, -0.96, 0.62 + o * 0.55)
    bob = math.sin(t * 2.4) * 0.05
    rig.rotation_euler = (0, 0, SWAY(t))
    rig.location.z = bob
    mantle.location.z = 1.55
    for i, p in enumerate(pupils):
        lx = math.sin(t * 1.7 + i) * 0.07
        lz = math.cos(t * 1.3 + i * 2) * 0.05
        p.location = (EYE_L if i == 0 else EYE_R) + Vector((lx, -0.12, lz))


# --- câmera e luz
cam_d = bpy.data.cameras.new("cam")
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
cam.location = (0, -10.6, 2.4)
cam.rotation_euler = (math.radians(82), 0, 0)
cam_d.lens = 38
sc.camera = cam
sun_d = bpy.data.lights.new("sun", "SUN")
sun_d.energy = 4
sun = bpy.data.objects.new("sun", sun_d)
sun.rotation_euler = (math.radians(55), math.radians(15), math.radians(55))
sc.collection.objects.link(sun)

frames = ONLY or list(range(1, N + 1))
for f in frames:
    sc.frame_set(f)
    animate(f)
    sc.render.filepath = f"{OUT}{f:05d}.png"
    bpy.ops.render.render(write_still=True)
print("OK", len(frames))

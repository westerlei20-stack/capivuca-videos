# Cena 3D do post de Natal da WLNET (Blender/Cycles).
# Uso: pip install bpy==4.5.18 pillow numpy (Python 3.11)
#      python natal3d.py saida.png [escala%] [amostras]
import bpy, math, random, sys
from mathutils import Vector, Matrix, Euler
out, esc, am = sys.argv[1], int((sys.argv + [0, 100])[2] or 100) if len(sys.argv) > 2 else 100, int(sys.argv[3]) if len(sys.argv) > 3 else 160
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; col = sc.collection
R = random.uniform; OURO = math.pi * (3 - math.sqrt(5))
Z0, H, RB = .75, 6.0, 2.8                       # base, altura e raio da árvore
raio = lambda t: RB * (1 - t) ** .92 + .03        # t: 0 na base, 1 no topo


def mat(nome, cor, metal=0, rug=.5, emis=0, coat=0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value = (*cor, 1); b['Metallic'].default_value = metal; b['Roughness'].default_value = rug; b['Coat Weight'].default_value = coat
    if emis: b['Emission Color'].default_value = (*cor, 1); b['Emission Strength'].default_value = emis
    return m


def obj(nome, dado, m=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    o = bpy.data.objects.new(nome, dado); col.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (s,) * 3 if isinstance(s, (int, float)) else s
    if m and not dado.materials: dado.materials.append(m)
    return o


folha = mat('folha', (.012, .11, .075), rug=.45); casca = mat('casca', (.06, .03, .015), rug=.8)
ouro = mat('ouro', (1, .56, .08), 1, .16); ciano = mat('ciano', (.0, .42, .52), .85, .14, coat=1); perola = mat('perola', (.86, .9, .92), .25, .18, coat=1)
fibra = mat('fibra', (.12, .78, 1), emis=9); quente = mat('quente', (1, .62, .22), emis=26); estrela = mat('estrela', (1, .58, .07), .9, .3)
estrela.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, .62, .08, 1); estrela.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .12


# ramo de pinheiro: galho, galhinhos laterais e agulhas
def ramo(i):
    v, f = [], []
    def agulha(p, d, l, w=.011):
        d = d.normalized(); lado = d.cross(Vector((R(-1, 1), R(-1, 1), R(-1, 1)))).normalized() * w; n = len(v)
        v.extend([p - lado, p + lado, p + d * l * .6 + lado * .8, p + d * l, p + d * l * .6 - lado * .8]); f.append((n, n + 1, n + 2, n + 3, n + 4))
    def galho(a, d, comp, dens):
        d = d.normalized(); k = int(comp * dens)
        for j in range(k):
            t = j / k; ang = j * OURO; u = d.orthogonal().normalized(); w = d.cross(u)
            agulha(a + d * comp * t, d * .85 + (u * math.cos(ang) + w * math.sin(ang)), R(.1, .15) * (1 - .35 * t))
        agulha(a + d * comp * .97, d, .13)
        p = d.orthogonal().normalized() * .012; q = d.cross(p); n = len(v)
        v.extend([a + p, a + q, a - p, a - q, a + d * comp]); f.extend([(n, n + 1, n + 4), (n + 1, n + 2, n + 4), (n + 2, n + 3, n + 4), (n + 3, n, n + 4)])
    galho(Vector((0, 0, 0)), Vector((1, 0, .04)), 1, 150)
    for j in range(9):
        x = .16 + j * .085; s = 1 if j % 2 else -1
        galho(Vector((x, 0, .04 * x)), Vector((.75, s * R(.6, .85), R(-.1, .12))), .46 * (1 - x * .72), 150)
    m = bpy.data.meshes.new(f'ramo{i}'); m.from_pydata(v, [], f); m.materials.append(folha); return m


ramos = [ramo(i) for i in range(4)]
N = 1900
for i in range(N):
    t = 1 - math.sqrt(1 - (i + .5) / N * .995); t = min(t, .985); r = raio(t); a = i * OURO
    c = min(1.0, .28 + r * .5) * R(.85, 1.12); base = max(0, r - c * .9)
    z = Z0 + t * H + R(-.05, .05); queda = R(.12, .42) * (1 - t * .9) - t * .55
    obj('r', random.choice(ramos), loc=(base * math.cos(a), base * math.sin(a), z), rot=Euler((R(-.4, .4), queda, a)), s=c)
bpy.ops.mesh.primitive_cone_add(radius1=RB * .62, radius2=.02, depth=H * .96, location=(0, 0, Z0 + H * .5)); bpy.context.object.data.materials.append(mat('miolo', (.003, .02, .016), rug=1))
bpy.ops.mesh.primitive_cylinder_add(radius=.24, depth=1.2, location=(0, 0, .55)); bpy.context.object.data.materials.append(casca)

# bolas
bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24); esf = bpy.context.object; bpy.ops.object.shade_smooth(); bola = esf.data; bpy.data.objects.remove(esf)
# cores vivas: dourado, vermelho, azul-claro e branco
vivas = [mat('b_ouro', (1, .5, .02), .55, .17, .22, 1), mat('b_verm', (.85, .008, .012), .25, .16, .22, 1), mat('b_azul', (.01, .55, .85), .2, .16, .3, 1), mat('b_bran', (.92, .94, .96), .1, .18, .1, 1)]
bolas = [bola.copy() for _ in vivas]
for b, m in zip(bolas, vivas): b.materials.append(m)
for i in range(118):
    t = 1 - math.sqrt(1 - (i + .5) / 118 * .93); a = i * OURO + .5; r = raio(t) + .07; g = R(.17, .25) * (1 - .5 * t)
    obj('bola', bolas[(1, 0, 2, 1, 0, 3, 1)[i % 7]], loc=(r * math.cos(a), r * math.sin(a), Z0 + t * H - .1), s=g)
# luzinhas
luz = bola.copy(); luz.materials.append(quente)
for i in range(420):
    t = 1 - math.sqrt(1 - (i + .5) / 420 * .97); a = i * OURO * 1.0 + 2.1; r = raio(t) + R(-.08, .07)
    obj('luz', luz, loc=(r * math.cos(a), r * math.sin(a), Z0 + t * H + R(-.05, .05)), s=R(.018, .028))

# fibra em espiral, que desce e corre pelo chão até a frente
def curva(pts, esp, m):
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = esp; c.bevel_resolution = 4; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 4
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    return obj('curva', c, m)
VOL = 5.25; pts = []
for i in range(361):
    t = .965 * (1 - i / 360); a = -math.pi * .5 - 2 * math.pi * VOL * (1 - (1 - i / 360)) ; r = raio(t) + .13
    pts.append((r * math.cos(a), r * math.sin(a), Z0 + t * H + .02))
u = Vector(pts[-1]); pts += [(-3.5, -.5, .4), (-4.3, -1.6, .05), (-3.9, -3.4, .05), (-1.5, -4.3, .05), (1.5, -4.4, .05), (4, -3.9, .05), (8, -3.2, .05)]
curva(pts, .032, fibra)

# estrela chanfrada
def estrela3d(R1, R2, e):
    v = [(0, -e, 0), (0, e, 0)]; f = []
    for i in range(10): q = R2 if i % 2 else R1; g = math.pi / 2 + i * math.pi / 5; v.append((q * math.cos(g), 0, q * math.sin(g)))
    for i in range(10): f += [(0, 2 + (i + 1) % 10, 2 + i), (1, 2 + i, 2 + (i + 1) % 10)]
    m = bpy.data.meshes.new('estrela'); m.from_pydata(v, [], f); return m
obj('estrela', estrela3d(.66, .27, .24), estrela, loc=(0, 0, Z0 + H + .4), rot=(0, 0, .3))

# presentes
def presente(x, y, l, p, a, rot, m, fita):
    def cx(lx, ly, lz, z, mt, bev=.02):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (lx, ly, lz); bpy.ops.object.transform_apply(scale=True)
        o.location = (x, y, z); o.rotation_euler = (0, 0, rot); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; o.data.materials.append(mt)
    cx(l, p, a, a / 2, m); cx(l * 1.06, p * 1.06, a * .2, a * .94, m); cx(l * .16, p * 1.075, a * 1.06, a * .53, fita, .006); cx(l * 1.075, p * .16, a * 1.06, a * .53, fita, .006)
    for s in (-1, 1):
        for k in (0, 1):
            g = rot + (0 if s > 0 else math.pi) + (k - .5) * .5; d = Vector((math.cos(g), math.sin(g), 0)); w = Vector((-d.y, d.x, 0)); L = l * .34; b = Vector((x, y, a * 1.05))
            curva([b, b + d * L * .5 + w * L * .25 + Vector((0, 0, L * .7)), b + d * L * 1.2 + Vector((0, 0, L * .75)), b + d * L * 1.1 - w * L * .2 + Vector((0, 0, L * .1)), b], l * .035, fita)
cx_ci = mat('cx_ciano', (.0, .30, .38), .1, .3, coat=.6); cx_br = mat('cx_branca', (.8, .84, .86), 0, .35, coat=.4); cx_am = mat('cx_amarela', (1, .52, .02), 0, .32, coat=.6); cx_es = mat('cx_escura', (.004, .05, .065), .2, .25, coat=1)
presente(-2.0, -1.7, 1.15, 1.0, .95, .35, cx_ci, ouro); presente(-.75, -2.35, .85, .8, .62, -.25, cx_am, perola); presente(1.95, -1.6, 1.2, 1.05, 1.15, -.4, cx_es, ouro)
presente(.75, -2.3, .95, .85, .78, .3, cx_br, ciano); presente(2.75, -2.3, .7, .7, .55, .2, cx_am, perola); presente(-2.95, -2.2, .72, .7, .6, -.2, cx_br, ouro)
for x, y, g, k in ((-1.5, -3.1, .2, 1), (.05, -3.2, .17, 0), (1.6, -3.0, .22, 1), (2.1, -3.35, .15, 2), (-2.3, -3.3, .14, 0)): obj('b', bolas[k], loc=(x, y, g), s=g)

# chão espelhado e fundo com luzes desfocadas
bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 0, 0)); chao = mat('chao', (.004, .035, .045), .0, .16, coat=1); bpy.context.object.data.materials.append(chao)
fundos = []
for c, e in (((1, .55, .15), 9), ((.1, .75, 1), 7), ((1, .85, .6), 7)): m = bola.copy(); m.materials.append(mat('bk', c, emis=e)); fundos.append(m)
for i in range(120): obj('bk', random.choice(fundos), loc=(R(-17, 17), R(12, 26), R(.2, 12) ** 1.0), s=R(.06, .15))

# clarão atrás da árvore
bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 32, 9), rotation=(math.pi / 2, 0, 0)); g = bpy.context.object; g.scale = (30, 26, 1); m = bpy.data.materials.new('clarao'); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); L = m.node_tree.links.new
tc, gr, rp, em, sa = [n.new('ShaderNode' + q) for q in ('TexCoord', 'TexGradient', 'ValToRGB', 'Emission', 'OutputMaterial')]; gr.gradient_type = 'SPHERICAL'; rp.color_ramp.interpolation = 'EASE'
rp.color_ramp.elements[0].color = (.001, .012, .017, 1); rp.color_ramp.elements[1].color = (.006, .1, .135, 1); L(tc.outputs['Object'], gr.inputs[0]); L(gr.outputs[1], rp.inputs[0]); L(rp.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.1; L(em.outputs[0], sa.inputs[0]); g.data.materials.append(m)

def area(loc, alvo, tam, w, cor):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = w; l.size = tam; l.color = cor; o = obj('a', l) if False else bpy.data.objects.new('a', l); col.objects.link(o) if o.name not in col.objects else None
    o.location = loc; o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
area((-7, -9, 9), (0, 0, 3), 5, 1500, (1, .86, .68)); area((8, -6, 5), (0, 0, 3), 4, 700, (.55, .88, 1))
area((-6, 7, 7), (0, 0, 4), 4, 1500, (.15, .75, 1)); area((6.5, 7, 8), (0, 0, 4), 4, 1500, (.15, .75, 1)); area((-3.2, -4, 9), (0, 0, 7.15), 1.6, 330, (1, .84, .55)); area((3.5, -4, 6), (0, 0, 7.15), 1.2, 60, (1, .6, .3)); area((0, -11, 1.5), (0, -1, 1), 5, 160, (1, .8, .6))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.004, .035, .048, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55

cam = bpy.data.cameras.new('cam'); cam.sensor_fit = 'VERTICAL'; cam.angle = .82; cam.dof.use_dof = True; cam.dof.focus_distance = 13.2; cam.dof.aperture_fstop = .4
o = bpy.data.objects.new('cam', cam); col.objects.link(o); o.location = (0, -15, 1.35); o.rotation_euler = (Vector((0, 0, 4.35)) - o.location).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o

sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = am; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.sample_clamp_indirect = 6; c.adaptive_threshold = .02
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1350, esc
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25
sc.render.filepath = out; sc.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)

# brilho suave em volta das luzes
from PIL import Image, ImageFilter, ImageChops
im = Image.open(out).convert('RGB'); k = im.width / 1080
claro = im.point(lambda v: max(0, int((v - 165) * 2.8)))
for r, f in ((8, .55), (28, .5), (80, .35)): im = ImageChops.screen(im, claro.filter(ImageFilter.GaussianBlur(r * k)).point(lambda v, f=f: int(v * f)))

# apaga as luzes do fundo que ficariam atrás de "Ano Novo" (interpola entre as bordas da caixa)
def apaga(im, x0, y0, x1, y1):
    import numpy as np
    a = np.asarray(im).astype(float); e, d = (a[y0:y1, x - 3:x + 3].mean(1)[:, None] for x in (x0, x1)); t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = e * (1 - t) + d * t + np.random.default_rng(1).normal(0, .8, (y1 - y0, x1 - x0, 1)); return Image.fromarray(a.clip(0, 255).astype('uint8'))
if esc == 100: im = apaga(im, 740, 385, 960, 552)
im.save(out)

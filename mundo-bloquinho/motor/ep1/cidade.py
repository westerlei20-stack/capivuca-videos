"""Episódio 1 em 3D (Blender/Cycles), 16:9, estilo roleplay na Cidade Bloquinho.
Uso: python3 cidade.py teste t1 t2 ...   -> quadros soltos em r/t_X.png
     python3 cidade.py tudo              -> todos os quadros em r/q/0000.png ... (pula os prontos)
Grava também r/pos.json com a posição na tela de quem fala (para os balões)."""
import bpy, bmesh, math, random, sys, os, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from roteiro import FPS3D, NOMES

TEMPO = json.load(open(os.path.join(AQUI, "tempo.json")))
OUT = os.path.join(AQUI, "r")
RES = (854, 480)
SAMPLES = int(os.environ.get("AMOSTRAS", "8"))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.cycles.diffuse_bounces = 2
sc.cycles.glossy_bounces = 2
sc.cycles.transmission_bounces = 2
sc.render.resolution_x, sc.render.resolution_y = RES
sc.render.use_persistent_data = True
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"

world = bpy.data.worlds.new("mundo")
sc.world = world
world.use_nodes = True
BG = world.node_tree.nodes.get("Background")


def ceu(cor, forca):
    BG.inputs[0].default_value = tuple((c / 255) ** 2.2 for c in cor) + (1,)
    BG.inputs[1].default_value = forca


def mat(nome, cor, rough=0.35, metal=0.0, emis=0.0, coat=True):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    c = tuple((x / 255) ** 2.2 for x in cor) + (1,)
    p.inputs["Base Color"].default_value = c
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if coat and not metal:
        p.inputs["Coat Weight"].default_value = 0.3
        p.inputs["Coat Roughness"].default_value = 0.15
    if emis:
        p.inputs["Emission Color"].default_value = c
        p.inputs["Emission Strength"].default_value = emis
    return m


def M(nome, cor=None, **kw):
    return bpy.data.materials.get(nome) or mat(nome, cor, **kw)


_malhas = {}


def malha(sx, sy, sz, ox, oy, oz):
    k = tuple(round(v, 4) for v in (sx, sy, sz, ox, oy, oz))
    if k not in _malhas:
        me = bpy.data.meshes.new("cx")
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts:
            v.co.x = v.co.x * sx + ox
            v.co.y = v.co.y * sy + oy
            v.co.z = (v.co.z + 0.5) * sz + oz
        bm.to_mesh(me)
        bm.free()
        _malhas[k] = me
    return _malhas[k]


def caixa(nome, s, m, pai=None, loc=(0, 0, 0), o=(0, 0, 0), bevel=0.035):
    ob = bpy.data.objects.new(nome, malha(*s, *o))
    bpy.context.collection.objects.link(ob)
    if not ob.data.materials:
        ob.data.materials.append(m)
    ob.material_slots[0].link = "OBJECT"
    ob.material_slots[0].material = m
    if bevel:
        b = ob.modifiers.new("bv", "BEVEL")
        b.width = min(bevel, min(s) * 0.3)
        b.segments = 2
    ob.location = loc
    if pai:
        ob.parent = pai
    return ob


def vazio(nome, pai=None, loc=(0, 0, 0)):
    e = bpy.data.objects.new(nome, None)
    bpy.context.collection.objects.link(e)
    e.location = loc
    if pai:
        e.parent = pai
    return e


def placa(txt, loc, tam, cor, rot=(90, 0, 0), pai=None):
    cu = bpy.data.curves.new("txt", "FONT")
    cu.body = txt
    cu.size = tam
    cu.align_x = "CENTER"
    cu.extrude = 0.02
    ob = bpy.data.objects.new("txt", cu)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(M("txt_" + txt[:6], cor, emis=0.2))
    ob.location = loc
    ob.rotation_euler = tuple(math.radians(a) for a in rot)
    if pai:
        ob.parent = pai
    return ob


PELE = M("pele", (255, 200, 150), rough=.5)
PRETO = M("preto", (15, 15, 18), rough=.2)
BRANCO = M("branco", (255, 255, 255), rough=.2, emis=.3)


# ------------------------------------------------------------------ personagens
class Boneco:
    def __init__(self, nome, tipo, corpo, pernas, extra=None, escala=1.0):
        self.nome = nome
        r = self.raiz = vazio(nome)
        r.scale = (escala,) * 3
        menina = tipo == "lili"
        mc, mp = M("c_" + nome, corpo), M("p_" + nome, pernas)
        self.pernas = []
        for sx in (-.16, .16):
            hip = vazio(nome + "_q", r, (sx, 0, .66))
            caixa("perna", (.24, .28, .66), PELE if menina else mp, hip, o=(0, 0, -.66))
            caixa("pe", (.28, .34, .12), M("sapato", (60, 60, 65)), hip, o=(0, -.02, -.66))
            self.pernas.append(hip)
        if menina:
            caixa("vestido", (1.12, .56, .74), mc, r, (0, 0, .5))
        else:
            caixa("corpo", (1.0, .5, .62), mc, r, (0, 0, .62))
        self.bracos = []
        for sx in (-1, 1):
            sh = vazio(nome + "_o", r, (sx * .615, 0, 1.2))
            caixa("braco", (.22, .26, .5), PELE if menina else mc, sh, o=(0, 0, -.5))
            caixa("mao", (.21, .25, .16), PELE, sh, o=(0, 0, -.66))
            self.bracos.append(sh)
        self.cab = vazio(nome + "_cab", r, (0, 0, 1.22))
        caixa("cabeca", (.76, .7, .8), PELE, self.cab, bevel=.08)
        fz = -.355
        for ex in (-.17, .17):
            caixa("olho", (.11, .03, .17), PRETO, self.cab, (ex, fz, .42), bevel=0)
            caixa("brilho", (.04, .02, .04), BRANCO, self.cab, (ex - .025, fz - .012, .54), bevel=0)
        self.bocas = {
            "sorriso": [caixa("b", (.28, .03, .05), PRETO, self.cab, (0, fz, .2), bevel=0),
                        caixa("b", (.05, .03, .06), PRETO, self.cab, (-.15, fz, .24), bevel=0),
                        caixa("b", (.05, .03, .06), PRETO, self.cab, (.15, fz, .24), bevel=0)],
            "aberta": [caixa("b", (.32, .03, .19), PRETO, self.cab, (0, fz, .1), bevel=0),
                       caixa("b", (.2, .035, .07), M("lingua", (200, 40, 50)), self.cab, (0, fz, .1), bevel=0)],
            "o": [caixa("b", (.14, .03, .16), PRETO, self.cab, (0, fz, .14), bevel=0)],
        }
        if tipo == "lili":
            cab = M("cabelo", (110, 70, 50), rough=.6)
            caixa("cabelo", (.88, .8, .9), cab, self.cab, (0, .07, -.04), bevel=.06)
            caixa("franja", (.82, .72, .2), cab, self.cab, (0, 0, .7), bevel=.04)
            ama = M("amarelo", (255, 210, 0))
            caixa("laco", (.2, .14, .2), ama, self.cab, (.2, 0, .82))
            caixa("laco", (.2, .14, .2), ama, self.cab, (.42, 0, .82))
        elif tipo == "tuca":
            vb = M("verde_bone", (40, 140, 50))
            caixa("bone", (.84, .78, .26), vb, self.cab, (0, .02, .72), bevel=.05)
            caixa("aba", (.6, .36, .07), vb, self.cab, (0, -.5, .72), bevel=.02)
        elif tipo == "prefeito":
            caixa("bigode", (.46, .05, .09), PRETO, self.cab, (0, fz - .01, .3), bevel=.02)
            caixa("cartola", (.66, .62, .55), PRETO, self.cab, (0, 0, .8), bevel=.03)
            caixa("aba_c", (.9, .86, .06), PRETO, self.cab, (0, 0, .78), bevel=.02)
            caixa("faixa_c", (.67, .63, .1), M("vermelho", (210, 30, 40)), self.cab, (0, 0, .86), bevel=0)
            caixa("gravata", (.14, .03, .4), M("vermelho", (210, 30, 40)), r, (0, -.26, .78), bevel=0)
        elif tipo == "npc":
            rnd = random.Random(nome)
            if rnd.random() < .5:
                cc = M("npc_cab" + nome, rnd.choice([(40, 30, 20), (230, 190, 90), (150, 70, 30), (20, 20, 25)]))
                caixa("cabelo", (.82, .76, .24), cc, self.cab, (0, .03, .7), bevel=.05)
            else:
                cc = M("npc_bone" + nome, rnd.choice([(220, 40, 40), (40, 90, 220), (250, 200, 0), (120, 60, 200)]))
                caixa("bone", (.84, .78, .26), cc, self.cab, (0, .02, .72), bevel=.05)
                caixa("aba", (.6, .36, .07), cc, self.cab, (0, -.5, .72), bevel=.02)
        # extras: coroa e faixa de prefeito do dia (só no Tuca)
        self.coroa = []
        if tipo == "tuca":
            ouro = M("ouro", (255, 190, 40), rough=.18, metal=1.0)
            self.coroa.append(caixa("coroa", (.7, .64, .14), ouro, self.cab, (0, .02, .97)))
            for px in (-.27, 0, .27):
                self.coroa.append(caixa("ponta", (.13, .13, .18), ouro, self.cab, (px, -.25, 1.08)))
            self.coroa.append(caixa("faixa", (.16, .53, .7), M("faixa", (220, 30, 50)), r, (0, 0, .72), bevel=.01))
            self.coroa[-1].rotation_euler = (0, math.radians(40), 0)
        self.pose()

    def pose(self, perna=0.0, bracos="baixo", boca="sorriso", coroa=False, rodo=False):
        self.pernas[0].rotation_euler = (math.radians(35 * perna), 0, 0)
        self.pernas[1].rotation_euler = (math.radians(-35 * perna), 0, 0)
        if bracos == "cima":
            b = [(0, math.radians(160), 0), (0, math.radians(-160), 0)]
        elif bracos == "aceno":
            b = [(0, 0, 0), (0, math.radians(-150 + 20 * math.sin(perna * 3)), 0)]
        elif bracos == "frente":
            b = [(math.radians(-80), 0, 0), (math.radians(-80), 0, 0)]
        elif bracos == "anda":
            b = [(math.radians(-40 * perna), 0, 0), (math.radians(40 * perna), 0, 0)]
        else:
            b = [(0, 0, 0), (0, 0, 0)]
        for sh, e in zip(self.bracos, b):
            sh.rotation_euler = e
        for k, obs in self.bocas.items():
            for o in obs:
                o.hide_render = k != boca
        for o in self.coroa:
            o.hide_render = not coroa

    def por(self, x, y, z=0.0, olha=0.0, tilt=0.0, vis=True):
        """olha: ângulo em graus para onde o rosto aponta (0 = -y, 90 = +x, 180 = +y)"""
        self.raiz.location = (x, y, z)
        self.raiz.rotation_euler = (0, math.radians(tilt), math.radians(olha))
        for o in [self.raiz] + list(self.raiz.children_recursive):
            if o.type == "MESH" and not vis:
                o.hide_render = True

    def cabeca_mundo(self):
        return self.cab.matrix_world.translation + Vector((0, 0, .45 * self.raiz.scale[0]))


# ------------------------------------------------------------------ cidade
GRAMA = M("grama", (110, 190, 60), rough=.8)
RUA = M("rua", (90, 90, 100), rough=.8)
CALC = M("calcada", (205, 205, 210), rough=.7)


def casa(x, y, cor, telhado, larg=3.0, alt=2.6, rot=0):
    r = vazio("casa", loc=(x, y, 0))
    r.rotation_euler = (0, 0, math.radians(rot))
    caixa("parede", (larg, 2.6, alt), M("casa" + str(cor), cor), r)
    caixa("telhado", (larg + .4, 3.0, .5), M("telha" + str(telhado), telhado), r, (0, 0, alt))
    caixa("telhado2", (larg - .6, 2.2, .45), M("telha" + str(telhado), telhado), r, (0, 0, alt + .5))
    caixa("porta", (.7, .06, 1.3), M("porta", (120, 75, 40)), r, (0, -1.31, 0))
    vid = M("vidro", (150, 210, 255), rough=.05, emis=.15)
    for wx in (-larg / 3, larg / 3):
        caixa("janela", (.6, .06, .6), vid, r, (wx, -1.31, 1.2))
    return r


# chão e ruas
caixa("chao", (260, 160, .3), GRAMA, None, (40, 0, -.3), bevel=0)
caixa("rua", (260, 3.0, .32), RUA, None, (40, -6.5, -.3), bevel=0)
caixa("calc", (260, 1.2, .36), CALC, None, (40, -4.4, -.3), bevel=0)
for i in range(-30, 60):
    caixa("faixa", (1.0, .2, .33), M("faixa_rua", (240, 240, 240)), None, (i * 3, -6.5, -.3), bevel=0)

# PRAÇA (x ~ 0): palco + prefeitura
caixa("palco", (6, 3, .55), M("palco", (200, 70, 60)), None, (0, 3.2, 0))
caixa("palco_borda", (6.2, .2, .62), M("dourado", (255, 200, 60)), None, (0, 1.75, 0))
caixa("prefeitura", (9, 4, 4.5), M("pref_parede", (245, 240, 230)), None, (0, 9, 0))
caixa("pref_teto", (9.6, 4.6, .6), M("pref_teto", (60, 110, 200)), None, (0, 9, 4.5))
caixa("pref_cupula", (3, 3, 1.4), M("pref_teto", (60, 110, 200)), None, (0, 9, 5.1))
for cx in (-3.5, -1.8, 1.8, 3.5):
    caixa("coluna", (.5, .5, 4.5), M("coluna", (255, 255, 255)), None, (cx, 6.8, 0))
placa("PREFEITURA", (0, 6.75, 3.3), .7, (40, 60, 140))
caixa("bandeira_m", (.1, .1, 3.5), M("mastro", (180, 180, 180)), None, (5.5, 6, 0))
caixa("bandeira", (1.4, .05, .9), M("bandeira", (40, 170, 90)), None, (6.2, 6, 2.6))
casa(-9, 7, (255, 180, 90), (200, 60, 50))
casa(9.5, 7, (150, 200, 255), (60, 90, 160))
casa(-15, 6, (255, 150, 200), (150, 50, 110))
casa(15.5, 6, (190, 240, 150), (60, 140, 60))
for tx in (-6, 6, -12, 12):  # árvores de bloco
    caixa("tronco", (.5, .5, 1.6), M("tronco", (120, 80, 45)), None, (tx, 2.5, 0))
    caixa("copa", (1.8, 1.8, 1.6), M("copa", (60, 160, 60)), None, (tx, 2.5, 1.5))
URNA = caixa("urna", (.8, .6, .7), M("urna", (60, 120, 230)), None, (1.2, 3.2, .55))
PAPEL = caixa("papel", (.4, .03, .3), BRANCO, None, (0, 0, -50), bevel=0)

# GABINETE (x ~ 40): sala aberta para a câmera
GX = 40
caixa("piso_gab", (8, 6, .1), M("piso", (180, 120, 70), rough=.5), None, (GX, 2, 0), bevel=0)
caixa("parede_fundo", (8, .3, 4.5), M("parede_gab", (250, 230, 190)), None, (GX, 5, 0), bevel=0)
caixa("parede_e", (.3, 6, 4.5), M("parede_gab", (250, 230, 190)), None, (GX - 4, 2, 0), bevel=0)
caixa("parede_d", (.3, 6, 4.5), M("parede_gab", (250, 230, 190)), None, (GX + 4, 2, 0), bevel=0)
caixa("mesa", (3.2, 1.4, .95), M("mesa", (130, 80, 40)), None, (GX, 1.6, .1))
caixa("cadeira", (1.4, .9, 2.6), M("cadeira", (180, 30, 40)), None, (GX, 3.6, .1))
caixa("quadro", (2.2, .1, 1.4), M("quadro", (255, 200, 60)), None, (GX, 4.8, 2.2))
placa("LEIS DA CIDADE", (GX, 4.72, 2.95), .22, (120, 60, 20))
caixa("bandeira_g", (.1, .1, 2.6), M("mastro", (180, 180, 180)), None, (GX + 3, 4, .1))
caixa("bandeira_g2", (1.0, .05, .7), M("bandeira", (40, 170, 90)), None, (GX + 3.5, 4, 1.8))

# SORVETERIA (x ~ 80)
SX = 80
caixa("sorv", (7, 4, 3.6), M("sorv_par", (255, 190, 220)), None, (SX, 6, 0))
caixa("sorv_teto", (7.6, 4.6, .5), M("sorv_teto", (255, 255, 255)), None, (SX, 6, 3.6))
for i in range(7):
    caixa("toldo", (1.0, 1.2, .25), M("toldo" + str(i % 2), (255, 80, 120) if i % 2 else (255, 255, 255)), None,
          (SX - 3 + i, 3.6, 2.6))
placa("SORVETES", (SX, 3.95, 3.0), .6, (200, 40, 100))
caixa("casquinha", (.8, .8, 1.4), M("casq", (220, 160, 80)), None, (SX, 6, 4.1))
caixa("bola1", (1.3, 1.3, 1.1), M("rosa", (255, 120, 170)), None, (SX, 6, 5.4))
MAQ = vazio("maquina", loc=(SX + 2.2, 2.6, 0))
caixa("maq", (1.4, 1.0, 1.8), M("maq", (230, 230, 240), rough=.2), MAQ)
caixa("maq_bico", (.3, .3, .4), M("maq_b", (160, 160, 170)), MAQ, (0, -.55, 1.0))
caixa("maq_luz", (.25, .05, .25), M("luz_v", (255, 40, 40), emis=2.0), MAQ, (.4, -.52, 1.5), bevel=0)
casa(SX - 9, 7, (255, 230, 120), (200, 120, 40))
casa(SX + 9, 7, (170, 230, 255), (50, 80, 170))
rs = random.Random(5)
SORV_CORES = [M("s_rosa", (255, 120, 170)), M("s_choc", (120, 70, 40)), M("s_baun", (255, 240, 200)),
              M("s_menta", (140, 230, 190))]
BOLAS = []
for i in range(46):
    s = rs.uniform(.35, .7)
    o = caixa("sorvete", (s, s, s * .7), SORV_CORES[i % 4], None, (0, 0, -50), bevel=.12)
    BOLAS.append((o, rs.uniform(-6, 6), rs.uniform(-2.5, 2.5), rs.uniform(4, 8), rs.uniform(0, .5)))
RODOS = [caixa("rodo", (.08, .08, 1.6), M("cabo", (200, 160, 90)), None, (0, 0, -50), bevel=0) for _ in range(3)]

# confete
rc = random.Random(9)
CONF = []
for i in range(60):
    m = M("conf" + str(i % 6), [(255, 82, 82), (255, 214, 0), (64, 196, 255), (105, 240, 174), (234, 128, 252), (255, 145, 0)][i % 6], emis=.4)
    o = caixa("conf", (.12, .02, .2), m, None, (0, 0, -50), bevel=0)
    CONF.append((o, rc.uniform(-4, 4), rc.uniform(-3, 1), rc.uniform(1.2, 2.2), rc.uniform(0, 1.2), rc.uniform(0, 6)))

# personagens
TUCA = Boneco("tuca", "tuca", (255, 120, 0), (21, 90, 200))
LILI = Boneco("lili", "lili", (140, 60, 185), (255, 200, 150))
PREF = Boneco("prefeito", "prefeito", (70, 70, 85), (50, 50, 60), escala=1.15)
rn = random.Random(1)
NPCS = [Boneco(f"npc{i}", "npc", rn.choice([(240, 80, 80), (80, 160, 240), (250, 200, 50), (120, 200, 120), (200, 120, 240), (255, 150, 80)]),
               rn.choice([(40, 50, 90), (60, 60, 60), (90, 60, 40)]), escala=rn.uniform(.9, 1.05)) for i in range(8)]
QUEM = {"tuca": TUCA, "lili": LILI, "prefeito": PREF}

# luzes e câmera
sol_d = bpy.data.lights.new("sol", "SUN")
sol_d.angle = math.radians(8)
SOL = bpy.data.objects.new("sol", sol_d)
bpy.context.collection.objects.link(SOL)
SOL.rotation_euler = (math.radians(50), math.radians(-20), math.radians(-35))
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 35
CAM = bpy.data.objects.new("cam", cam_d)
bpy.context.collection.objects.link(CAM)
sc.camera = CAM


def luz(dia=True):
    if dia:
        ceu((140, 200, 255), 1.0)
        sol_d.energy, sol_d.color = 3.0, (1, .97, .9)
    else:  # pôr do sol
        ceu((255, 150, 90), .8)
        sol_d.energy, sol_d.color = 2.4, (1, .6, .35)


def camera(pos, alvo, lente=35):
    CAM.location = pos
    CAM.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    cam_d.lens = lente


def foco(b, lado=0.0, dist=4.6, lente=40, alt=1.9):
    """câmera em plano médio de frente para o rosto do boneco"""
    h = b.cabeca_mundo()
    ang = b.raiz.rotation_euler[2] + math.radians(lado)
    d = Vector((math.sin(ang), -math.cos(ang), 0))
    pos = h + d * dist
    pos.z = h.z - 1.6 + alt
    camera(pos, (h.x, h.y, h.z - .45), lente)


# ------------------------------------------------------------------ tempo
FALAS = TEMPO["falas"]
CENAS = TEMPO["cenas"]
import soundfile as sf
import numpy as np

ENV = {}
for l in FALAS:
    x, sr = sf.read(os.path.join(AQUI, l["arq"]))
    n = int(len(x) / sr * FPS3D * 2) + 1
    passo = len(x) / n
    ENV[l["i"]] = [float(np.sqrt(np.mean(x[int(k * passo):int((k + 1) * passo)] ** 2))) for k in range(n)]


def falando(t):
    for l in FALAS:
        if l["ini"] <= t <= l["fim"]:
            return l
    return None


def boca_de(quem, t):
    l = falando(t)
    if not l or l["quem"] != quem:
        return "sorriso"
    e = ENV[l["i"]]
    k = min(len(e) - 1, int((t - l["ini"]) * FPS3D * 2))
    return "aberta" if e[k] > 0.035 and int(t * FPS3D * 2) % 2 == 0 else ("o" if e[k] > 0.035 else "sorriso")


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def pulo(t, t0, dur, h):
    k = (t - t0) / dur
    return 0 if k <= 0 or k >= 1 else 4 * h * k * (1 - k)


def esconde_tudo():
    for b in [TUCA, LILI, PREF] + NPCS:
        b.por(0, -60, vis=False)
    PAPEL.location = (0, 0, -50)
    for o, *_ in CONF + BOLAS:
        o.location = (0, 0, -50)
    for o in RODOS:
        o.location = (0, 0, -50)


def mostra(b, *a, **k):
    for o in b.raiz.children_recursive:
        if o.type == "MESH":
            o.hide_render = False
    b.por(*a, **k)


def multidao(cx, cy, olha, n=8, sp=1.3, t=0):
    for i, b in enumerate(NPCS[:n]):
        x = cx + (i % 4 - 1.5) * sp + (.4 if i >= 4 else 0)
        y = cy - (i // 4) * 1.2
        mostra(b, x, y, olha=olha + (i * 7 % 20 - 10), z=.03 * abs(math.sin(t * 3 + i)))
        b.pose(boca="sorriso")


def confete(t, t0, cx, cy):
    for o, x0, y0, v, st, ph in CONF:
        tt = t - t0 - st
        z = 6.0 - tt * v
        if tt < 0 or z < 0:
            o.location = (0, 0, -50)
            continue
        o.location = (cx + x0 + .3 * math.sin(tt * 3 + ph), cy + y0, z)
        o.rotation_euler = (tt * 4 + ph, tt * 3, ph)


def plano(t, cena, quem_fala, padrao):
    """troca de câmera: plano geral nos primeiros segundos da cena, depois em quem fala"""
    l = falando(t)
    if l and l["quem"] in quem_fala:
        return l["quem"]
    return padrao


def c_praca(t, t0):
    luz(True)
    multidao(0, -1.3, 180, t=t)
    mostra(PREF, 0, 3.4, .55, olha=0)
    PREF.pose(boca=boca_de("prefeito", t), bracos="aceno" if falando(t) and falando(t)["quem"] == "prefeito" else "baixo", perna=t)
    l = falando(t)
    tuca_pula = l and l["quem"] == "tuca"
    mostra(TUCA, -1.2, .3, z=pulo(t % .5, 0, .5, .35) if tuca_pula else 0, olha=200 if not l or l["quem"] == "prefeito" else 160)
    TUCA.pose(bracos="cima" if tuca_pula else "baixo", boca=boca_de("tuca", t))
    mostra(LILI, 1.2, .3, olha=180 if not l or l["quem"] == "prefeito" else 220)
    LILI.pose(boca=boca_de("lili", t))
    q = plano(t, "praca", ("prefeito", "tuca", "lili"), None)
    if t < 2.2 or q is None:
        k = ease(t / 2.2)
        camera((lerp(-6, 0, k), lerp(-9, -6.5, k), 3.2), (0, 3, 1.8), 30)
    elif q == "prefeito":
        camera((1.5, -1.8, 2.6), (0, 3.4, 2.4), 38)
    elif q == "tuca":
        camera((-1.6, 3.3, 2.1), (-1.2, .3, 1.6), 26)
    else:
        camera((1.6, 3.3, 2.1), (1.2, .3, 1.6), 26)


def c_sorteio(t, t0):
    luz(True)
    multidao(0, -1.3, 180, t=t)
    l = falando(t)
    nome_t = next(x["ini"] for x in FALAS if x["cena"] == "sorteio" and x["texto"] == "O Tuca!") - t0
    mostra(PREF, 0, 3.4, .55, olha=0)
    PREF.pose(boca=boca_de("prefeito", t), bracos="frente" if t < nome_t else "cima")
    URNA.location = (.6 + .05 * math.sin(t * 25) * (t < nome_t), 2.8, .55 + .3 * (t < nome_t))
    if t > nome_t - .4:
        PAPEL.location = (0, 2.7, lerp(1.6, 2.8, ease((t - nome_t + .4) / .4)))
    ganhou = t > nome_t + .3
    mostra(TUCA, -1.2, .3, z=pulo(t % .55, 0, .55, .5) if ganhou else 0, olha=180)
    TUCA.pose(bracos="cima" if ganhou else "baixo", boca=boca_de("tuca", t) if ganhou else ("o" if t > nome_t - 1 else "sorriso"))
    mostra(LILI, 1.2, .3, olha=200 if ganhou else 180)
    LILI.pose(bracos="cima" if ganhou else "baixo", boca="aberta" if ganhou else "o")
    if ganhou:
        confete(t, nome_t + .3, -1.2, .5)
    if t < nome_t - .6:  # rufar de tambores: câmera aproxima do prefeito
        k = ease(t / max(.1, nome_t - .6))
        camera((lerp(3, 1.2, k), lerp(-4, -1.0, k), 2.6), (0, 3.4, 2.3), lerp(35, 45, k))
    else:
        camera((-1.5, 3.4, 2.3), (-1.2, .3, 1.8), 22)


def c_gabinete(t, t0):
    luz(True)
    l = falando(t)
    mostra(TUCA, GX, 3.0, z=.55, olha=0)
    TUCA.pose(boca=boca_de("tuca", t), coroa=True, bracos="cima" if l and "Sorvete" in l["texto"] else "baixo")
    mostra(LILI, GX + 2.4, 1.2, olha=-60)
    LILI.pose(boca=boca_de("lili", t))
    if l and l["quem"] == "lili":
        camera((GX + 1.0, -2.6, 2.0), (GX + 2.4, 1.2, 1.7), 42)
    elif t < 1.6:
        camera((GX, -6, 2.6), (GX, 2.5, 2.0), 30)
    else:
        camera((GX - .4, -2.2, 2.2), (GX, 3.0, 2.3), 40)


def c_sorveteria(t, t0):
    luz(True)
    l = falando(t)
    exp_t = next(x["fim"] for x in FALAS if "explodir" in x["texto"]) - t0
    for i, b in enumerate(NPCS):  # fila
        mostra(b, SX + 1.8 - i * 1.15, 1.4, olha=90 if t < exp_t else 180, z=pulo((t + i * .2) % .6, 0, .6, .3) if t > exp_t else 0)
        b.pose(bracos="cima" if t > exp_t else "baixo", boca="aberta" if t > exp_t else "sorriso")
    mostra(TUCA, SX - 2.5, -1.2, olha=0 if l and l["quem"] == "tuca" else 60)
    TUCA.pose(boca=boca_de("tuca", t) if t < exp_t + .2 else "o", coroa=True)
    mostra(LILI, SX - 4.0, -1.2, olha=-30 if l and l["quem"] == "lili" else 60)
    LILI.pose(boca=boca_de("lili", t), bracos="cima" if l and "fila" in l["texto"] else "baixo")
    treme = .06 * math.sin(t * 40) if exp_t - 2 < t < exp_t + .5 else 0
    MAQ.location = (SX + 2.2 + treme, 2.6, 0)
    MAQ.scale = (1, 1, 1 + (.15 * math.sin(t * 20) if exp_t - 2 < t < exp_t + .5 else 0))
    if t > exp_t + .5:
        tt = t - exp_t - .5
        for o, vx, vy, vz, st in BOLAS:
            k = tt - st
            if k < 0:
                continue
            z = 1.2 + vz * k - 6 * k * k
            if z < .15:  # caiu no chão e fica
                kk = (vz + math.sqrt(vz * vz + 4 * 6 * 1.05)) / 12
                o.location = (SX + 2.2 + vx * kk * .7, 2.6 + vy * kk * .7 - 1, .0)
            else:
                o.location = (SX + 2.2 + vx * k * .7, 2.6 + vy * k * .7 - 1, z)
    if l and l["quem"] == "lili" and t < exp_t:
        camera((SX - 3.0, -5.0, 2.0), (SX - 4.0, -1.2, 1.6), 40)
    elif l and l["quem"] == "tuca":
        camera((SX - 2.0, -5.0, 2.0), (SX - 2.5, -1.2, 1.6), 40)
    elif t > exp_t and not l:
        camera((SX - 1, -9, 3.8), (SX + .5, 2.5, 1.5), 28)
    elif l and l["quem"] == "lili":
        camera((SX - 3.0, -5.0, 2.0), (SX - 4.0, -1.2, 1.6), 40)
    else:
        camera((SX - 2, -10, 3.2), (SX, 2.5, 1.8), 30)


def c_limpeza(t, t0):
    luz(True)
    dur = CENAS["limpeza"][1] - CENAS["limpeza"][0]
    limpo = ease((t - 1.0) / (dur - 2.0))
    # sorvetes no chão somem aos poucos
    for j, (o, vx, vy, vz, st) in enumerate(BOLAS):
        if j / len(BOLAS) < limpo:
            continue
        kk = (vz + math.sqrt(vz * vz + 4 * 6 * 1.05)) / 12
        o.location = (SX + 2.2 + vx * kk * .7, 2.6 + vy * kk * .7 - 1, 0)
    for i, b in enumerate(NPCS[:6]):
        x = SX - 3 + i * 1.4 + .3 * math.sin(t * 3 + i)
        mostra(b, x, 1.6 - (i % 2) * 1.5, olha=(i * 40) % 360)
        b.pose(bracos="frente", boca="sorriso", perna=math.sin(t * 6 + i) * .4)
    l = falando(t)
    mostra(TUCA, SX - 1.5 + .4 * math.sin(t * 3), -1.6, olha=0 if l and l["quem"] == "tuca" else 30)
    TUCA.pose(boca=boca_de("tuca", t), bracos="frente", coroa=True)
    mostra(LILI, SX + 1.5 + .4 * math.sin(t * 3 + 1), -1.6, olha=0 if l and l["quem"] == "lili" else -30)
    LILI.pose(boca=boca_de("lili", t), bracos="frente")
    for o, b in zip(RODOS, (TUCA, LILI, NPCS[0])):
        p = b.raiz.location
        o.location = (p.x, p.y - .55, 0)
        o.rotation_euler = (math.radians(-25), 0, 0)
    if l and l["quem"] == "tuca":
        camera((SX - 1.5, -5.6, 2.0), (SX - 1.5, -1.6, 1.6), 40)
    elif l and l["quem"] == "lili":
        camera((SX + 1.5, -5.6, 2.0), (SX + 1.5, -1.6, 1.6), 40)
    else:
        camera((SX + lerp(-3, 3, t / dur), -9.5, 3.5), (SX, 1.5, 1.2), 30)


def c_fim(t, t0):
    luz(False)
    l = falando(t)
    mostra(PREF, 1.8, -1.0, olha=25 if l and l["quem"] == "prefeito" else -40)
    PREF.pose(boca=boca_de("prefeito", t))
    ultima = l and "inscreve" in l["texto"].lower()
    mostra(TUCA, 0, -1.4, olha=0 if (not l or l["quem"] == "tuca") else 60)
    TUCA.pose(boca=boca_de("tuca", t), coroa=True, bracos="aceno" if ultima else "baixo", perna=t)
    mostra(LILI, -1.6, -1.2, olha=20 if not l or l["quem"] == "lili" else 50)
    LILI.pose(boca=boca_de("lili", t))
    if l and l["quem"] == "prefeito":
        camera((3.6, -5.0, 2.6), (1.8, -1.0, 2.2), 40)
    elif l and l["quem"] == "lili":
        camera((-1.4, -5.0, 2.0), (-1.6, -1.2, 1.6), 40)
    elif l and l["quem"] == "tuca":
        camera((0, -4.8, 2.0), (0, -1.4, 1.6), 38)
    else:
        camera((0, -8.5, 2.6), (0, 1.0, 2.0), 30)


FUNCS = {"praca": c_praca, "sorteio": c_sorteio, "gabinete": c_gabinete, "sorveteria": c_sorveteria,
         "limpeza": c_limpeza, "fim": c_fim}


def monta(t):
    esconde_tudo()
    URNA.location = (1.2, 3.2, .55)
    MAQ.scale = (1, 1, 1)
    for nome, (a, b) in CENAS.items():
        if a <= t < b or (nome == "fim" and t >= a):
            FUNCS[nome](t - a, a)
            return nome


def pos_tela(t):
    l = falando(t)
    if not l:
        return None
    b = QUEM[l["quem"]]
    bpy.context.view_layer.update()
    co = world_to_camera_view(sc, CAM, b.cabeca_mundo())
    return [round(co.x, 4), round(1 - co.y, 4), round(co.z, 3)]


def render(path):
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "q"), exist_ok=True)
    if sys.argv[1] == "teste":
        for x in sys.argv[2:]:
            monta(float(x))
            render(os.path.join(OUT, f"t_{x}.png"))
    else:
        total = TEMPO["total"]
        nf = int(math.ceil(total * FPS3D))
        pj = os.path.join(OUT, "pos.json")
        pos = json.load(open(pj)) if os.path.exists(pj) else {}
        for f in range(nf):
            p = os.path.join(OUT, "q", f"{f:04d}.png")
            t = f / FPS3D
            monta(t)
            pos[str(f)] = pos_tela(t)
            if not os.path.exists(p):
                render(p)
            if f % 10 == 0:
                json.dump(pos, open(pj, "w"))
        json.dump(pos, open(pj, "w"))
        open(os.path.join(OUT, "fim.txt"), "w").write("ok")

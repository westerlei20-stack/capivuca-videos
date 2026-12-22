# Short 9 — DESEJOS DE ANO NOVO
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
FIM = I(5) - .1
SFX = [("ding", .4), ("pop", I(1) + .5), ("pop", I(2) + .5), ("pop", I(3) + .5), ("whoosh", I(4)), ("fanfarra", FIM), ("ding", FIM + .8)]
POS = {"lili": (-1.5, -1.0), "tuca": (0.1, -1.2), "prefeito": (1.8, -.8)}
# sonhos acima da cabeça
bici = vazio("bici")
for sx in (-.45, .45):
    caixa("roda_b", (.1, .55, .55), M.PRETO, bici, (0, sx, -.27), bevel=.12)
    caixa("cubo_b", (.12, .22, .22), M.M("cubo", (200, 200, 210)), bici, (0, sx, -.11), bevel=.03)
caixa("quadro_b", (.12, .9, .14), M.M("bici", (240, 80, 160)), bici, (0, 0, .2))
q = caixa("quadro_d", (.12, .6, .12), M.M("bici", (240, 80, 160)), bici, (0, -.05, .02))
q.rotation_euler = (math.radians(-35), 0, 0)
caixa("banco_b", (.15, .25, .07), M.PRETO, bici, (0, .2, .45))
caixa("guidao", (.4, .06, .06), M.PRETO, bici, (0, -.4, .5))
torre = vazio("torre")
caixa("cone_s", (.24, .24, .4), M.M("casq", (220, 160, 80)), torre)
for k in range(7):
    caixa("bola_s", (.36, .36, .26), M.SORV_CORES[k % 4], torre, (0, 0, .4 + k * .24), bevel=.1)
cor = vazio("coracao")
VERM = M.M("coracao", (230, 40, 70), emis=.5)
for y, linha in enumerate(["01100110", "11111111", "11111111", "01111110", "00111100", "00011000"]):
    for x, ch in enumerate(linha):
        if ch == "1":
            caixa("pix", (.12, .12, .12), VERM, cor, (x * .12 - .42, 0, -y * .12), bevel=0)
BALAO = [caixa("balao_s", (1.2, .1, 1.1), M.M("balao_s", (255, 255, 255), emis=.3), bevel=.3) for _ in range(3)]
SONHOS = [("lili", bici, 1, (0, 0, .25)), ("tuca", torre, 2, (0, 0, -.4)), ("prefeito", cor, 3, (0, 0, .35))]
rs = random.Random(2)
ESTRELAS = [caixa("estrela_c", (.14, .14, .14), M.M("estr", (255, 240, 180), emis=6), None, (rs.uniform(-6, 6), 12, rs.uniform(4, 11)), bevel=0)
            for _ in range(40)]
FOG = [(caixa("faisca9", (.3, .3, .3), M.M("f9_" + str(k % 4), [(255, 70, 90), (70, 170, 255), (255, 220, 60), (120, 255, 140)][k % 4], emis=8), bevel=0),
        rs.uniform(0, 2 * math.pi), rs.uniform(-1, 1), k // 18) for k in range(54)]


def cena(t):
    M.luz(False)
    M.ceu((90, 80, 150), .55)
    M.sol_d.energy = 1.6
    for k, o in enumerate(ESTRELAS):
        o.hide_render = int(t * 4 + k) % 7 == 0
    for nome, b in (("lili", LILI), ("tuca", TUCA), ("prefeito", PREF)):
        x, y = POS[nome]
        fim = t > FIM
        mostra(b, x, y, olha={"lili": 15, "tuca": 0, "prefeito": -15}[nome], z=pulo((t - FIM) % .7, 0, .5, .4) if fim else 0)
        b.pose(bracos="cima" if fim else ("frente" if falando(t) and falando(t)["quem"] == nome else "baixo"), boca=boca_de(nome, t) if not fim else "aberta",
               perna=t)
    X.poe_cao(.9, -2.0, olha=-10, t=t, z=pulo(t % .6, 0, .3, .2) if t > FIM else 0)
    for j, (nome, obj, i, off) in enumerate(SONHOS):
        x, y = POS[nome]
        k = ease((t - I(i)) / .5) if t > I(i) else 0
        some = t > I(4) - .3
        if k <= 0 or some:
            obj.location = (0, 0, -50)
            BALAO[j].location = (0, 0, -50)
            continue
        h = 3.6 + .08 * math.sin(t * 3 + j)
        BALAO[j].location = (x, y + .2, h)
        BALAO[j].scale = (k, 1, k)
        obj.location = (x + off[0], y - .05 + off[1], h + off[2])
        obj.scale = (k * (1.3 if nome == "tuca" else .9),) * 3
        obj.rotation_euler = (0, 0, math.radians(90) if nome == "lili" else 0)
    for o, a, b, n in FOG:
        tt = t - FIM - n * .5
        if 0 < tt < 1.6:
            r = 2.4 * (1 - (1 - min(1, tt / .8)) ** 2)
            cx = [-1.5, 1.8, .2][n]
            o.location = (cx + math.cos(a) * math.sqrt(1 - b * b) * r, 9, 7 + b * r - tt * tt * .6)
        else:
            o.location = (0, 0, -50)
    l = falando(t)
    if I(4) - .3 < t < FIM:
        k = ease((t - I(4) + .3) / 2.5)
        camera((.1, -8.0, lerp(2.2, 1.6, k)), (.1, 4, lerp(2.6, 6.5, k)), 30)
    elif t > FIM:
        camera((.1, -9.6, 2.2), (.1, 0, 3.0), 30)
    else:
        camera((.1, -9.6, 2.6), (.1, -1, 2.4), 30)

# Short 21 — RICO vs POBRE na virada do Ano Novo (foguete de ouro x estrelinha)
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 14.0
SOBE = I(4) + .3
PUF = I(4) + 2.0
JUNTA = I(6) + .3
FOGOS = I(7) + .2
SFX = [("fanfarra", .4), ("ding", I(1) + .8), ("pop", I(2) + .5), ("ding", I(3)), ("ding", I(3) + .55), ("ding", I(3) + 1.1),
       ("whoosh", SOBE), ("splat", PUF), ("boing", I(5) + .2), ("ding", JUNTA + .8),
       ("whoosh", FOGOS), ("pop", FOGOS + .8), ("pop", FOGOS + 1.2), ("pop", FOGOS + 1.7), ("fanfarra", I(8))]

OURO = M.M("ouro21", (255, 205, 50), rough=.15, metal=.3, emis=.4)
FOG = vazio("foguete21", loc=(OX - 1.9, OY + .2, 0))
caixa("fog_corpo", (.7, .7, 2.4), OURO, FOG, (0, 0, .4))
caixa("fog_ponta", (.45, .45, .5), M.M("fog_ponta", (230, 40, 40)), FOG, (0, 0, 2.8), bevel=.1)
caixa("fog_ponta2", (.2, .2, .3), M.M("fog_ponta", (230, 40, 40)), FOG, (0, 0, 3.3), bevel=.05)
for sx, sy in ((-1, 0), (1, 0), (0, 1)):
    caixa("fog_asa", (.25 if sx else .7, .7 if sx else .25, .7), M.M("fog_ponta", (230, 40, 40)), FOG, (sx * .45, sy * .45, .4), bevel=.03)
placa_fog = M.placa("$", (0, -.37, 1.5), .55, (150, 100, 0), pai=FOG)
FOGO_M = M.M("fogo21", (255, 140, 20), emis=6)
CHAMA = caixa("chama21", (.4, .4, .5), FOGO_M, None, (0, 0, -50), bevel=.1)
FUMACA = [caixa("fumaca21", (1, 1, 1), M.M("fumaca21", (170, 170, 180), rough=.9, emis=.25), None, (0, 0, -50), bevel=.2) for _ in range(7)]
rr = random.Random(4)
FUM_P = [(rr.uniform(-1.0, 1.0), rr.uniform(-.5, .5), rr.uniform(.2, 1.6), rr.uniform(.9, 1.5)) for _ in FUMACA]
FAISCA = M.M("faisca21", (255, 245, 170), emis=8)
ESTRELAS = [caixa("estrelinha21", (.12, .12, .12), FAISCA, None, (0, 0, -50), bevel=0) for _ in range(4)]
CABO = [caixa("cabo21", (.04, .04, .45), M.M("cabo21", (160, 160, 170)), None, (0, 0, -50), bevel=0) for _ in range(4)]
CORES = [(255, 82, 82), (255, 214, 0), (64, 196, 255), (105, 240, 174), (234, 128, 252)]
BURST = []
for c in range(4):
    cx, cz, t0 = [(OX - 2.3, 7.5, 0), (OX + 2.1, 9.0, .5), (OX, 10.0, 1.0), (OX + 1.4, 7.0, 1.6)][c]
    m = M.M("fogos21_" + str(c), CORES[c], emis=9)
    for k in range(16):
        a = k * 2 * math.pi / 16
        o = caixa("fogos21", (.22, .22, .22), m, None, (0, 0, -50), bevel=0)
        BURST.append((o, cx, cz, t0, a))
caixa("banco21", (1.6, .6, .5), M.M("banco21", (120, 80, 45)), None, (OX + 2.6, OY + 1.6, 0))
for tx in (-4.6, 4.6):
    caixa("tronco", (.5, .5, 1.6), M.M("tronco", (120, 80, 45)), None, (OX + tx, OY + 3.5, 0))
    caixa("copa", (1.8, 1.8, 1.6), M.M("copa", (60, 160, 60)), None, (OX + tx, OY + 3.5, 1.5))


def estrelinha(k, b, t, lado=.45):
    M.bpy.context.view_layer.update()
    p = b.raiz.location
    ang = b.raiz.rotation_euler[2]
    x = p.x + math.cos(ang) * lado + math.sin(ang) * .5
    y = p.y + math.sin(ang) * lado - math.cos(ang) * .5
    CABO[k].location = (x, y, 1.05 * b.raiz.scale[0])
    s = 1 + .5 * math.sin(t * 37 + k)
    ESTRELAS[k].location = (x, y, 1.5 * b.raiz.scale[0])
    ESTRELAS[k].scale = (s, s, s)


def cena(t):
    M.luz(False)
    M.ceu((20, 25, 70), .4)
    M.sol_d.energy, M.sol_d.color = 1.2, (.6, .65, 1.0)
    for o in ESTRELAS + CABO:
        o.location = (0, 0, -50)
    # Prefeito (rico) com o foguete; Tuca (pobre) com a estrelinha
    junto = ease((t - JUNTA) / 1.2)
    mostra(PREF, lerp(OX - .9, OX - .5, junto), OY - .3, olha=lerp(-20, 15, junto) if t < SOBE or t > PUF + .4 else -60)
    PREF.pose(bracos="cima" if I(1) < t < E(1) or t > FOGOS else ("frente" if t > JUNTA + 1 else "baixo"),
              boca="aberta" if PUF < t < I(5) else boca_de("prefeito", t))
    mostra(TUCA, lerp(OX + 1.6, OX + .9, junto), OY - .3, olha=lerp(15, -10, junto))
    TUCA.pose(bracos="frente" if t < FOGOS else "cima", boca=boca_de("tuca", t))
    estrelinha(0, TUCA, t)
    if t > JUNTA + .9:
        estrelinha(1, PREF, t)
    mostra(LILI, OX + 2.6, OY + .4, olha=-25)
    LILI.pose(bracos="cima" if t > FOGOS else "frente", boca=boca_de("lili", t))
    estrelinha(2, LILI, t)
    # foguete: sobe tremendo um pouquinho e faz puf
    if t < SOBE:
        FOG.location, FOG.rotation_euler = (OX - 1.9, OY + .2, 0), (0, 0, 0)
        CHAMA.location = (0, 0, -50)
    elif t < PUF:
        k = (t - SOBE) / (PUF - SOBE)
        FOG.location = (OX - 1.9 + .06 * math.sin(t * 50), OY + .2, 1.6 * ease(k))
        FOG.rotation_euler = (0, math.sin(t * 20) * .08, 0)
        CHAMA.location = (OX - 1.9, OY + .2, 1.6 * ease(k) + .05)
        CHAMA.scale = (1, 1, 1 + .4 * math.sin(t * 60))
    else:
        k = ease((t - PUF) / .7)
        FOG.location = (OX - 1.9 + .6 * k, OY + .2, lerp(1.6, .35, k))
        FOG.rotation_euler = (0, math.radians(80 * k), 0)
        CHAMA.location = (0, 0, -50)
    for (dx, dy, dz, s), o in zip(FUM_P, FUMACA):
        tt = t - PUF
        if 0 < tt < 3.5:
            g = s * min(1, tt / .4) * (1 - max(0, tt - 2.5))
            o.location = (OX - 1.9 + dx * (1 + tt * .3), OY + .2 + dy, 1.4 + dz + tt * .25)
            o.scale = (max(.01, g),) * 3
        else:
            o.location = (0, 0, -50)
    # fogos coloridos no céu
    for o, cx, cz, t0, a in BURST:
        tt = t - FOGOS - t0
        if tt > 2.9:
            tt = (tt % 2.9) - .3
        if 0 < tt < 2.6:
            r = 2.6 * (1 - math.exp(-tt * 2.2))
            o.location = (cx + math.cos(a) * r, OY + 4, cz + math.sin(a) * r - .5 * tt * tt)
            s = max(.01, 1 - tt / 2.6)
            o.scale = (s, s, s)
        elif -.8 < tt <= 0:
            o.location = (cx, OY + 4, cz - 8 * (-tt))
            o.scale = (.6, .6, .6)
        else:
            o.location = (0, 0, -50)
    if t > I(8):
        M.confete(t, I(8), OX + .6, OY - .6)
    X.poe_cao(OX + .3, OY - 1.4, olha=-10, t=t)
    if t > FOGOS + .4:
        estrelinha(3, LILI, t, lado=-.45)
    l = falando(t)
    if t < I(1):
        k = ease(t / 2.5)
        camera((OX, OY - 13 + 2 * k, 3.4), (OX + .2, OY, 1.6), 28)
    elif l and l["quem"] == "prefeito" and t < SOBE:
        camera((OX - 1.3, OY - 7.0, 2.2), (OX - 1.4, OY, 1.8), 32)
    elif I(2) - .2 < t < I(3):
        camera((OX + 1.4, OY - 6.4, 2.0), (OX + 1.5, OY - .3, 1.4), 32)
    elif SOBE - .3 < t < I(5) + .6:
        camera((OX - 1.2, OY - 10.0, 2.6), (OX - 1.5, OY, 2.2), 28)
    elif t > FOGOS - .3:
        k = ease((t - FOGOS + .3) / 1.0)
        camera((OX, OY - 12.5, 2.0), (OX, OY + 2, lerp(2.0, 5.5, k)), 26)
    else:
        camera((OX + .2, OY - 10.5, 3.0), (OX + .3, OY, 1.5), 28)

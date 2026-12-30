# Short 22 — NOOB vs PRO no ESCORREGADOR GIGANTE (pro cai certinho; noob voa e cai de cabeça na piscina do Biscoito)
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 24.0
TOPO = 4.0
AX, AZ = OX - 1.5, TOPO          # começo da rampa
BX, BZ = OX + 2.5, .7            # fim da rampa
ANG = math.atan2(AZ - BZ, BX - AX)
LEN = math.hypot(BX - AX, AZ - BZ)
P1 = (OX + 3.9, OY)               # piscina da Lili
P2 = (OX + 6.6, OY - .4)          # piscina do Biscoito
LS = I(2) + .2                    # Lili desce
LV = LS + 1.5                     # Lili sai da rampa
LC = LV + .6                      # Lili cai na piscina
TS = I(4) + .2                    # Tuca desce (de costas)
TV = TS + 1.3                     # Tuca sai da rampa e voa
TC = I(6) + .15                   # Tibum!
SAI = I(8) + .1                   # Tuca sai da piscina
SFX = [("whoosh", .3), ("boing", .9), ("ding", I(1) + .4), ("whoosh", LS), ("pop", LC), ("ding", LC + .3),
       ("whoosh", TS), ("boing", TV), ("whoosh", TV + 1.2), ("whoosh", TV + 2.6), ("splat", TC), ("pop", TC + .1),
       ("boing", SAI), ("fanfarra", I(9))]

# torre com plataforma, escada e rampa
MAD = M.M("torre22", (240, 80, 70))
caixa("plat22", (2.4, 2.2, .25), M.M("plat22", (255, 210, 60)), None, (OX - 2.7, OY, TOPO - .25))
for sx in (-1, 1):
    for sy in (-1, 1):
        caixa("poste22", (.25, .25, TOPO - .25), MAD, None, (OX - 2.7 + sx * 1.0, OY + sy * .9, 0), bevel=.02)
for k in range(1, 8):
    caixa("degrau22", (.8, .12, .1), M.M("degrau22", (255, 255, 255)), None, (OX - 3.95, OY - .2, k * .5), bevel=0)
for sx in (-1, 1):
    caixa("grade22", (.1, .1, TOPO), M.M("degrau22", (255, 255, 255)), None, (OX - 3.95, OY - .2 + sx * .4, 0), bevel=0)
RAMPA = vazio("rampa22", loc=(AX, OY, AZ))
RAMPA.rotation_euler = (0, ANG, 0)
caixa("rampa22_f", (LEN, 1.3, .14), M.M("rampa22", (64, 180, 255), rough=.15), RAMPA, (0, 0, 0), o=(LEN / 2, 0, -.14), bevel=.02)
for sy in (-1, 1):
    caixa("rampa22_b", (LEN, .1, .35), M.M("borda22", (30, 110, 220)), RAMPA, (0, 0, 0), o=(LEN / 2, sy * .66, -.14), bevel=0)
# piscinas de bolinhas
CORES = [M.M("bola22_" + str(i), c, rough=.3) for i, c in enumerate([(255, 82, 82), (255, 214, 0), (64, 196, 255), (105, 240, 174), (234, 128, 252)])]
rr = random.Random(22)
for (px, py), cor in ((P1, (255, 255, 255)), (P2, (255, 160, 200))):
    PM = M.M("pisc22" + str(px), cor)
    for sx in (-1, 1):
        caixa("pisc22_l", (.2, 2.2, .8), PM, None, (px + sx * 1.0, py, 0), bevel=.03)
        caixa("pisc22_f", (2.2, .2, .8), PM, None, (px, py + sx * 1.0, 0), bevel=.03)
    for _ in range(26):
        caixa("bolinha22", (.26, .26, .26), rr.choice(CORES), None,
              (px + rr.uniform(-.8, .8), py + rr.uniform(-.8, .8), rr.uniform(.35, .62)), bevel=.1)
# bolinhas que espirram
ESP = [(caixa("esp22", (.24, .24, .24), CORES[k % 5], None, (0, 0, -50), bevel=.1),
        rr.uniform(0, 2 * math.pi), rr.uniform(1.0, 2.2), rr.uniform(3.0, 5.0)) for k in range(18)]
caixa("placa22_poste", (.15, .15, 2.4), MAD, None, (OX - 5.0, OY + 1.5, 0), bevel=0)
PLACA = caixa("placa22", (1.9, .12, .8), M.M("placa22", (255, 255, 255)), None, (OX - 5.0, OY + 1.5, 2.2), bevel=.02)
M.placa("NOOB vs PRO", (0, -.08, .4), .26, (220, 40, 40), pai=PLACA)
for tx in (-7.5, 9.5):
    caixa("tronco", (.5, .5, 1.6), M.M("tronco", (120, 80, 45)), None, (OX + tx, OY + 3.5, 0))
    caixa("copa", (1.8, 1.8, 1.6), M.M("copa", (60, 160, 60)), None, (OX + tx, OY + 3.5, 1.5))


def na_rampa(k):
    x = lerp(AX + .2, BX, k)
    return x, AZ - (x - AX) * math.tan(ANG) + .02


def espirra(t, t0, px, py):
    tt = t - t0
    on = 0 < tt < 1.4
    for o, a, r, v in ESP:
        if on:
            o.location = (px + math.cos(a) * r * tt, py + math.sin(a) * r * tt * .5, .6 + v * tt - 5 * tt * tt)
            if o.location.z < .3:
                o.location = (0, 0, -50)
        else:
            o.location = (0, 0, -50)


def cena(t):
    M.luz(True)
    # LILI (pro)
    if t < LS:
        mostra(LILI, OX - 2.3, OY - .3, z=TOPO, olha=0 if t < I(1) - .3 else 60)
        LILI.pose(bracos="cima" if I(1) < t < E(1) else "aceno" if t < I(1) else "baixo", perna=t, boca=boca_de("lili", t))
    elif t < LV:
        x, z = na_rampa(ease((t - LS) / (LV - LS)) * .4 + (t - LS) / (LV - LS) * .6)
        mostra(LILI, x, OY, z=z, olha=90, tilt=0)
        LILI.pose(bracos="cima", boca="aberta")
    elif t < LC:
        k = (t - LV) / (LC - LV)
        mostra(LILI, lerp(BX, P1[0], k), lerp(OY, P1[1], k), z=lerp(BZ, .1, k) + pulo(t, LV, LC - LV, .9), olha=90)
        LILI.pose(bracos="cima", boca="aberta")
    elif t < I(7) - .3:
        mostra(LILI, P1[0], P1[1] - .2, z=.15 + .05 * math.sin(t * 6), olha=-10)
        LILI.pose(bracos="cima" if t < LC + 2 else "baixo", boca=boca_de("lili", t))
    else:  # vai até a piscina do Tuca
        k = ease((t - I(7) + .3) / 1.2)
        mostra(LILI, lerp(P1[0], P2[0] - 1.6, k), lerp(P1[1] - .2, P2[1] - 1.5, k), z=pulo(t, I(7) - .3, .6, .9), olha=lerp(-10, 40, k))
        LILI.pose(bracos="cima" if t > I(9) else "frente", boca=boca_de("lili", t))
    # TUCA (noob)
    if t < TS:
        sobe = ease((t - (I(3) - 1.2)) / .8)
        mostra(TUCA, lerp(OX - 3.1, OX - 2.2, sobe), OY + .4, z=TOPO, olha=-20 if t < I(3) else 0)
        TUCA.pose(bracos="cima" if t < 2.2 else ("frente" if I(3) < t < E(3) else "baixo"), boca=boca_de("tuca", t))
    elif t < TV:
        kk = (t - TS) / (TV - TS)
        x, z = na_rampa(kk * kk)
        mostra(TUCA, x, OY, z=z, olha=-90 + 200 * kk)
        TUCA.pose(bracos="frente", boca="o")
    elif t < TC:
        k = (t - TV) / (TC - TV)
        z = lerp(BZ, 1.7, k) + pulo(t, TV, TC - TV, 4.5)
        mostra(TUCA, lerp(BX, P2[0], k), lerp(OY, P2[1], k), z=z, olha=110 + 900 * k, tilt=lerp(0, 180, ease(k * 1.3 - .3)))
        TUCA.pose(bracos="cima", boca="aberta" if int(t * 4) % 2 else boca_de("tuca", t))
    elif t < SAI:  # de cabeça na piscina: só as pernas para fora
        mostra(TUCA, P2[0] + .06 * math.sin(t * 9), P2[1], z=1.75, olha=0, tilt=180)
        TUCA.pose(perna=math.sin(t * 10) * .8, bracos="baixo")
    else:
        mostra(TUCA, P2[0], P2[1], z=.15 + pulo(t, SAI, .7, 1.2), olha=-15)
        TUCA.pose(bracos="cima", boca=boca_de("tuca", t))
    if TC - .05 < t:
        espirra(t, TC, P2[0], P2[1])
    elif LC - .05 < t < LC + 1.5:
        espirra(t, LC, P1[0], P1[1])
    else:
        espirra(t, -9, 0, 0)
    # Biscoito ao lado da piscina dele
    pulinho = pulo(t, TC + .2, .5, .6) + pulo(t, TC + .8, .5, .6)
    X.poe_cao(P2[0] + 1.7, P2[1] - 1.2, z=pulinho, olha=-40 if t < TC else -80, t=t)
    if t > I(9):
        M.confete(t, I(9), OX + 4.5, OY - .5)
    # câmera
    l = falando(t)
    if t < I(1):
        k = ease(t / 3.0)
        camera((lerp(OX - 1.8, OX + .6, k), lerp(OY - 7.5, OY - 13.5, k), lerp(5.4, 4.2, k)), (lerp(OX - 2.4, OX + .8, k), OY, lerp(4.6, 2.6, k)), 28)
    elif t < LS - .2 and l and l["quem"] == "lili":
        camera((OX - 1.4, OY - 6.5, 5.6), (OX - 2.2, OY, 5.0), 32)
    elif LS - .2 <= t < LC + 1.6:
        camera((OX + 1.4, OY - 12.5, 3.4), (OX + 1.6, OY, 2.0), 30)
    elif I(3) - .3 < t < TS:
        camera((OX - 1.4, OY - 6.5, 5.6), (OX - 2.2, OY + .3, 5.0), 32)
    elif TS <= t < TC + 1.2:
        M.bpy.context.view_layer.update()
        p = TUCA.raiz.location
        camera((OX + 2.6, OY - 15, 3.8), (lerp(OX + 2.0, p.x, .6), OY, max(2.0, lerp(2.2, p.z, .6))), 28)
    elif t < I(9):
        camera((P2[0] - .5, OY - 9.5, 3.0), (P2[0] - .6, OY - .6, 1.4), 30)
    else:
        camera((OX + 3.6, OY - 12.5, 3.2), (OX + 4.0, OY, 1.8), 28)

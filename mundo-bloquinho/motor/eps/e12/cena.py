# Episódio 12 — CADÊ O BISCOITO?
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, SX, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, cena_de, pulo, PRETO
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
SACODE = I(8) + .3
ACHA = I(9) - .2
PLACA = I(11) + 1.8
SFX = [("ding", .4), ("whoosh", I(2) + .5), ("whoosh", I(3)), ("whoosh", I(5)), ("boing", I(6) + .3), ("ding", I(7) + .3),
       ("boing", SACODE), ("boing", SACODE + .7), ("fanfarra", ACHA + .3), ("pop", PLACA), ("fanfarra", PLACA + .3)]
PX, PY = 3.0, .2  # caixa de presente (a casinha)
VERM = M.M("papel12", (220, 35, 50), rough=.4)
FITA = M.M("fita12", (255, 210, 40), rough=.3, emis=.1)
cx = vazio("caixa12", loc=(PX, PY, 0))
for nome, s, p in (("cx_f", (2.0, .12, 1.6), (0, -.94, 0)), ("cx_t", (2.0, .12, 1.6), (0, .94, 0)), ("cx_e", (.12, 2.0, 1.6), (-.94, 0, 0)),
                   ("cx_d", (.12, 2.0, 1.6), (.94, 0, 0)), ("cx_b", (2.0, 2.0, .1), (0, 0, 0))):
    caixa(nome, s, VERM, cx, p)
caixa("cx_fita", (.3, .14, 1.62), FITA, cx, (0, -.95, 0), bevel=0)
PLACA_O = vazio("placa_bisc", loc=(0, 0, -50))
caixa("placa_fundo", (1.7, .06, .4), M.M("placa12", (255, 240, 200)), PLACA_O, (0, 0, 0), bevel=.03)
M.placa("BISCOITO", (0, -.05, .2), .3, (40, 60, 160), pai=PLACA_O)
ZZ = [caixa("zz", (.16, .04, .16), M.M("zz", (255, 255, 255), emis=.6), bevel=0) for _ in range(3)]
VELHA = [caixa("velha_copa", (.5, .46, .42), PRETO), caixa("velha_aba", (.68, .64, .05), PRETO)]


def cena(t):
    M.luz(True)
    c, tc = cena_de(t)
    for o in ZZ + VELHA:
        o.location = (0, 0, -50)
    PLACA_O.location = (0, 0, -50)
    cx.location = (PX, PY, 0)
    cx.rotation_euler = (0, 0, 0)
    # Biscoito dentro da caixa (escondido até sacudir)
    sac = pulo(t, SACODE, .4, .2) + pulo(t, SACODE + .7, .4, .2)
    cx.location = (PX, PY, sac)
    if t < ACHA:
        X.poe_cao(PX, PY + .2, z=.1 + sac, olha=0, t=t, feliz=False)
        for j, z in enumerate(ZZ):  # zzz saindo da caixa
            tt = (t * .8 + j * .33) % 1
            z.location = (PX + .3 + tt * .6, PY - .2, 1.7 + tt * 1.0) if c == "caixa" else (0, 0, -50)
    else:
        k = ease((t - ACHA) / .6)
        X.poe_cao(PX, PY + .2 - .3 * k, z=lerp(.1, 1.0, k), olha=0, t=t)
    if t > PLACA:
        k = ease((t - PLACA) / .5)
        PLACA_O.location = (PX, PY - 1.03, lerp(-.5, 1.0, k))
    if c == "busca":
        mostra(LILI, -1.0, -.6, olha=(t * 50) % 120 - 60)
        LILI.pose(bracos="frente" if I(1) < t < E(1) else "baixo", boca=boca_de("lili", t))
        mostra(TUCA, .5, -.9, olha=-20)
        TUCA.pose(bracos="cima" if I(2) < t < E(2) else "baixo", boca=boca_de("tuca", t))
        mostra(PREF, -2.6, .6, olha=30)
        PREF.pose(boca="sorriso")
        if t < I(1):
            k = ease(t / 3.5)
            camera((PX - 3, -12, 5 - 2 * k), (0, 0, 1.2), 28)
        else:
            camera((-.2, -6.2, 2.0), (-.2, -.5, 1.4), 32)
        return
    if c == "sorv":
        k = ease(tc / 2.0)
        mostra(TUCA, lerp(SX - 5, SX - .5, k), lerp(-2, .8, k), olha=50 if k < 1 else (math.sin(t * 2) * 60))
        TUCA.pose(perna=math.sin(t * 9) if k < 1 else 0, bracos="anda" if k < 1 else "baixo", boca=boca_de("tuca", t))
        for i, b in enumerate(NPCS[:3]):
            mostra(b, SX + 1.5 + i * 1.1, 1.6 - (i % 2) * .4, olha=-20)
            b.pose(boca="sorriso")
        camera((SX + .5, -6.5, 2.4), (SX + .5, 1.6, 1.5), 30)
        return
    if c == "palco":  # atrás do palco: a cartola velha
        M.URNA.location = (0, 0, -50)
        VELHA[0].location = (-1.5, 5.0, .21)
        VELHA[1].location = (-1.5, 5.0, .025)
        mostra(PREF, -.4, 5.3, olha=-90 if t < I(6) else -40)
        PREF.pose(bracos="frente" if t > I(6) else "baixo", boca=boca_de("prefeito", t), perna=t)
        mostra(LILI, -3.4, 5.4, olha=90)
        LILI.pose(boca=boca_de("lili", t))
        camera((-1.3, -.4, 4.2), (-1.4, 5.3, 1.1), 28)
        return
    # a caixa de presente
    mostra(LILI, PX - 2.0, PY - 1.1, olha=60, z=pulo(t, ACHA + .3, .6, .4))
    LILI.pose(bracos="frente" if I(7) < t < E(7) else ("cima" if t > ACHA else "baixo"), boca="o" if SACODE < t < ACHA else boca_de("lili", t))
    mostra(TUCA, PX + 2.0, PY - 1.3, olha=-60)
    TUCA.pose(bracos="cima" if t > ACHA else "baixo", boca="o" if SACODE < t < ACHA else boca_de("tuca", t))
    mostra(PREF, PX + 3.4, PY - .3, olha=-70)
    PREF.pose(bracos="aceno" if I(11) < t < E(11) else "baixo", boca=boca_de("prefeito", t), perna=t)
    l = falando(t)
    if t < SACODE - .5:
        camera((PX - .5, -7.0, 2.0), (PX, PY, 1.0), 30)
    elif t < I(10):
        camera((PX, -4.8, 2.1), (PX, PY, 1.2), 32)
    elif l and l["quem"] == "prefeito":
        camera((PX + 2.8, -5.6, 2.4), (PX + 2.4, PY, 1.8), 32)
    else:
        camera((PX + .5, -8.5, 2.6), (PX + .5, PY, 1.3), 30)

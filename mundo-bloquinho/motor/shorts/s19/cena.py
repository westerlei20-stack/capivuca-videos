# Short 19 — NOOB vs PRO: atravessar o rio (ponte x trampolim)
import math
import motor as M
from motor import TUCA, LILI, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 14.0
B0, B1 = I(1) + .6, I(2) + 1.6          # blocos da ponte aparecem
LC0, LC1 = B1 + .1, E(2) + .3          # Lili atravessa
PULA = I(4) + .2
CAI = I(6) + .25
RES0, RES1 = I(8) + .2, E(8) + .4      # Biscoito nada até o Tuca e puxa
NP = 6
SFX = [("fanfarra", .4)] + [("pop", B0 + k * (B1 - B0) / NP) for k in range(NP)] + [
    ("ding", LC1), ("boing", I(3) + .4), ("boing", I(3) + 1.0), ("whoosh", PULA), ("splat", CAI), ("whoosh", RES0 + .3),
    ("ding", RES1), ("fanfarra", I(9) + .3)]

AGUA = caixa("rio19", (4.0, 40, .06), M.M("agua19", (40, 140, 255), rough=.08, emis=.35), None, (OX, OY, .0), bevel=0)
for sx in (-1, 1):
    caixa("margem19", (.25, 40, .12), M.M("areia19", (235, 210, 150)), None, (OX + sx * 2.1, OY, 0), bevel=0)
MAD = M.M("madeira19", (190, 130, 70))
PONTE = [caixa("ponte19", (4.4 / NP - .05, 1.3, .2), MAD, None, (0, 0, -50), bevel=.02) for _ in range(NP)]
PY = OY + 1.6                          # ponte atrás, trampolim na frente
TY = OY - .9
TRAMP = vazio("tramp19", loc=(OX - 3.2, TY, 0))
caixa("tramp_base", (1.3, 1.3, .25), M.M("tramp_pe", (60, 60, 70)), TRAMP, (0, 0, 0), bevel=.03)
LONA = caixa("tramp_lona", (1.15, 1.15, .06), M.M("tramp_lona", (255, 60, 90)), TRAMP, (0, 0, .25), bevel=0)
GOTAS = [caixa("gota19", (.18, .18, .18), M.M("espuma19", (230, 245, 255), emis=.6), None, (0, 0, -50), bevel=.05) for _ in range(10)]
PLACA = M.placa("DESAFIO DO RIO", (OX, OY + 6.5, 3.0), .5, (30, 80, 200))
caixa("placa19_fundo", (4.6, .1, 1.0), M.M("placa19", (255, 230, 120)), None, (OX, OY + 6.6, 2.55), bevel=.03)
for tx in (-4.5, 4.5):
    caixa("tronco", (.5, .5, 1.6), M.M("tronco", (120, 80, 45)), None, (OX + tx, OY + 4.5, 0))
    caixa("copa", (1.8, 1.8, 1.6), M.M("copa", (60, 160, 60)), None, (OX + tx, OY + 4.5, 1.5))


def cena(t):
    M.luz(True)
    # ponte: um bloco de cada vez
    for k, b in enumerate(PONTE):
        tk = B0 + k * (B1 - B0) / NP
        if t < tk:
            b.location = (0, 0, -50)
        else:
            q = ease((t - tk) / .3)
            b.location = (OX - 2.2 + (k + .5) * 4.4 / NP, PY, .12 + (1 - q) * 1.5)
    # Lili: constrói na margem esquerda, atravessa, comemora do outro lado
    if t < LC0:
        mostra(LILI, OX - 3.0, PY, olha=-90 if B0 < t < B1 else 0)
        LILI.pose(bracos="frente" if B0 - .4 < t < B1 else "baixo", boca=boca_de("lili", t))
    else:
        k = ease((t - LC0) / (LC1 - LC0))
        andando = 0 < k < 1
        mostra(LILI, lerp(OX - 3.0, OX + 3.0, k), PY, z=.3 if abs(lerp(-3, 3, k)) < 2.2 else 0, olha=-90 if andando else 0)
        LILI.pose(bracos="anda" if andando else ("frente" if I(7) < t < E(7) else ("cima" if t > I(9) else "baixo")),
                  perna=math.sin(t * 11) if andando else 0, boca="o" if CAI < t < I(7) else boca_de("lili", t))
    # Tuca: trampolim -> voo -> rio -> resgate
    if t < PULA:
        b = pulo((t - I(3)) % .6, 0, .6, .35) if t > I(3) + .2 else 0
        mostra(TUCA, OX - 3.2, TY, z=.3 + b, olha=0)
        TUCA.pose(bracos="cima" if t > I(3) + .2 else "baixo", boca=boca_de("tuca", t))
        LONA.location = (0, 0, .25 - (.12 if b < .05 and t > I(3) + .2 else 0))
    elif t < CAI:
        k = (t - PULA) / (CAI - PULA)
        mostra(TUCA, lerp(OX - 3.2, OX - .1, k), TY, z=.3 + 4 * 4.5 * k * (1 - k) - .8 * k, olha=-60, tilt=-20 * math.sin(k * 6))
        TUCA.pose(bracos="cima", boca="aberta" if I(5) < t < E(5) or t > E(5) else boca_de("tuca", t), perna=math.sin(t * 9))
    elif t < RES1:
        sob = .25 * math.sin(t * 6)
        afunda = -1.0 + .15 * sob if t < RES0 + .8 else -.9
        if t > RES0 + .8:
            k = ease((t - RES0 - .8) / (RES1 - RES0 - .8))
            x = lerp(OX - .1, OX + 2.9, k)
            z = lerp(-.9, 0, ease((k - .6) / .4))
        else:
            x, z = OX - .1, afunda
        mostra(TUCA, x, TY, z=z, olha=0)
        TUCA.pose(bracos="cima", boca="aberta" if t < RES0 else boca_de("tuca", t))
    else:
        mostra(TUCA, OX + 2.9, TY, olha=-20)
        TUCA.pose(bracos="cima" if t > I(9) else "frente", boca=boca_de("tuca", t))
    # respingos
    for n, g in enumerate(GOTAS):
        tt = t - CAI
        if 0 < tt < .9:
            a = n * 2 * math.pi / len(GOTAS)
            g.location = (OX - .1 + math.cos(a) * tt * 2.0, TY + math.sin(a) * tt * 1.2, max(0, .2 + 5 * tt - 7 * tt * tt))
        else:
            g.location = (0, 0, -50)
    # Biscoito: fica na margem direita, nada até o Tuca e volta
    if t < RES0:
        X.poe_cao(OX + 3.4, TY - .3, olha=-60, t=t)
    elif t < RES0 + .8:
        k = ease((t - RES0) / .8)
        X.poe_cao(lerp(OX + 3.4, OX + .6, k), TY - .3, z=-.35 * math.sin(k * math.pi / 2) + .05 * math.sin(t * 9), olha=90, t=t)
    elif t < RES1:
        k = ease((t - RES0 - .8) / (RES1 - RES0 - .8))
        X.poe_cao(lerp(OX + .6, OX + 3.5, k), TY - .3, z=lerp(-.35, 0, ease((k - .6) / .4)), olha=-90, t=t)
    else:
        X.poe_cao(OX + 3.6, TY - .4, olha=-30, t=t)
    l = falando(t)
    if t < I(1):
        k = ease(t / 2.5)
        camera((OX, OY - 15 + 2 * k, 5.5), (OX, OY + .4, 1.0), 26)
    elif B0 - .5 < t < LC1:
        camera((OX - .8, OY - 10.5, 4.0), (OX - .6, PY, 1.0), 28)
    elif I(3) < t < PULA:
        camera((OX - 3.0, OY - 7.4, 2.2), (OX - 3.1, TY, 1.4), 32)
    elif PULA <= t < CAI + 1.0:
        camera((OX - 1.2, OY - 13.5, 4.2), (OX - 1.3, OY, 2.4), 26)
    elif l and l["quem"] == "tuca" and t > RES1:
        camera((OX + 2.6, OY - 7.0, 2.0), (OX + 2.9, TY, 1.3), 32)
    else:
        camera((OX + .4, OY - 12.0, 4.0), (OX + .4, OY + .2, 1.0), 28)

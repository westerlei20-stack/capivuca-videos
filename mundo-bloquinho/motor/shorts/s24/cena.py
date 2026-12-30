# Short 24 — RICO vs POBRE no dia de calor (piscina e boia de ouro x mangueira)
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, -32.0
PX, PY = OX - 1.8, OY + .8          # centro da piscina
TX, TY = OX + 2.0, OY - .9          # Tuca
PULA = I(3) + .4                    # Prefeito pula
CAI = PULA + .9                     # cai na água
AFUNDA = I(4) + .6                  # boia afunda
JOGA = I(6) + .6                    # Tuca joga a mangueira
PUXA = JOGA + 1.0                   # puxa o Prefeito
FORA = PUXA + 1.3                   # Prefeito fora da piscina
JATO = I(8) - .2                    # banho de mangueira
SFX = [("fanfarra", .3), ("ding", 1.0), ("ding", I(1) + 1.5), ("pop", I(2) + .6), ("whoosh", PULA), ("splat", CAI),
       ("boing", AFUNDA), ("pop", AFUNDA + .4), ("pop", AFUNDA + .9), ("pop", I(5) + .5), ("whoosh", JOGA), ("ding", PUXA),
       ("boing", FORA), ("whoosh", JATO), ("splat", JATO + .6), ("fanfarra", I(9)), ("pop", I(10) + .4)]

OURO = M.M("ouro24", (255, 205, 50), rough=.15, metal=.3, emis=.4)
AGUA = M.M("agua24", (60, 170, 255), rough=.05, emis=.35)
CAL = M.M("piso24", (235, 225, 205), rough=.6)
caixa("deck24", (8.5, 6.0, .06), CAL, None, (OX, OY, 0), bevel=0)
FRENTE = None
for sx in (-1, 1):
    caixa("pisc24_l", (.35, 2.9, 1.0), OURO, None, (PX + sx * 1.75, PY, 0), bevel=.03)
    o = caixa("pisc24_f", (3.85, .35, 1.0), OURO, None, (PX, PY + sx * 1.3, 0), bevel=.03)
    if sx < 0: FRENTE = o
caixa("agua24", (3.2, 2.3, .82), AGUA, None, (PX, PY, 0), bevel=0)
M.placa("$", (0, -.18, .55), .5, (150, 100, 0), pai=FRENTE)
# boia de ouro (anel quadrado)
BOIA = vazio("boia24")
for nome, s, o in [("b1", (1.4, .3, .32), (0, -.55, 0)), ("b2", (1.4, .3, .32), (0, .55, 0)),
                   ("b3", (.3, 1.4, .32), (-.55, 0, 0)), ("b4", (.3, 1.4, .32), (.55, 0, 0))]:
    caixa("boia24_" + nome, s, OURO, BOIA, o, bevel=.08)
# torneira e mangueira do Tuca
caixa("torn24_poste", (.25, .25, 1.0), M.M("torn24", (170, 170, 180), metal=.5), None, (TX + 1.3, TY + 1.0, 0), bevel=0)
caixa("torn24_bico", (.35, .15, .15), M.M("torn24", (170, 170, 180), metal=.5), None, (TX + 1.2, TY + .9, .8), bevel=0)
VERDE = M.M("mang24", (40, 190, 70))
for k in range(5):  # rolo de mangueira no chão
    a = k * 2 * math.pi / 5
    caixa("rolo24", (.35, .18, .15), VERDE, None, (TX + 1.3 + .4 * math.cos(a), TY + .3 + .4 * math.sin(a), 0), bevel=.03)
MANG = [caixa("mang24", (.16, .16, .16), VERDE, None, (0, 0, -50), bevel=.03) for _ in range(14)]
GOTA_M = M.M("gota24", (170, 225, 255), rough=.05, emis=1.2)
rr = random.Random(24)
GOTAS = [(caixa("gota24", (.12, .12, .16), GOTA_M, None, (0, 0, -50), bevel=.03), rr.random(), rr.uniform(-.5, .5)) for _ in range(40)]
BOLHAS = [caixa("bolha24", (.14, .14, .14), M.M("bolha24", (220, 245, 255), emis=1.0), None, (0, 0, -50), bevel=.05) for _ in range(6)]
for tx in (-4.8, 4.8):
    caixa("tronco", (.5, .5, 1.6), M.M("tronco", (120, 80, 45)), None, (OX + tx, OY + 3.5, 0))
    caixa("copa", (1.8, 1.8, 1.6), M.M("copa", (60, 160, 60)), None, (OX + tx, OY + 3.5, 1.5))
SOL_B = caixa("sol24", (1.2, .1, 1.2), M.M("sol24", (255, 220, 60), emis=5), None, (OX + 3.2, OY + 8, 6.5), bevel=.1)


def arco(p0, p1, k, h):
    return (lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k), lerp(p0[2], p1[2], k) + 4 * h * k * (1 - k))


def mao(b):
    M.bpy.context.view_layer.update()
    return tuple(b.bracos[1].matrix_world.translation)


def cena(t):
    M.luz(True)
    M.ceu((120, 200, 255), 1.1)
    M.sol_d.energy = 3.4
    # PREFEITO
    olha_p = -10
    if t < PULA:
        px, py, pz = PX + .2, OY - 1.4, 0.0
        olha_p = -15 if t < I(1) + 2.5 else 160
        bra = "cima" if I(1) < t < E(1) else "frente"
    elif t < CAI:
        k = (t - PULA) / (CAI - PULA)
        px, py, pz = lerp(PX + .2, PX, k), lerp(OY - 1.4, PY, k), pulo(t, PULA, CAI - PULA, 2.2) + .6 * k
        olha_p, bra = -15, "cima"
    elif t < AFUNDA:
        px, py, pz = PX, PY, .6 + .05 * math.sin(t * 5)
        bra = "cima"
    elif t < PUXA:
        k = ease((t - AFUNDA) / 1.0)
        px, py, pz = PX, PY, lerp(.6, -.95, k) + .06 * math.sin(t * 8)
        bra = "cima"
    elif t < FORA:
        k = ease((t - PUXA) / (FORA - PUXA))
        px, py, pz = lerp(PX, PX + .9, k), lerp(PY, OY - .9, k), lerp(-.95, 0, k) + pulo(t, FORA - .6, .6, 1.0)
        bra = "frente"
    else:
        px, py, pz = PX + .9, OY - 1.1, 0.0
        olha_p = 10 if t < JATO else 30
        bra = "cima" if t > JATO + .5 else "aceno"
    mostra(PREF, px, py, z=pz, olha=olha_p)
    PREF.pose(bracos=bra, perna=t, boca="aberta" if CAI < t < CAI + .6 or (JATO + .4 < t < I(10)) and not falando(t) else boca_de("prefeito", t))
    # boia: na cintura até afundar, depois some no fundo
    if t < AFUNDA + .3:
        BOIA.location = (px, py, pz + .75)
        BOIA.rotation_euler = (0, 0, math.radians(olha_p))
    elif t < AFUNDA + 1.0:
        BOIA.location = (px, py, lerp(pz + .75, -.3, (t - AFUNDA - .3) / .7))
    else:
        BOIA.location = (0, 0, -50)
    for k, o in enumerate(BOLHAS):
        tt = t - AFUNDA - .2 - k * .35
        if 0 < tt < 1.2 and t < PUXA + .5:
            o.location = (PX + .5 * math.sin(k * 2.1), PY - .5 + .2 * k % .6, .8 + tt * .9)
        else:
            o.location = (0, 0, -50)
    # TUCA
    mostra(TUCA, TX, TY, olha=-20 if t < I(3) else (-90 if t < FORA + .5 else -60))
    TUCA.pose(bracos="frente" if JOGA - .3 < t < FORA or t > JATO else ("aceno" if I(2) < t < E(2) else "baixo"), perna=t,
              boca="o" if AFUNDA < t < JOGA else boca_de("tuca", t))
    # mangueira jogada até o Prefeito
    for k, o in enumerate(MANG):
        f = k / (len(MANG) - 1)
        if JOGA < t < FORA + .2:
            vai = ease((t - JOGA) / .6)
            if f > vai:
                o.location = (0, 0, -50)
                continue
            m = mao(TUCA)
            alvo = mao(PREF)
            o.location = arco(m, alvo, f, .8 * (1 - ease((t - PUXA) / .6)))
        else:
            o.location = (0, 0, -50)
    # jato d'água para todo mundo
    if t > JATO:
        m = mao(TUCA)
        for o, ph, dy in GOTAS:
            f = (t * .9 + ph) % 1
            alvo_x = lerp(OX - .4, OX + 1.0, .5 + .5 * math.sin(t * 1.3 + ph * 6))
            o.location = arco(m, (alvo_x, OY - 1.2 + dy, 2.3), f, 1.6)
    else:
        for o, *_ in GOTAS:
            o.location = (0, 0, -50)
    # LILI chega para o banho
    if t > I(8) - .8:
        k = ease((t - I(8) + .8) / 1.2)
        mostra(LILI, lerp(OX + 4.5, OX + .7, k), OY - 1.6, z=pulo(t, I(9), .5, .6), olha=lerp(-80, -10, k))
        LILI.pose(bracos="cima" if t > I(8) + .6 else "anda", perna=t * 3, boca=boca_de("lili", t))
    if t > I(9):
        X.poe_cao(OX + 1.5, OY - 2.2, z=pulo(t, I(9) + .3, .5, .5), olha=-30, t=t)
    # câmera
    l = falando(t)
    if t < I(1):
        k = ease(t / 3.0)
        camera((lerp(PX + .5, OX + .2, k), lerp(OY - 6.5, OY - 11.5, k), lerp(2.4, 3.6, k)), (lerp(PX, OX, k), PY, lerp(1.2, 1.5, k)), 28)
    elif l and l["quem"] == "prefeito" and t < PULA:
        camera((PX + .3, OY - 6.4, 2.4), (PX + .2, OY - 1.0, 1.9), 32)
    elif I(2) - .2 < t < I(3):
        camera((TX + .2, OY - 6.4, 2.2), (TX, TY, 1.6), 32)
    elif PULA - .2 < t < JOGA - .3:
        camera((PX + .5, OY - 8.0, 2.8), (PX, PY, 1.0), 30)
    elif JOGA - .3 <= t < FORA + .6:
        camera((OX + .1, OY - 10.5, 3.2), (OX + .1, OY, 1.2), 28)
    elif l and l["quem"] == "prefeito":
        camera((PX + 1.6, OY - 6.6, 2.3), (PX + 1.4, OY - 1.1, 1.9), 32)
    else:
        camera((OX + .6, OY - 10.5, 3.2), (OX + .5, OY - .6, 1.5), 28)

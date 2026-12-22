# Episódio 9 — FESTA DE ANO NOVO (fogos só de luz)
import math, random
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, cena_de, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
FOGO = E(6) + .1
SFX = [("ding", .4), ("fanfarra", I(2)), ("ding", I(4) + .5), ("whoosh", I(5)), ("ding", I(6) + .6), ("ding", I(6) + 1.4),
       ("ding", I(6) + 2.2), ("fanfarra", FOGO), ("ding", FOGO + 1.2), ("ding", FOGO + 2.6), ("fanfarra", I(11) + .8)]

TUBOS = []
for k, cor in enumerate([(240, 60, 60), (60, 140, 240), (255, 210, 40), (90, 210, 110), (220, 90, 220)]):
    TUBOS.append(caixa("tubo", (.3, .3, .6), M.M("tubo" + str(k), cor, rough=.3), None, (-3 + k * 1.5, 1.2, 0)))
CORES = [(255, 70, 90), (70, 170, 255), (255, 220, 60), (120, 255, 140), (240, 120, 255)]
MATS = [M.M("fogo" + str(k), c, emis=8.0) for k, c in enumerate(CORES)]
rf = random.Random(11)
EXPLOS = []  # (t0, centro, cor, peças)
for n in range(10):
    t0 = FOGO + n * .55 + rf.uniform(0, .2)
    cen = (rf.uniform(-7, 7), rf.uniform(8, 12), rf.uniform(6.5, 10))
    pecas = []
    for j in range(22):
        a, b = rf.uniform(0, 2 * math.pi), rf.uniform(-1, 1)
        d = (math.cos(a) * math.sqrt(1 - b * b), math.sin(a) * math.sqrt(1 - b * b) * .4, b)
        pecas.append((caixa("faisca", (.42, .42, .42), MATS[n % 5], bevel=0), d))
    EXPLOS.append((t0, cen, pecas))


def noite(k):
    M.ceu((lerp(255, 45, k), lerp(150, 60, k), lerp(90, 130, k)), lerp(.8, .45, k))
    M.sol_d.energy = lerp(2.4, 1.3, k)
    M.sol_d.color = (lerp(1, .6, k), lerp(.6, .7, k), lerp(.35, 1, k))


def fogos(t):
    for t0, cen, pecas in EXPLOS:
        for o, d in pecas:
            tt = (t - t0) % 5.5 if t > t0 else -1
            if 0 <= tt < 1.8:
                r = 3.2 * (1 - (1 - min(1, tt / .9)) ** 2)
                o.location = (cen[0] + d[0] * r, cen[1] + d[1] * r, cen[2] + d[2] * r - tt * tt * .8)
                s = max(.05, 1 - tt / 1.8)
                o.scale = (s, s, s)
            else:
                o.location = (0, 0, -50)


def cena(t):
    c, tc = cena_de(t)
    if c == "prepara":
        M.luz(True)
    else:
        M.luz(False)
        noite(ease((t - CENAS0) / 6))
    fogos(t)
    if c == "prepara":
        mostra(PREF, 3.0, -.2, olha=-60)
        PREF.pose(bracos="aceno" if I(1) < t < E(1) else "baixo", boca=boca_de("prefeito", t), perna=t)
        mostra(TUCA, -1.0, -.8, olha=40, z=pulo(t, I(2), .6, .5))
        TUCA.pose(bracos="cima" if I(2) < t < E(2) else "baixo", boca=boca_de("tuca", t))
        mostra(LILI, .6, -1.2, olha=-20)
        LILI.pose(bracos="frente" if I(3) < t < E(3) else "baixo", boca=boca_de("lili", t))
        X.poe_cao(1.6, -1.6, olha=-20, t=t, feliz=not (I(3) < t < E(3)))
        X.cao.location.z = 0
        l = falando(t)
        if t < I(1):
            camera((0, -11, 4.0), (0, 1, 1.2), 28)
        elif l and l["quem"] == "prefeito":
            camera((1.8, -4.6, 2.4), (2.6, -.2, 2.0), 34)
        elif l and l["quem"] == "lili":
            camera((.9, -4.4, 1.6), (1.0, -1.3, 1.1), 34)
        else:
            camera((.6, -7.4, 2.4), (.6, -.5, 1.4), 30)
        return
    # noite: todos reunidos olhando o céu
    olham_ceu = t > FOGO - .5 and c == "noite"
    for i, b in enumerate(NPCS[:7]):
        x = -5.6 + i * 1.1 + (4.6 if i > 3 else 0)
        mostra(b, x, -.7 - (i % 2) * .6, olha=0 if not olham_ceu else 0)
        b.pose(bracos="cima" if olham_ceu else "baixo", boca="aberta" if olham_ceu else "sorriso")
    mostra(PREF, 3.0, -1.2, olha=-30)
    PREF.pose(bracos="cima" if I(6) < t < FOGO + 2 or t > I(11) else "baixo", boca=boca_de("prefeito", t), perna=t)
    mostra(TUCA, -1.0, -1.8, olha=20 if c != "desejo" else 50)
    TUCA.pose(bracos="cima" if olham_ceu or t > I(11) + .5 else "baixo", boca=boca_de("tuca", t) if c == "desejo" or not olham_ceu else "aberta")
    mostra(LILI, .5, -1.9, olha=-20 if c != "desejo" else -50)
    LILI.pose(bracos="frente" if I(8) < t < E(8) else ("cima" if olham_ceu or t > I(11) + .5 else "baixo"), boca=boca_de("lili", t))
    X.poe_cao(1.4, -2.4, olha=-30, t=t, z=pulo(t % .8, 0, .35, .2) if t > I(8) + 1 else 0)
    if t > I(11) + .5:
        M.confete(t, I(11) + .5, 0, -2)
    l = falando(t)
    if c == "noite" and t < I(6):
        camera((0, -12, 3.0), (0, 0, 2.0), 28)
    elif c == "noite" and t < I(8):  # céu com fogos
        camera((0, -9.5, 1.6), (0, 10, 6.5), 30)
    elif l and l["quem"] == "lili" and c == "noite":
        camera((1.0, -5.2, 1.4), (.9, -2.0, 1.0), 34)
    elif c == "desejo":
        camera((-.25, -5.8, 1.9), (-.25, -1.8, 1.5), 32)
    else:
        camera((0, -10, 2.4), (0, 2, 3.0), 28)


CENAS0 = M.CENAS["noite"][0]

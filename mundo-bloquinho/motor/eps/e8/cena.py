# Episódio 8 — SHOW DE TALENTOS NA PRAÇA
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, anda, cena_de, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
PZ = .55  # altura do palco
SFX = [("fanfarra", .4), ("ding", I(1) + 2.4), ("pop", I(3) + .3), ("pop", I(3) + 1.0), ("pop", I(3) + 1.7), ("pop", I(3) + 2.4),
       ("whoosh", E(5) - 1.6), ("whoosh", E(5) - .9), ("whoosh", E(5) - .2), ("fanfarra", I(6)), ("boing", I(8) + .5),
       ("whoosh", I(8) + 1.5), ("fanfarra", I(10) + .5)]
caixa("cortina_e", (.6, .5, 3.4), M.M("cortina", (180, 30, 60), rough=.8), None, (-3.2, 4.4, PZ))
caixa("cortina_d", (.6, .5, 3.4), M.M("cortina", (180, 30, 60), rough=.8), None, (3.2, 4.4, PZ))
caixa("cortina_t", (7.0, .5, .6), M.M("cortina", (180, 30, 60), rough=.8), None, (0, 4.4, PZ + 3.4))
M.placa("SHOW DE TALENTOS", (0, 4.12, PZ + 3.55), .38, (255, 220, 60))
HOLOF = [caixa("holofote", (.3, .3, .3), M.M("holof", (255, 250, 200), emis=4.0), None, (x, 4.1, PZ + 3.2)) for x in (-2, 0, 2)]
MEDALHAS = [caixa("medalha", (.26, .06, .26), M.M("ouro", (255, 190, 40), rough=.2, metal=1.0), bevel=.03) for _ in range(3)]


def plateia(t):
    aplaude = I(6) < t < E(6) + .5 or I(3) < t < E(3) or t > I(10) + .5 or I(8) + 1.5 < t < E(8) + .5
    for i, b in enumerate(NPCS[:8]):
        x = -3.3 + (i % 4) * 2.2 + (.8 if i >= 4 else 0)
        y = -3.8 - (i // 4) * 1.3
        mostra(b, x, y, olha=180 + (x * -4), z=pulo((t + i * .3) % 1.0, 0, .4, .2) if aplaude else 0)
        b.pose(bracos="cima" if aplaude else "baixo", boca="aberta" if aplaude else "sorriso")


def cena(t):
    M.luz(True)
    M.URNA.location = (0, 0, -50)
    c, tc = cena_de(t)
    plateia(t)
    for m in MEDALHAS:
        m.location = (0, 0, -50)
    # apresentador
    mostra(PREF, 2.4, 2.3, z=PZ, olha=-30 if falando(t) and falando(t)["quem"] == "prefeito" else -70)
    PREF.pose(bracos="aceno" if falando(t) and falando(t)["quem"] == "prefeito" else ("cima" if t > I(10) else "baixo"),
              boca=boca_de("prefeito", t), perna=t)
    # Tuca: dança do robô
    if t < I(2) - .3:
        mostra(TUCA, -2.0, 3.6, z=PZ, olha=20)
        TUCA.pose(boca=boca_de("tuca", t))
    elif t < E(3) + .3:
        mostra(TUCA, 0, 2.6, z=PZ, olha=int(t * 2) % 2 * 30 - 15)
        fase = int(t * 3) % 4
        TUCA.pose(bracos=["cima", "frente", "baixo", "frente"][fase], perna=(1 if fase % 2 else -1) * .5, boca=boca_de("tuca", t) if t < E(2) else "aberta")
    else:
        mostra(TUCA, -2.0, 3.6, z=PZ, olha=15)
        TUCA.pose(bracos="cima" if I(6) < t < E(6) else "baixo", boca=boca_de("tuca", t))
    # Lili: estrelinhas (giram de lado e atravessam o palco)
    estrela = E(5) - 1.9
    if t < I(5) - .3:
        mostra(LILI, -2.9, 3.4, z=PZ, olha=20)
        LILI.pose(boca=boca_de("lili", t))
    elif t < estrela:
        mostra(LILI, -1.4, 2.6, z=PZ, olha=-10)
        LILI.pose(bracos="cima", boca=boca_de("lili", t))
    elif t < estrela + 2.1:
        k = (t - estrela) / 2.1
        mostra(LILI, lerp(-1.4, 1.4, k), 2.6, z=PZ + .5 * abs(math.sin(k * 3 * math.pi)), olha=0, tilt=k * 3 * 360)
        LILI.pose(bracos="cima", boca="aberta")
    else:
        mostra(LILI, -1.0 if t > I(9) else 1.4, 2.6, z=PZ, olha=-10, tilt=0)
        LILI.pose(bracos="cima" if I(6) < t < E(6) or t > I(11) else "baixo", boca=boca_de("lili", t))
    # Biscoito gira
    if t < I(8):
        X.poe_cao(-3.4, 2.4, z=PZ, olha=20, t=t)
    elif t < E(8):
        k = ease((t - I(8)) / .8)
        X.poe_cao(lerp(-3.4, 0, k), lerp(2.4, 2.2, k), z=PZ, olha=0 if k < 1 else (t - I(8) - .8) * 720, t=t)
    else:
        X.poe_cao(0, 2.0, z=PZ, olha=0, t=t)
    if c == "premio":
        mostra(TUCA, -1.6, 2.4, z=PZ, olha=10, )
        TUCA.pose(bracos="cima" if t > I(10) else "baixo", boca=boca_de("tuca", t))
        mostra(LILI, 1.2, 2.4, z=PZ + pulo(t, I(11), .6, .4), olha=-10)
        LILI.pose(bracos="aceno" if t > I(11) else ("cima" if t > I(10) else "baixo"), boca=boca_de("lili", t), perna=t)
        if t > I(10) + .5:
            MEDALHAS[0].location = (-1.6, 2.4 - .32, PZ + 1.15)
            MEDALHAS[1].location = (1.2, 2.4 - .34, PZ + 1.05)
            MEDALHAS[2].location = (0, 2.0 - .62, PZ + .55)
            M.confete(t, I(10) + .5, 0, 2)
    l = falando(t)
    if t < I(1):
        k = ease(t / 3.5)
        camera((0, -13 + 2 * k, 6.2 - k), (0, 3, 1.8), 28)
    elif l and l["quem"] == "prefeito" and c != "premio":
        camera((1.3, -1.2, 2.5), (2.3, 2.3, 2.2), 32)
    elif I(3) < t < E(3):
        camera((0, -2.0, 2.0), (0, 2.6, 1.8), 34)
    elif I(5) - .3 < t < E(5) + .3:
        camera((0, -2.8, 2.2), (0, 2.6, 1.6), 30)
    elif I(8) < t < E(8):
        camera((0, -2.4, 2.2), (0, 2.2, 1.1), 30)
    elif c == "premio":
        camera((0, -3.4, 2.4), (0, 2.4, 1.8), 30)
    else:
        camera((0, -12.5, 5.0), (0, 2.6, 1.6), 28)

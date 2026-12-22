# Short 8 — ESTÁTUA!
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
DANCA0, PARA = I(1) - .2, E(2) - .1
RISO = I(3) + 1.6
DANCA2 = I(6)
SFX = [("ding", .4), ("fanfarra", DANCA0), ("pop", DANCA0 + 1), ("pop", DANCA0 + 2), ("pop", DANCA0 + 3), ("ding", PARA),
       ("boing", RISO), ("fanfarra", I(5) + 1.5), ("fanfarra", DANCA2)]
GENTE = [(TUCA, "tuca", -1.4, -1.0), (LILI, "lili", .1, -1.3), (PREF, "prefeito", 1.7, -.8)] + [(NPCS[0], "npc", -2.6, .2), (NPCS[1], "npc", 2.8, .3)]


def danca(b, nome, x, y, tt, i, boca):
    f = int(tt * 3 + i) % 4
    mostra(b, x, y, z=abs(math.sin(tt * 6 + i)) * .25, olha=math.sin(tt * 3 + i) * 35)
    b.pose(bracos=["cima", "frente", "aceno", "baixo"][f], perna=math.sin(tt * 6 + i) * .9, boca=boca)


def cena(t):
    M.luz(True)
    for i, (b, nome, x, y) in enumerate(GENTE):
        dancando = DANCA0 < t < PARA or t > DANCA2
        if dancando:
            danca(b, nome, x, y, t, i, boca_de(nome, t) if nome != "npc" and falando(t) and falando(t)["quem"] == nome else "aberta")
        elif t >= PARA and t <= DANCA2:
            if nome == "tuca" and t > I(3) + .3:
                if t < RISO:  # balança tentando ficar parado
                    danca(b, nome, x, y, PARA, i, "o")
                    b.raiz.rotation_euler = (0, math.sin(t * 9) * .12 * (t - I(3)), b.raiz.rotation_euler[2])
                else:  # cai na risada
                    mostra(b, x, y, z=pulo((t - RISO) % .6, 0, .5, .3), olha=0)
                    b.pose(bracos="cima", boca=boca_de("tuca", t) if falando(t) and falando(t)["quem"] == "tuca" else "aberta")
            elif nome == "lili" and t > I(5) - .2:
                mostra(b, x, y, olha=-20)
                b.pose(bracos="aceno" if t < E(5) else "cima", perna=t, boca=boca_de("lili", t))
            else:
                danca(b, nome, x, y, PARA, i, boca_de(nome, t) if nome == "lili" else "sorriso")
        else:
            mostra(b, x, y, olha=0)
            b.pose(bracos="frente" if nome == "lili" and I(0) < t < E(0) else "baixo", boca=boca_de(nome, t) if nome != "npc" else "sorriso")
    # Biscoito: dança e fica parado como estátua (o campeão)
    if DANCA0 < t < PARA or t > DANCA2:
        X.poe_cao(.9, -2.2, olha=math.sin(t * 4) * 40, t=t, z=pulo(t % .5, 0, .3, .2))
    else:
        X.poe_cao(.9, -2.2, olha=10, t=0, feliz=t > I(5))
    l = falando(t)
    if l and l["quem"] == "tuca" or I(3) < t < I(5):
        camera((-1.1, -5.0, 1.9), (-1.2, -1, 1.4), 32)
    elif I(5) < t < E(5) + .3:
        camera((.5, -5.2, 1.5), (.5, -1.6, 1.0), 32)
    else:
        camera((0, -8.6, 2.4), (0, -.6, 1.3), 30)

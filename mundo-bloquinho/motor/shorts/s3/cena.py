# Short 3 — ESCONDE-ESCONDE na Cidade Bloquinho
import math
import motor as M
from motor import TUCA, LILI, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
ACHOU = I(3)
SFX = [("whoosh", .5), ("ding", I(2) + .3), ("boing", ACHOU + .1), ("fanfarra", I(5))]

ARB = M.M("arbusto", (35, 105, 45), rough=.7)
BX, BY = -3.0, 1.2  # arbusto
arb = [caixa("arb", (2.4, 1.3, 1.5), ARB, None, (BX, BY, 0), bevel=.2)]
FLOR = [M.M("flor" + str(i), c, emis=.2) for i, c in enumerate([(255, 90, 140), (255, 220, 60), (255, 255, 255)])]
for i in range(9):
    caixa("flor", (.16, .16, .16), FLOR[i % 3], None, (BX - 1.0 + (i % 5) * .5, BY - .66, .3 + (i // 5) * .6 + (i % 2) * .3), bevel=.04)
LX0, LY0 = 1.6, -1.0


def cena(t):
    M.luz(True)
    for i, b in enumerate(NPCS[4:8]):  # moradores passeando ao fundo
        mostra(b, -6 + ((t * .6 + i * 3) % 14), 4.2, olha=90, z=0)
        b.pose(perna=math.sin(t * 6 + i) * .6, bracos="anda")
    # Lili: conta de costas (rosto nas mãos), depois procura e acha
    if t < E(0) + .2:
        mostra(LILI, LX0, LY0, olha=160)
        LILI.pose(bracos="frente", boca=boca_de("lili", t))
    elif t < ACHOU - .3:
        k = ease((t - E(0) - .2) / (ACHOU - .3 - E(0) - .2))
        mostra(LILI, lerp(LX0, BX + 1.9, k), lerp(LY0, BY - 1.2, k), olha=lerp(180, 300, k) % 360 if k < .6 else -60)
        LILI.pose(perna=math.sin(t * 9) * (1 if k < 1 else 0), bracos="anda" if k < 1 else "baixo", boca="o")
    else:
        mostra(LILI, BX + 1.9, BY - 1.2, olha=-40)
        LILI.pose(bracos="frente", boca=boca_de("lili", t) if t < I(4) else "aberta")
    # Tuca: corre e se esconde atrás do arbusto, agachado; o boné aparece
    if t < 2.2:
        k = ease(t / 2.2)
        mostra(TUCA, lerp(LX0 - 1.2, BX, k), lerp(LY0, BY + 1.1, k), olha=lerp(240, 180, k), z=0)
        TUCA.pose(perna=math.sin(t * 10), bracos="anda", boca="lingua" if False else "aberta")
    elif t < ACHOU:
        espia = .12 * math.sin(t * 3)
        mostra(TUCA, BX + espia, BY + 1.1, z=-.55, olha=0)
        TUCA.pose(boca="sorriso")
    else:
        k = ease((t - ACHOU) / .7)
        h = pulo(t, ACHOU, .7, 1.2)
        mostra(TUCA, lerp(BX, BX + .2, k), lerp(BY + 1.1, BY - 1.1, k), z=-.55 * (1 - k) + h, olha=0)
        TUCA.pose(bracos="cima" if t < I(5) else "aceno", perna=t, boca=boca_de("tuca", t) if t > I(4) else "o")
    l = falando(t)
    if t < 2.2:
        camera((0, -6.0, 2.4), (-.6, .5, 1.6), 26)
    elif I(2) - .2 < t < ACHOU:  # aproxima no boné verde
        k = ease((t - I(2) + .2) / 1.5)
        camera((lerp(-1.5, BX + .2, k), lerp(-5.5, BY - 3.0, k), lerp(2.4, 2.2, k)), (BX, BY + 1.1, lerp(1.4, 1.8, k)), lerp(28, 32, k))
    elif l and l["quem"] == "lili":
        camera((BX + 2.4, BY - 4.2, 2.0), (BX + 1.4, BY - .5, 1.6), 30)
    else:
        camera((BX + 1.0, BY - 5.4, 2.3), (BX + 1.0, BY - .6, 1.5), 28)

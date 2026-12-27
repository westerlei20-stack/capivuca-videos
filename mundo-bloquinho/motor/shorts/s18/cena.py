# Short 18 — RICO vs POBRE na hora do lanche
import math
import motor as M
from motor import TUCA, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 4.0
MORDE = I(4) - .3
DIVIDE = I(6)
SFX = [("fanfarra", .4), ("ding", I(1) + .5), ("pop", I(2) + .6), ("whoosh", MORDE - .3), ("splat", MORDE), ("boing", MORDE + .1),
       ("ding", DIVIDE + .3), ("fanfarra", DIVIDE + .6)]
OURO = M.M("ouro18", (255, 205, 50), rough=.15, metal=.3, emis=.35)
MESA = caixa("mesa18", (5.2, 1.4, .7), M.M("toalha18", (255, 255, 255)), None, (OX, OY, 0))
BOLO = vazio("bolo_ouro", loc=(OX - .5, OY, .7))
for k, (w, h) in enumerate(((1.3, .45), (1.0, .4), (.7, .35))):
    caixa("bolo_c", (w, w, h), OURO, BOLO, (0, 0, sum(x[1] for x in ((1.3, .45), (1.0, .4), (.7, .35))[:k])), bevel=.05)
caixa("bolo_estrela", (.25, .1, .25), M.M("estrela18", (255, 255, 200), emis=3), BOLO, (0, 0, 1.3), bevel=.03)
PAO = vazio("pao", loc=(OX + 1.5, OY, .7))
caixa("pao_c", (.6, .38, .3), M.M("pao18", (230, 170, 90)), PAO, bevel=.12)
METADE = caixa("pao_metade", (.3, .38, .3), M.M("pao18", (230, 170, 90)), bevel=.1)
DENTE = caixa("dente", (.08, .03, .1), M.BRANCO, bevel=0)


def cena(t):
    M.luz(True)
    mostra(PREF, OX - 1.8, OY + 1.0, olha=-25 if MORDE - .5 < t < MORDE + .4 else 0)
    mostra(TUCA, OX + 1.6, OY + 1.0, olha=0 if t < DIVIDE else 20)
    PREF.pose(bracos="cima" if I(1) < t < E(1) else ("frente" if MORDE - .4 < t < MORDE + .2 or t > DIVIDE + .4 else "baixo"),
              boca="aberta" if MORDE < t < E(4) else boca_de("prefeito", t))
    TUCA.pose(bracos="frente" if I(2) < t < E(2) or DIVIDE - .2 < t < DIVIDE + .6 else ("cima" if t > I(7) else "baixo"), boca=boca_de("tuca", t))
    # o Prefeito morde o bolo: dente pula
    DENTE.location = (0, 0, -50)
    if MORDE < t < MORDE + .8:
        k = (t - MORDE) / .8
        M.bpy.context.view_layer.update()
        h = PREF.cab.matrix_world.translation
        DENTE.location = (h.x + k * .8, h.y - .5, h.z - .3 + math.sin(k * math.pi) * .8 - k * .6)
    BOLO.location = (OX - .5, OY, .7)
    BOLO.rotation_euler = (0, 0, math.sin(t * 40) * .05 if MORDE < t < MORDE + .3 else 0)
    # divide o pão: metade vai para o Prefeito
    METADE.location = (0, 0, -50)
    if t > DIVIDE + .3:
        k = ease((t - DIVIDE - .3) / .6)
        METADE.location = (lerp(OX + 1.3, OX - 1.5, k), OY - .1, .7 + .15 + math.sin(k * math.pi) * .6)
        PAO.scale = (.5, 1, 1)
        PAO.location = (OX + 1.65, OY, .7)
    else:
        PAO.scale = (1, 1, 1)
        PAO.location = (OX + 1.5, OY, .7)
    X.poe_cao(OX + 2.6, OY - .9, olha=-30, t=t)
    l = falando(t)
    if t < I(1):
        camera((OX, OY - 9.5, 2.6), (OX, OY + .5, 1.4), 30)
    elif l and l["quem"] == "prefeito" or MORDE - .5 < t < I(5):
        camera((OX - 1.0, OY - 6.6, 2.2), (OX - 1.1, OY + .6, 1.5), 32)
    elif l and l["quem"] == "tuca" and t < DIVIDE:
        camera((OX + 1.4, OY - 6.4, 2.0), (OX + 1.5, OY + .6, 1.4), 32)
    else:
        camera((OX, OY - 9.5, 2.6), (OX, OY + .5, 1.4), 30)

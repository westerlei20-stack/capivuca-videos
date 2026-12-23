# Short 11 — BOLHAS DE SABÃO
import math, random
import motor as M
from motor import TUCA, LILI, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
PLOC = I(2) + 1.4
GIG = I(4) + 1.0
SFX = [("pop", 1.0), ("pop", 1.6), ("whoosh", I(1)), ("boing", PLOC - .4), ("pop", PLOC), ("ding", I(3) + .3), ("whoosh", GIG),
       ("boing", GIG + 2.0), ("fanfarra", I(6))]
BOLHA_M = M.M("bolha", (180, 220, 255), rough=.02, emis=.25)
BOLHA_M.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .45
try:
    BOLHA_M.blend_method = "BLEND"
except Exception:
    pass
rb = random.Random(6)
BOLHAS = [(caixa("bolha", (.32, .32, .32), BOLHA_M, bevel=.15), rb.uniform(0, 6.28), rb.uniform(.6, 1.2), rb.uniform(0, 3)) for _ in range(14)]
GIGANTE = caixa("bolha_g", (1.3, 1.3, 1.3), BOLHA_M, bevel=.6)
VARA = caixa("varinha", (.06, .06, .5), M.M("varinha", (255, 120, 180)), bevel=0)
LX, LY = -1.2, -.6


def cena(t):
    M.luz(True)
    mostra(LILI, LX, LY, olha=40)
    LILI.pose(bracos="frente" if t < I(5) else "cima", boca=boca_de("lili", t) if falando(t) and falando(t)["quem"] == "lili" else "sorriso")
    M.bpy.context.view_layer.update()
    VARA.location = LILI.cab.matrix_world @ M.Vector((.3, -.6, -.55))
    mostra(TUCA, 1.9, -.2, olha=-40)
    TUCA.pose(bracos="cima" if I(3) < t < E(3) or I(2) + 1.4 < t < I(3) else "baixo", boca="aberta" if PLOC < t < I(3) else boca_de("tuca", t))
    for j, (o, a, v, ph) in enumerate(BOLHAS):
        tt = (t + ph) % 4.0
        if t > .8 and not (j == 0 and t > PLOC):
            o.location = (LX + .5 + tt * .5 * math.cos(a * .3), LY - .4 + math.sin(a) * .3, 1.4 + tt * v * .6 + math.sin(t * 2 + a) * .1)
        else:
            o.location = (0, 0, -50)
    GIGANTE.location = (0, 0, -50)
    if t < I(4):
        # Biscoito corre e pula nas bolhas
        x = .3 + math.sin(t * 1.5) * .8
        jump = pulo(t, PLOC - .5, .6, 1.0)
        X.poe_cao(x if t < PLOC - .5 else .6, -1.2, z=jump, olha=90 if math.cos(t * 1.5) > 0 else -90, t=t)
    else:
        k = ease((t - GIG) / 1.0)
        sobe = max(0, t - GIG - .8)
        gx, gz = lerp(LX + .8, .6, k), 1.0 + sobe * .8
        if t > GIG - .8:
            GIGANTE.location = (gx, -1.2, gz if t > GIG + .8 else lerp(1.6, 1.0, k))
            GIGANTE.scale = (min(1, (t - GIG + .8) / 1.2),) * 3
        if t > GIG + .8:
            X.poe_cao(gx, -1.2, z=gz - .45, olha=math.sin(t * 2) * 30, t=t)
        else:
            X.poe_cao(.6, -1.2, olha=-60, t=t)
    if t < I(4) + 1:
        camera((.3, -7.0, 2.0), (.3, -.5, 1.5), 30)
    else:
        z = max(1.6, GIGANTE.location.z)
        camera((.3, -8.0, 2.0 + (z - 1.6) * .5), (.3, -.5, 1.4 + (z - 1.6) * .7), 30)

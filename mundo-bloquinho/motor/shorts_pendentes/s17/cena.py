# Short 17 — DESAFIO: o chão virou lava!
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 4.0
LAVA_T = I(3) - .1
SALVA = E(7) + .1
SFX = [("ding", .4), ("whoosh", I(1) + .8), ("ding", I(2) + .1), ("ding", I(2) + .6), ("ding", I(2) + 1.1), ("fanfarra", LAVA_T),
       ("boing", I(6)), ("boing", I(6) + .6), ("boing", SALVA - .4), ("fanfarra", SALVA + .3)]
LAVA = caixa("lava17", (11, 9, .04), M.M("lava17", (255, 50, 0), rough=.3, emis=4.0), None, (OX, OY, 0), bevel=0)
CX_L = caixa("caixa_l", (1.1, 1.1, .8), M.M("caixote17", (200, 140, 70)), None, (OX + 1.6, OY - .4, 0))
CX_T = caixa("caixa_t", (1.1, 1.1, .8), M.M("caixote17", (200, 140, 70)), None, (OX - 1.4, OY - .2, 0))
SOFA = caixa("sofa17", (1.8, 1.0, .7), M.M("sofa17", (90, 150, 230)), None, (OX + .1, OY + 1.8, 0))


def cena(t):
    M.luz(True)
    k = ease((t - LAVA_T) / .6)
    LAVA.location = (OX, OY, .02) if t > LAVA_T else (0, 0, -50)
    LAVA.scale = (max(.01, k), max(.01, k), 1)
    # Lili e Tuca correm para as caixas
    sobe_l = ease((t - I(1) + .2) / .7)
    sobe_t = ease((t - I(1) - .4) / .9)
    mostra(LILI, lerp(OX + .6, OX + 1.6, sobe_l), lerp(OY - 2.6, OY - .4, sobe_l), z=.8 * sobe_l + math.sin(sobe_l * math.pi) * .5, olha=-20)
    LILI.pose(bracos="frente" if I(1) < t < E(1) or I(7) < t < E(7) else ("cima" if t > SALVA else "baixo"), boca=boca_de("lili", t))
    mostra(TUCA, lerp(OX - .4, OX - 1.4, sobe_t), lerp(OY - 2.8, OY - .2, sobe_t), z=.8 * sobe_t + math.sin(sobe_t * math.pi) * .5, olha=20,
           tilt=0)
    TUCA.pose(bracos="cima" if I(4) < t < E(4) or t > SALVA else "baixo", boca=boca_de("tuca", t), perna=math.sin(t * 10) if 0 < sobe_t < 1 else 0)
    # Prefeito fica no chão pulando, depois pula no sofá
    if t < SALVA - .5:
        pul = pulo(t % .5, 0, .45, .35) if t > LAVA_T + .5 else 0
        mostra(PREF, OX + .1, OY - 1.8, z=pul, olha=0)
        PREF.pose(bracos="cima" if t > LAVA_T + .5 else "baixo", boca="aberta" if t > LAVA_T + .5 and not falando(t) else boca_de("prefeito", t),
                  perna=math.sin(t * 14) if t > LAVA_T + .5 else 0)
    else:
        kk = ease((t - SALVA + .5) / .6)
        mostra(PREF, OX + .1, lerp(OY - 1.8, OY + 1.8, kk), z=.7 * kk + math.sin(kk * math.pi) * .8, olha=0)
        PREF.pose(bracos="cima", boca="sorriso" if kk >= 1 else "aberta")
    X.poe_cao(OX + .1, OY + 1.8, z=.7, olha=0, t=t)
    l = falando(t)
    if t < I(1):
        camera((OX, OY - 9.0, 3.0), (OX, OY - 1.2, 1.1), 30)
    elif LAVA_T - .2 < t < LAVA_T + 1.2:
        camera((OX, OY - 11.5, 6.5), (OX, OY, .3), 30)
    elif l and l["quem"] == "prefeito" or I(5) < t < I(6):
        camera((OX + .4, OY - 6.4, 1.8), (OX + .1, OY - 1.8, 1.3), 32)
    else:
        camera((OX, OY - 9.0, 2.8), (OX, OY, 1.3), 30)

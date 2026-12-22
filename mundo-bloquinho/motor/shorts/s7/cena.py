# Short 7 — PULA NA POÇA!
import math, random
import motor as M
from motor import TUCA, LILI, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
PT = I(3) + .1             # Tuca pula
PL = E(4) + .1             # Lili pula
PULOS = [PT, PL] + [I(5) + k * .7 for k in range(5)]
SFX = [("ding", .4), ("whoosh", PT - .4)] + [("splat", p + .45) for p in PULOS] + [("fanfarra", I(6))]
PX, PY = 0.4, -1.4
POCA = caixa("poca", (2.6, 1.6, .05), M.M("poca", (90, 150, 230), rough=.05, emis=.15), None, (PX, PY, 0), bevel=.2)
rg = random.Random(4)
GOTAS = [(caixa("gotinha", (.13, .13, .13), M.M("gotinha", (140, 190, 255), emis=.3), bevel=.04), rg.uniform(0, 2 * math.pi),
          rg.uniform(1.5, 3.0), rg.uniform(1.5, 3.2)) for _ in range(40)]


def respingo(t):
    for o, *_ in GOTAS:
        o.location = (0, 0, -50)
    for j, p in enumerate(PULOS):
        tt = t - p - .45
        if 0 <= tt < .7:
            cx = PX - .5 if j % 2 == 0 else PX + .5
            for o, a, v, h in GOTAS[(j % 2) * 20:(j % 2) * 20 + 20]:
                o.location = (cx + math.cos(a) * v * tt, PY + math.sin(a) * v * tt * .5, h * tt - 5 * tt * tt + .1)


def cena(t):
    M.luz(True)
    respingo(t)
    molhada = t > PT + .5
    # Tuca
    pulando = [p for p in PULOS[0:1] + PULOS[2:] if p <= t < p + .6]
    if t < PT - .4:
        mostra(TUCA, PX - 1.6, PY + .3, olha=40)
    else:
        k = ease((t - PT + .4) / .4)
        mostra(TUCA, lerp(PX - 1.6, PX - .5, k), PY + .1, z=pulo(t, pulando[0], .55, .9) if pulando else 0, olha=10)
    TUCA.pose(bracos="cima" if pulando else ("frente" if I(1) < t < E(1) else "baixo"), boca="aberta" if pulando or t > I(5) else boca_de("tuca", t), perna=t)
    # Lili
    lp = [p for p in PULOS[1:] if p <= t < p + .6]
    if t < PL - .4:
        mostra(LILI, PX + 1.5, PY + .2, olha=-40, z=0)
        LILI.pose(bracos="frente" if I(2) < t < E(2) else ("cima" if PT + .4 < t < I(4) else "baixo"),
                  boca="aberta" if PT + .4 < t < I(4) else boca_de("lili", t))
    else:
        k = ease((t - PL + .4) / .4)
        mostra(LILI, lerp(PX + 1.5, PX + .5, k), PY + .1, z=pulo(t, lp[0], .55, .9) if lp else 0, olha=-10)
        LILI.pose(bracos="cima" if lp else "baixo", boca="aberta" if lp or t > I(5) else boca_de("lili", t), perna=t)
    X.poe_cao(PX + 2.4, PY - .4, olha=-40, t=t, z=pulo(t % .8, 0, .35, .2) if t > I(5) else 0)
    l = falando(t)
    if t < I(1):
        k = ease(t / 3.0)
        camera((PX, -6.5 + k, 3.6 - k), (PX, PY, .3 + k * .6), 30)
    else:
        camera((PX + .2, -6.8, 2.0), (PX + .2, PY, 1.0), 30)

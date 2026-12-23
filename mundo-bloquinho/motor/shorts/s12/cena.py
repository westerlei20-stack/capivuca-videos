# Short 12 — ONDE ESTÁ O OSSO?
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo, PRETO
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
SFX = [("ding", .4), ("pop", I(1) + .6), ("pop", I(1) + 1.6), ("pop", I(1) + 2.6), ("boing", I(3) + .4), ("pop", I(4) + .6),
       ("ding", I(5) + 1.0), ("fanfarra", I(5) + 1.6)]
OSSO = caixa("osso12", (.4, .12, .12), M.BRANCO, bevel=.05)
TERRA = M.M("terra", (120, 80, 45), rough=.9)
BURACOS = [(x, y, I(1) + .2 + k * 1.0 if k < 3 else I(3) + .6 + (k - 3) * .55) for k, (x, y) in
           enumerate([(-1.2, -.8), (.2, -1.6), (1.4, -.6), (-.4, .4), (2.0, -1.8), (-1.8, -1.9), (.9, .6), (-.9, -2.6)])]
MONTES = [caixa("monte", (.6, .45, .18), TERRA, bevel=.08) for _ in BURACOS]
chapeu = [caixa("ch12_copa", (.34, .32, .3), PRETO), caixa("ch12_aba", (.48, .46, .04), PRETO)]
CARTOLA_CAB = [o for o in PREF.cab.children if o.name.startswith(("cartola", "aba_c", "faixa_c"))]


def pos_cao(t):
    feitos = [b for b in BURACOS if b[2] <= t]
    if not feitos:
        return (-.3, -1.4)
    x, y, t0 = feitos[-1]
    return (x + .1, y - .4)


def cena(t):
    M.luz(True)
    for (x, y, t0), m in zip(BURACOS, MONTES):
        m.location = (x, y, 0) if t > t0 + .5 else (0, 0, -50)
    cx, cy = pos_cao(t)
    cavando = any(t0 <= t < t0 + .6 for _, _, t0 in BURACOS)
    X.poe_cao(cx, cy, olha=0 if not cavando else 20, t=t, z=.05 * abs(math.sin(t * 25)) if cavando else 0)
    if cavando:
        X.cao.rotation_euler = (.25, 0, X.cao.rotation_euler[2])
    OSSO.location = (cx, cy - .55, .55) if t < I(1) + 2.6 else (0, 0, -50)
    for o in chapeu:
        o.location = (0, 0, -50)
    achou = t > I(5) + 1.0
    if achou:  # o Biscoito acha a cartola do Prefeito
        M.bpy.context.view_layer.update()
        p = X.cab_c.matrix_world @ M.Vector((0, -.45, .02))
        chapeu[0].location = (p.x, p.y, p.z)
        chapeu[1].location = (p.x, p.y, p.z - .02)
    mostra(TUCA, -2.3, .2, olha=40)
    TUCA.pose(bracos="frente" if I(2) < t < E(2) else ("cima" if achou else "baixo"), boca=boca_de("tuca", t) if not achou else "aberta")
    mostra(LILI, 2.5, .3, olha=-40)
    LILI.pose(bracos="cima" if I(4) < t < E(4) or achou else "baixo", boca=boca_de("lili", t) if not achou else "aberta")
    if t > I(5) - .5:
        mostra(PREF, 3.4, 1.3, olha=-50)
        PREF.pose(bracos="cima" if achou else "baixo", boca="o" if achou else "sorriso", perna=t)
        for o in CARTOLA_CAB:
            o.hide_render = True
    if t < I(3):
        camera((cx + .2, -5.8, 1.8), (cx * .5, cy + .4, .7), 32)
    else:
        camera((.2, -8.6, 3.6), (.2, -.6, .9), 30)

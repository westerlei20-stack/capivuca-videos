# Episódio 11 — VAMOS PLANTAR UMA ÁRVORE (1º de janeiro)
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, cena_de, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
CRESCE0, CRESCE1 = I(6) - .4, E(7)
SFX = [("ding", .4), ("pop", I(3) + .5), ("pop", I(3) + 1.2), ("pop", I(3) + 1.9), ("pop", I(4) + 1.0), ("whoosh", I(5) + .3),
       ("ding", CRESCE0), ("boing", I(7) + 1.0), ("fanfarra", CRESCE1 - .4), ("pop", I(9) + .4)]
HX, HY = 6.0, -.4  # onde planta
TERRA = M.M("terra11", (120, 80, 45), rough=.9)
BURACO = caixa("buraco", (1.1, .9, .03), M.M("buraco", (70, 45, 25), rough=.9), None, (0, 0, -50), bevel=0)
MONTE = caixa("monte11", (.9, .6, .3), TERRA, None, (0, 0, -50), bevel=.1)
SEM = caixa("semente", (.14, .14, .14), M.M("semente", (140, 90, 40)), bevel=.04)
rt = random.Random(9)
TORRAO = [(caixa("torrao", (.13, .13, .13), TERRA, bevel=.03), rt.uniform(-.8, .8), rt.uniform(1.5, 2.5), rt.uniform(0, .5)) for _ in range(12)]
REG = vazio("regador")
caixa("reg_corpo", (.4, .28, .35), M.M("regador", (60, 170, 220), rough=.3), REG)
bico = caixa("reg_bico", (.36, .07, .07), M.M("regador", (60, 170, 220), rough=.3), REG, (.3, 0, .28), bevel=0)
bico.rotation_euler = (0, math.radians(-30), 0)
GOTAS = [caixa("gota11", (.05, .05, .14), M.M("gota11", (120, 180, 255), emis=.4), bevel=0) for _ in range(10)]
ARV = vazio("arvore_nova", loc=(HX, HY, 0))
caixa("tronco11", (.4, .4, 2.0), M.M("tronco11", (120, 80, 45)), ARV)
COPA = [caixa("copa11", s, M.M("copa11", (60, 170, 70), rough=.7), ARV, p, bevel=.12)
        for s, p in (((2.2, 2.0, 1.4), (0, 0, 1.8)), ((1.5, 1.5, .9), (0, 0, 3.1)))]
MACAS = [caixa("maca", (.24, .24, .24), M.M("maca", (225, 40, 50), rough=.25), ARV, p, bevel=.08)
         for p in ((-1.12, -.3, 2.2), (1.12, .2, 2.0), (.4, -1.03, 2.4), (-.5, -1.03, 1.7), (.6, -.78, 3.3), (-.4, -.78, 3.0))]


def cena(t):
    M.luz(True)
    c, tc = cena_de(t)
    cav = I(3) + .3 < t < E(3)
    BURACO.location = (HX, HY, 0) if t > I(3) + .5 else (0, 0, -50)
    MONTE.location = (HX + 1.1, HY + .5, 0) if t > I(3) + .5 else (0, 0, -50)
    for o, dx, v, ph in TORRAO:
        tt = (t - I(3) - ph) % .6
        o.location = (HX + dx * tt * 2, HY + .3, .2 + v * tt - 5 * tt * tt) if cav else (0, 0, -50)
    SEM.location = (0, 0, -50)
    if I(4) < t < I(4) + 1.2:
        k = (t - I(4)) / 1.2
        SEM.location = (HX - .3 + .3 * k, HY - .2, lerp(1.0, .05, k * k))
    # árvore cresce
    k = ease((t - CRESCE0) / (CRESCE1 - CRESCE0)) if t > CRESCE0 else 0
    ARV.scale = (max(.001, lerp(.08, 1, k)),) * 3
    ARV.location = (HX, HY, 0) if t > CRESCE0 else (0, 0, -50)
    for j, m in enumerate(MACAS):
        m.hide_render = t < CRESCE1 - .6 + j * .12
    # regador na mão da Lili
    rega = I(4) + 1.0 < t < CRESCE0 + 1.0
    M.bpy.context.view_layer.update()
    for g in GOTAS:
        g.location = (0, 0, -50)
    if rega:
        REG.location = (HX - 1.0, HY - .3, 1.05)
        REG.rotation_euler = (0, math.radians(25), 0)
        for j, g in enumerate(GOTAS):
            tt = (t * 2 + j * .1) % 1
            g.location = (HX - .55 + tt * .3, HY - .3, 1.0 - tt * 1.0)
    else:
        REG.location = (0, 0, -50)
    feliz = t > CRESCE1 - .5
    mostra(LILI, HX - 1.5, HY - .4, olha=70 if t > I(1) else 20, z=pulo(t, CRESCE1 - .4, .6, .5))
    LILI.pose(bracos="frente" if rega or I(4) < t < I(4) + 1 else ("cima" if feliz and t < I(9) + 2.5 else "baixo"), boca=boca_de("lili", t))
    mostra(TUCA, HX + 1.6, HY - .7, olha=-70 if t < I(9) else -20)
    TUCA.pose(bracos="cima" if I(6) < t < E(6) or feliz else ("frente" if I(2) < t < E(2) else "baixo"), boca=boca_de("tuca", t) if falando(t) else ("aberta" if I(7) < t < CRESCE1 else "sorriso"))
    if cav:
        X.poe_cao(HX, HY - .7, olha=180, t=t, z=.05 * abs(math.sin(t * 25)))
        X.cao.rotation_euler = (.3, 0, math.radians(180))
    else:
        X.poe_cao(HX + .6, HY - 1.6, olha=-20, t=t, z=pulo(t % .7, 0, .35, .25) if feliz else 0)
    if c == "fruta":
        mostra(PREF, HX + 2.8, HY + .3, olha=-60)
        PREF.pose(bracos="aceno" if I(8) < t < E(8) else "baixo", boca=boca_de("prefeito", t), perna=t)
    l = falando(t)
    if c == "planta":
        if t < I(1):
            k = ease(t / 4)
            camera((HX - 1 + k, -10, 4 - k), (HX, HY, .9), 28)
        elif cav or I(4) < t:
            camera((HX + .3, -6.2, 2.1), (HX, HY, .8), 32)
        else:
            camera((HX, -6.2, 2.0), (HX, HY, 1.2), 32)
    elif c == "cresce":
        camera((HX, -9.0 - 2 * k, 1.6 + 1.2 * k), (HX, HY, 1.0 + 1.6 * k), 30)
    else:
        if l and l["quem"] == "prefeito":
            camera((HX + 4.2, -5.6, 2.4), (HX + 2.8, HY + .3, 2.0), 32)
        else:
            camera((HX + .4, -10.5, 2.8), (HX + .4, HY, 2.0), 30)

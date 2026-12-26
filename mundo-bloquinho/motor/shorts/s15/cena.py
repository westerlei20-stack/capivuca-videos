# Short 15 — RICO vs POBRE na Cidade Bloquinho
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo, anda
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 4.0
RX, PX = OX - 3.4, OX + 3.4  # casa rica (esq) e casa pobre (dir)
FESTA = I(5) + 1.0
SFX = [("fanfarra", .4), ("ding", I(1) + .8), ("boing", I(2) + 1.2), ("whoosh", I(3) + .3), ("boing", I(4) + .9), ("fanfarra", FESTA),
       ("pop", FESTA + .5), ("pop", FESTA + 1.2), ("whoosh", I(7) + .3), ("ding", I(8))]
OURO = M.M("ouro15", (255, 200, 40), rough=.2, metal=.7)
caixa("mansao", (5.0, 3.4, 4.4), M.M("mansao", (255, 245, 220)), None, (RX, OY + 1.0, 0))
caixa("mansao_t", (5.6, 4.0, .6), OURO, None, (RX, OY + 1.0, 4.4))
for cx in (-1.8, -.6, .6, 1.8):
    caixa("col_ouro", (.35, .35, 4.4), OURO, None, (RX + cx, OY - .8, 0))
caixa("mansao_porta", (1.2, .1, 2.2), M.M("porta_r", (140, 40, 40)), None, (RX, OY - .7, 0), bevel=0)
caixa("piscina_b", (3.2, 2.0, .25), OURO, None, (RX, OY - 3.0, 0))
caixa("piscina_a", (2.8, 1.6, .05), M.M("agua15", (60, 190, 255), rough=.05, emis=.8), None, (RX, OY - 3.0, .22), bevel=0)
M.placa("RICO", (RX, OY - .8, 5.3), .7, (255, 200, 40))
caixa("barraco", (2.6, 2.4, 2.2), M.M("barraco", (150, 130, 110), rough=.9), None, (PX, OY + 1.0, 0))
t_ = caixa("barraco_t", (3.0, 2.8, .25), M.M("telha15", (120, 70, 40)), None, (PX, OY + 1.0, 2.2))
t_.rotation_euler = (0, math.radians(6), 0)
caixa("barraco_porta", (.8, .1, 1.5), M.M("porta_p", (100, 70, 40)), None, (PX, OY - .22, 0), bevel=0)
M.placa("POBRE", (PX, OY - .3, 2.9), .6, (200, 200, 210))
BALDE = vazio("balde", loc=(PX - .9, OY - 1.5, 0))
caixa("balde_c", (.5, .5, .55), M.M("balde", (90, 140, 230), rough=.3), BALDE)
caixa("balde_agua", (.42, .42, .04), M.M("agua15", (60, 190, 255), rough=.05, emis=.8), BALDE, (0, 0, .5), bevel=0)
LIMO, R1 = X.carrinho("limo", (255, 200, 40))
LIMO.scale = (2.0, 2.0, 1.6)
ROLI, R2 = X.carrinho("rolima", (190, 140, 80))
ROLI.scale = (.8, .8, .6)
BAND = [caixa("bandeirinha", (.3, .05, .35), M.M("band" + str(k % 4), [(255, 70, 90), (70, 170, 255), (255, 220, 60), (120, 255, 140)][k % 4], emis=.3), bevel=0)
        for k in range(10)]


def cena(t):
    M.luz(True)
    festa = t > FESTA
    LIMO.location = (RX - .6, OY - 5.4, 0) if t > I(3) else (0, 0, -50)
    LIMO.rotation_euler = (0, 0, math.radians(90))
    ROLI.location = (PX + 1.0, OY - 2.4, 0) if t > I(4) else (0, 0, -50)
    for k, b in enumerate(BAND):
        b.location = (PX - 1.8 + k * .4, OY - .25, 2.0 - abs(k - 4.5) * .06) if festa else (0, 0, -50)
    # Prefeito (rico) e Tuca (pobre)
    if t < I(7):
        mostra(PREF, RX + 1.6, OY - 2.0, olha=20 if t < FESTA else 60)
        PREF.pose(bracos="aceno" if I(1) < t < E(1) or I(3) < t < E(3) else "baixo", boca=boca_de("prefeito", t) if not festa else "o", perna=t)
    else:
        anda(PREF, t, I(7) + .2, I(8), (RX + 1.6, OY - 2.0), (PX - .2, OY - 2.6))
        PREF.pose(bracos="cima", perna=math.sin(t * 9), boca=boca_de("prefeito", t))
    mostra(TUCA, PX - .1, OY - 1.6, olha=-20 if not festa else 0, z=pulo((t - FESTA) % .8, 0, .45, .35) if festa else 0)
    TUCA.pose(bracos="frente" if I(2) < t < E(2) or I(4) < t < E(4) else ("cima" if festa else "baixo"), boca=boca_de("tuca", t) if not festa or falando(t) else "aberta")
    # festa na casa do pobre: todos chegam
    for i, b in enumerate(NPCS[:5]):
        if not festa:
            b.raiz.location = (0, 0, -50)
            continue
        dest = [(PX - 2.2, OY - 1.4), (PX + 2.4, OY - 1.2), (PX - 3.1, OY - 2.5), (PX + 3.2, OY - 2.4), (PX - 1.6, OY - .5)][i]
        ch = anda(b, t, FESTA + i * .25, FESTA + 1.5 + i * .25, (PX + 6, OY - 4 - i * .3), dest)
        b.pose(perna=math.sin(t * 9) if ch else 0, bracos="anda" if ch else "cima", boca="aberta")
        if not ch and t > FESTA + 1.5 + i * .25:
            mostra(b, dest[0], dest[1], olha=0, z=pulo((t + i * .2) % .9, 0, .45, .3))
    if festa:
        anda(LILI, t, FESTA - .2, FESTA + 1.2, (PX + 5, OY - 3.2), (PX + 1.1, OY - 1.6))
        LILI.pose(perna=math.sin(t * 9) if t < FESTA + 1.2 else 0, bracos="cima" if t > FESTA + 1.2 else "anda", boca=boca_de("lili", t))
        if t > FESTA + 1.2:
            mostra(LILI, PX + 1.1, OY - 1.6, olha=-10)
        M.confete(t, FESTA + .4, PX, OY - 1.5)
    X.poe_cao(PX + .8, OY - 1.0, olha=-30, t=t, z=pulo(t % .7, 0, .35, .25) if festa else 0)
    l = falando(t)
    if t < I(1):
        k = ease(t / 3)
        camera((OX, OY - 21 + 3 * k, 4.2), (OX, OY, 2.0), 30)
    elif l and l["quem"] == "prefeito" and t < I(7) or I(3) - .2 < t < I(4):
        camera((RX + .6, OY - 12.0, 4.4), (RX + .2, OY - 2.6, 1.7), 30)
    elif t < FESTA - .3:
        camera((PX + .2, OY - 8.6, 2.2), (PX + .1, OY - 1.0, 1.4), 30)
    elif t < I(7) + .2:
        camera((PX + .2, OY - 12.5, 2.8), (PX + .2, OY - 1.6, 1.6), 30)
    else:
        camera((PX - 1.6, OY - 14.0, 3.0), (PX - 1.4, OY - 1.6, 1.6), 30)

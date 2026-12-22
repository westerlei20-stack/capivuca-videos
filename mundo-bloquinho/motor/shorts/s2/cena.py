# Short 2 — A TORRE DE SORVETE do Tuca
import math
import motor as M
from motor import TUCA, LILI, NPCS, SX, mostra, camera, ease, lerp, boca_de, falando, caixa

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
QUEDA = E(4) - 1.6  # "ploft"
SFX = [("pop", I(1) + .2 + k * .55) for k in range(8)] + [("ding", I(3)), ("splat", QUEDA + .35), ("boing", QUEDA + .5),
                                                          ("fanfarra", I(6) + .3)]

CASQ = M.M("casq", (220, 160, 80))
CORES = [M.M("s_rosa", (255, 120, 170)), M.M("s_choc", (120, 70, 40)), M.M("s_baun", (255, 240, 200)), M.M("s_menta", (140, 230, 190))]
cone_t = caixa("cone_t", (.26, .26, .45), CASQ)
cone_l = caixa("cone_l", (.26, .26, .45), CASQ)
bolas = [caixa("bola", (.42, .42, .34), CORES[i % 4], bevel=.12) for i in range(9)]
bolas_l = [caixa("bola_l", (.42, .42, .34), CORES[(i + 2) % 4], bevel=.12) for i in range(2)]
TX, TY, LX, LY = SX - 1.0, 1.0, SX - 2.6, 1.1


def cena(t):
    M.luz(True)
    for i, b in enumerate(NPCS[:4]):  # moradores ao fundo
        mostra(b, SX + .8 + i * 1.1, 3.0, olha=200, z=0)
        b.pose(boca="aberta" if QUEDA < t < QUEDA + 2 else "sorriso", bracos="cima" if QUEDA < t < QUEDA + 2 else "baixo")
    caiu = t > QUEDA
    mostra(TUCA, TX, TY, olha=0)
    TUCA.pose(bracos="frente", coroa=False, boca=("o" if QUEDA < t < I(5) else boca_de("tuca", t)))
    mostra(LILI, LX, LY, olha=20 if t < I(6) else 50)
    LILI.pose(bracos="frente" if t > I(6) else "baixo", boca=("aberta" if QUEDA < t < I(5) else boca_de("lili", t)))
    # casquinha do Tuca na frente do corpo
    cx, cy, cz = TX + .85, TY - .4, 1.0
    cone_t.location = (cx, cy, cz)
    n = 0 if t < I(1) else min(len(bolas), 1 + int((t - I(1)) / .55))
    balanço = 0.0
    if I(2) < t < QUEDA:
        balanço = math.sin(t * 7) * min(1, (t - I(2)) / 4) * .35
    for k, o in enumerate(bolas):
        if k >= n:
            o.location = (0, 0, -50)
            continue
        h = cz + .45 + k * .3
        if not caiu:
            ang = balanço * (k / len(bolas))
            o.location = (cx + math.sin(ang) * (h - cz), cy, cz + .45 + (h - cz - .45) * math.cos(ang))
            o.rotation_euler = (0, ang, 0)
        else:
            q = ease((t - QUEDA) / .5)
            # caem na cabeça do Tuca e em volta
            alvo = (TX + ((k % 3) - 1) * .3, TY - .1 + ((k // 3) % 2) * .2, 2.3 + (k // 3) * .25) if k < 6 else \
                (TX + (k - 7) * .7, TY - .9, .15)
            o.location = (lerp(cx, alvo[0], q), lerp(cy, alvo[1], q), lerp(h, alvo[2], q) + math.sin(q * math.pi) * .6)
            o.rotation_euler = (q * 2, q * 1.3, 0)
    # casquinha da Lili (aparece quando ela oferece)
    if t > I(6) - .3:
        cone_l.location = (LX + .35, LY - .8, 1.0)
        for k, o in enumerate(bolas_l):
            o.location = (LX + .35, LY - .8, 1.45 + k * .3)
    else:
        cone_l.location = (0, 0, -50)
        for o in bolas_l:
            o.location = (0, 0, -50)
    # câmera vertical
    l = falando(t)
    if l and l["quem"] == "lili" and t < I(6):
        camera((LX + .4, LY - 3.6, 2.1), (LX, LY, 1.8), 30)
    elif I(1) < t < QUEDA:  # sobe junto com a torre
        topo = cz + .45 + n * .3
        camera((TX + .3, TY - 4.2, 1.6 + n * .12), (TX, TY - .6, min(topo, 3.6) * .75 + .5), 32)
    else:
        camera((SX - 1.8, -4.6, 2.3), (SX - 1.8, 1.0, 1.7), 28)

# Episódio 7 — OS TRUQUES DO BISCOITO
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, anda, cena_de, pulo, vazio
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
PULO_C = E(6) - 1.0      # Biscoito pula o bambolê
PULO_P = I(8) + 1.0      # Prefeito pula e entala
SOLTA = I(11) + .3       # crianças puxam e ele sai
SFX = [("ding", .4), ("ding", I(2) + .2), ("pop", I(4) + .3), ("whoosh", PULO_C), ("fanfarra", PULO_C + .7), ("whoosh", PULO_P),
       ("boing", PULO_P + .45), ("splat", SOLTA), ("boing", SOLTA + .1), ("fanfarra", I(12))]

BX, BY = -2.5, -1.0  # área de treino (grama na frente da praça)
aro = vazio("bambole", loc=(BX, BY, 0))
COR_A = [M.M("aro" + str(k), c) for k, c in enumerate([(255, 60, 120), (255, 210, 40), (60, 200, 230)])]
for a in range(16):
    ang = math.radians(a * 22.5)
    o = caixa("aro_p", (.16, .16, .3), COR_A[a % 3], aro, (math.cos(ang) * .85, 0, math.sin(ang) * .85), bevel=.03)
    o.rotation_euler = (0, -ang, 0)
for sx in (-1.1, 1.1):
    caixa("aro_pe", (.12, .4, .6), M.M("aro_pe", (230, 230, 230)), aro, (sx * .9, 0, -1.0))
OSSO = caixa("osso", (.32, .1, .1), M.BRANCO, bevel=.04)


def poe_aro(z=1.05, x=BX, y=BY, rot=0.0):
    aro.location = (x, y, z)
    aro.rotation_euler = (0, 0, math.radians(rot))


def cena(t):
    M.luz(True)
    c, tc = cena_de(t)
    OSSO.location = (0, 0, -50)
    for i, b in enumerate(NPCS[:4]):  # vizinhos olhando
        mostra(b, BX - 5 + i * 1.1 + (6.5 if i > 1 else 0), BY + 2.6, olha=0 if i < 2 else 0)
        rindo = t > SOLTA
        b.pose(bracos="cima" if rindo or PULO_C < t < PULO_C + 1.5 else "baixo", boca="aberta" if rindo or PULO_P < t < SOLTA else "sorriso")
    if c == "treino":
        poe_aro(z=-50)
        mostra(LILI, BX - 1.6, BY - .2, olha=50)
        LILI.pose(bracos="frente" if I(1) < t < E(1) + .5 else "baixo", boca=boca_de("lili", t))
        mostra(TUCA, BX + 1.7, BY - .2, olha=-50)
        TUCA.pose(bracos="frente" if I(3) < t < E(4) else "baixo", boca=boca_de("tuca", t))
        senta = I(2) - .2 < t < I(3)
        da_pata = I(4) - .2 < t
        X.poe_cao(BX + (.6 if da_pata else 0), BY - 1.0, olha=-40 if da_pata else 0, t=t, z=.12 if senta else 0)
        X.cao.rotation_euler = (-.45 if senta else 0, 0, math.radians(-40 if da_pata else 0))
        if da_pata:
            OSSO.location = (BX + 1.2, BY - .85, 1.0)
        if t < I(1):
            camera((BX + 1.5, -10, 3.5), (BX, BY, .8), 30)
        elif t < I(3):
            camera((BX + .4, -6.6, 2.1), (BX, BY - .5, 1.0), 30)
        else:
            camera((BX + 1.0, -6.8, 2.2), (BX + .6, BY - .4, 1.1), 30)
        return
    if c == "pulo":
        poe_aro()
        mostra(LILI, BX - 2.2, BY - .6, olha=60)
        LILI.pose(bracos="frente" if I(5) < t < E(5) else ("cima" if PULO_C < t < PULO_C + 1.2 else "baixo"),
                  boca="aberta" if PULO_P < t < I(9) else boca_de("lili", t))
        mostra(TUCA, BX + 2.4, BY - .7, olha=-60)
        TUCA.pose(bracos="cima" if PULO_C < t < PULO_C + 1.2 else "baixo", boca="aberta" if PULO_P < t < I(9) else boca_de("tuca", t))
        # Biscoito corre e pula pelo aro (de -x para +x)
        if t < PULO_C - .8:
            X.poe_cao(BX, BY + 2.6, olha=0, t=t)
        elif t < PULO_C + .9:
            k = ease((t - PULO_C + .8) / 1.7)
            y = lerp(BY + 2.6, BY - 2.4, k)
            X.poe_cao(BX, y, olha=0, t=t, z=max(0, .75 - abs(y - BY) * .3))
        else:
            X.poe_cao(BX + .3, BY - 2.4, olha=-20, t=t)
        # Prefeito entra, pula e entala
        if t < PULO_P - .6:
            anda(PREF, t, I(7), I(7) + 1.5, (BX - 5, BY + 3), (BX, BY + 1.8))
            PREF.pose(perna=math.sin(t * 7) if t < I(7) + 1.5 else 0, bracos="aceno" if t > I(7) + 1.5 else "anda",
                      boca=boca_de("prefeito", t))
            if t >= I(7) + 1.5:
                mostra(PREF, BX, BY + 1.8, olha=0)
        else:
            k = ease((t - PULO_P + .6) / 1.0)
            mostra(PREF, BX, lerp(BY + 1.8, BY, k), z=math.sin(k * math.pi) * .5, olha=0)
            PREF.pose(bracos="frente", boca="o" if t < I(9) else boca_de("prefeito", t),
                      perna=math.sin(t * 12) * .8 if t > PULO_P + .4 else 0)
            if k >= 1:  # aro fica preso na cintura
                poe_aro(z=1.0 + .05 * math.sin(t * 9), x=BX, y=BY, rot=0)
        if t < I(6):
            camera((BX + 1, -8.5, 2.2), (BX, BY, 1.0), 30)
        elif t < I(7):
            camera((BX + .2, -6.2, 1.4), (BX, BY, .9), 30)
        else:
            camera((BX + .6, -8.0, 2.4), (BX, BY, 1.2), 30)
        return
    # fim: Tuca e Lili puxam o prefeito; todos riem
    solto = t > SOLTA
    mostra(PREF, BX, BY - (0 if not solto else .3), z=0, olha=0)
    PREF.pose(bracos="frente" if not solto else "cima", boca="aberta" if solto else boca_de("prefeito", t), perna=math.sin(t * 12) * .5 if not solto else 0)
    puxa = math.sin(t * 8) * .08
    mostra(TUCA, BX - 1.5 - puxa, BY - .3, olha=90 if not solto else 20)
    TUCA.pose(bracos="frente" if not solto else "cima", boca=boca_de("tuca", t) if not solto else "aberta")
    mostra(LILI, BX + 1.5 + puxa, BY - .3, olha=-90 if not solto else -20, z=pulo(t, I(12), .6, .4))
    LILI.pose(bracos="frente" if not solto else "aceno", boca=boca_de("lili", t), perna=t)
    if not solto:
        poe_aro(z=1.0, x=BX, y=BY)
    else:
        k = ease((t - SOLTA) / .5)
        poe_aro(z=lerp(1.0, 1.05, k), x=lerp(BX, BX + 2.6, k), y=BY + 1.2, rot=20)
    X.poe_cao(BX + 2.0, BY - .9, olha=-40, t=t, z=pulo(t % .7, 0, .35, .25) if solto else 0)
    if t > I(12):
        M.confete(t, I(12), BX, BY)
    camera((BX + .2, -7.6, 2.2), (BX, BY, 1.1), 30)

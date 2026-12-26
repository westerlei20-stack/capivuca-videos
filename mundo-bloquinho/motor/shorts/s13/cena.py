# Short 13 — NOOB vs PRO no parkour de lava
import math
import motor as M
from motor import TUCA, LILI, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX = -40.0
YS = [0.0, 1.7, 3.4, 5.1, 6.8, 8.5, 10.4]  # largada, 5 blocos, chegada
XS = [0.0, .7, -.6, .6, -.5, .3, 0.0]
ZT = .6
LILI_PULOS = [I(1) + .5 + k * .42 for k in range(6)]
QUEDAS = [I(4) + .2, I(6) - .6]
ESCADA = I(8) - .2
SFX = [("ding", .3)] + [("pop", t + .35) for t in LILI_PULOS] + [("fanfarra", LILI_PULOS[-1] + .5)] + \
      [x for q in QUEDAS for x in (("boing", q), ("splat", q + .55), ("whoosh", q + 1.0))] + [("ding", ESCADA), ("fanfarra", I(9))]

LAVA = caixa("lava", (9, 13, .05), M.M("lava", (255, 50, 0), rough=.3, emis=4.0), None, (OX, 5.2, .02), bevel=0)
caixa("lava_borda", (9.4, 13.4, .03), M.M("lava_b", (90, 30, 20)), None, (OX, 5.2, 0), bevel=0)
PEDRA = M.M("bloco_obby", (90, 200, 255), rough=.3)
for k, (x, y) in enumerate(zip(XS, YS)):
    if k == 0:
        caixa("largada", (2.4, 2.4, ZT), M.M("pedra", (160, 160, 170)), None, (OX, y - .6, 0))
    elif k == len(YS) - 1:
        caixa("chegada", (2.6, 2.2, ZT), M.M("ouro", (255, 200, 40), rough=.2, metal=.6), None, (OX, y + .3, 0))
    else:
        caixa("bloco", (.9, .9, ZT), PEDRA, None, (OX + x, y, 0))
M.placa("CHEGADA", (OX, y + 1.45, 1.6), .45, (220, 40, 40))
caixa("faixa_cheg", (2.8, .1, .5), M.M("faixa_c", (255, 255, 255), emis=.3), None, (OX, y + 1.42, 1.35))
for sx in (-1.3, 1.3):
    caixa("poste_c", (.15, .15, 1.9), M.M("poste", (230, 230, 230)), None, (OX + sx, y + 1.42, 0))
ESC = vazio("escada_noob", loc=(0, 0, -50))
MAD = M.M("madeira", (170, 120, 70))
for sx in (-.45, .45):
    caixa("esc_lado", (.12, 10.4, .12), MAD, ESC, (sx, 0, 0), bevel=0)
for k in range(15):
    caixa("esc_degrau", (1.0, .14, .1), MAD, ESC, (0, -5.0 + k * .72, 0), bevel=0)
BRILHO = caixa("respawn", (1.2, 1.2, 2.4), M.M("respawn", (255, 255, 255), emis=3), bevel=0)


def hop(t, t0, a, b, dur=.38, h=.7):
    k = max(0.0, min(1.0, (t - t0) / dur))
    return lerp(a[0], b[0], k), lerp(a[1], b[1], k), ZT + math.sin(k * math.pi) * h, 0 < k < 1


def pos_lili(t):
    p = (OX + XS[0] + .5, YS[0] - .6)
    for k, t0 in enumerate(LILI_PULOS):
        if t < t0:
            return p[0], p[1], ZT, False
        nxt = (OX + XS[k + 1] + (.8 if k + 1 == len(YS) - 1 else 0), YS[k + 1] + (.3 if k + 1 == len(YS) - 1 else 0))
        if t < t0 + .38:
            return hop(t, t0, p, nxt)
        p = nxt
    return p[0], p[1], ZT, False


def pos_tuca(t):
    base = (OX - .5, YS[0] - .6)
    for q in QUEDAS:
        if q <= t < q + 1.0:  # pula, cai na lava, afunda
            k = (t - q)
            if k < .55:
                kk = k / .55
                return lerp(base[0], OX + .1, kk), lerp(base[1], 2.55, kk), ZT + math.sin(kk * math.pi) * .8 - kk * (ZT + .1), "cai"
            return OX + .1, 2.55, -.1 - (k - .55) * 2.2, "afunda"
    if t >= ESCADA + .6:  # anda pela escada até a chegada
        k = ease((t - ESCADA - .6) / 2.6)
        return lerp(OX, OX - .6, max(0, (k - .8) / .2)), lerp(base[1] + .9, YS[-1] + .1, k), ZT + .12, "anda" if k < 1 else "fim"
    return base[0], base[1], ZT, "parado"


def cena(t):
    M.luz(True)
    x, y, z, pulando = pos_lili(t)
    mostra(LILI, x, y, z=z, olha=180 if LILI_PULOS[0] - .2 < t < LILI_PULOS[-1] + .4 else (0 if t > LILI_PULOS[-1] else 20))
    LILI.pose(bracos="cima" if pulando or LILI_PULOS[-1] + .4 < t < I(3) else ("frente" if I(9) < t < E(9) else "baixo"),
              boca=boca_de("lili", t), perna=.8 if pulando else 0)
    tx, ty, tz, est = pos_tuca(t)
    mostra(TUCA, tx, ty, z=tz, olha=180 if est in ("cai", "afunda", "anda") else (0 if est == "fim" else 20))
    TUCA.pose(bracos="cima" if est in ("cai", "afunda") or est == "fim" else ("anda" if est == "anda" else ("frente" if I(3) < t < E(3) else "baixo")),
              boca="aberta" if est in ("cai", "afunda") else boca_de("tuca", t), perna=math.sin(t * 9) if est == "anda" else 0)
    BRILHO.location = (0, 0, -50)
    for q in QUEDAS:
        if q + 1.0 <= t < q + 1.25:
            BRILHO.location = (OX - .5, YS[0] - .6, ZT)
    ESC.location = (OX, (YS[0] + YS[-1]) / 2, ZT + .02) if t > ESCADA else (0, 0, -50)
    X.poe_cao(OX + 3.0, YS[0] - 2.6, olha=-30, t=t)
    l = falando(t)
    if t < I(1):
        k = ease(t / 3)
        camera((OX + 2.5, -7.5 + k, 6 - k), (OX, 4.5, 0), 26)
    elif t < I(3):  # acompanha a Lili por trás
        camera((OX + 1.8, y - 6.2, 4.2), (OX, y + 1.5, .8), 28)
    elif t < ESCADA:
        camera((OX + 3.2, YS[0] - 6.0, 4.2), (OX, YS[1] + .6, .3), 28)
    elif t < ESCADA + 3.4 and est != "fim":
        camera((OX + 2.2, ty - 5.5, 3.6), (OX, ty + 1.2, .8), 28)
    else:
        camera((OX + .2, YS[-1] - 5.6, 2.8), (OX + .1, YS[-1] + .3, 1.5), 30)

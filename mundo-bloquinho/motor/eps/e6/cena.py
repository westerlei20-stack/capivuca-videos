# Episódio 6 — PIQUENIQUE COM ARCO-ÍRIS
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, anda, cena_de, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
CHUVA0, CHUVA1 = I(5), I(9) - .3
SFX = [("ding", .5), ("pop", I(1) + .4), ("boing", I(2) + 1.2), ("whoosh", I(3) + .5), ("splat", CHUVA0 + .2), ("whoosh", I(6)),
       ("ding", I(9) + 1.5), ("fanfarra", I(10)), ("pop", I(13) + .5)]

GX_, GY_ = 6.5, -1.0  # toalha do piquenique (na grama à direita da praça)
caixa("toalha", (3.0, 2.2, .04), M.M("toalha_xadrez", (230, 60, 60)), None, (GX_, GY_, 0), bevel=0)
for i in range(3):
    for j in range(2):
        caixa("xadrez", (.5, .37, .045), M.BRANCO, None, (GX_ - 1.0 + i * 1.0, GY_ - .55 + j * 1.1, 0), bevel=0)
caixa("cesta", (.7, .45, .45), M.M("cesta", (200, 140, 70)), None, (GX_ - .9, GY_ + .5, .04))
caixa("bolo", (.6, .6, .35), M.M("chocolate", (100, 55, 30)), None, (GX_ + .2, GY_ + .2, .04), bevel=.05)
caixa("cobertura", (.62, .62, .08), M.M("cobertura", (255, 240, 240)), None, (GX_ + .2, GY_ + .2, .39), bevel=.03)
caixa("suco", (.22, .22, .4), M.M("suco", (255, 150, 30), rough=.1), None, (GX_ + 1.0, GY_ + .5, .04))
caixa("sand", (.5, .4, .15), M.M("pao", (240, 200, 130)), None, (GX_ + .9, GY_ - .4, .04))
BOLA = caixa("bola_b", (.36, .36, .36), M.M("bola_azul", (60, 120, 240)), bevel=.12)

NUVEM = M.vazio("nuvem")
NUV = M.M("nuvem", (110, 115, 130), rough=.9)
for dx, dz, s in ((0, 0, 2.2), (1.6, -.2, 1.7), (-1.6, -.3, 1.6), (.7, .7, 1.5)):
    caixa("nuv", (s * 1.3, s, s * .7), NUV, NUVEM, (dx, 0, dz), bevel=.2)
rr = random.Random(7)
GOTAS = [(caixa("gota", (.07, .07, .4), M.M("gota", (120, 180, 255), emis=.4), bevel=0), rr.uniform(-12, 12), rr.uniform(-6, 4),
          rr.uniform(0, 1)) for _ in range(220)]
ARCO = []
for k, cor in enumerate([(240, 60, 60), (255, 150, 40), (255, 220, 50), (80, 200, 90), (60, 140, 240), (150, 80, 210)]):
    m = M.M("arco" + str(k), cor, emis=.6)
    r = 15 - k * .8
    for a in range(31):
        ang = math.radians(a * 6)
        ARCO.append((caixa("arco", (.9, .4, .8), m, bevel=0), (GX_ - 2 + math.cos(ang) * r, 26, math.sin(ang) * r - 2)))


def cena(t):
    c, tc = cena_de(t)
    nublado = I(3) < t < CHUVA1 + 1.5
    M.luz(True)
    if nublado:
        k = min(1, (t - I(3)) / 3) * (1 - max(0, min(1, (t - CHUVA1) / 1.5)))
        M.ceu((lerp(140, 120, k), lerp(200, 125, k), lerp(255, 140, k)), 1.0 - .45 * k)
        M.sol_d.energy = 3.0 - 2.0 * k
    # nuvem chega e vai embora
    if I(3) - .5 < t < CHUVA1 + 2:
        k = ease((t - I(3) + .5) / 4)
        sai = ease((t - CHUVA1) / 2)
        NUVEM.location = (lerp(-18, GX_ - 1, k) + sai * 25, 0, 7.5)
    else:
        NUVEM.location = (0, 0, -50)
    for o, x0, y0, ph in GOTAS:
        if CHUVA0 < t < CHUVA1:
            z = 7 - ((t * 9 + ph * 7) % 7)
            o.location = (GX_ + x0 * .8, y0, z)
        else:
            o.location = (0, 0, -50)
    for o, p in ARCO:
        o.location = p if t > I(9) + 1.2 else (0, 0, -50)
    # personagens
    if c == "pic":
        mostra(LILI, GX_ - 1.9, GY_ - .3, olha=60)
        LILI.pose(bracos="frente" if I(1) < t < E(1) else ("frente" if I(4) < t < E(4) else "baixo"), boca=boca_de("lili", t))
        mostra(TUCA, GX_ + 2.0, GY_ - .4, olha=-60)
        TUCA.pose(bracos="cima" if I(2) < t < I(2) + 1.3 else "baixo", boca=boca_de("tuca", t))
        # bola jogada para o Biscoito
        tb = (t - I(2) - 1.2) / 1.3
        if 0 < tb < 1:
            BOLA.location = (lerp(GX_ + 2.0, GX_ + 3.8, tb), lerp(GY_ - .4, GY_ - 3, tb), 1.6 + math.sin(tb * math.pi) * 1.5 - tb * 1.4)
        elif tb >= 1:
            BOLA.location = (GX_ + .6, GY_ - 1.4, .18)
        else:
            BOLA.location = (GX_ + 2.3, GY_ - .4, 1.1)
        corre = 0 < tb < 1.6
        X.poe_cao(GX_ + .6 + (3.2 * math.sin(min(1, tb) * math.pi) if corre else 0), GY_ - 1.6 - (1.2 * math.sin(min(1, tb) * math.pi) if corre else 0),
                  olha=-60 if corre else 0, t=t, z=pulo(t % .5, 0, .3, .12) if corre else 0)
        if t < I(3):
            k = ease(t / 4)
            camera((GX_ + 3 - k * 2, -9.5, 4.5 - k * 1.5), (GX_, GY_, .6), 30)
        elif t < I(4):  # olha a nuvem chegando
            camera((GX_ + 4.5, -8.5, 1.6), (GX_ - 2, 0, 4.5), 30)
        else:
            camera((GX_ - .4, -6.4, 1.9), (GX_ - 1.2, GY_, 1.3), 34)
        return
    if c == "chuva":
        # correm para a varanda da prefeitura
        anda(TUCA, t, I(6) - .2, I(7) + .5, (GX_ + 2.0, GY_ - .4), (1.6, 6.0))
        anda(LILI, t, I(6), I(7) + .8, (GX_ - 1.9, GY_ - .3), (-.4, 6.0))
        a = I(6) - .2 < t < I(7) + .8
        TUCA.pose(perna=math.sin(t * 10) if a else 0, bracos="cima" if a else "baixo", boca=boca_de("tuca", t))
        LILI.pose(perna=math.sin(t * 10) if a else 0, bracos="cima" if a else "baixo", boca=boca_de("lili", t))
        if t > I(7) + .8:
            mostra(TUCA, 1.6, 6.0, olha=10)
            mostra(LILI, -.4, 6.0, olha=-10)
            LILI.pose(boca=boca_de("lili", t))
        mostra(PREF, 3.2, 6.2, olha=-40)
        PREF.pose(bracos="aceno" if I(7) < t < E(7) else "baixo", boca=boca_de("prefeito", t), perna=t)
        X.poe_cao(.6, 5.6, olha=0, t=t, feliz=False) if t > I(7) else X.poe_cao(lerp(GX_ + .6, .6, ease((t - I(6)) / 2)), lerp(GY_ - 1.6, 5.6, ease((t - I(6)) / 2)), olha=180, t=t)
        BOLA.location = (GX_ + .6, GY_ - 1.4, .18)
        if t < I(6):
            camera((GX_ + 1, -9, 3.0), (GX_, GY_, 1.0), 30)
        else:
            camera((1.3, -2.8, 2.6), (1.3, 6.2, 1.8), 34)
        return
    # arco-íris: voltam para a toalha
    BOLA.location = (GX_ + .6, GY_ - 1.4, .18)
    voltam = t < I(11)
    anda(TUCA, t, I(9) + .5, I(10) + .6, (1.6, 6.0), (GX_ + 2.0, GY_ - .4))
    anda(LILI, t, I(9) + .8, I(11) - .2, (-.4, 6.0), (GX_ - 1.9, GY_ - .3))
    anda(PREF, t, I(11), I(12), (3.2, 6.2), (GX_ + .3, GY_ + 1.7))
    ta, la = I(9) + .5 < t < I(10) + .6, I(9) + .8 < t < I(11) - .2
    TUCA.pose(perna=math.sin(t * 8) if ta else 0, bracos="cima" if I(10) < t < E(10) else ("anda" if ta else "baixo"), boca=boca_de("tuca", t))
    LILI.pose(perna=math.sin(t * 8) if la else 0, bracos="cima" if I(11) < t < E(11) else ("anda" if la else "baixo"), boca=boca_de("lili", t))
    PREF.pose(perna=math.sin(t * 7) if I(11) < t < I(12) else 0, boca=boca_de("prefeito", t), bracos="frente" if t > I(13) else "baixo")
    if t > I(10) + .6: mostra(TUCA, GX_ + 2.0, GY_ - .4, olha=-40)
    if t > I(11) - .2: mostra(LILI, GX_ - 1.9, GY_ - .3, olha=40)
    if t > I(12): mostra(PREF, GX_ + .3, GY_ + 1.7, olha=0)
    X.poe_cao(GX_ + .6, GY_ - 1.6, olha=0, t=t)
    if t < I(10) + .5:
        camera((GX_ - 1, -10, 1.0), (GX_ - 1, 8, 5.0), 28)  # câmera olha o arco-íris
    else:
        camera((GX_ + .2, -8.4, 2.6), (GX_ + .2, GY_ + 3, 2.4), 28)

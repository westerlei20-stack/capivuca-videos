# Episódio 5 — A GRANDE CORRIDA DE CARRINHOS
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, cena_de, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
JA = E(1) - .3
SFX = [("ding", I(1) + 1.2), ("ding", I(1) + 1.9), ("fanfarra", JA), ("whoosh", JA + .3), ("whoosh", I(3)), ("boing", I(5) + 1.5),
       ("splat", I(6) + 1.0), ("boing", I(8) + .8), ("whoosh", E(9)), ("fanfarra", I(10) + 1.4), ("ding", I(11) + .5)]

Y_T, Y_L = -6.0, -7.4  # faixas da pista (rua em y=-6.5)
X0, XC, XP = -4.0, 34.0, 16.0  # largada, chegada, onde o Biscoito atravessa
BR = M.M("branco_l", (255, 255, 255))
for k in range(8):
    caixa("largada", (.25, .38, .02), BR if k % 2 else M.PRETO, None, (X0 + .9, -8.0 + k * .4, 0), bevel=0)
    caixa("chegada", (.25, .38, .02), BR if k % 2 else M.PRETO, None, (XC + .6, -8.0 + k * .4, 0), bevel=0)
for sy in (-8.6, -4.6):
    caixa("poste", (.18, .18, 3.2), M.M("poste", (230, 230, 230)), None, (XC + .6, sy, 0))
caixa("faixa_cheg", (.1, 4.2, .8), M.M("faixa_ch", (255, 200, 0), emis=.2), None, (XC + .6, -6.6, 2.6))
M.placa("CHEGADA", (XC + .53, -6.6, 2.75), .45, (200, 40, 40), rot=(90, 0, -90))
CT, RT = X.carrinho("carro_t", (230, 50, 40))
CL, RL = X.carrinho("carro_l", (150, 70, 210))
MEDALHAS = [caixa("medalha", (.26, .06, .26), M.M("ouro", (255, 190, 40), rough=.2, metal=1.0), bevel=.03) for _ in range(3)]


def pos_carros(t):
    """posição x dos carros no tempo t"""
    if t < JA:
        return X0, X0
    if t < I(6) + .4:  # correm; o Tuca um pouco na frente
        k = (t - JA) / (I(6) + .4 - JA)
        return X0 + (XP - 2.6 - X0) * ease(k) * 1.0, X0 + (XP - 3.4 - X0) * ease(k)
    if t < E(9):
        return XP - 2.6, XP - 3.4
    k = ease((t - E(9)) / (I(10) + 1.6 - E(9)))
    return lerp(XP - 2.6, XC + 1.5, k), lerp(XP - 3.4, XC + 1.5, k)


def cena(t):
    M.luz(True)
    c, tc = cena_de(t)
    xt, xl = pos_carros(t)
    for car, rodas, x, y in ((CT, RT, xt, Y_T), (CL, RL, xl, Y_L)):
        car.location = (x, y, 0)
        car.rotation_euler = (0, 0, math.radians(90))  # frente para +x
        for r in rodas:
            r.rotation_euler = (x * 2.5, 0, 0)
    corre = JA < t < I(6) + .4 or E(9) < t < I(10) + 1.6
    mostra(TUCA, xt, Y_T, z=.15, olha=90 if t > JA else 30)
    TUCA.pose(bracos="frente" if corre or t < I(7) else ("cima" if t > I(10) + 1.6 else "baixo"), boca=boca_de("tuca", t))
    mostra(LILI, xl, Y_L, z=.15, olha=90 if t > JA else 30)
    LILI.pose(bracos="frente" if corre or I(6) < t < E(6) else ("cima" if t > I(10) + 1.6 else "baixo"),
              boca="aberta" if I(5) + 1.5 < t < I(6) else boca_de("lili", t))
    # Biscoito atravessa a pista e pula no carrinho da Lili
    if t < I(5) + 1.0:
        X.cao.location = (0, 0, -50)
    elif t < I(8) + .6:
        k = ease((t - I(5) - 1.0) / 2.2)
        X.poe_cao(XP, lerp(-3.6, -9.0, k) if k < 1 else -9.0, olha=180 if k < 1 else 90, t=t,
                  z=pulo(t % .5, 0, .3, .12) if k < 1 else 0)
        if t > I(7):
            X.poe_cao(XP - 1.6, -8.6, olha=-90, t=t)
    elif t < I(8) + 1.3:
        k = ease((t - I(8) - .6) / .7)
        X.poe_cao(lerp(XP - 1.6, xl + .05, k), lerp(-8.6, Y_L + .55, k), z=lerp(0, .5, k) + math.sin(k * math.pi) * 1.2, olha=90, t=t)
    else:
        X.poe_cao(xl + .05, Y_L + .55, z=.5, olha=90, t=t)
    # público e prefeito
    if c == "largada":
        mostra(PREF, X0 + 2.4, -3.9, olha=-30)
        PREF.pose(bracos="cima" if t > JA - .4 else "aceno", boca=boca_de("prefeito", t), perna=t)
        for i, b in enumerate(NPCS[:5]):
            mostra(b, X0 - 3 + i * 1.2, -3.6, olha=-10)
            b.pose(bracos="cima" if t > JA else "baixo", boca="aberta" if t > JA else "sorriso")
        if t < I(1):
            camera((X0 + 5, -14, 3.6), (X0 + .5, -6.2, 1.0), 30)
        else:
            camera((X0 + 4.5, -11.5, 2.4), (X0 + 1, -5.5, 1.3), 32)
        return
    if c == "corrida":
        l = falando(t)
        if I(5) < t < I(7):  # mostra o Biscoito na pista
            camera((XP + 4, -12.5, 3.0), (XP - 1.5, -6.5, .6), 30)
        elif t > I(8) - .3:
            camera((XP + 1.5, -11.8, 2.2), (XP - 3, -6.8, .9), 32)
        elif l and l["quem"] == "tuca":
            camera((xt + 3.4, -3.0, 1.8), (xt, Y_T, 1.1), 34)
        elif l and l["quem"] == "lili":
            camera((xl + 3.4, -10.6, 1.8), (xl, Y_L, 1.1), 34)
        else:
            camera(((xt + xl) / 2 + 6.5, -12.5, 2.6), ((xt + xl) / 2 + .5, -6.7, .9), 30)
        return
    # chegada: público comemora
    mostra(PREF, XC + 3.2, -3.9, olha=-40)
    PREF.pose(bracos="aceno" if t > I(11) else "baixo", boca=boca_de("prefeito", t), perna=t)
    for i, b in enumerate(NPCS[:7]):
        mostra(b, XC - 4 + i * 1.1, -3.6, olha=-10, z=pulo((t - I(10)) % 1.2, .1 * i, .45, .3) if t > I(10) + 1.6 else 0)
        b.pose(bracos="cima" if t > I(10) + 1.6 else "baixo", boca="aberta" if t > I(10) + 1.6 else "sorriso")
    for j, m in enumerate(MEDALHAS):
        m.location = (0, 0, -50)
        if t > I(11) + .5:
            m.location = [(xt + .28, Y_T, 1.15), (xl + .28, Y_L, 1.15), (xl + .4, Y_L + .55, .95)][j]
            m.rotation_euler = (0, 0, math.radians(90))
    if t > I(10) + 1.6:
        M.confete(t, I(10) + 1.6, XC, -6.5)
    l = falando(t)
    if t < I(10) + 1.8:
        camera((XC + 7, -13.0, 3.0), (XC + .5, -6.6, 1.2), 30)
    elif l and l["quem"] == "prefeito":
        camera((XC + 4.4, -8.6, 2.4), (XC + 3.2, -4.2, 2.0), 34)
    else:
        camera((XC + 6.5, -11.5, 2.4), (XC + 1.2, -6.6, 1.1), 32)

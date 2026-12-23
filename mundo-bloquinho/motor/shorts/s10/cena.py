# Short 10 — QUEM PULA MAIS ALTO NO ANO NOVO?
import math, random
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
PT, PL, PC = I(3) + .2, I(3) + 1.8, I(4) + 1.2
SFX = [("ding", .4), ("ding", I(2) + .4), ("ding", I(2) + 1.0), ("ding", I(2) + 1.6), ("boing", PT), ("boing", PL), ("boing", PC),
       ("fanfarra", PC + .9), ("fanfarra", I(5))]
rf = random.Random(8)
FOG = [(caixa("f_s10", (.3, .3, .3), M.M("fs10_" + str(k % 4), [(255, 70, 90), (70, 170, 255), (255, 220, 60), (120, 255, 140)][k % 4], emis=8), bevel=0),
        rf.uniform(0, 6.28), rf.uniform(-1, 1), k // 18) for k in range(54)]


def cena(t):
    M.luz(False)
    M.ceu((60, 60, 130), .5)
    M.sol_d.energy = 1.5
    for o, a, b, n in FOG:
        tt = (t - 1.0 - n * 1.3) % 4.0
        r = 2.2 * (1 - (1 - min(1, tt / .8)) ** 2)
        cx = [-1.5, 1.8, .2][n]
        o.location = (cx + math.cos(a) * math.sqrt(1 - b * b) * r, 9, 7.5 + b * r - tt * tt * .5) if tt < 1.6 else (0, 0, -50)
    mostra(TUCA, -.9, -.6, olha=15, z=pulo(t, PT, .8, 1.2))
    TUCA.pose(bracos="cima" if PT < t < PT + .8 or t > PC else ("frente" if I(1) < t < E(1) else "baixo"), boca=boca_de("tuca", t) if t < PT else "aberta")
    mostra(LILI, .6, -.8, olha=-15, z=pulo(t, PL, .9, 1.7))
    LILI.pose(bracos="cima" if PL < t < PL + .9 or t > I(5) else ("frente" if I(2) < t < E(2) else "baixo"), boca=boca_de("lili", t))
    mostra(PREF, 2.1, .3, olha=-30)
    PREF.pose(bracos="aceno" if t > PC else "baixo", boca="aberta" if t > PC else "sorriso", perna=t)
    # Biscoito pula em cima do palco (atrás deles)
    if t < PC:
        X.poe_cao(-.1, -1.6, olha=0, t=t)
    elif t < PC + .9:
        k = ease((t - PC) / .9)
        X.poe_cao(lerp(-.1, -2.2, k), lerp(-1.6, 2.4, k), z=lerp(0, .55, k) + math.sin(k * math.pi) * 2.2, olha=180 if k < .9 else 0, t=t)
    else:
        X.poe_cao(-2.2, 2.4, z=.55 + pulo((t - PC) % .7, 0, .35, .3), olha=0, t=t)
    if t > PC + .9:
        M.confete(t, PC + .9, 0, 0)
    if t < I(1):
        camera((0, -9.5, 2.6), (0, 1, 3.0), 30)
    else:
        camera((.1, -8.4, 2.2), (.1, .4, 1.7), 30)

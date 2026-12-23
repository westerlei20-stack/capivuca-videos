# Episódio 10 — O RELÓGIO DA PRAÇA PAROU! (véspera de Ano Novo)
import math, random
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, cena_de, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
CLIQUE = I(7) + .3
MEIANOITE = E(9) - .2
SFX = [("ding", .4), ("boing", I(2) + .4), ("whoosh", I(4)), ("pop", I(6) + 1.2), ("pop", I(6) + 1.9), ("ding", CLIQUE),
       ("ding", I(9) + .3), ("ding", I(9) + 1.0), ("ding", I(9) + 1.7), ("fanfarra", MEIANOITE), ("ding", MEIANOITE + 1.2)]

CX, CY, CZ = 0, 7.42, 5.85  # centro do relógio, na cúpula
caixa("rel_borda", (1.5, .12, 1.5), M.M("rel_borda", (230, 180, 40), rough=.3, metal=.6), None, (CX, CY + .02, CZ - .75), bevel=.15)
caixa("rel_face", (1.3, .1, 1.3), M.M("rel_face", (255, 252, 235), emis=.25), None, (CX, CY - .03, CZ - .65), bevel=.1)
for k in range(12):
    a = math.radians(k * 30)
    caixa("rel_marca", (.07, .05, .12 if k % 3 else .2), M.PRETO, None, (CX + math.sin(a) * .5, CY - .1, CZ + math.cos(a) * .5 - .06), bevel=0)
ponteiros = []
for nome, comp, larg in (("hora", .32, .08), ("minuto", .48, .05)):
    piv = vazio("piv_" + nome, loc=(CX, CY - .14, CZ))
    caixa("pont_" + nome, (larg, .03, comp), M.PRETO, piv, (0, 0, 0), bevel=0)
    ponteiros.append(piv)
# escada encostada na prefeitura
for k in range(9):
    caixa("degrau", (1.0, .5, .12), M.M("madeira", (170, 120, 70)), None, (-3.3, 6.1 + k * .1, .3 + k * .57))
for sx in (-.5, .5):
    t_ = caixa("escada_lado", (.1, .1, 5.4), M.M("madeira", (170, 120, 70)), None, (-3.3 + sx, 6.4, 0))
    t_.rotation_euler = (math.radians(-10), 0, 0)
ENG = vazio("engrenagem")
OURO = M.M("engr", (240, 190, 50), rough=.3, metal=.7)
caixa("eng_c", (.5, .14, .5), OURO, ENG, (0, 0, -.25), bevel=.05)
for k in range(4):
    d = caixa("eng_d", (.18, .12, .78), OURO, ENG, (0, 0, -.39), bevel=.02)
    d.rotation_euler = (0, math.radians(k * 45), 0)
    d.location = (0, 0, 0)
rf = random.Random(5)
FOG = [(caixa("f10", (.38, .38, .38), M.M("f10_" + str(k % 4), [(255, 70, 90), (70, 170, 255), (255, 220, 60), (120, 255, 140)][k % 4], emis=8), bevel=0),
        rf.uniform(0, 6.28), rf.uniform(-1, 1), k // 20) for k in range(80)]


def hora(t):
    """minutos depois das 23:55; parado até o clique"""
    if t < CLIQUE:
        return 0
    return min(5, (t - CLIQUE) / (MEIANOITE - CLIQUE) * 5)


def cena(t):
    c, tc = cena_de(t)
    if c == "festa":
        M.luz(False)
        k = ease(tc / 3)
        M.ceu((lerp(255, 40, k), lerp(150, 55, k), lerp(90, 120, k)), lerp(.8, .45, k))
        M.sol_d.energy = lerp(2.4, 1.3, k)
    else:
        M.luz(True)
    m = hora(t)
    ponteiros[0].rotation_euler = (0, math.radians((11 + (55 + m) / 60) * 30), 0)
    ponteiros[1].rotation_euler = (0, math.radians((55 + m) * 6), 0)
    for o, a, b, n in FOG:
        tt = t - MEIANOITE - n * .6
        if 0 < tt < 1.8:
            r = 2.8 * (1 - (1 - min(1, tt / .8)) ** 2)
            cx = [-5, 5, -1.5, 2.5][n]
            o.location = (cx + math.cos(a) * math.sqrt(1 - b * b) * r, 14, 9 + b * r - tt * tt * .6)
        else:
            o.location = (0, 0, -50)
    ENG.location = (0, 0, -50)
    if c == "relogio":
        mostra(PREF, 1.8, 2.4, olha=180 if t < I(1) else -30)
        PREF.pose(bracos="cima" if I(1) < t < E(1) else "baixo", boca=boca_de("prefeito", t), perna=t)
        mostra(TUCA, -.6, 2.0, olha=180 if t < I(2) else 20)
        TUCA.pose(bracos="cima" if I(2) < t < E(2) else "baixo", boca=boca_de("tuca", t))
        mostra(LILI, .6, 1.8, olha=180 if t < I(3) else -10)
        LILI.pose(bracos="frente" if I(3) < t < E(3) else "baixo", boca=boca_de("lili", t))
        X.poe_cao(.0, 1.0, olha=0, t=t)
        if t < I(1):
            k = ease(t / 4)
            camera((0, -9 + k * 2, 2.0), (0, 6, lerp(3.0, 4.6, k)), 28)
        elif I(2) - .3 < t < I(3):
            camera((CX, CY - 4.2, CZ - .4), (CX, CY, CZ - .1), 30)  # close no relógio parado
        else:
            camera((.4, -4.5, 2.2), (.4, 2.0, 1.8), 32)
        return
    if c == "conserto":
        # sobem a escada e ficam no telhado ao lado da cúpula
        z_t = lerp(0, 5.1, ease((t - I(4)) / 2.2))
        z_l = lerp(0, 5.1, ease((t - I(4) - .6) / 2.2))
        mostra(TUCA, -3.3 if z_t < 5.1 else -2.2, 6.2 if z_t < 5.1 else 7.2, z=z_t, olha=180 if z_t < 5.1 else 90)
        TUCA.pose(bracos="cima" if z_t < 5.1 else ("frente" if t > I(6) else "baixo"), perna=math.sin(t * 8) * .7 if 0 < z_t < 5.1 else 0,
                  boca=boca_de("tuca", t))
        mostra(LILI, -3.3 if z_l < 5.1 else 2.2, 6.2 if z_l < 5.1 else 7.2, z=z_l, olha=180 if z_l < 5.1 else -90)
        LILI.pose(bracos="cima" if z_l < 5.1 else ("frente" if t > I(6) else "baixo"), perna=math.sin(t * 8 + 1) * .7 if 0 < z_l < 5.1 else 0,
                  boca=boca_de("lili", t) if t < CLIQUE else "aberta")
        if I(5) - .3 < t < CLIQUE:  # engrenagem solta é empurrada para dentro
            k = ease((t - I(6) - .8) / 1.5)
            ENG.location = (lerp(-1.4, CX, k), lerp(7.1, CY + .1, k), lerp(5.6, CZ - .1, k))
            ENG.rotation_euler = (0, t * 2 * (k > 0), 0)
        if t < I(5) - .3:
            camera((-1.0, -1.5, 3.4), (-2.6, 6.6, 3.6), 30)
        elif t < CLIQUE + .8:
            camera((0, 2.2, 6.6), (0, 7.3, 5.6), 34)
        else:
            camera((CX, CY - 4.0, CZ - .3), (CX, CY, CZ - .1), 30)
        return
    # festa da meia-noite
    for i, b in enumerate(NPCS[:7]):
        x = -5.4 + i * 1.1 + (4.4 if i > 3 else 0)
        festa = t > MEIANOITE
        mostra(b, x, 1.2 - (i % 2) * .6, olha=0, z=pulo((t - MEIANOITE) % .9, i * .1, .45, .35) if festa else 0)
        b.pose(bracos="cima" if festa else "baixo", boca="aberta" if festa else "sorriso")
    fim = t > MEIANOITE
    mostra(PREF, 2.0, .6, olha=-20)
    PREF.pose(bracos="cima" if fim else ("aceno" if I(8) < t < E(8) else "baixo"), boca=boca_de("prefeito", t), perna=t)
    mostra(TUCA, -.7, .2, olha=15, z=pulo((t - MEIANOITE) % .8, 0, .5, .4) if fim else 0)
    TUCA.pose(bracos="cima" if fim else "baixo", boca=boca_de("tuca", t) if falando(t) and falando(t)["quem"] == "tuca" else ("aberta" if fim else "sorriso"))
    mostra(LILI, .6, .1, olha=-15, z=pulo((t - MEIANOITE + .3) % .8, 0, .5, .4) if fim else 0)
    LILI.pose(bracos="cima" if fim else "baixo", boca=boca_de("lili", t))
    X.poe_cao(1.0, -.6, olha=0, t=t, z=pulo(t % .6, 0, .3, .2) if fim else 0)
    if fim:
        M.confete(t, MEIANOITE, 0, 0)
    if I(9) < t < MEIANOITE:
        camera((CX, CY - 4.5, CZ - .5), (CX, CY, CZ - .1), 30)
    elif t < MEIANOITE + 2.5:
        camera((0, -9, 1.6), (0, 6, 6.0), 30)
    else:
        camera((0, -6.2, 2.0), (0, .4, 1.5), 32)

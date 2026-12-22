# Episódio 3 — A ÁRVORE DE NATAL DA PRAÇA
import math, random
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, anda, cena_de, foco, pulo

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
ACENDE = E(11) + .1
SFX = [("ding", .4), ("pop", I(4) + .2), ("pop", I(4) + 1.0), ("pop", I(4) + 1.8), ("ding", I(5) + .5), ("boing", I(8) + .4),
       ("ding", I(9) + 1.4), ("whoosh", I(10) - .4), ("fanfarra", ACENDE), ("ding", ACENDE + .1)]

AX, AY = -4.2, .8  # árvore de Natal
VERDE = M.M("pinheiro", (30, 120, 60), rough=.7)
caixa("tronco_n", (.5, .5, .7), M.M("tronco", (120, 80, 45)), None, (AX, AY, 0))
CAMADAS = [(2.6, .6), (2.0, 1.45), (1.4, 2.3), (.8, 3.15)]
for w, z in CAMADAS:
    caixa("pinho", (w, w, .9), VERDE, None, (AX, AY, z), bevel=.06)
ESTRELA = caixa("estrela", (.5, .2, .5), M.M("estrela", (255, 215, 40), emis=1.5), bevel=.06)
ESTRELA2 = caixa("estrela2", (.5, .2, .5), M.M("estrela", (255, 215, 40), emis=1.5), bevel=.06)
CORES = [(230, 40, 40), (50, 110, 240), (255, 200, 0), (240, 120, 220)]
rb = random.Random(3)
BOLAS = []  # (obj, pos, quando aparece)
for k in range(12):
    w, z = CAMADAS[k % 3]
    lado = k % 4
    dx, dy = [(w / 2 + .05, 0), (-w / 2 - .05, 0), (0, -w / 2 - .05), (0, -w / 2 - .05)][lado]
    if lado >= 2:
        dx = (k % 2 - .5) * w * .6
    o = caixa("bolinha", (.22, .22, .22), M.M("bol" + str(k % 4), CORES[k % 4], rough=.15, emis=.1), bevel=.08)
    BOLAS.append((o, (AX + dx, AY + dy, z + .2 + rb.uniform(0, .4)), I(4) + k * .22))
LUZ_ON = M.M("pisca_on", (255, 240, 150), emis=6.0)
LUZ_OFF = M.M("pisca_off", (200, 200, 190))
LUZES = []
for k in range(18):
    w, z = CAMADAS[k % 4]
    a = k * 2.4
    o = caixa("pisca", (.12, .12, .12), LUZ_OFF, bevel=0)
    o2 = caixa("pisca", (.12, .12, .12), LUZ_ON, bevel=0)
    pos = (AX + math.cos(a) * w * .52, AY - abs(math.sin(a)) * w * .52, z + .65)
    LUZES.append((o, o2, pos, I(5) + k * .1))


def cena(t):
    c, tc = cena_de(t)
    M.luz(c != "noite")
    # enfeites conforme o tempo
    for o, p, t0 in BOLAS:
        o.location = p if t > t0 else (0, 0, -50)
    for o, o2, p, t0 in LUZES:
        o.location = o2.location = (0, 0, -50)
        if t > t0:
            if t > ACENDE and int(t * 3 + p[2] * 2) % 3 != 0:
                o2.location = p
            else:
                o.location = p
    ESTRELA2.location = (0, 0, -50)
    if t > I(9) + 1.4:
        ESTRELA.location = (AX, AY, 4.1)
        ESTRELA.rotation_euler = (0, math.radians(45), 0)
    else:
        ESTRELA.location = (0, 0, -50)

    if c == "dia":
        mostra(PREF, AX + 2.2, AY - .3, olha=-30 if t < I(2) else 40)
        PREF.pose(boca=boca_de("prefeito", t), bracos="aceno" if I(1) < t < E(1) else "baixo", perna=t)
        anda(TUCA, t, .3, 3.0, (6, -2), (AX + 3.6, AY - 1.6))
        TUCA.pose(perna=math.sin(t * 8) if t < 3 else 0, bracos="anda" if t < 3 else "baixo", boca=boca_de("tuca", t))
        anda(LILI, t, .5, 3.3, (7.2, -2.4), (AX + 4.8, AY - 1.2))
        LILI.pose(perna=math.sin(t * 8) if t < 3.3 else 0, bracos="cima" if t > I(2) + .4 else ("anda" if t < 3.3 else "baixo"),
                  boca=boca_de("lili", t))
        if t > 3.3:
            mostra(TUCA, AX + 3.6, AY - 1.6, olha=-110)
            mostra(LILI, AX + 4.8, AY - 1.2, olha=-120, z=pulo(t, I(2) + .4, .6, .5))
        if t < I(1):
            k = ease(t / 3)
            camera((AX + 2 + k * 1.5, -10, 4.5 - k), (AX + 1.5, AY, 2.0), 28)
        elif falando(t) and falando(t)["quem"] == "prefeito":
            camera((AX + 3.4, -4.6, 2.5), (AX + 2.3, AY, 2.0), 34)
        else:
            camera((AX + 4.5, -6.5, 2.6), (AX + 3, AY, 1.6), 32)
        return
    if c == "enfeita":
        # Tuca e Lili ao redor da árvore
        mostra(LILI, AX + 1.9, AY - 1.1, olha=-120)
        LILI.pose(bracos="frente" if t < I(6) else "baixo", boca=boca_de("lili", t))
        sobe = t > I(9) - .3
        if not sobe:
            mostra(TUCA, AX - 1.8, AY - 1.2, olha=100 if t < I(7) else 30)
            TUCA.pose(bracos="frente" if t < I(6) else ("cima" if t > I(7) else "baixo"), boca=boca_de("tuca", t),
                      perna=t)
            mostra(PREF, AX + 3.4, AY - 1.5, olha=-100)
            PREF.pose(boca=boca_de("prefeito", t), bracos="aceno" if I(8) < t < E(8) else "baixo", perna=t)
        else:  # Tuca nos ombros do Prefeito, colocando a estrela
            k = ease((t - I(9) + .3) / 1.0)
            mostra(PREF, AX + .3, AY - 1.5, olha=0)
            PREF.pose(bracos="cima", boca="sorriso")
            mostra(TUCA, AX + .3, AY - 1.5, z=lerp(0, 2.55, k), olha=180 if k > .9 else 0)
            TUCA.pose(bracos="cima", boca="aberta" if t > I(9) + 1.4 else "sorriso")
            if t < I(9) + 1.4:  # estrela na mão do Tuca
                ESTRELA2.location = (AX + .3, AY - 1.5, 2.55 + 2.3 * k)
        if t < I(4):
            camera((AX + .3, -8.2, 3.0), (AX + .2, AY, 1.8), 30)
        elif t < I(6):
            camera((AX + 1.3, -5.0, 2.6), (AX, AY, 2.0), 34)
        elif t < I(8):  # mostra o topo vazio
            k = ease((t - I(6)) / 2.5)
            camera((AX + .5, -6.5, lerp(2.4, 4.2, k)), (AX, AY, lerp(2.0, 3.6, k)), 32)
        else:
            camera((AX + 1.6, -9.5, 3.6), (AX + .8, AY, 2.6), 30)
        return
    # fim de tarde: a cidade toda olha a árvore
    for i, b in enumerate(NPCS[:7]):
        px = AX - 4.4 + i * .8 if i < 3 else AX + 5.6 + (i - 3) * .8
        mostra(b, px, AY - 1.4 - (i % 2) * .9, olha=(-130 if i >= 3 else 130) if t < ACENDE else 0,
               z=pulo((t - ACENDE) % 1.3, .1 * i, .5, .3) if t > ACENDE else 0)
        b.pose(bracos="cima" if t > ACENDE else "baixo", boca="aberta" if t > ACENDE else "sorriso")
    mostra(LILI, AX + 2.2, AY - 2.2, olha=-160 if t < I(11) else -10)
    LILI.pose(bracos="cima" if t > ACENDE else "frente", boca=boca_de("lili", t))
    mostra(TUCA, AX + 3.3, AY - 2.5, olha=-150 if t < I(13) else -10, z=pulo(t, I(13), .6, .5))
    TUCA.pose(bracos="aceno" if t > I(13) else "baixo", boca=boca_de("tuca", t), perna=t)
    mostra(PREF, AX + 4.6, AY - 2.2, olha=-140 if t < I(14) else -15)
    PREF.pose(bracos="aceno" if t > I(14) else "baixo", boca=boca_de("prefeito", t), perna=t)
    if t > ACENDE:
        M.confete(t, ACENDE, AX, AY - 1)
    l = falando(t)
    if t < I(11):
        camera((AX + 6, -11, 3.2), (AX + 1, AY - 1, 2.0), 30)
    elif t < I(13):
        camera((AX + 1.0, -9.5, 2.2), (AX, AY, 2.4), 30)
    elif l and l["quem"] == "tuca":
        camera((AX + 3.0, -7.4, 2.2), (AX + 3.1, AY - 2.4, 1.6), 34)
    elif l and l["quem"] == "prefeito":
        camera((AX + 4.3, -7.2, 2.4), (AX + 4.4, AY - 2.2, 1.8), 34)
    else:
        camera((AX + 1.5, -11.5, 3.0), (AX + 1.5, AY - 1, 2.0), 30)

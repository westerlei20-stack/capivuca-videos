# Episódio 2 — O MISTÉRIO DO SORVETE SUMIDO
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, SX, MAQ, mostra, camera, ease, lerp, boca_de, falando, caixa, anda, cena_de, foco

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
SFX = [("ding", I(1)), ("boing", I(2) + .4), ("whoosh", I(5) - .5), ("pop", I(9) + .2), ("boing", I(11) + .3),
       ("fanfarra", I(12)), ("ding", I(13))]

ROSA = M.M("pegada", (255, 110, 170), rough=.5)
# pegadas cor de rosa (na sorveteria e na praça)
PEG_S = [caixa("peg", (.22, .34, .03), ROSA, None, (SX + 1.2 - k * .75, 1.6 - (k % 2) * .35, 0), bevel=0) for k in range(9)]
PEG_P = [caixa("peg", (.22, .34, .03), ROSA, None, (9.5 - k * .8, -.2 - (k % 2) * .35, 0), bevel=0) for k in range(10)]
for o in PEG_S + PEG_P:
    o.rotation_euler = (0, 0, math.radians(90))
BIG = caixa("bigode_rosa", (.52, .06, .1), ROSA)
# mesa da festa com sorvetes
MESA = caixa("mesa_festa", (3.2, 1.2, .8), M.M("toalha", (255, 255, 255)), None, (-3.2, 1.2, 0))
SORV = []
for k in range(6):
    SORV.append(caixa("casq_f", (.22, .22, .36), M.M("casq", (220, 160, 80)), None, (0, 0, -50)))
    SORV.append(caixa("bola_f", (.34, .34, .28), M.SORV_CORES[k % 4], None, (0, 0, -50), bevel=.1))


def fora():
    for o in [BIG] + SORV:
        o.location = (0, 0, -50)
    MESA.location = (0, 0, -50)


def cena(t):
    M.luz(True)
    fora()
    c, tc = cena_de(t)
    if c == "sorv":
        MAQ.scale = (1.3, 1.3, 1.3)
        # Tuca e Lili chegam correndo até a máquina vazia
        andou = anda(TUCA, t, .2, 3.8, (SX - 5, -1.5), (SX + .6, 1.2))
        TUCA.pose(perna=math.sin(t * 9) if andou else 0, bracos="anda" if andou else ("frente" if t > I(1) else "baixo"),
                  boca=boca_de("tuca", t))
        if not andou:
            mostra(TUCA, SX + .6, 1.2, olha=50 if t < I(3) else (-60 if t > I(4) else 0))
        andou_l = anda(LILI, t, .6, 4.3, (SX - 6, -1.8), (SX + 3.6, 1.0))
        LILI.pose(perna=math.sin(t * 9) if andou_l else 0, bracos="anda" if andou_l else "baixo",
                  boca="o" if I(2) - .3 < t < I(2) else boca_de("lili", t))
        if not andou_l:
            mostra(LILI, SX + 3.6, 1.0, olha=-50 if t < I(3) else -80)
        if t < I(1):
            camera((SX, -9.5, 3.2), (SX, 2.5, 1.6), 30)
        elif t < I(4):
            l = falando(t)
            camera((SX + 2.0, -4.6, 2.4), (SX + 2.0, 2.4, 1.5), 32)
            if l and l["quem"] == "lili":
                foco(LILI, lado=-15, dist=4.4)
        else:  # mostra as pegadas indo embora
            k = ease((t - I(4)) / 2.0)
            camera((SX - 1 + k * -1.5, -6.5, 4.2), (SX - 2 - k * 1.5, 1.0, .2), 30)
        return
    if c == "praca":
        # seguem as pegadas até a prefeitura
        andou = anda(TUCA, t, I(5), E(5) + .3, (12, -.2), (4.2, -.4))
        andou_l = anda(LILI, t, I(5) + .3, E(5) + .7, (13.3, -.6), (5.4, -.7))
        for b, a in ((TUCA, andou), (LILI, andou_l)):
            b.pose(perna=math.sin(t * 8) if a else 0, bracos="anda" if a else "baixo", boca=boca_de(b.nome, t))
        if not andou:
            mostra(TUCA, 4.2, -.4, olha=-90 if t > I(7) - .5 else 0)
            TUCA.pose(bracos="frente" if t > I(8) else "baixo", boca=boca_de("tuca", t))
        if not andou_l:
            mostra(LILI, 5.4, -.7, olha=-80 if t > I(7) - .5 else 10)
            LILI.pose(bracos="frente" if I(10) < t < E(10) else "baixo", boca="o" if I(9) < t < I(10) else boca_de("lili", t))
        # o prefeito aparece saindo da prefeitura
        anda(PREF, t, I(7) - 1.6, I(7) - .1, (1.0, 5.5), (1.2, -.3))
        if t >= I(7) - .1:
            mostra(PREF, 1.2, -.3, olha=0 if I(9) < t < I(10) else 80)
        PREF.pose(perna=math.sin(t * 7) if I(7) - 1.6 < t < I(7) - .1 else 0, boca=boca_de("prefeito", t),
                  bracos="aceno" if I(7) < t < E(7) else "baixo")
        if t > I(9):  # bigode de sorvete
            PREF.raiz.matrix_world  # garante atualização
            M.bpy.context.view_layer.update()
            BIG.location = PREF.cab.matrix_world @ M.Vector((0, -.375, .25))
            BIG.rotation_euler = PREF.raiz.rotation_euler
        if t < I(6):
            k = ease((t - I(5)) / 3.5)
            camera((lerp(11, 6, k), -7.5, 3.4), (lerp(9, 4, k), 0, .9), 30)
        elif I(9) - .2 < t < I(10):
            k = ease((t - I(9) + .2) / 1.2)
            h = PREF.cabeca_mundo()
            camera((h.x, lerp(-6, -3.4, k), h.z - .2), (h.x, h.y, h.z - .5), 38)
        else:
            l = falando(t)
            if l and l["quem"] == "prefeito":
                camera((3.4, -5.6, 2.3), (1.8, 0, 1.6), 34)
            else:
                camera((2.9, -8.0, 2.6), (3.0, 0, 1.3), 30)
        return
    # FESTA DO SORVETE na praça
    MESA.location = (-3.2, 1.2, 0)
    for k in range(6):
        x = -4.4 + k * .48
        SORV[2 * k].location = (x, .9, .8)
        SORV[2 * k + 1].location = (x, .9, 1.25)
    mostra(PREF, -.5, .4, olha=0)
    PREF.pose(boca=boca_de("prefeito", t) if t < I(12) else "sorriso", bracos="cima" if t > I(12) else "aceno", perna=t)
    M.bpy.context.view_layer.update()
    BIG.location = PREF.cab.matrix_world @ M.Vector((0, -.375, .25))
    for i, b in enumerate(NPCS[:6]):
        mostra(b, -6 + i * 1.25 + (0 if i < 3 else 6.5), 2.4 - (i % 2) * .6, olha=0, z=M.pulo(t % 1.4, .2 + i * .1, .5, .25) if t > I(12) else 0)
        b.pose(bracos="cima" if t > I(12) else "baixo", boca="aberta" if t > I(12) else "sorriso")
    mostra(TUCA, 1.6, -.5, olha=-10, z=M.pulo(t, I(13), .6, .5))
    TUCA.pose(bracos="aceno" if t > I(13) else "baixo", perna=t, boca=boca_de("tuca", t))
    mostra(LILI, 2.9, -.3, olha=-20)
    LILI.pose(bracos="cima" if t > I(12) else "baixo", boca=boca_de("lili", t))
    if t > I(12):
        M.confete(t, I(12), 0, 0)
    l = falando(t)
    if l and l["quem"] == "prefeito":
        camera((.3, -4.8, 2.4), (-.5, .4, 1.8), 36)
    elif t > I(13) - .2:
        camera((2.0, -5.5, 2.2), (2.0, 0, 1.4), 36)
    else:
        camera((-.8, -10.5, 3.6), (-.8, 1.5, 1.2), 30)

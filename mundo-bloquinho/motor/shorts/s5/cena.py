# Short 5 — O BISCOITO E A BOLA (volta com a cartola do Prefeito)
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo, PRETO
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
JOGA = E(0) - .2
VOLTA = I(1) + 2.0
SFX = [("whoosh", JOGA), ("boing", JOGA + 1.0), ("ding", VOLTA + .4), ("boing", I(3)), ("whoosh", I(4) + .5), ("whoosh", I(5) + .5),
       ("fanfarra", I(6))]
BOLA = caixa("bola_b", (.34, .34, .34), M.M("bola_azul", (60, 120, 240)), bevel=.12)
VERM = M.M("vermelho", (210, 30, 40))
chapeu = [caixa("ch_copa", (.34, .32, .3), PRETO), caixa("ch_aba", (.48, .46, .04), PRETO), caixa("ch_faixa", (.35, .33, .06), VERM, bevel=0)]
CARTOLA_CAB = [o for o in PREF.cab.children if o.name.startswith(("cartola", "aba_c", "faixa_c"))]
TX, TY = -.8, 0.0


def poe_chapeu(x, y, z):
    chapeu[0].location = (x, y, z)
    chapeu[1].location = (x, y, z - .02)
    chapeu[2].location = (x, y, z + .05)


def circulo(t, t0, raio, fase, cx=.6, cy=-1.4):
    a = (t - t0) * 2.2 + fase
    return cx + math.cos(a) * raio, cy + math.sin(a) * raio * .6, math.degrees(a) + 180


def cena(t):
    M.luz(True)
    BOLA.location = (0, 0, -50)
    poe_chapeu(0, 0, -50)
    corrida = t > I(4) + .3
    if not corrida:
        mostra(TUCA, TX, TY, olha=20 if t < VOLTA else -10)
        TUCA.pose(bracos="cima" if JOGA - .4 < t < JOGA + .3 else ("frente" if t < JOGA else "baixo"), boca=boca_de("tuca", t))
        mostra(LILI, TX + 1.6, TY + .2, olha=-20)
        LILI.pose(bracos="frente" if I(2) < t < E(2) else "baixo", boca="o" if VOLTA < t < I(2) else boca_de("lili", t))
        # bola voa para longe
        if JOGA < t < JOGA + 1.0:
            k = (t - JOGA) / 1.0
            BOLA.location = (lerp(TX + .3, 6, k), lerp(TY - .3, 4, k), 2.0 + math.sin(k * math.pi) * 2.5 - k * 1.8)
        # Biscoito corre e volta com a cartola
        if t < JOGA:
            X.poe_cao(TX + .8, TY - .9, olha=0, t=t)
        elif t < VOLTA - 1.2:
            k = ease((t - JOGA) / (VOLTA - 1.2 - JOGA))
            X.poe_cao(lerp(TX + .8, 6, k), lerp(TY - .9, 4, k), olha=-140, t=t, z=pulo(t % .45, 0, .3, .15))
        elif t < VOLTA:
            k = ease((t - VOLTA + 1.2) / 1.2)
            X.poe_cao(lerp(6, TX + .9, k), lerp(4, TY - 1.1, k), olha=40, t=t, z=pulo(t % .45, 0, .3, .15))
        else:
            X.poe_cao(TX + .9, TY - 1.1, olha=0, t=t)
        if t > VOLTA - 1.2:
            M.bpy.context.view_layer.update()
            p = X.cab_c.matrix_world @ M.Vector((0, -.45, .02))
            poe_chapeu(p.x, p.y, p.z)
        # Prefeito chega sem a cartola
        if t > I(3) - 1.0:
            k = ease((t - I(3) + 1.0) / 1.0)
            mostra(PREF, lerp(5, TX + 3.0, k), lerp(2, TY + .4, k), olha=-60)
            PREF.pose(bracos="cima" if t > I(3) else "anda", perna=math.sin(t * 9) if k < 1 else 0, boca=boca_de("prefeito", t))
            for o in CARTOLA_CAB:
                o.hide_render = True
        l = falando(t)
        if t < I(1):
            camera((TX + .8, -6.0, 2.0), (TX + .8, TY, 1.2), 30)
        elif t < VOLTA - 1.2:
            camera((TX + 1.2, -6.2, 2.6), (2.5, 2.5, .8), 28)
        elif t < I(3) - 1:
            camera((TX + .9, -4.6, 1.4), (TX + .9, TY - 1.1, .7), 32)
        else:
            camera((TX + 1.4, -7.2, 2.0), (TX + 1.4, TY, 1.2), 28)
        return
    # todos correm atrás do Biscoito em círculo
    t0 = I(4) + .3
    for b, fase, nome in ((TUCA, -.9, "tuca"), (LILI, -1.5, "lili"), (PREF, -2.1, "prefeito")):
        x, y, ol = circulo(t, t0, 1.7, fase)
        mostra(b, x, y, olha=ol)
        b.pose(perna=math.sin(t * 10), bracos="frente" if nome != "lili" else "anda", boca=boca_de(nome, t) if falando(t) else "aberta")
    for o in CARTOLA_CAB:
        o.hide_render = True
    x, y, ol = circulo(t, t0, 1.7, 0)
    X.poe_cao(x, y, olha=ol, t=t, z=pulo(t % .45, 0, .3, .15))
    M.bpy.context.view_layer.update()
    p = X.cab_c.matrix_world @ M.Vector((0, -.45, .02))
    poe_chapeu(p.x, p.y, p.z)
    camera((.6, -7.6, 2.6), (.6, -1.2, .8), 30)

# Short 6 — QUEM É O MAIS ALTO?
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
SOBE = I(4) + 1.0
SFX = [("ding", .4), ("boing", I(1) + .3), ("pop", I(2) + .4), ("pop", I(2) + 1.2), ("whoosh", I(3) - .8), ("boing", SOBE - .4),
       ("boing", SOBE + .2), ("fanfarra", I(5))]
CX, CY = 0.5, -1.0


def cena(t):
    M.luz(True)
    ponta = .14 if I(2) < t < I(3) + .5 else 0
    mostra(TUCA, CX - .9, CY, z=ponta + (.06 * abs(math.sin(t * 8)) if ponta else 0), olha=25 if t < I(3) else 40)
    TUCA.pose(bracos="cima" if I(0) < t < E(0) or ponta else "baixo", boca=boca_de("tuca", t) if t < I(4) else ("aberta" if t > SOBE else "sorriso"))
    mostra(LILI, CX + .4, CY + .1, z=ponta + (.06 * abs(math.sin(t * 8 + 1)) if ponta else 0), olha=-25 if t < I(3) else 30)
    LILI.pose(bracos="cima" if ponta or t > I(5) else ("frente" if I(1) < t < E(1) else "baixo"), boca=boca_de("lili", t), perna=t)
    # Prefeito chega
    k = ease((t - I(3) + .9) / .9)
    if t > I(3) - .9:
        mostra(PREF, lerp(CX + 4, CX + 1.8, k), CY + .3, olha=-60 if k < 1 else -15)
        PREF.pose(perna=math.sin(t * 8) if k < 1 else 0, bracos="aceno" if I(3) < t < E(3) else ("cima" if t > SOBE + .5 else "baixo"),
                  boca=boca_de("prefeito", t) if t < SOBE else "o")
    # Biscoito sobe: Tuca, Lili e ... em cima da cartola do Prefeito!
    M.bpy.context.view_layer.update()
    topo = PREF.cab.matrix_world @ M.Vector((0, 0, 1.08))
    if t < SOBE - .6:
        X.poe_cao(CX - .2, CY - .9, olha=0, t=t)
    elif t < SOBE + .4:
        kk = ease((t - SOBE + .6) / 1.0)
        X.poe_cao(lerp(CX - .2, topo.x, kk), lerp(CY - .9, topo.y, kk), z=lerp(0, topo.z, kk) + math.sin(kk * math.pi) * 1.2, olha=-30, t=t)
    else:
        X.poe_cao(topo.x, topo.y, z=topo.z, olha=-10 + math.sin(t * 2) * 15, t=t)
    l = falando(t)
    if t < I(3) - .9:
        camera((CX - .2, -6.4, 1.9), (CX - .2, CY, 1.3), 30)
    elif t < I(4):
        camera((CX + .5, -7.8, 2.2), (CX + .5, CY, 1.5), 30)
    else:
        camera((CX + .6, -8.8, 2.6), (CX + .6, CY, 2.1), 30)

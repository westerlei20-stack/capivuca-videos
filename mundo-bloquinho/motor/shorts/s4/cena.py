# Short 4 — O PREFEITO PERDEU A CARTOLA
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, pulo, PRETO

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
VX, VY = 6.0, 2.5  # árvore da praça
TOPO = (VX + .2, VY - .6, 3.25)
PEGA = I(4)
B = [I(3) + .3, I(3) + 1.0, I(3) + 1.7]  # blocos chegando
SFX = [("whoosh", .3), ("whoosh", 1.0)] + [("pop", b) for b in B] + [("boing", PEGA - .6), ("ding", PEGA), ("fanfarra", I(5) + .3)]

VERM = M.M("vermelho", (210, 30, 40))
CX = M.M("caixote", (200, 140, 70))
chapeu = [caixa("ch_copa", (.66, .62, .55), PRETO), caixa("ch_aba", (.9, .86, .06), PRETO), caixa("ch_faixa", (.67, .63, .1), VERM, bevel=0)]
blocos = [caixa("bloco_pilha", (.9, .9, .6), CX) for _ in range(3)]
PX, PY = 3.6, -.8
PILHA = (VX - .9, VY - 1.7)
# esconde a cartola presa na cabeça do prefeito (usamos a solta)
CARTOLA_CAB = [o for o in PREF.cab.children if o.name.startswith(("cartola", "aba_c", "faixa_c"))]


def poe_chapeu(x, y, z, rot=0.0):
    chapeu[0].location = (x, y, z)
    chapeu[1].location = (x, y, z - .02)
    chapeu[2].location = (x, y, z + .06)
    for o in chapeu:
        o.rotation_euler = (0, rot, rot * .5)


def cena(t):
    M.luz(True)
    # cartola: voa da cabeça até a árvore, depois volta pra cabeça
    cab = PREF.cabeca_mundo()
    if t < .3:
        poe_chapeu(PX, PY, 2.88)
    elif t < 2.6:
        k = ease((t - .3) / 2.3)
        poe_chapeu(lerp(PX, TOPO[0], k) + math.sin(k * 9) * .4 * (1 - k), lerp(PY, TOPO[1], k),
                   lerp(2.88, TOPO[2], k) + math.sin(k * math.pi) * 1.4, rot=k * 6)
    elif t < PEGA:
        poe_chapeu(*TOPO, rot=.2)
    elif t < I(5):
        k = ease((t - PEGA) / 1.2)
        poe_chapeu(lerp(TOPO[0], PX + .9, k), lerp(TOPO[1], PY, k), lerp(TOPO[2], 1.7, k))
    else:
        k = ease((t - I(5)) / .5)
        poe_chapeu(lerp(PX + .9, PX, k), PY, lerp(1.7, 2.88, k))
    # prefeito
    mostra(PREF, PX, PY, olha=40 if t < I(5) else 0)
    for o in CARTOLA_CAB:
        o.hide_render = True
    PREF.pose(boca=boca_de("prefeito", t) if t > .3 else "o", bracos="cima" if .3 < t < 2.6 else ("aceno" if t > I(5) + .5 else "baixo"), perna=t)
    # blocos empilhados
    for j, o in enumerate(blocos):
        if t < B[j]:
            o.location = (0, 0, -50)
            continue
        k = ease((t - B[j]) / .45)
        o.location = (lerp(PILHA[0] - 2.5, PILHA[0], k), PILHA[1], lerp(1.5, j * .6, k) + math.sin(k * math.pi) * .8)
    # Tuca e Lili
    if t < I(2):
        mostra(TUCA, PX + 1.0, PY - .3, olha=60)
        TUCA.pose(boca="o")
        mostra(LILI, PX + 2.0, PY - .2, olha=30)
        LILI.pose(boca="o")
    else:
        sobe = t > B[2] + .5
        mostra(TUCA, PILHA[0] - 1.0, PILHA[1] - .3, olha=40)
        TUCA.pose(boca=boca_de("tuca", t), bracos="cima" if t > PEGA else ("frente" if t < B[2] + .5 else "baixo"))
        if not sobe:
            mostra(LILI, PILHA[0] + 1.0, PILHA[1] - .3, olha=-30)
            LILI.pose(boca=boca_de("lili", t), bracos="frente")
        elif t < PEGA + 1.4:
            k = ease((t - B[2] - .5) / .6)
            mostra(LILI, lerp(PILHA[0] + 1.0, PILHA[0], k), PILHA[1], z=lerp(0, 1.8, k) + pulo(t, PEGA - .6, .6, .5), olha=0)
            LILI.pose(boca=boca_de("lili", t) if t > PEGA else "sorriso", bracos="cima")
        else:
            mostra(LILI, PX + 1.0, PY - .3, olha=-20)
            LILI.pose(boca=boca_de("lili", t) if t < I(5) else "sorriso", bracos="frente" if t < I(5) + .5 else "cima")
    l = falando(t)
    if t < 2.8:
        camera((PX + 1.5, -6.2, 2.6), (PX + 1.0, .5, 2.2), 24)
    elif l and l["quem"] == "prefeito":
        camera((PX + .6, PY - 3.6, 2.3), (PX + .3, PY, 2.0), 30)
    else:
        camera((PILHA[0] - .3, -6.2, 2.8), (PILHA[0], .8, 2.2), 24)

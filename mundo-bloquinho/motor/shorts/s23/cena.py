# Short 23 — TERROR LEVE: a sombra de monstro na parede (era o Biscoito na frente do abajur)
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, -14.0
CRESCE = I(3) + .2
LUZ_ON = E(5) - .25
SOBE_C = LUZ_ON + .5          # Biscoito aparece em cima do baú
CAMA_C = I(8) + .3            # Biscoito pula na cama
SFX = [("whoosh", .4), ("ding", 1.2), ("pop", I(1) + .3), ("boing", I(2)), ("whoosh", CRESCE), ("whoosh", CRESCE + 1.2),
       ("ding", I(5) + .1), ("ding", I(5) + .6), ("ding", I(5) + 1.1), ("fanfarra", LUZ_ON), ("boing", SOBE_C),
       ("boing", CAMA_C), ("pop", CAMA_C + .7)]

PAR = M.M("par23", (150, 170, 230))
caixa("piso23", (9.3, 20, .1), M.M("piso23", (160, 110, 70), rough=.5), None, (OX, OY - 6.5, 0), bevel=0)
caixa("par23_f", (9, .3, 4.8), PAR, None, (OX, OY + 3.5, 0), bevel=0)
caixa("par23_e", (.3, 7, 4.8), PAR, None, (OX - 4.5, OY, 0), bevel=0)
caixa("par23_d", (.3, 7, 4.8), PAR, None, (OX + 4.5, OY, 0), bevel=0)
caixa("janela23", (1.4, .1, 1.2), M.M("janela23", (40, 50, 110), emis=.6), None, (OX - 2.6, OY + 3.33, 2.6), bevel=0)
# cama do Tuca
caixa("cama23", (2.2, 3.0, .6), M.M("cama23", (200, 120, 60)), None, (OX - 2.9, OY + 1.4, 0))
caixa("colchao23", (2.0, 2.8, .3), M.M("lencol23", (255, 255, 255)), None, (OX - 2.9, OY + 1.4, .6))
caixa("coberta23", (2.05, 1.8, .34), M.M("coberta23", (255, 120, 0)), None, (OX - 2.9, OY + .9, .6))
caixa("traves23", (1.4, .6, .3), M.M("trav23", (255, 230, 150)), None, (OX - 2.9, OY + 2.5, .9))
# baú de brinquedos (o Biscoito e o abajur ficam atrás dele)
BX, BY = OX + 1.5, OY + 1.2
caixa("bau23", (2.0, 1.0, 1.35), M.M("bau23", (60, 150, 220)), None, (BX, BY, 0))
caixa("bau23_t", (2.1, 1.1, .15), M.M("bau23_t", (255, 200, 60)), None, (BX, BY, 1.35))
caixa("bau23_e", (.5, .05, .5), M.M("bau23_e", (255, 255, 255)), None, (BX, BY - .52, .5), bevel=0)
# abajur atrás do baú
caixa("abaj23_pe", (.12, .12, .7), M.M("abaj23_pe", (90, 90, 100)), None, (BX + .2, BY + 1.0, 0), bevel=0)
CUPULA = caixa("abaj23_c", (.6, .6, .45), M.M("abaj23_c", (255, 230, 150), emis=3), None, (BX + .2, BY + 1.0, .7), bevel=.05)
LZ = M.bpy.data.lights.new("lampada23", "POINT")
LZ_O = M.bpy.data.objects.new("lampada23", LZ)
M.bpy.context.collection.objects.link(LZ_O)
LZ_O.location = (BX + .2, BY + 1.0, 1.0)
LZ.shadow_soft_size = .3
TETO = M.bpy.data.lights.new("teto23", "POINT")
TETO_O = M.bpy.data.objects.new("teto23", TETO)
M.bpy.context.collection.objects.link(TETO_O)
TETO_O.location = (OX - .5, OY - 1.0, 3.8)
# sombra de "monstro" na parede (silhueta de cachorro com orelhas enormes)
SOMBRA_M = M.M("sombra23", (8, 8, 14), rough=.95, coat=False)
SOMB = vazio("sombra23", loc=(BX + .2, OY + 3.33, 1.4))
for nome, s, o in [("s_corpo", (1.7, .03, .85), (-.25, 0, .55)), ("s_cab", (.9, .03, .85), (.75, 0, 1.0)),
                   ("s_fuc", (.45, .03, .35), (1.3, 0, 1.0)), ("s_or1", (.28, .03, 1.1), (.5, 0, 1.75)),
                   ("s_or2", (.28, .03, 1.1), (.98, 0, 1.75)), ("s_rabo", (.2, .03, .7), (-1.05, 0, 1.2))] + \
                  [("s_pata", (.2, .03, .6), (x, 0, 0)) for x in (-.9, -.5, .1, .45)]:
    caixa(nome, s, SOMBRA_M, SOMB, o, bevel=0)


def cena(t):
    claro = t > LUZ_ON
    if claro:
        M.luz(True)
        M.ceu((90, 80, 140), .7)
        TETO.energy, TETO.color = 1000, (1, .95, .85)
        LZ.energy = 60
    else:
        M.luz(False)
        M.ceu((15, 15, 40), .25)
        M.sol_d.energy, M.sol_d.color = .4, (.5, .55, 1.0)
        TETO.energy, TETO.color = 90, (.55, .6, 1.0)
        LZ.energy = 160
    # sombra: cresce e treme um pouco; some quando a luz acende
    if not claro:
        g = 1.0 + .55 * ease((t - CRESCE) / 2.2) + .25 * ease((t - I(5)) / 2.0)
        SOMB.scale = (g, 1, g)
        SOMB.location = (BX + .2 - .4 * (g - 1), OY + 3.33, 1.4 + .03 * math.sin(t * 7))
    else:
        SOMB.location = (0, 0, -50)
    # Tuca em pé na cama, Lili ao lado
    medo = I(2) - .2 < t < LUZ_ON
    treme = .04 * math.sin(t * 40) if medo else 0
    olha_parede = 0 < t < I(1) - .4 or CRESCE < t < I(4) - .3 or I(5) < t < LUZ_ON
    pulo_t = pulo(t, I(2), .5, .5) + pulo(t, LUZ_ON + 1.2, .6, .6)
    mostra(TUCA, OX - 2.7 + treme, OY + .9, z=.94 + pulo_t, olha=150 if olha_parede else (-15 if t < LUZ_ON else 30))
    TUCA.pose(bracos="cima" if I(2) < t < E(2) + .4 or LUZ_ON + 1 < t < LUZ_ON + 2.2 or t > I(9) else
              ("frente" if t > E(8) - 1 else "baixo"),
              boca="o" if medo and not falando(t) else boca_de("tuca", t))
    vem = ease((t - I(4)) / 1.0)
    mostra(LILI, lerp(OX - 1.2, OX - .7, vem) - treme, OY - .2, olha=160 if olha_parede else (-30 if t < I(8) else -10))
    LILI.pose(bracos="frente" if I(1) < t < E(1) or I(4) < t < E(5) else ("aceno" if I(8) < t < E(8) else ("cima" if t > I(9) else "baixo")),
              perna=t, boca="o" if CRESCE < t < I(4) else boca_de("lili", t))
    # Biscoito: escondido atrás do baú; aparece com a luz; pula na cama
    if t < SOBE_C:
        X.poe_cao(BX + .3, BY + .95, olha=180, t=t)
    elif t < CAMA_C:
        k = ease((t - SOBE_C) / .5)
        X.poe_cao(BX, lerp(BY + .95, BY, k), z=lerp(0, 1.5, k) + pulo(t, SOBE_C, .5, .6), olha=lerp(180, 20, k), t=t)
    else:
        k = ease((t - CAMA_C) / .8)
        X.poe_cao(lerp(BX, OX - 2.0, k), lerp(BY, OY + 1.2, k), z=lerp(1.5, .94, k) + pulo(t, CAMA_C, .8, 1.2), olha=lerp(20, -20, k), t=t)
    l = falando(t)
    if t < I(1):  # gancho: a sombra na parede
        k = ease(t / 3.2)
        camera((lerp(OX - .5, OX + 1.0, k), lerp(OY - 12, OY - 7.5, k), 2.4), (OX + 1.2, OY + 3.3, lerp(2.4, 2.7, k)), 28)
    elif CRESCE - .3 < t < I(4) - .2:
        k = ease((t - CRESCE) / 2.4)
        camera((OX + .6, OY - 8.5 + 1.5 * k, 2.4), (OX + 1.0, OY + 3.3, 2.6), 28)
    elif l and l["quem"] in ("tuca", "lili") and t < LUZ_ON:
        camera((OX - 1.6, OY - 6.6, 2.4), (OX - 1.9, OY + .6, 1.8), 32)
    elif LUZ_ON - .1 < t < CAMA_C:
        camera((OX + .3, OY - 8.0, 2.6), (OX + .5, OY + 1.0, 1.6), 28)
    elif t > I(9) - .2:
        camera((OX - 1.3, OY - 7.6, 2.6), (OX - 1.8, OY + 1.0, 1.4), 30)
    else:
        camera((OX - .3, OY - 10.5, 3.0), (OX - .2, OY + 1.0, 1.6), 28)

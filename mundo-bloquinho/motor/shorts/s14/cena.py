# Short 14 — A CASA ASSOMBRADA da Cidade Bloquinho (terror leve, final engraçado)
import math, random
import motor as M
from motor import TUCA, LILI, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo, PRETO
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 6.0
PORTA = I(2) - .1
FANT = I(4) - .3
FOGE = I(5) - .1
TROPECA = I(6) + 1.2
SFX = [("whoosh", .5), ("ding", 2.0), ("whoosh", PORTA), ("whoosh", I(3) + 1.2), ("boing", FANT), ("whoosh", FOGE), ("splat", TROPECA),
       ("boing", TROPECA + .2), ("fanfarra", I(7) + .2)]
CINZA = M.M("assomb", (95, 80, 110), rough=.8)
ESC_T = M.M("assomb_t", (50, 40, 60), rough=.8)
caixa("casa_a", (5.0, 3.6, 4.2), CINZA, None, (OX, OY, 0))
caixa("casa_a_t", (5.6, 4.2, .6), ESC_T, None, (OX, OY, 4.2))
caixa("casa_a_torre", (1.6, 1.6, 2.6), CINZA, None, (OX + 1.6, OY + .4, 4.8))
caixa("casa_a_torre_t", (2.0, 2.0, .5), ESC_T, None, (OX + 1.6, OY + .4, 7.4))
JAN = M.M("jan_verde", (120, 255, 150), emis=3.0)
JAN_OFF = M.M("jan_off", (30, 40, 35))
JANS = [(caixa("jan_a", (.8, .08, .8), JAN, None, (OX + jx, OY - 1.82, jz), bevel=0), caixa("jan_b", (.8, .08, .8), JAN_OFF, None, (0, 0, -50), bevel=0), (OX + jx, OY - 1.82, jz))
        for jx, jz in ((-1.5, 2.6), (1.5, 2.6), (1.6, 5.8))]
caixa("batente", (1.5, .1, 2.3), PRETO, None, (OX, OY - 1.8, 0), bevel=0)
porta = vazio("porta_a", loc=(OX - .65, OY - 1.86, 0))
caixa("porta_a_f", (1.3, .1, 2.2), M.M("porta_a", (90, 55, 30)), porta, (.65, 0, 0), bevel=0)
for tx in (-4.2, 4.4):
    caixa("tronco_seco", (.35, .35, 3.0), M.M("seco", (70, 55, 45)), None, (OX + tx, OY - 1.2, 0))
    g = caixa("galho", (1.4, .2, .2), M.M("seco", (70, 55, 45)), None, (OX + tx + .4, OY - 1.2, 2.4))
    g.rotation_euler = (0, math.radians(-30), 0)
LUA = caixa("lua", (1.4, .3, 1.4), M.M("lua", (255, 250, 210), emis=4), None, (OX - 3.5, OY + 14, 10), bevel=.3)
# fantasma = Biscoito com lençol
LENCOL = vazio("lencol", loc=(0, 0, -50))
caixa("lencol_c", (1.0, .9, 1.4), M.M("lencol", (250, 250, 255), emis=.4), LENCOL, (0, 0, 0), bevel=.25)
for ex in (-.2, .2):
    caixa("lencol_olho", (.16, .04, .22), PRETO, LENCOL, (ex, -.46, .9), bevel=0)
caixa("lencol_boca", (.24, .04, .2), PRETO, LENCOL, (0, -.46, .55), bevel=0)


def cena(t):
    M.luz(False)
    M.ceu((25, 25, 60), .35)
    M.sol_d.energy, M.sol_d.color = 1.4, (.55, .6, 1.0)
    pisca = (FANT - .6 < t < FANT + .6 and int(t * 12) % 2) or (I(3) + 1.0 < t < I(3) + 1.4)
    for on, off, p in JANS:
        on.location = (0, 0, -50) if pisca else p
        off.location = p if pisca else (0, 0, -50)
    porta.rotation_euler = (0, 0, math.radians(-100 * ease((t - PORTA) / .8)))
    # Tuca e Lili: chegam, olham a porta, fogem, voltam
    fugindo = FOGE < t < TROPECA + .6
    if not fugindo:
        perto = ease((t - 2.0) / 2.6)
        mostra(TUCA, OX - .7, lerp(OY - 6.5, OY - 3.6, perto) if t < TROPECA else OY - 3.0, olha=180 if t < FOGE else 0)
        mostra(LILI, OX + .8, lerp(OY - 6.8, OY - 3.9, perto) if t < TROPECA else OY - 3.0, olha=0 if t > TROPECA else (180 if t < I(3) else 160))
    else:
        k = ease((t - FOGE) / 1.4)
        mostra(TUCA, OX - .7 - .6 * k, OY - 3.6 - 4.0 * k, olha=0)
        mostra(LILI, OX + .8 + .5 * k, OY - 3.9 - 4.0 * k, olha=0)
    corre = FOGE < t < FOGE + 1.4 or 2.0 < t < 4.6
    TUCA.pose(bracos="cima" if FOGE < t < TROPECA else ("anda" if corre else "frente" if I(1) < t < E(1) else "baixo"),
              perna=math.sin(t * 11) if corre else 0, boca="aberta" if FANT < t < TROPECA else boca_de("tuca", t))
    LILI.pose(bracos="cima" if FOGE < t < TROPECA else ("anda" if corre else ("frente" if t > I(7) else "baixo")),
              perna=math.sin(t * 11 + 1) if corre else 0, boca="o" if I(3) + 1 < t < FANT else boca_de("lili", t))
    # fantasma sai pela porta e vai atrás; tropeça e o lençol cai
    LENCOL.scale = (1, 1, 1)
    if t < FANT:
        LENCOL.location = (0, 0, -50)
        X.cao.location = (0, 0, -50)
    elif t < TROPECA:
        k = ease((t - FANT) / (TROPECA - FANT))
        LENCOL.location = (OX + .05, lerp(OY - 1.5, OY - 4.2, k), .3 + .25 * math.sin(t * 5))
        LENCOL.rotation_euler = (0, 0, math.sin(t * 3) * .15)
        X.cao.location = (0, 0, -50)
    else:
        k = ease((t - TROPECA) / .5)
        LENCOL.location = (OX + .05 + .9 * k, OY - 4.3 - .3 * k, lerp(.3, .0, k))
        LENCOL.rotation_euler = (0, 0, .3)
        LENCOL.scale = (1 + .4 * k, 1 + .4 * k, max(.08, 1 - .92 * k))
        X.poe_cao(OX + .05, OY - 4.0, olha=0, t=t)
    l = falando(t)
    if t < I(1):
        k = ease(t / 4)
        camera((OX + .6, OY - 15 + 3 * k, 3.4), (OX, OY, lerp(5.5, 2.8, k)), 28)
    elif PORTA - .2 < t < I(3):
        camera((OX + 2.4, OY - 8.0, 3.6), (OX, OY - 1.8, 1.2), 30)
    elif I(3) < t < FANT:
        camera((OX + 2.6, OY - 8.2, 3.4), (OX + .2, OY - 2.2, 1.2), 30)
    elif FANT < t < FOGE + .3:
        camera((OX + .1, OY - 10.5, 3.4), (OX, OY - 2.2, 1.0), 30)
    elif t < TROPECA + .8:
        camera((OX + .2, OY - 13.5, 2.4), (OX, OY - 5, 1.0), 30)
    else:
        camera((OX + .2, OY - 8.6, 1.9), (OX, OY - 3.8, 1.0), 30)

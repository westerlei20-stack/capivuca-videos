# Short 20 — TERROR LEVE: tem alguém no guarda-roupa! (era festa surpresa)
import math
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, ease, lerp, boca_de, falando, caixa, vazio, pulo, PRETO
import extras as X

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
OX, OY = -40.0, 4.0
FRESTA = I(3) + .2          # porta abre um pouco sozinha
OLHOS = I(3) + 1.6
ABRE = E(6) + .05           # "três!" -> abre tudo
SFX = [("whoosh", .5), ("pop", I(1) - .5), ("pop", I(1) + 1.6), ("whoosh", FRESTA), ("ding", OLHOS), ("boing", I(4)),
       ("ding", I(6) + .1), ("ding", I(6) + .6), ("ding", I(6) + 1.1), ("fanfarra", ABRE), ("pop", ABRE + .2), ("boing", I(9) + .3)]

PISO = caixa("piso20", (9.3, 20, .1), M.M("piso20", (160, 110, 70), rough=.5), None, (OX, OY - 6.5, 0), bevel=0)
PAR_F = caixa("par20_f", (9, .3, 4.8), M.M("par20", (120, 150, 220)), None, (OX, OY + 3.5, 0), bevel=0)
PAR_E = caixa("par20_e", (.3, 7, 4.8), M.M("par20", (120, 150, 220)), None, (OX - 4.5, OY, 0), bevel=0)
PAR_D = caixa("par20_d", (.3, 7, 4.8), M.M("par20", (120, 150, 220)), None, (OX + 4.5, OY, 0), bevel=0)
# cama
caixa("cama20", (2.2, 3.0, .6), M.M("cama20", (200, 120, 60)), None, (OX - 2.9, OY + 1.4, 0))
caixa("colchao20", (2.0, 2.8, .3), M.M("lencol20", (255, 255, 255)), None, (OX - 2.9, OY + 1.4, .6))
caixa("coberta20", (2.05, 1.8, .34), M.M("coberta20", (255, 120, 0)), None, (OX - 2.9, OY + .9, .6))
caixa("traves20", (1.4, .6, .3), M.M("trav20", (255, 230, 150)), None, (OX - 2.9, OY + 2.5, .9))
# guarda-roupa (aberto pela frente; portas giram)
GX, GY = OX + 2.2, OY + 2.3
MADE = M.M("guarda20", (110, 70, 40))
caixa("gr_fundo", (2.6, .2, 3.4), MADE, None, (GX, GY + .8, 0))
for sx in (-1, 1):
    caixa("gr_lado", (.2, 1.8, 3.4), MADE, None, (GX + sx * 1.3, GY, 0))
caixa("gr_topo", (2.8, 1.9, .25), MADE, None, (GX, GY, 3.4))
caixa("gr_dentro", (2.4, 1.6, 3.4), M.M("gr_esc", (8, 8, 12), rough=.9), None, (GX, GY + .1, 0), bevel=0)
PE = vazio("gr_pe", loc=(GX - 1.2, GY - .9, .05))
caixa("gr_pe_f", (1.2, .12, 3.3), M.M("gr_porta", (150, 95, 50)), PE, (.6, 0, 0), bevel=.02)
PD = vazio("gr_pd", loc=(GX + 1.2, GY - .9, .05))
caixa("gr_pd_f", (1.2, .12, 3.3), M.M("gr_porta", (150, 95, 50)), PD, (-.6, 0, 0), bevel=.02)
for p, sx in ((PE, 1.05), (PD, -1.05)):
    caixa("gr_puxa", (.1, .1, .4), M.M("dourado", (255, 200, 60)), p, (sx, -.08, 1.5), bevel=0)
OLHO_M = M.M("olho20", (255, 240, 60), emis=6)
OLHOS_O = [caixa("olho20", (.15, .05, .15), OLHO_M, None, (0, 0, -50), bevel=0) for _ in range(2)]
# luz do quarto (abajur) e festa
LAMP = caixa("abajur20", (.5, .5, .5), M.M("abajur20", (255, 230, 150), emis=5), None, (0, 0, -50), bevel=.1)
caixa("mesinha20", (.7, .7, .7), M.M("cama20", (200, 120, 60)), None, (OX - 1.3, OY + 2.6, 0))
FAIXA = caixa("faixa20", (2.6, .05, .45), M.M("faixa20", (255, 80, 140), emis=.8), None, (0, 0, -50), bevel=0)
CHAPEU = caixa("chapeu20", (.35, .35, .5), M.M("chapeu20", (60, 220, 120), emis=.6), None, (0, 0, -50), bevel=.08)
LUZ = M.bpy.data.lights.new("luz20", "POINT")
LUZ_O = M.bpy.data.objects.new("luz20", LUZ)
M.bpy.context.collection.objects.link(LUZ_O)
LUZ_O.location = (OX - .5, OY - 1.0, 3.6)


def cena(t):
    festa = t > ABRE
    if festa:
        M.luz(True)
        M.ceu((60, 40, 90), .6)
        LUZ.energy, LUZ.color = 900, (1, .9, .8)
    else:
        M.luz(False)
        M.ceu((15, 15, 40), .25)
        M.sol_d.energy, M.sol_d.color = .5, (.5, .55, 1.0)
        LUZ.energy, LUZ.color = 140, (.55, .6, 1.0)
    LAMP.location = (OX - 1.3, OY + 2.6, .75) if festa else (0, 0, -50)
    # portas
    a_e = 40 * ease((t - FRESTA) / .7) if t < ABRE else 105 * ease((t - ABRE) / .4) + 40 * (1 - ease((t - ABRE) / .4))
    a_d = 0 if t < ABRE else 105 * ease((t - ABRE) / .4)
    PE.rotation_euler = (0, 0, math.radians(-a_e))
    PD.rotation_euler = (0, 0, math.radians(a_d))
    # olhos no escuro, piscando
    vis = OLHOS < t < ABRE and int((t - OLHOS) * 3) % 5 != 4
    for k, o in enumerate(OLHOS_O):
        o.location = (GX - .36 + k * .24, GY - .77, 2.3) if vis else (0, 0, -50)
    # Tuca e Lili: no meio do quarto, olhando o guarda-roupa
    medo = OLHOS < t < ABRE
    treme = .04 * math.sin(t * 40) if medo else 0
    perto = ease((t - I(5) - .5) / 1.2) if t < ABRE else 1
    mostra(TUCA, OX - .6 + treme + .6 * perto, lerp(OY - 1.6, OY - .9, perto), olha=-35 if t < I(9) else -10)
    mostra(LILI, OX + .9 - treme + .2 * perto, lerp(OY - 2.0, OY - 1.2, perto), olha=-150 if I(1) < t < E(1) else (-20 if t > I(9) else -30))
    TUCA.pose(bracos="cima" if I(4) < t < E(4) or ABRE < t < ABRE + 1.2 or t > I(9) + .8 else ("frente" if I(1) < t < E(1) else "baixo"),
              boca="aberta" if ABRE < t < ABRE + .9 else boca_de("tuca", t))
    LILI.pose(bracos="frente" if I(5) < t < E(6) else ("cima" if ABRE < t < ABRE + 1.2 or t > I(9) else "baixo"),
              boca="o" if OLHOS < t < I(4) or ABRE < t < ABRE + .9 else boca_de("lili", t))
    # Prefeito sai do guarda-roupa
    if festa:
        k = ease((t - ABRE) / .7)
        z = pulo(t, ABRE, .7, .8)
        mostra(PREF, GX - .1, lerp(GY - .2, GY - 1.6, k), z=z, olha=-10)
        PREF.pose(bracos="cima" if t < E(7) + .5 or t > I(9) else "aceno", boca=boca_de("prefeito", t))
        M.bpy.context.view_layer.update()
        h = PREF.cab.matrix_world.translation
        CHAPEU.location = (h.x, h.y, h.z + .55)
        FAIXA.location = (OX - .2, OY + 3.33, 3.4)
        M.confete(t, ABRE, OX + .8, OY - .2)
        X.poe_cao(OX + .4, OY - 2.0, olha=-20, t=t)
    else:
        CHAPEU.location = (0, 0, -50)
        FAIXA.location = (0, 0, -50)
        X.cao.location = (0, 0, -50)
    l = falando(t)
    if t < I(1):
        k = ease(t / 3.5)
        camera((OX - .5, OY - 12 + 3 * k, 3.6), (OX + .6, OY + 1.4, 1.6), 26)
    elif I(3) - .2 < t < I(4):
        k = ease((t - OLHOS + .3) / 1.0)
        camera((GX + .6, GY - 7.0 + 1.2 * k, 2.4), (GX - .3, GY - .8, 2.1), 32)
    elif ABRE - .1 < t < ABRE + 1.4 or (l and l["quem"] == "prefeito"):
        camera((GX - .6, OY - 7.2, 2.4), (GX - .2, GY - 1.4, 1.7), 30)
    elif l and l["quem"] in ("tuca", "lili") and t < ABRE:
        camera((OX + .2, OY - 6.8, 2.0), (OX + .2, OY - 1.4, 1.4), 32)
    else:
        camera((OX + .3, OY - 11.0, 3.4), (OX + .6, OY + .8, 1.5), 28)

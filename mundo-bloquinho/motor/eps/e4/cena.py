# Episódio 4 — O PRESENTE DE NATAL (chega o Biscoito)
import math
import motor as M
from motor import TUCA, LILI, PREF, NPCS, mostra, camera, ease, lerp, boca_de, falando, caixa, anda, cena_de, pulo, vazio

F = M.FALAS
I = lambda i: F[i]["ini"]
E = lambda i: F[i]["fim"]
ABRE = I(8) - .5
SFX = [("ding", .5), ("boing", I(4) + 1.6), ("boing", I(5) - .2), ("whoosh", I(7) + 1.0), ("pop", ABRE), ("fanfarra", ABRE + .5),
       ("boing", I(10) + 1.4), ("ding", I(11)), ("fanfarra", I(12) + .3)]

PX, PY = 0.0, 0.4  # presente na praça
VERM = M.M("papel_pres", (220, 35, 50), rough=.4)
FITA = M.M("fita", (255, 210, 40), rough=.3, emis=.1)
pres = vazio("presente", loc=(PX, PY, 0))
caixa("pres_base", (2.0, 2.0, 1.6), VERM, pres)
caixa("fita_v", (2.04, .3, 1.62), FITA, pres, bevel=0)
caixa("fita_h", (.3, 2.04, 1.62), FITA, pres, bevel=0)
tampa = vazio("tampa", loc=(PX, PY, 1.6))
caixa("tampa_b", (2.2, 2.2, .35), VERM, tampa)
caixa("tampa_f", (2.24, .32, .37), FITA, tampa, bevel=0)
caixa("tampa_f2", (.32, 2.24, .37), FITA, tampa, bevel=0)
caixa("laco1", (.5, .2, .4), FITA, tampa, (-.28, 0, .35))
caixa("laco2", (.5, .2, .4), FITA, tampa, (.28, 0, .35))
caixa("cartao", (.5, .04, .35), M.BRANCO, pres, (.5, -1.02, .9), bevel=0)

# BISCOITO, o cachorrinho
MARROM = M.M("cao", (190, 130, 70), rough=.6)
ESC = M.M("cao_esc", (110, 70, 40), rough=.6)
cao = vazio("biscoito")
caixa("cao_corpo", (.5, .8, .45), MARROM, cao, (0, .1, .28))
cab_c = vazio("cao_cab", cao, (0, -.35, .55))
caixa("cao_cabeca", (.5, .46, .44), MARROM, cab_c, bevel=.06)
caixa("cao_focinho", (.26, .2, .18), M.M("cao_cl", (240, 210, 170)), cab_c, (0, -.28, .06))
caixa("cao_nariz", (.1, .05, .07), M.PRETO, cab_c, (0, -.39, .16), bevel=0)
for ex in (-.12, .12):
    caixa("cao_olho", (.07, .03, .09), M.PRETO, cab_c, (ex, -.235, .26), bevel=0)
orelhas = [caixa("cao_orelha", (.12, .14, .26), ESC, cab_c, (sx * .29, .02, .18)) for sx in (-1, 1)]
for sx in (-.16, .16):
    for sy in (-.2, .38):
        caixa("cao_pata", (.13, .13, .28), MARROM, cao, (sx, sy, 0), bevel=.02)
rabo = caixa("cao_rabo", (.1, .32, .1), ESC, cao, (0, .58, .58), bevel=.02)
LINGUA = caixa("cao_lingua", (.1, .04, .12), M.M("lingua", (230, 80, 100)), cab_c, (0, -.39, -.04), bevel=0)


def poe_cao(x, y, z=0.0, olha=0.0, t=0.0, feliz=True):
    cao.location = (x, y, z)
    cao.rotation_euler = (0, 0, math.radians(olha))
    rabo.rotation_euler = (math.sin(t * 18) * .6 if feliz else 0, 0, 0)
    cab_c.rotation_euler = (0, math.sin(t * 3) * .15, 0)
    LINGUA.hide_render = not feliz


def cena(t):
    M.luz(True)
    c, tc = cena_de(t)
    # presente
    pres.location = (PX, PY, 0)
    pres.rotation_euler = (0, 0, 0)
    tampa.location = (PX, PY, 1.6)
    tampa.rotation_euler = (0, 0, 0)
    for tp in (I(4) + 1.6, I(5) - .2, I(6) + 1.2):  # a caixa pula
        h = pulo(t, tp, .45, .35)
        if h:
            pres.location = (PX, PY, h)
            tampa.location = (PX, PY, 1.6 + h * 1.3)
            pres.rotation_euler = (0, math.sin(t * 30) * .06, 0)
    if t > ABRE:
        k = ease((t - ABRE) / .7)
        tampa.location = (PX + 2.6 * k, PY + .5 * k, 1.6 + math.sin(k * math.pi) * 2.2 - 1.6 * k * k)
        tampa.rotation_euler = (0, k * 1.5, 0)
    # Biscoito
    if t < ABRE + .2:
        cao.location = (0, 0, -50)
    elif t < I(9):
        k = ease((t - ABRE - .2) / .9)
        poe_cao(lerp(PX, PX + .8, k), lerp(PY, PY - 1.9, k), z=1.0 * (1 - k) + math.sin(k * math.pi) * 1.4, olha=0, t=t)
    else:
        corre = I(10) + 1.4 < t < I(11)
        poe_cao(PX + .8 + (math.sin((t - I(10)) * 4) * .8 if corre else 0), PY - 1.9, z=pulo(t % .8, .05, .35, .2) if corre or t > I(11) else 0,
                olha=(90 if math.cos((t - I(10)) * 4) > 0 else -90) if corre else 0, t=t)
    if c == "manha":
        anda(TUCA, t, .2, 3.6, (-8, -3), (PX - 2.2, PY - 1.6))
        anda(LILI, t, .5, 4.0, (-9.2, -3.4), (PX + 2.3, PY - 1.4))
        anda(PREF, t, I(3) - 2.5, I(3) - .2, (5, 6.5), (PX + 3.6, PY - .5))
        a1, a2 = t < 3.6, t < 4.0
        TUCA.pose(perna=math.sin(t * 8) if a1 else 0, bracos="anda" if a1 else ("cima" if I(1) < t < E(1) else "baixo"), boca=boca_de("tuca", t))
        LILI.pose(perna=math.sin(t * 8) if a2 else 0, bracos="anda" if a2 else ("frente" if I(2) < t < E(2) else "baixo"), boca=boca_de("lili", t))
        PREF.pose(perna=math.sin(t * 7) if I(3) - 2.5 < t < I(3) - .2 else 0, bracos="cima" if t > I(3) + .5 else "baixo", boca=boca_de("prefeito", t))
        if not a1: mostra(TUCA, PX - 2.2, PY - 1.6, olha=55)
        if not a2: mostra(LILI, PX + 2.3, PY - 1.4, olha=-40 if t > I(3) else -60)
        if t >= I(3) - .2: mostra(PREF, PX + 3.6, PY - .5, olha=-65)
        if t < I(1):
            k = ease(t / 4)
            camera((PX - 2 + 2 * k, -12, 6 - 2.5 * k), (PX, PY, 1.0), 28)
        elif t < I(3):
            camera((PX + .5, -6.5, 2.4), (PX, PY, 1.4), 34)
        else:
            camera((PX + 2.8, -6.8, 2.6), (PX + 2, PY, 1.6), 32)
        return
    # abrindo e dando nome: personagens em volta
    olhar = t > ABRE
    mostra(TUCA, PX - 2.3, PY - 1.8, olha=60 if not olhar else 35)
    TUCA.pose(bracos="cima" if I(5) < t < E(5) or ABRE < t < I(9) + 1 else ("aceno" if t > I(12) else "baixo"),
              boca="o" if ABRE < t < I(9) else boca_de("tuca", t), perna=t)
    mostra(LILI, PX + 2.4, PY - 1.7, olha=-60 if not olhar else -35, z=pulo(t, I(9), .6, .4) + pulo(t, I(11), .6, .4))
    LILI.pose(bracos="frente" if I(6) < t < E(6) else ("cima" if t > I(9) else "baixo"), boca="o" if ABRE < t < I(9) else boca_de("lili", t))
    mostra(PREF, PX + 3.8, PY - .2, olha=-65 if t < I(12) else -20)
    PREF.pose(bracos="aceno" if t > I(12) else "baixo", boca=boca_de("prefeito", t), perna=t)
    if t > I(12):
        M.confete(t, I(12), PX, PY - 1)
    l = falando(t)
    if c == "abre" and t < I(8) + .3:
        if l and l["quem"] == "tuca":
            camera((PX - 1.0, -5.6, 2.2), (PX - 1.8, PY - 1, 1.6), 36)
        elif l and l["quem"] == "lili":
            camera((PX + 1.6, -5.6, 2.2), (PX + 2.2, PY - 1, 1.6), 36)
        else:
            camera((PX, -7.4, 2.6), (PX, PY, 1.3), 32)
    elif t < I(10):
        camera((PX + .6, -6.2, 1.8), (PX + .6, PY - 1.2, .9), 34)
    elif l and l["quem"] == "prefeito":
        camera((PX + 3.0, -6.0, 2.4), (PX + 2.6, PY - .6, 1.6), 34)
    else:
        camera((PX + .4, -8.4, 2.6), (PX + .4, PY - 1, 1.2), 30)

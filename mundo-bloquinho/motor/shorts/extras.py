"""objetos extras reutilizáveis: Biscoito (cachorrinho) e carrinho"""
import math
import motor as M
from motor import caixa, vazio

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




def carrinho(nome, cor):
    r = vazio(nome)
    caixa(nome + "_base", (1.0, 1.7, .3), M.M(nome + "_cor", cor, rough=.25), r, (0, 0, .25))
    for sx in (-1, 1):
        caixa(nome + "_lado", (.12, 1.7, .4), M.M(nome + "_cor", cor, rough=.25), r, (sx * .5, 0, .5))
    caixa(nome + "_frente", (1.0, .14, .5), M.M(nome + "_cor", cor, rough=.25), r, (0, -.8, .5))
    caixa(nome + "_volante", (.4, .06, .4), M.PRETO, r, (0, -.55, .85))
    rodas = []
    for sx in (-.6, .6):
        for sy in (-.55, .55):
            rodas.append(caixa(nome + "_roda", (.18, .42, .42), M.PRETO, r, (sx, sy, 0), bevel=.06))
    return r, rodas

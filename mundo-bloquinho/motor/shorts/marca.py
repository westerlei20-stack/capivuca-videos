"""Banner (2560x1440) e foto (800x800) do canal com Tuca, Lili, Prefeito Bigode e Biscoito.
Uso: SHORT_DIR=s10 python3 marca.py banner|foto saida.png"""
import sys, math, os
import motor as M
from motor import TUCA, LILI, PREF, mostra, camera, esconde_tudo, luz, sc, render
import extras as X
qual, saida = sys.argv[1], os.path.abspath(sys.argv[2])
esconde_tudo(); luz(True)
M.ceu((120, 190, 255), 1.1)
sc.cycles.samples = int(os.environ.get("AMOSTRAS", "48"))
if qual == "banner":
    sc.render.resolution_x, sc.render.resolution_y = 2560, 1440
    TUCA.pose(bracos="aceno", boca="aberta", perna=.6)
    LILI.pose(bracos="cima", boca="aberta")
    PREF.pose(bracos="aceno", boca="sorriso", perna=1.0)
    mostra(TUCA, -2.2, 0.6, olha=16)
    mostra(LILI, 2.2, 0.6, olha=-16)
    mostra(PREF, 4.2, 1.6, olha=-24)
    TUCA.pose(bracos="aceno", boca="aberta", perna=.6)
    LILI.pose(bracos="cima", boca="aberta")
    PREF.pose(bracos="aceno", boca="sorriso", perna=1.0)
    X.poe_cao(-3.9, .2, olha=25, t=.1)
    camera((0, -8.0, 1.6), (0, 2, 2.35), lente=30)
else:
    sc.render.resolution_x, sc.render.resolution_y = 800, 800
    TUCA.pose(bracos="aceno", boca="aberta", perna=.6)
    LILI.pose(boca="sorriso")
    mostra(TUCA, -.5, 0, olha=10)
    mostra(LILI, .55, .25, olha=-12)
    TUCA.pose(bracos="aceno", boca="aberta", perna=.6)
    LILI.pose(boca="sorriso")
    X.poe_cao(0, -60)
    camera((0, -3.7, 1.7), (0, 0.2, 1.62), lente=46)
render(saida)

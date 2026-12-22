"""python3 roda.py DIR [teste t1 t2 ...]  — renderiza um Short usando motor.py + DIR/cena.py"""
import sys, os, json, math, importlib.util
D = os.path.abspath(sys.argv[1])
os.environ["SHORT_DIR"] = D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motor as M
spec = importlib.util.spec_from_file_location("cena", os.path.join(D, "cena.py"))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
os.makedirs(os.path.join(D, "r", "q"), exist_ok=True)
json.dump(getattr(C, "SFX", []), open(os.path.join(D, "sfx.json"), "w"))


def monta(t):
    M.esconde_tudo()
    M.URNA.location = (1.2, 3.2, .55)
    M.MAQ.scale = (1, 1, 1)
    C.cena(t)


if len(sys.argv) > 2 and sys.argv[2] == "teste":
    for x in sys.argv[3:]:
        monta(float(x))
        M.render(os.path.join(D, "r", f"t_{x}.png"))
else:
    nf = int(math.ceil(M.TEMPO["total"] * M.FPS3D))
    pos = {}
    for f in range(nf):
        t = f / M.FPS3D
        monta(t)
        pos[str(f)] = M.pos_tela(t)
        p = os.path.join(D, "r", "q", f"{f:04d}.png")
        if not os.path.exists(p):
            M.render(p)
        if f % 10 == 0:
            json.dump(pos, open(os.path.join(D, "r", "pos.json"), "w"))
    json.dump(pos, open(os.path.join(D, "r", "pos.json"), "w"))
    open(os.path.join(D, "r", "fim.txt"), "w").write("ok")

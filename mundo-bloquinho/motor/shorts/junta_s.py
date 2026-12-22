"""python3 junta_s.py DIR "TÍTULO LINHA 1" "LINHA 2" saida.mp4  -> Short vertical 1080x1920 com balões, narração na tela e som"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache

D, L1, L2, SAIDA = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
H_ = os.environ.get("FORMATO") == "h"
W, H, FPSV, FPS3D = (1920, 1080, 24, 8) if H_ else (1080, 1920, 24, 8)
T = json.load(open(os.path.join(D, "tempo.json")))
POS = json.load(open(os.path.join(D, "r", "pos.json")))
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COR = {"tuca": (255, 140, 0), "lili": (160, 80, 210), "prefeito": (60, 60, 80)}
NOMES = {"tuca": "Tuca", "lili": "Lili", "prefeito": "Prefeito Bigode"}
NQ = len(os.listdir(os.path.join(D, "r", "q")))


@lru_cache(maxsize=None)
def fonte(t): return ImageFont.truetype(BOLD, t)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def quebra(txt, f, larg):
    pal, ls, cur = txt.split(), [], ""
    for p in pal:
        t = (cur + " " + p).strip()
        if f.getlength(t) > larg and cur: ls.append(cur); cur = p
        else: cur = t
    return ls + [cur]


def texto_c(d, cx, cy, txt, tam, cor, c=9):
    f = fonte(tam); b = d.textbbox((0, 0), txt, font=f)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), txt, font=f, fill=cor, stroke_width=c, stroke_fill=(20, 20, 20))


def narracao(d, l, t):
    k = ease((t - l["ini"] + .05) / .2)
    tam = int(52 + 14 * k)
    ls = quebra(l["texto"].upper(), fonte(tam), 1500 if H_ else 960)
    y0 = (120 if H_ else 330) - (len(ls) - 1) * tam * .6
    for i, x in enumerate(ls):
        texto_c(d, W / 2, y0 + i * tam * 1.2, x, tam, (255, 255, 255), 9)


def balao(d, l, t, f3d):
    k = ease((t - l["ini"] + .05) / .18)
    f = fonte(52)
    ls = quebra(l["texto"], f, 1100 if H_ else 820)
    lh = 64
    bw = max(f.getlength(x) for x in ls) + 80
    bh = len(ls) * lh + 56
    p = POS.get(str(f3d))
    hx = p[0] * W if p and 0 <= p[0] <= 1 else W / 2
    hy = p[1] * H if p and 0 <= p[1] <= 1 else H * .5
    s = .6 + .4 * k
    bx = min(max(hx - bw / 2, 30), W - bw - 30)
    by = 70 if H_ else 230
    cx, cy = bx + bw / 2, by + bh / 2
    w2, h2 = bw * s, bh * s
    x0, y0 = cx - w2 / 2, cy - h2 / 2
    d.rounded_rectangle([x0 + 6, y0 + 8, x0 + w2 + 6, y0 + h2 + 8], radius=34, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y0, x0 + w2, y0 + h2], radius=34, fill=(255, 255, 255), outline=(20, 20, 20), width=6)
    if hy > y0 + h2 + 90:
        tx = min(max(hx, x0 + 70), x0 + w2 - 70)
        d.polygon([(tx - 30, y0 + h2 - 3), (tx + 30, y0 + h2 - 3), (tx, y0 + h2 + 60)], fill=(255, 255, 255), outline=(20, 20, 20))
        d.rectangle([tx - 26, y0 + h2 - 8, tx + 26, y0 + h2 - 1], fill=(255, 255, 255))
    if k >= 1:
        for i, x in enumerate(ls):
            d.text((x0 + 40, y0 + 30 + i * lh), x, font=f, fill=(25, 25, 25))
    fn = fonte(40)
    nome = NOMES[l["quem"]]
    nw = fn.getlength(nome) + 44
    d.rounded_rectangle([x0 + 24, y0 - 36, x0 + 24 + nw, y0 + 20], radius=20, fill=COR[l["quem"]], outline=(20, 20, 20), width=5)
    d.text((x0 + 46, y0 - 30), nome, font=fn, fill=(255, 255, 255))


def quadro(f):
    t = f / FPSV
    f3d = min(int(t * FPS3D), NQ - 1)
    img = Image.open(os.path.join(D, "r", "q", f"{f3d:04d}.png")).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for l in T["falas"]:
        if l["ini"] - .05 <= t <= l["fim"] + .3:
            (narracao if l["quem"] == "narr" else lambda dd, ll, tt: balao(dd, ll, tt, f3d))(d, l, t)
            break
    if t < 2.6:  # título no começo, embaixo
        k = ease(t / .35) * (1 - ease((t - 2.2) / .4))
        if k > 0:
            yb = H - 330 if H_ else H - 560
            x0 = 420 if H_ else 60
            d.rounded_rectangle([x0, yb, W - x0, yb + 260], radius=40, fill=(255, 200, 0, int(235 * k)), outline=(20, 20, 20, int(255 * k)), width=8)
            texto_c(d, W / 2, yb + 85, L1, int(78 * (.75 + .25 * k)), (255, 255, 255), 9)
            texto_c(d, W / 2, yb + 175, L2, int(70 * (.75 + .25 * k)), (255, 70, 70), 9)
    if t > T["total"] - 2.4:
        k = ease((t - T["total"] + 2.4) / .4)
        ye = H - 250 if H_ else H - 470
        texto_c(d, W / 2, ye, "INSCREVA-SE!", int(118 * k) + 1, (255, 70, 70), 12)
        texto_c(d, W / 2, ye + 110, "Mundo Bloquinho", int(70 * k) + 1, (255, 214, 0), 9)
    img.alpha_composite(ov)
    return img.convert("RGB")


if __name__ == "__main__":
    if SAIDA.endswith(".jpg"):
        quadro(int(float(sys.argv[5]) * FPSV)).resize((540, 960)).save(SAIDA, quality=85)
        sys.exit()
    nf = int(T["total"] * FPSV)
    tmp = SAIDA.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPSV), "-i", "-",
                          "-i", os.path.join(D, "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", tmp], stdin=subprocess.PIPE)
    for f in range(nf):
        p.stdin.write(quadro(f).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, SAIDA); print("ok", SAIDA)

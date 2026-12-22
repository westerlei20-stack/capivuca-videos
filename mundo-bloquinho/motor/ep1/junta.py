"""Junta os quadros 3D com balões de fala, título e fim -> episodio1.mp4 (1920x1080, 24 fps)"""
import sys, os, json, math, subprocess
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from roteiro import FPS3D, NOMES

W, H = 1920, 1080
FPSV = 24
T = json.load(open("tempo.json"))
FALAS = T["falas"]
POS = json.load(open("r/pos.json")) if os.path.exists("r/pos.json") else {}
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COR = {"tuca": (255, 140, 0), "lili": (160, 80, 210), "prefeito": (60, 60, 80)}


@lru_cache(maxsize=None)
def fonte(t):
    return ImageFont.truetype(BOLD, t)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def texto_c(d, cx, cy, txt, tam, cor, contorno=8):
    f = fonte(tam)
    b = d.textbbox((0, 0), txt, font=f)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), txt, font=f, fill=cor,
           stroke_width=contorno, stroke_fill=(20, 20, 20))


def quebra(txt, f, larg):
    pal, linhas, cur = txt.split(), [], ""
    for p in pal:
        t = (cur + " " + p).strip()
        if f.getlength(t) > larg and cur:
            linhas.append(cur); cur = p
        else:
            cur = t
    return linhas + [cur]


def balao(img, l, t, f3d):
    """balão branco com o nome em cima, perto da cabeça de quem fala"""
    k = ease((t - l["ini"] + .05) / .18)
    if k <= 0:
        return
    d = ImageDraw.Draw(img)
    f = fonte(44)
    linhas = quebra(l["texto"], f, 760)
    lh = 56
    bw = max(f.getlength(x) for x in linhas) + 70
    bh = len(linhas) * lh + 50
    p = POS.get(str(f3d))
    if p and 0 <= p[0] <= 1 and 0 <= p[1] <= 1 and p[2] > 0:
        hx, hy = p[0] * W, p[1] * H
    else:
        hx, hy = W / 2, H * .62
    bx = min(max(hx - bw / 2, 30), W - bw - 30)
    by = 60  # balão sempre no alto da tela, acima de quem fala
    cauda = hy > by + bh + 80
    s = .6 + .4 * k
    cx, cy = bx + bw / 2, by + bh / 2
    bw2, bh2 = bw * s, bh * s
    x0, y0 = cx - bw2 / 2, cy - bh2 / 2
    d.rounded_rectangle([x0 + 6, y0 + 8, x0 + bw2 + 6, y0 + bh2 + 8], radius=30, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y0, x0 + bw2, y0 + bh2], radius=30, fill=(255, 255, 255), outline=(20, 20, 20), width=5)
    if cauda:
        tx = min(max(hx, x0 + 60), x0 + bw2 - 60)
        d.polygon([(tx - 26, y0 + bh2 - 3), (tx + 26, y0 + bh2 - 3), (tx, y0 + bh2 + 52)], fill=(255, 255, 255), outline=(20, 20, 20))
        d.rectangle([tx - 22, y0 + bh2 - 7, tx + 22, y0 + bh2 - 1], fill=(255, 255, 255))
    if k >= 1:
        for i, ln in enumerate(linhas):
            d.text((x0 + 35, y0 + 28 + i * lh), ln, font=f, fill=(25, 25, 25))
    # etiqueta com o nome
    fn = fonte(34)
    nome = NOMES[l["quem"]]
    nw = fn.getlength(nome) + 40
    d.rounded_rectangle([x0 + 20, y0 - 32, x0 + 20 + nw, y0 + 18], radius=18, fill=COR[l["quem"]], outline=(20, 20, 20), width=4)
    d.text((x0 + 40, y0 - 26), nome, font=fn, fill=(255, 255, 255))


def quadro(f):
    t = f / FPSV
    f3d = int(t * FPS3D)
    n3 = len(os.listdir("r/q"))
    f3d = min(f3d, n3 - 1)
    img = Image.open(f"r/q/{f3d:04d}.png").convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # título no começo
    if t < 3.2:
        k = ease(t / .4) * (1 - ease((t - 2.8) / .4))
        if k > 0:
            d.rounded_rectangle([W / 2 - 820, H - 270, W / 2 + 820, H - 50], radius=40, fill=(255, 200, 0, int(230 * k)),
                                outline=(20, 20, 20, int(255 * k)), width=8)
            texto_c(d, W / 2, H - 200, "O TUCA VIROU PREFEITO", int(90 * (.7 + .3 * k)), (255, 255, 255), 9)
            texto_c(d, W / 2, H - 112, "POR 1 DIA!", int(78 * (.7 + .3 * k)), (255, 60, 60), 9)
    for l in FALAS:
        if l["ini"] - .05 <= t <= l["fim"] + .3:
            balao(ov, l, t, f3d)
            break
    fim = T["total"]
    if t > fim - 3.0:
        k = ease((t - fim + 3.0) / .4)
        texto_c(d, W / 2, 150, "INSCREVA-SE!", int(130 * k) + 1, (255, 70, 70), 12)
    img.alpha_composite(ov)
    # flash nas trocas de cena
    for nome, (a, b) in T["cenas"].items():
        if a > 0 and 0 <= t - a < .2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - (t - a) / .2)))))
    return img.convert("RGB")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        for x in sys.argv[2:]:
            quadro(int(float(x) * FPSV)).resize((960, 540)).save(f"s_{x}.jpg", quality=85)
    else:
        nf = int(T["total"] * FPSV)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPSV), "-i", "-", "-i", "mix.wav", "-map", "0:v", "-map", "1:a",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                              "-c:a", "aac", "-b:a", "192k", "-shortest", "ep.tmp.mp4"], stdin=subprocess.PIPE)
        for f in range(nf):
            p.stdin.write(quadro(f).tobytes())
        p.stdin.close()
        if p.wait() == 0:
            os.replace("ep.tmp.mp4", "Episodio1_Tuca_virou_prefeito.mp4")
            print("ok")

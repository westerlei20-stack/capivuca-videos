"""Música original + efeitos + vozes do episódio 1 -> mix.wav"""
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly, lfilter, butter

T = json.load(open("tempo.json"))
TOTAL = T["total"]
SR = 48000
N = int(SR * TOTAL)
rng = np.random.default_rng(4)
FALAS = T["falas"]
CENAS = T["cenas"]


def nota(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a=0.005, r=0.08):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    if nr < n:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def quad(f, d, duty=.5):
    t = np.arange(int(d * SR)) / SR
    return np.where((t * f) % 1 < duty, 1.0, -1.0)


def tri(f, d):
    t = np.arange(int(d * SR)) / SR
    return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1


def ruido(d):
    return rng.uniform(-1, 1, int(d * SR))


def poe(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i < 0:
        return
    x = x[: len(buf) - i]
    buf[i:i + len(x)] += x * g


# ---------------- música: groove leve tipo "cidade", 112 BPM, muda no pôr do sol
BPM = 112
B = 60 / BPM
mus = np.zeros(N)
prog_dia = [(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)]  # Cmaj7 Am7 Dm7 G7
mel = [(0, 76, .5), (.5, 74, .5), (1, 72, 1), (2.5, 74, .5), (3, 76, 1), (4, 77, .5), (4.5, 76, .5), (5, 74, 1),
       (6.5, 72, .5), (7, 71, 1), (8, 72, 1.5), (10, 74, .5), (10.5, 76, .5), (11, 79, 1), (12, 77, 1), (13, 76, .5),
       (13.5, 74, .5), (14, 72, 2)]
nb = int(TOTAL / B) + 1
fim_ini = CENAS["fim"][0]
for b in range(nb):
    t = b * B
    ac = prog_dia[(b // 4) % 4]
    calmo = t >= fim_ini
    poe(mus, tri(nota(ac[0] - 24), B * .85) * env(int(B * .85 * SR)), t, .16)
    if b % 2 == 0:
        for k, m in enumerate(ac):
            poe(mus, tri(nota(m), B * 1.8) * env(int(B * 1.8 * SR), a=.02, r=.4), t, .018)
    if not calmo:
        if b % 4 in (0, 2):
            n = int(.12 * SR)
            f = np.linspace(140, 45, n)
            poe(mus, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (SR * .04)), t, .3)
        if b % 4 in (1, 3):
            n = int(.15 * SR)
            poe(mus, ruido(.15) * np.exp(-np.arange(n) / (SR * .05)), t, .09)
        poe(mus, ruido(.03) * env(int(.03 * SR), r=.02), t + B / 2, .04)
for rep in range(nb // 16 + 1):
    for bb, m, du in mel:
        t = (rep * 16 + bb) * B
        if t < TOTAL:
            poe(mus, quad(nota(m), du * B * .9, .25) * env(int(du * B * .9 * SR), r=.05), t, .022)
mus[:int(.4 * SR)] *= np.linspace(0, 1, int(.4 * SR))
mus[-int(2.5 * SR):] *= np.linspace(1, 0, int(2.5 * SR))

# ---------------- efeitos
fx = np.zeros(N)


def boing(t, g=.2, f0=220, f1=660):
    n = int(.28 * SR)
    f = np.linspace(f0, f1, n)
    poe(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, r=.12), t, g)


def whoosh(t, g=.18):
    n = int(.45 * SR)
    b, a = butter(2, [300 / (SR / 2), 3000 / (SR / 2)], btype="band")
    poe(fx, lfilter(b, a, ruido(.45)) * np.sin(np.linspace(0, np.pi, n)) ** 2, t, g * 3)


def ding(t, g=.2, m=84):
    n = int(.6 * SR)
    tt = np.arange(n) / SR
    poe(fx, (np.sin(2 * np.pi * nota(m) * tt) + .4 * np.sin(2 * np.pi * nota(m + 12) * tt)) * np.exp(-tt / .18), t, g)


def fanfarra(t, g=.15):
    for k, (m, d) in enumerate([(72, .15), (76, .15), (79, .15), (84, .7)]):
        poe(fx, quad(nota(m), d) * env(int(d * SR), r=.1), t + k * .15, g)
        poe(fx, quad(nota(m - 12), d, .25) * env(int(d * SR), r=.1), t + k * .15, g * .6)


def rufar(t, d, g=.12):
    k = 0
    while k * .045 < d:
        n = int(.05 * SR)
        b, a = butter(2, 1500 / (SR / 2), btype="high")
        poe(fx, lfilter(b, a, ruido(.05)) * np.exp(-np.arange(n) / (SR * .015)), t + k * .045, g * (.5 + .5 * k * .045 / d))
        k += 1


def boom(t, g=.5):
    n = int(1.2 * SR)
    b, a = butter(2, 900 / (SR / 2))
    x = lfilter(b, a, ruido(1.2)) * np.exp(-np.arange(n) / (SR * .25))
    f = np.linspace(90, 30, n)
    x += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (SR * .3))
    poe(fx, x, t, g)


def splat(t, g=.12):
    n = int(.12 * SR)
    b, a = butter(2, [200 / (SR / 2), 1200 / (SR / 2)], btype="band")
    poe(fx, lfilter(b, a, ruido(.12)) * np.exp(-np.arange(n) / (SR * .03)), t, g * 3)


def esfrega(t, d, g=.05):
    n = int(d * SR)
    b, a = butter(2, [800 / (SR / 2), 5000 / (SR / 2)], btype="band")
    e = (np.sin(np.arange(n) / SR * 2 * np.pi * 3) ** 2)
    poe(fx, lfilter(b, a, ruido(d)) * e, t, g)


for nome, (a, b) in CENAS.items():
    if a > 0:
        whoosh(a - .2)
ding(.3, .18, 88)
f_tuca_eu = [l for l in FALAS if l["cena"] == "praca" and l["quem"] == "tuca"][0]
for k in range(int((f_tuca_eu["fim"] - f_tuca_eu["ini"]) / .5)):
    boing(f_tuca_eu["ini"] + k * .5, .1)
nome = [l for l in FALAS if l["texto"] == "O Tuca!"][0]
rufar(CENAS["sorteio"][0] + .6, nome["ini"] - CENAS["sorteio"][0] - .7)
fanfarra(nome["ini"] + .3)
for k in range(10):
    boing(nome["ini"] + .3 + k * .55, .08)
sorv = [l for l in FALAS if "Sorvete de" in l["texto"]][0]
ding(sorv["ini"] + .2, .15, 91)
exp = [l for l in FALAS if "explodir" in l["texto"]][0]
boom(exp["fim"] + .5)
for k in range(20):
    splat(exp["fim"] + .9 + k * .09 + rng.uniform(0, .05))
lim = CENAS["limpeza"]
esfrega(lim[0] + .5, lim[1] - lim[0] - 1, .06)
ding(CENAS["fim"][1] - 3.0, .2, 84)
ding(CENAS["fim"][1] - 2.85, .2, 88)

# ---------------- mix
v, vsr = sf.read("voz.wav")
voz = resample_poly(v, SR, vsr)[:N]
voz = np.pad(voz, (0, N - len(voz)))
nivel = np.convolve(np.abs(voz), np.ones(int(.15 * SR)) / int(.15 * SR), mode="same")
duck = np.convolve(np.where(nivel > .02, .45, 1.0), np.ones(int(.12 * SR)) / int(.12 * SR), mode="same")
mix = voz + mus * duck + fx
mix /= np.abs(mix).max() / .92
sf.write("mix.wav", np.stack([mix, mix], 1).astype(np.float32), SR)
print("mix", round(TOTAL, 2))

"""python3 som_s.py DIR -> DIR/mix.wav (música original + efeitos do sfx.json + vozes)"""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import resample_poly, lfilter, butter

D = sys.argv[1]
T = json.load(open(os.path.join(D, "tempo.json")))
TOTAL = T["total"]
SR = 48000
N = int(SR * TOTAL)
rng = np.random.default_rng(len(D) + int(TOTAL))


def nota(m): return 440 * 2 ** ((m - 69) / 12)


def env(n, a=.005, r=.08):
    e = np.ones(n); na, nr = max(1, int(a * SR)), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    if nr < n: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def quad(f, d, duty=.5):
    t = np.arange(int(d * SR)) / SR
    return np.where((t * f) % 1 < duty, 1.0, -1.0)


def tri(f, d):
    t = np.arange(int(d * SR)) / SR
    return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1


def ruido(d): return rng.uniform(-1, 1, int(d * SR))


def poe(buf, x, t, g=1.0):
    i = int(t * SR)
    if 0 <= i < len(buf):
        x = x[:len(buf) - i]; buf[i:i + len(x)] += x * g


# música: progressão e melodia variam com a semente de cada Short
BPM = 118 + int(rng.integers(0, 14))
B = 60 / BPM
progs = [[(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)], [(62, 65, 69), (55, 59, 62), (60, 64, 67), (57, 60, 64)],
         [(53, 57, 60), (60, 64, 67), (55, 59, 62), (60, 64, 67)]]
prog = progs[int(rng.integers(0, 3))]
escala = [72, 74, 76, 77, 79, 81]
mel = []
b = 0.0
while b < 16:
    d = float(rng.choice([.5, .5, 1, 1, 1.5]))
    mel.append((b, int(rng.choice(escala)), d)); b += d
mus = np.zeros(N)
nb = int(TOTAL / B) + 1
for k in range(nb):
    t = k * B
    ac = prog[(k // 4) % 4]
    poe(mus, quad(nota(ac[0] - 24), B * .85) * env(int(B * .85 * SR)), t, .09)
    for j in range(2):
        poe(mus, quad(nota(ac[(k * 2 + j) % 3] + 12), B * .45, .25) * env(int(B * .45 * SR), r=.05), t + j * B / 2, .028)
    if k % 2 == 0:
        n = int(.12 * SR); f = np.linspace(150, 45, n)
        poe(mus, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (SR * .04)), t, .3)
    else:
        n = int(.1 * SR); poe(mus, ruido(.1) * np.exp(-np.arange(n) / (SR * .03)), t, .08)
for rep in range(nb // 16 + 1):
    for bb, m, du in mel:
        t = (rep * 16 + bb) * B
        if t < TOTAL:
            poe(mus, tri(nota(m), du * B * .9) * env(int(du * B * .9 * SR), r=.06), t, .03)
mus[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))
mus[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))

fx = np.zeros(N)


def boing(t, g=.22):
    n = int(.28 * SR); f = np.linspace(220, 660, n)
    poe(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, r=.12), t, g)


def pop(t, g=.18):
    n = int(.08 * SR); f = np.linspace(900, 300, n)
    poe(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (SR * .02)), t, g)


def ding(t, g=.2, m=88):
    n = int(.6 * SR); tt = np.arange(n) / SR
    poe(fx, (np.sin(2 * np.pi * nota(m) * tt) + .4 * np.sin(2 * np.pi * nota(m + 12) * tt)) * np.exp(-tt / .18), t, g)


def whoosh(t, g=.18):
    n = int(.45 * SR); b, a = butter(2, [300 / (SR / 2), 3000 / (SR / 2)], btype="band")
    poe(fx, lfilter(b, a, ruido(.45)) * np.sin(np.linspace(0, np.pi, n)) ** 2, t, g * 3)


def splat(t, g=.3):
    n = int(.5 * SR); b, a = butter(2, [200 / (SR / 2), 1500 / (SR / 2)], btype="band")
    poe(fx, lfilter(b, a, ruido(.5)) * np.exp(-np.arange(n) / (SR * .1)), t, g * 3)


def fanfarra(t, g=.14):
    for k, (m, d) in enumerate([(72, .15), (76, .15), (79, .15), (84, .6)]):
        poe(fx, quad(nota(m), d) * env(int(d * SR), r=.1), t + k * .15, g)


FX = dict(boing=boing, pop=pop, ding=ding, whoosh=whoosh, splat=splat, fanfarra=fanfarra)
for nome, t in json.load(open(os.path.join(D, "sfx.json"))):
    FX[nome](t)
ding(TOTAL - 1.8, .18, 84); ding(TOTAL - 1.65, .18, 88)

v, vsr = sf.read(os.path.join(D, "voz.wav"))
voz = resample_poly(v, SR, vsr)[:N]
voz = np.pad(voz, (0, N - len(voz)))
nivel = np.convolve(np.abs(voz), np.ones(int(.15 * SR)) / int(.15 * SR), mode="same")
duck = np.convolve(np.where(nivel > .02, .45, 1.0), np.ones(int(.12 * SR)) / int(.12 * SR), mode="same")
mix = voz + mus * duck + fx
mix /= np.abs(mix).max() / .92
sf.write(os.path.join(D, "mix.wav"), np.stack([mix, mix], 1).astype(np.float32), SR)
print("mix", D, round(TOTAL, 1))

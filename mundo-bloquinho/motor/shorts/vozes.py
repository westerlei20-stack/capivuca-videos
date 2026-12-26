"""Gera as vozes e a linha do tempo de um Short: python3 vozes.py DIR  (DIR/roteiro.json = [[quem, texto, pausa_depois], ...])"""
import sys, os, json, subprocess
sys.path.insert(0, "/home/claude/canal")
import kk, soundfile as sf, numpy as np

D = sys.argv[1]
VOZ = {"narr": (42, 1.0, .95), "tuca": (43, 1.22, 1.0), "lili": (42, 1.12, 1.0), "prefeito": (44, .97, 1.0)}
SR = 24000
rot = json.load(open(os.path.join(D, "roteiro.json")))
os.makedirs(os.path.join(D, "vozes"), exist_ok=True)
t = 0.6
falas = []
cena_at = "x"
for i, linha in enumerate(rot):
    quem, txt, pausa = linha[:3]
    if len(linha) > 3 and linha[3]: cena_at = linha[3]
    tela = linha[4] if len(linha) > 4 else txt
    sid, pitch, vel = VOZ[quem]
    f0, f1 = f"vozes/{i:02d}_raw.wav", f"vozes/{i:02d}.wav"
    sf.write(os.path.join(D, f0), kk.gen(txt, sid=sid, speed=vel), SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(D, f0), "-af",
                    f"asetrate={int(SR * pitch)},aresample={SR},atempo={1 / pitch:.4f}", os.path.join(D, f1)], check=True)
    d = len(sf.read(os.path.join(D, f1))[0]) / SR
    falas.append(dict(i=i, quem=quem, texto=tela, ini=round(t, 3), fim=round(t + d, 3), arq=f1, cena=cena_at))
    t += d + 0.3 + pausa
total = t + 1.2
voz = np.zeros(int(SR * total) + SR)
for l in falas:
    b = sf.read(os.path.join(D, l["arq"]))[0]
    s = int(l["ini"] * SR)
    voz[s:s + len(b)] += b
voz = voz[:int(SR * total)]
voz /= np.abs(voz).max() / .9
sf.write(os.path.join(D, "voz.wav"), voz.astype(np.float32), SR)
cenas = {}
for k, l in enumerate(falas):
    ini = 0 if k == 0 else round((falas[k - 1]["fim"] + l["ini"]) / 2, 3)
    if l["cena"] not in cenas: cenas[l["cena"]] = [ini, round(total, 3)]
    if k and falas[k - 1]["cena"] != l["cena"]: cenas[falas[k - 1]["cena"]][1] = ini
json.dump(dict(total=round(total, 3), cenas=cenas, falas=falas), open(os.path.join(D, "tempo.json"), "w"),
          ensure_ascii=False, indent=1)
print(D, round(total, 1), "s")

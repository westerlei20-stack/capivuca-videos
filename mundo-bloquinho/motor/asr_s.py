import sherpa_onnx as so,soundfile as sf,sys,json
from scipy.signal import resample_poly
d="/home/claude/canal/tts/sherpa-onnx-whisper-small/small-"
r=so.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="pt",num_threads=1)
x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1)
T=json.load(open(sys.argv[2]))
for l in T["falas"]:
    s=r.create_stream();s.accept_waveform(16000,resample_poly(x[int((l["ini"]-.2)*sr):int((l["fim"]+.2)*sr)],16000,sr));r.decode_stream(s)
    print(l["quem"],"|",s.result.text)

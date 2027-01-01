import sherpa_onnx as so,soundfile as sf,sys
from scipy.signal import resample_poly
from song import *
d="tts/sherpa-onnx-whisper-small/small-"
r=so.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="pt",num_threads=2)
def rec(x,sr):
    s=r.create_stream();s.accept_waveform(16000,resample_poly(x,16000,sr));r.decode_stream(s);return s.result.text
x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1)
for n,b,l in SECT:
    if n=="r2":continue
    if len(sys.argv)>2 and n not in sys.argv[2]:continue
    h=l//2
    print(n,"|",rec(x[int((b*BAR-.3)*sr) if b else 0:int((b+l/2)*BAR*sr)],sr),"||",rec(x[int(((b+l/2)*BAR-.3)*sr):int((b+l)*BAR*sr)],sr))

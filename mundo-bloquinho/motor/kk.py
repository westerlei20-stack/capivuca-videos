import onnxruntime as ort,numpy as np,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
import os;d=os.path.join(os.path.dirname(os.path.abspath(__file__)),"tts")+"/"
d=d+"kokoro-multi-lang-v1_0/"
tok={}
for l in open(d+"tokens.txt",encoding="utf8"):
    l=l.rstrip("\n");k,v=l.rsplit(" ",1);tok[k]=int(v)
V=np.fromfile(d+"voices.bin",dtype=np.float32).reshape(-1,510,256)
S=ort.InferenceSession(d+"model.onnx",providers=["CPUExecutionProvider"])
B=EspeakBackend("pt-br",with_stress=True,preserve_punctuation=True,tie='^')
OV={'e.':'i.','a.':'a.','o.':'ʊ.'}
def ph(t):
    if t in OV: return OV[t]
    p=B.phonemize([t])[0].strip()
    for a,b in [("t^ʃ","ʧ"),("d^ʒ","ʤ"),("^",""),("r","ɾ") if False else ("x","x")]: p=p.replace(a,b)
    return p
def gen(t,sid=42,speed=1.0):
    p=ph(t);ids=[tok[c] for c in p if c in tok]
    n=[i.name for i in S.get_inputs()]
    f={n[0]:np.array([[0]+ids+[0]],dtype=np.int64),n[1]:V[sid][len(ids)][None],n[2]:np.array([speed],dtype=np.float32)}
    return S.run(None,f)[0].squeeze()
if __name__=="__main__":
    print(V.shape,[ (i.name,i.shape,i.type) for i in S.get_inputs()])
    for s in ["escova.","Bom dia! Eu sou o Nino!","dente.","o sol.","e.","lá.","de."]:
        p=ph(s);print(s,p,[c for c in p if c not in tok],len(gen(s))/24000)

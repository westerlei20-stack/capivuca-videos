import sys,os,json
os.environ['VF']='e n';os.environ['VM']='e y n'
sys.path.insert(0,os.getcwd());sys.path.insert(0,'/home/claude/umi')
import canta,numpy as np,soundfile as sf
from song import *
from scipy.signal import resample_poly
from kk import gen
v2='am' in L
v3='sa' in L
sc=SCALE if 'SCALE' in globals() else [0,2,4,5,7,9,10] if v2 else [0,2,4,6,7,9,11] if v3 else [0,2,4,5,7,9,11]
def third(m):
    s=[o*12+k for o in range(3,8) for k in sc];return s[s.index(m)+2]
canta.render('solo.wav',seed=3)
canta.render('harm.wav',third,HARM if 'HARM' in globals() else ['fi','az'] if v2 else ['r1','r2'] if v3 else ['r2','r3','r4'] if 'r4' in L else ['r2','r3'],seed=5)
# falas: gera mais lento e acelera (timbre de desenho, sem vocoder), mesma duracao de antes
SR=24000;N=int((TOTAL+1)*SR);o=np.zeros(N)
def tr(x):
    i=np.where(np.abs(x)>.012)[0];return x[max(0,i[0]-400):i[-1]+900]
for w,t,d,tx in json.load(open('fala.json')):
    r={'nino':1.2,'pipa':1.36}[w];sp=1.0
    for _ in range(4):
        x=tr(np.array(gen(tx,42,sp),float));L_=len(x)/SR/r;sp*=L_/d
    sp=min(1.3,max(.6,sp));x=tr(np.array(gen(tx,42,sp),float))
    y=resample_poly(x,100,int(100*r));y=y/np.abs(y).max()*.5;p=int(t*SR);o[p:p+len(y)]+=y;print(w,tx,round(d,2),round(len(y)/SR,2))
sf.write('fala2.wav',o,SR)

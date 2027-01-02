# Shorts da música 8 (Chuvinha e Arco-íris): 6 verticais. python3 shorts.py s (quadros) | python3 shorts.py NOME
import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True;F.NOCAM=True;F.VERT=True;F.XN=715;F.XP=1235
DEF=dict(TREE=(545,800,.8),SUNP=(1330,150,62),RAIN=(960,F.CHAO+60,430),CLOUD=(1180,215,.85),POCA=(960,930))
OVR={'vento':{},'chuva':{},'trovao':{},'poca':{},'arco':{},'refrao':{}}
def fundo(c,t=0):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#A9B8CF','#CFEFFF'))
    r=random.Random(3)
    for _ in range(16):gota(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(8,16),.5)
def mk(nm,cx,ttl,a0,k=1.1,dur=None,LY=1760,cy=560):
    dur=dur or 8*BAR
    def fn(c,t):
        for kk,v in DEF.items():setattr(F,kk,v)
        for kk,v in OVR[nm].items():setattr(F,kk,v)
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1060);c.scale(k,k);c.translate(-cx,-cy);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+dur,LY)
    return fn,dur
S0=F.S0;D={}
for n,nm,ttl in (('v1','vento',["Imite o vento!","Fiu, fiu!"]),('v2','chuva',["Imite a chuva!","Plic, ploc!"]),
                 ('v3','trovao',["Imite o trovão!","Bum, bum!"]),('v4','poca',["Pule na poça!","Tchibum!"]),
                 ('ar','arco',["Olha o arco-íris!","Uau!"]),('r2','refrao',["Chuvinha, chuvinha,","pode cair!"])):
    fn,d=mk(nm,960,ttl,S0[n][0]);D[nm]=(fn,S0[n][0]-.3,d+.6)
run(D)

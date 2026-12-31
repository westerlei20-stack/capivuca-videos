# Shorts da música 6 (Mexe o Corpinho): 6 verticais. python3 shorts.py s (quadros) | python3 shorts.py NOME
import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True;F.NOCAM=True;F.SOMPOS=[(660,300),(955,235),(1260,300)];F.SOMK=.8;F.XN=770;F.XP=1170
def fundo(c,t=0):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#BFEAFF','#C9F0B0'))
    r=random.Random(3)
    for _ in range(16):star(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(14,30),.7,'#FFFFFF')
def mk(cx,ttl,a0,k=1.25,dur=None,LY=1660,cy=640):
    dur=dur or 8*BAR
    def fn(c,t):
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1000);c.scale(k,k);c.translate(-cx,-cy);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+dur,LY)
    return fn,dur
S0=F.S0;D={}
for n,nm,ttl in (('v1','cabeca',["Mexe a cabeça!","Sim, sim! Não, não!"]),('v2','palminha',["Bate palminha!","Plá, plá, plá!"]),
                 ('v3','barriga',["Mostra a barriga!","Tum, tum, tum!"]),('v4','pezinhos',["Pisa bem forte!","Pá, pá, pá!"]),
                 ('r2','estatua',["Mexe o corpinho!","E agora... parou!"]),('po','devagar',["Devagarinho...","e rapidinho!"])):
    fn,d=mk(950,ttl,S0[n][0]);D[nm]=(fn,S0[n][0]-.3,d+(.6 if n!='r2' else .3))
run(D)

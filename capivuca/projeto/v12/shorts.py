# Shorts da música 7 (As Formas): 6 verticais. python3 shorts.py s (quadros) | python3 shorts.py NOME
import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True;F.NOCAM=True;F.XN=760;F.XP=1185
DEF=dict(SUN=F.SUN,CAST=F.CAST,BOAT=F.BOAT,STAR=F.STAR,XP=F.XP,XN=F.XN)
OVR={'circulo':dict(SUN=(720,150,62)),'quadrado':dict(CAST=(960,850,.55),BOAT=(1700,612,.62)),'triangulo':dict(BOAT=(990,612,.6),XP=1305,XN=705),'estrela':{},
     'refrao':dict(SUN=(720,150,62)),'adivinha':dict(SUN=(720,150,62))}
def fundo(c,t=0):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#BFEFFF','#FFE7A8'))
    r=random.Random(3)
    for _ in range(16):star(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(14,30),.7,'#FFFFFF')
def mk(nm,cx,ttl,a0,k=1.25,dur=None,LY=1760,cy=560):
    dur=dur or 8*BAR
    def fn(c,t):
        for kk,v in DEF.items():setattr(F,kk,v)
        for kk,v in OVR[nm].items():setattr(F,kk,v)
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1060);c.scale(k,k);c.translate(-cx,-cy);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+dur,LY)
    return fn,dur
S0=F.S0;D={}
for n,nm,ttl in (('v1','circulo',["Desenhe o círculo!","Roda, roda!"]),('v2','quadrado',["O quadrado!","Um, dois, três, quatro!"]),
                 ('v3','triangulo',["O triângulo!","Três pontinhas!"]),('v4','estrela',["A estrela-do-mar!","Brilha, brilha!"]),
                 ('r2','refrao',["Formas, formas!","Vamos achar!"]),('ad','adivinha',["Que forma é essa?","Adivinhe!"])):
    fn,d=mk(nm,960,ttl,S0[n][0]);D[nm]=(fn,S0[n][0]-.3,d+.6)
run(D)

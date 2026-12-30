import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True;F.NOCAM=True;F.SOMPOS=((560,330),(1360,300),(960,190))
def fundo(c,t=0):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#EDE4FF','#FFD9A8'))
    r=random.Random(1)
    for _ in range(18):star(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(14,30),.7,'#FFFFFF')
def mk(cx,ttl,a0,k=1.0,dur=None,LY=1640,cy=600):
    dur=dur or 8*BAR
    def fn(c,t):
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1000);c.scale(k,k);c.translate(-cx,-cy);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+dur,LY)
    return fn,dur
S0=F.S0;D={}
# sons grandes perto dos personagens no vertical
SP={'t1':((360,340),(720,250),(540,160)),'t2':((1080,340),(1480,300),(1280,190)),'t3':((700,330),(1100,300),(900,190)),'t4':((1030,340),(1430,300),(1230,190))}
def mkt(n,cx,ttl,k):
    fn,d=mk(cx,ttl,S0[n][0],k)
    def g(c,t):F.SOMPOS=SP[n];fn(c,t)
    return g,d
for n,nm,cx,k,ttl in (('t1','bola',540,1.15,["Guarde a bola!","Pum, pum, pum!"]),('t2','carrinho',1300,.95,["Guarde o carrinho!","Vrum, vrum!"]),
                      ('t3','blocos',900,.8,["Empilhe os blocos!","Toc, toc, toc!"]),('t4','ursinho',1250,.95,["Guarde o ursinho!","Muá, muá!"])):
    fn,d=mkt(n,cx,ttl,k);D[nm]=(fn,S0[n][0]-.3,d+.6)
fn,d=mk(960,["Vamos guardar!","Cada um no lugar"],S0['r2'][0],.85);D['refrao']=(fn,S0['r2'][0]-.3,d+.6)
a=S0['t4'][0]+6*BAR;fn,d=mk(960,["Conte comigo!","1, 2, 3, 4!"],a,.62,6*BAR,cy=540);D['contagem']=(fn,a-.3,d+.6)
run(D)

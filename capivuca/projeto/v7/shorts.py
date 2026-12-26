import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
from art2 import numero
F.NOCAP=True;F.SIDE=(350,1580)
def fundo(c,t=0):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#9BE3FF','#7BD36A'))
    r=random.Random(1)
    for _ in range(18):star(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(14,30),.7,'#FFFFFF')
def mk(cx,ttl,a0,k=1.0):
    def fn(c,t):
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1080);c.scale(k,k);c.translate(-cx,-540);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+8*BAR,1520)
    return fn
a1=2*BAR;a2=26*BAR
run({'Short Os Numeros':(mk(960,["Um, dois, três,","quatro, cinco!"],a1,.75),a1-.3,8*BAR+.6),'Short Passarinhos':(mk(960,["Vamos contar","os bichinhos?"],a2,.75),a2-.3,8*BAR+.5)})

import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True
def fundo(c):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#8FDCE6','#6FD3E8'))
    r=random.Random(1)
    for _ in range(22):bubble(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(14,40),.6)
def mk(cx,ttl,a0,k=1.0):
    def fn(c,t):
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1100);c.scale(k,k);c.translate(-cx,-540);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+8*BAR,1760)
    return fn
a1=2*BAR;a2=26*BAR
run({'Short Hora do Banho':(mk(1050,["Hora do banho!","Tchibum!"],a1,.78),a1-.3,8*BAR+.6),'Short Patinho Qua Qua':(mk(1050,["O patinho","faz quá, quá!"],a2,.78),a2-.3,8*BAR+.5)})

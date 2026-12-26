import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True
def fundo(c):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#16224F','#3A4C93'))
    r=random.Random(1)
    for _ in range(40):star(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(6,14),.8,'#FFF3B0')
def mk(cx,ttl,a0,k=1.0):
    def fn(c,t):
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        x0=cx(t) if callable(cx) else cx
        c.save();c.translate(VW/2,1100);c.scale(k,k);c.translate(-x0,-540);rr(c,x0-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+8*BAR,1760)
        estr=(t*2)%1;star(c,880,150,30*(.6+.4*sin(t*3)),1,'#FFE27A')
    return fn
a1=2*BAR;a2=26*BAR
cx2=lambda t:1280 if t<a2+2*BAR else (960 if t<a2+4*BAR else 620)
run({'Short Hora de Dormir':(mk(1110,["Hora de","dormir!"],a1,.9),a1-.3,8*BAR+.6),'Short Uma Duas Tres Estrelas':(mk(cx2,["Uma, duas,","três estrelas!"],a2,.85),a2-.3,8*BAR+.5)})

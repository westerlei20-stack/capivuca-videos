import sys;sys.path[:0]=['.','..']
from vert import *
import film as F
F.NOCAP=True;F.SIDE=(590,1340);F.SOMPOS=((720,330),(1200,300),(960,180));F.SOM4=(780,360)
def fundo(c,t=0):
    c.rectangle(0,0,VW,VH);fill(c,lg(0,VH,'#9BE3FF','#7BD36A'))
    r=random.Random(1)
    for _ in range(18):star(c,r.uniform(0,VW),r.uniform(0,VH),r.uniform(14,30),.7,'#FFFFFF')
def mk(cx,ttl,a0,k=1.0,LY=1760):
    def fn(c,t):
        fundo(c);s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);F.frame(ca.Context(s),t)
        c.save();c.translate(VW/2,1080);c.scale(k,k);c.translate(-cx,-540);rr(c,cx-540/k,0,1080/k,1080,0);c.clip();c.set_source_surface(s);c.paint();c.restore()
        titulo(c,ttl,250);letra(c,t,a0,a0+8*BAR,LY)
    return fn
S0=F.S0;D={}
for n,ttl in (('v1',["Imite a vaca!","Mu, mu, mu!"]),('v2',["Imite o porquinho!","Óinc, óinc!"]),('v3',["Imite a galinha!","Có, có, có!"]),('v4',["Imite a ovelha!","Mé, mé, mé!"]),('r1',["Na fazendinha,","que alegria!"])):
    a=S0[n][0];D['Short '+n]=(mk(960,ttl,a,1.1) if n[0]=='v' else mk(960,ttl,a,.72,1560),a-.3,8*BAR+.6)
run(D)

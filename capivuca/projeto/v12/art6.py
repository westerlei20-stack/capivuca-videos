# Música 6 (Mexe o Corpinho): parquinho de dia, toalha de piquenique, tartaruga e coelho da ponte.
from art5 import *
from art2 import sol,borboleta
def bg_parque(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,800,'#7FD3FF','#E6F7FF'))
    # morros
    for x0,r,col in((300,520,'#A6E08E'),(1000,620,'#94D67C'),(1700,560,'#A6E08E')):ell(c,x0,900,r,300,col)
    # escorregador ao longe (direita)
    c.save();c.translate(1560,700);c.scale(.8,.8)
    for d in(0,170):rrf(c,d,-230,16,240,6,'#FF8A5C')
    for k in range(5):rrf(c,0,-200+k*44,186,10,4,'#FFB08A')
    c.move_to(170,-230);c.curve_to(300,-200,330,-40,420,0);c.line_to(390,14);c.curve_to(300,-20,280,-180,170,-200);c.close_path();fill(c,'#FFD84A')
    c.restore()
    # balanço ao longe (esquerda)
    c.save();c.translate(560,690);c.scale(.75,.75)
    line(c,[(-120,0),(-80,-260),(80,-260),(120,0)],16,'#5BA8F5')
    for d in(-40,40):line(c,[(d,-260),(d,-80)],5,'#8E5A2C')
    rrf(c,-60,-86,120,16,6,'#FF6B88');c.restore()
    # grama
    c.rectangle(-100,800,2120,400);fill(c,lg(800,1080,'#8EDC74','#5DBB4A'))
    r=random.Random(7)
    for _ in range(140):
        x=r.uniform(-20,1940);y=r.uniform(815,1075);line(c,[(x,y),(x+r.uniform(-6,6),y-r.uniform(10,22))],4,(.3,.6,.25,.5))
    for _ in range(26):
        x=r.uniform(20,1900);y=r.uniform(830,1060);col=r.choice(('#FFFFFF','#FFD84A','#FF8FB0','#B07CFF'))
        for k in range(5):a=k*2*pi/5;ell(c,x+cos(a)*9,y+sin(a)*9,7,7,col)
        ell(c,x,y,6,6,'#FFB628')
    # árvores
    for x,y,s in((110,640,1.15),(1830,620,1.25)):
        rrf(c,x-26*s,y,52*s,230*s,20,'#9A6234');arbusto(c,x,y-40*s,1.5*s,'#3E9E4A');arbusto(c,x+20,y-150*s,1.1*s,'#4FAE5B')
        for k in range(4):ell(c,x-60*s+k*40*s,y-60*s+(k%2)*50*s,14*s,14*s,'#FF5C5C')
    # toalha de piquenique (xadrez) embaixo dos personagens
    c.save();c.translate(955,950);c.scale(1,.2);c.arc(0,0,640,0,2*pi);c.restore();c.save();c.clip()
    for i in range(-14,15):
        for j in range(-4,5):
            if (i+j)%2==0:c.rectangle(955+i*48-24,950+j*24-12,48,24);fill(c,'#FF6B6B')
            else:c.rectangle(955+i*48-24,950+j*24-12,48,24);fill(c,'#FFF5F0')
    c.restore()
    c.save();c.translate(955,950);c.scale(1,.2);c.arc(0,0,640,0,2*pi);c.restore();c.set_source_rgba(*h('#D94C4C',.6));c.set_line_width(8);c.stroke()
def nuvenzinha(c,x,y,s):
    for a,b,r in((-60,10,46),(60,10,48),(0,-20,60),(0,15,55)):ell(c,x+a*s,y+b*s,r*s,r*s,(1,1,1,.95))
def anel(c,x,y,rx,ry,t,k=1,col='#FFD84A'):
    """anel tracejado girando em volta da parte do corpo"""
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k)
    ell(c,0,0,rx,ry,(1,.95,.5,.18))
    c.save();c.scale(1,ry/rx);c.arc(0,0,rx,0,2*pi);c.restore()
    c.set_dash([34,22],t*90);c.set_line_width(12);c.set_line_cap(1);c.set_source_rgba(*h(col));c.stroke();c.set_dash([])
    c.restore()
def poeira(c,x,y,u,s=1):
    if not 0<=u<1:return
    for k in range(5):
        a=pi+k*pi/4;d=40+90*u;ell(c,x+cos(a)*d*s*1.6,y+sin(a)*d*.35*s,(26-12*u)*s,(22-10*u)*s,(1,1,1,.85*(1-u)))
def tartaruga(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,4,90)
    st=sin(t*3)
    for d,p in((-50,0),(40,1)):ell(c,d,-10+6*sin(t*3+p*pi),20,24,'#8ED26A')
    ell(c,95+4*st,-48,34,28,'#8ED26A');eye(c,108,-56,8,blinkf(t,.4),(0,0),True);c.arc(112,-42,9,.2,2.6);c.set_line_width(3);c.set_source_rgba(*h('#3A6A2A'));c.stroke()
    ell(c,0,-50,86,58,rg(0,-60,80,'#B9E86A','#5BA83A'))
    for a,b in((-34,-62),(10,-74),(46,-50),(-8,-38),(30,-28)):ell(c,a,b,18,14,'#FFD84A')
    c.restore()
def coelho(c,x,y,s,t,pulo=0):
    c.save();c.translate(x,y-pulo);c.scale(s,s);shadow(c,0,4+pulo/s,70)
    ell(c,-40,-40,30,22,'#FFFFFF');ell(c,0,-60,62,52,'#FFFFFF');ell(c,-62,-70,16,16,'#FFFFFF')
    for d,r in((20,-.3),(48,.2)):ell(c,40+d*.3,-190,16,58,'#FFFFFF',r);ell(c,40+d*.3,-186,8,40,'#FFC0D0',r)
    ell(c,52,-118,44,40,'#FFFFFF');eye(c,64,-126,9,blinkf(t,.2));ell(c,94,-110,8,6,'#FF8FB0');ell(c,72,-102,10,6,(1,.5,.6,.5))
    ell(c,20,-14,28,14,'#F2F2F2');ell(c,70,-14,24,12,'#F2F2F2')
    c.restore()

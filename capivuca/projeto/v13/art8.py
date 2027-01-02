# Música 8 (Chuvinha e Arco-íris): jardim na chuva. Céu cinza que vira azul, nuvem com rosto,
# gotas, vento com folhas, trovãozinho, poça com respingo, guarda-chuva, botinha e arco-íris.
from art7 import *
import art as _A
_A.ROUPA='capa'  # Nino de capa de chuva amarela e botas vermelhas
CHAO=720
def ceu(c,w):
    """céu: w=0 cinza de chuva, w=1 azul de sol"""
    c.rectangle(-100,-100,2120,CHAO+140)
    top=tuple(a+(b-a)*w for a,b in zip(h('#8F9DB5'),h('#6CCBFF')));bot=tuple(a+(b-a)*w for a,b in zip(h('#C9D3E2'),h('#E4F6FF')))
    p=ca.LinearGradient(0,0,0,CHAO);p.add_color_stop_rgba(0,*top);p.add_color_stop_rgba(1,*bot);c.set_source(p);c.fill()
def bg_jardim(c):
    """chão do jardim (o céu é desenhado por cima de tudo antes, em cenario)"""
    # morros ao longe
    for x0,r,col in((250,480,'#8CC97A'),(1050,600,'#7FC070'),(1800,520,'#8CC97A')):ell(c,x0,CHAO+60,r,170,col)
    # casinha ao fundo
    c.save();c.translate(1560,CHAO+20);c.scale(.75,.75)
    rrf(c,-150,-230,300,230,10,'#FFE0C2');c.move_to(-185,-220);c.line_to(0,-360);c.line_to(185,-220);c.close_path();fill(c,'#E8604A')
    rrf(c,-40,-130,80,130,10,'#A8743F');rrf(c,-125,-190,70,62,8,'#7FD0FF');rrf(c,55,-190,70,62,8,'#7FD0FF')
    line(c,[(-90,-190),(-90,-128)],5,'#FFFFFF');line(c,[(90,-190),(90,-128)],5,'#FFFFFF')
    c.restore()
    # gramado
    c.rectangle(-100,CHAO+40,2120,500);fill(c,lg(CHAO+40,1080,'#9BDB6E','#5FB54A'))
    r=random.Random(8)
    for _ in range(160):
        x=r.uniform(0,1920);y=r.uniform(CHAO+60,1075);line(c,[(x,y),(x+r.uniform(-6,6),y-r.uniform(10,22))],3,(.25,.55,.2,.45))
    # florzinhas
    for x,y,col in((140,1000,'#FF7BB0'),(420,1045,'#FFD84A'),(1240,1050,'#FF7BB0'),(1480,1010,'#B07CFF'),(1800,1050,'#FFD84A'),(300,880,'#B07CFF'),(1700,900,'#FF7BB0')):
        line(c,[(x,y),(x,y+26)],4,'#3F8F3A')
        for k in range(5):a=k*2*pi/5;ell(c,x+cos(a)*11,y+sin(a)*11,9,9,col)
        ell(c,x,y,7,7,'#FFF4B0')
def arvore(c,x,y,s,t,sway=0):
    """árvore; sway = quanto o vento balança a copa"""
    c.save();c.translate(x,y);c.scale(s,s)
    shadow(c,0,4,170)
    c.move_to(-34,0);c.curve_to(-26,-120,-30,-220,-20,-300);c.line_to(20,-300);c.curve_to(30,-220,26,-120,34,0);c.close_path();fill(c,'#A8743F')
    line(c,[(0,-230),(-70,-300)],18,'#A8743F')
    c.save();c.translate(0,-300);c.rotate(.08*sway*sin(t*7));c.translate(12*sway*sin(t*7),0)
    for a,b,r,col in((-110,-40,110,'#3FA34A'),(110,-50,115,'#3FA34A'),(0,-140,140,'#4FB75A'),(-60,-10,100,'#4FB75A'),(60,-5,105,'#5CC467'),(0,-60,120,'#5CC467')):ell(c,a,b,r,r*.92,col)
    for a,b in((-60,-110),(70,-130),(20,-40),(-100,-30)):ell(c,a,b,14,14,'#FF5C5C')
    c.restore();c.restore()
def nuvem_chuva(c,x,y,s,t,op=0,happy=True,k=1,col='#B8C4D6',sq=0):
    """nuvem de chuva com rosto; k=escala de entrada; sq=susto do trovão (treme)"""
    if k<=.02:return
    c.save();c.translate(x+6*sq*sin(t*60),y);c.scale(s*k*(1+.05*sq),s*k*(1-.03*sq))
    for a,b,r in((-150,30,80),(150,30,82),(-70,-40,100),(60,-50,112),(0,40,104)):ell(c,a,b+8,r,r,'#8E9AAE')
    for a,b,r in((-150,30,80),(150,30,82),(-70,-40,100),(60,-50,112),(0,40,104)):ell(c,a,b,r,r*.96,col)
    for a,b,r in((-80,-70,40),(50,-85,46)):ell(c,a,b,r,r*.7,(1,1,1,.35))
    eye(c,-50,0,20,blinkf(t,.4),happy=happy);eye(c,50,0,20,blinkf(t,.4),happy=happy)
    ell(c,-92,32,18,11,(1,.5,.55,.5));ell(c,92,32,18,11,(1,.5,.55,.5))
    if op>.05:ell(c,0,42,16+12*op,8+22*op,'#5A2A3A')
    else:c.arc(0,30,22,.2*pi,.8*pi);c.set_line_width(7);c.set_line_cap(1);c.set_source_rgba(*h('#5A2A3A'));c.stroke()
    c.restore()
def chuva(c,t,dens=1,x0=-100,x1=2020,y0=-40,y1=1080,seed=4,vel=900,ang=.18):
    """gotas caindo inclinadas; dens 0..1"""
    if dens<=.01:return
    r=random.Random(seed);n=int(140*dens);Hh=y1-y0
    for _ in range(n):
        x=r.uniform(x0,x1);ph=r.uniform(0,Hh);v=vel*r.uniform(.8,1.2);yy=y0+(ph+t*v)%Hh;xx=x-ang*(yy-y0)
        line(c,[(xx,yy),(xx+ang*34,yy-34)],5,(.55,.8,1,.75))
def gotao(c,x,y,r,a=1):
    """gota grande com brilho"""
    gota(c,x,y,r,a);ell(c,x-r*.35,y-r*.1,r*.22,r*.32,(1,1,1,.7*a))
def respingo(c,x,y,t,t0,k=1):
    u=(t-t0)/.5
    if not 0<=u<1:return
    c.save();c.translate(x,y);c.scale(1,.45);c.arc(0,0,40+160*u*k,0,2*pi);c.restore()
    c.set_line_width(8*(1-u));c.set_source_rgba(1,1,1,.8*(1-u));c.stroke()
    for j in range(6):
        a=-pi*(.15+.7*j/5);rr_=70*k+130*u*k
        gota(c,x+cos(a)*rr_,y+sin(a)*rr_*.9+120*u*u,9*k,.9*(1-u))
def poca(c,x,y,rx,ry,t,k=1):
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k)
    ell(c,0,0,rx,ry,'#5BA8E8');ell(c,0,-ry*.15,rx*.9,ry*.75,'#7FC4F5')
    for j in range(2):
        u=(t*.8+j*.5)%1;c.save();c.scale(1,ry/rx*.9);c.arc(0,0,rx*.2+rx*.6*u,0,2*pi);c.restore();c.set_line_width(4);c.set_source_rgba(1,1,1,.6*(1-u));c.stroke()
    ell(c,-rx*.4,-ry*.3,rx*.18,ry*.12,(1,1,1,.55))
    c.restore()
def guarda_chuva(c,x,y,s,ang=0,k=1,col='#FF5C8A',col2='#FFFFFF'):
    """guarda-chuva com o cabo em (x,y); k=0 fechado, 1 aberto"""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s)
    line(c,[(0,0),(0,-300)],9,'#6B4A2B');c.arc(-18,0,18,0,pi);c.set_line_width(9);c.set_line_cap(1);c.set_source_rgba(*h('#6B4A2B'));c.stroke()
    w=max(.08,k)*200;hh=60+70*k
    c.move_to(-w,-300+20*(1-k));c.curve_to(-w*.8,-300-hh,w*.8,-300-hh,w,-300+20*(1-k))
    for j in range(4,-5,-2):
        xa=w*(j+1)/4 if j<4 else w;xb=w*(j-1)/4
        c.curve_to(xa-(xa-xb)*.3,-312+20*(1-k),xb+(xa-xb)*.3,-312+20*(1-k),xb,-300+20*(1-k))
    c.close_path();c.set_source_rgba(*h(col));c.fill()
    for j in(-1,1):
        c.move_to(j*w*.5,-300+10*(1-k));c.curve_to(j*w*.45,-300-hh*.6,j*w*.15,-300-hh*.9,0,-300-hh*.75);c.line_to(j*w*.25,-300+10*(1-k));c.close_path();fill(c,(1,1,1,.45))
    ell(c,0,-300-hh*.75,9,9,'#6B4A2B')
    c.restore()
def botinha(c,x,y,s,col='#E8404A'):
    if s<=.01:return
    c.save();c.translate(x,y);c.scale(s,s)
    rrf(c,-40,-130,80,130,20,col);ell(c,20,-8,60,26,col);rrf(c,-46,-140,92,26,12,'#FFFFFF');ell(c,-10,-80,12,26,(1,1,1,.4))
    c.restore()
def raio(c,x,y,s,a=1):
    """raiozinho amarelo, fofo (sem susto)"""
    if a<=.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(10,0);c.line_to(-40,110);c.line_to(0,110);c.line_to(-30,220);c.line_to(50,80);c.line_to(8,80);c.line_to(40,0);c.close_path()
    c.set_source_rgba(1,1,1,a);c.set_line_width(18);c.set_line_join(1);c.stroke_preserve();c.set_source_rgba(1,.85,.2,a);c.fill()
    c.restore()
def vento_linhas(c,t,x0,y0,k=1,w=900,seed=2,a=.85):
    """linhas de vento em espiral passando da esquerda para a direita"""
    if k<=.02:return
    r=random.Random(seed)
    for j in range(5):
        yy=y0+j*70+r.uniform(-20,20);ph=r.uniform(0,1);u=(t*.7+ph)%1;xx=x0+u*w
        c.move_to(xx-180,yy);c.curve_to(xx-90,yy-30,xx,yy+20,xx+40,yy-10)
        c.arc(xx+40,yy-40,30,pi/2,pi/2+pi*1.6)
        c.set_line_width(9*k);c.set_line_cap(1);c.set_source_rgba(1,1,1,a*sin(u*pi)*k);c.stroke()
def folha_voa(c,t,x,y,s,seed=0,col='#5CC467'):
    r=random.Random(seed);a=t*3+r.uniform(0,6)
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    c.move_to(-26,0);c.curve_to(-10,-22,14,-20,28,0);c.curve_to(14,20,-10,22,-26,0);c.set_source_rgba(*h(col));c.fill()
    line(c,[(-24,0),(24,0)],3,(.2,.5,.2,.6));c.restore()
ARCO=['#FF5A5A','#FF9A3A','#FFD84A','#5CC467','#4FA8F5','#8E5FD8']
def arco_iris(c,x,y,R,prog=1,a=1,bw=34):
    """arco-íris centrado em (x,y) (base), desenhado da esquerda até prog"""
    if prog<=0 or a<=.02:return
    for j,col in enumerate(ARCO):
        r=R-j*bw;c.arc(x,y,r,pi,pi+pi*min(1,prog));c.set_line_width(bw+1);c.set_line_cap(0);c.set_source_rgba(*h(col,a));c.stroke()
    if prog>=1:
        for d in(-1,1):nuvenzinha(c,x+d*(R-bw*2.5),y-10,1.1)

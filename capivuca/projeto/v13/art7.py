# Música 7 (As Formas): praia. Castelo de areia (janela quadrada), barquinho (vela triangular),
# estrela-do-mar, bola de praia, toalha quadrada e o contorno das formas.
from art6 import *
import art as _A
_A.ROUPA='praia'  # Nino de regata listrada neste vídeo
HOR=560  # linha do mar
def bg_praia(c):
    c.rectangle(-100,-100,2120,HOR+100);fill(c,lg(0,HOR,'#7FD6FF','#DFF6FF'))
    # ilhas ao longe
    for x0,r,col in((1500,260,'#9ED79A'),(1760,200,'#8CCB88')):ell(c,x0,HOR,r,70,col)
    # mar
    c.rectangle(-100,HOR,2120,140);fill(c,lg(HOR,HOR+140,'#3FB7E8','#7FDBF2'))
    r=random.Random(11)
    for _ in range(40):
        x=r.uniform(0,1920);y=r.uniform(HOR+12,HOR+125);w=r.uniform(20,60);line(c,[(x,y),(x+w,y)],4,(1,1,1,.55))
    # espuma da beira
    pts=[(x,HOR+140+10*sin(x/70)) for x in range(-40,1980,20)]
    c.move_to(-40,HOR+130)
    for x,y in pts:c.line_to(x,y)
    c.line_to(1980,HOR+160);c.line_to(-40,HOR+160);c.close_path();fill(c,'#FFFFFF')
    # areia
    c.rectangle(-100,HOR+150,2120,600);fill(c,lg(HOR+150,1080,'#FFE7A8','#F5C979'))
    for _ in range(220):
        x=r.uniform(0,1920);y=r.uniform(HOR+160,1075);ell(c,x,y,2.5,2,(.78,.58,.3,.35))
    # conchinhas
    for x,y,col in((260,1010,'#FFB0C4'),(1540,1030,'#FFFFFF'),(1100,1055,'#FFC98A'),(80,860,'#FFB0C4')):
        c.save();c.translate(x,y)
        for k in range(5):c.move_to(0,0);c.arc(0,0,20,pi+k*pi/5,pi+(k+1)*pi/5-.05);c.close_path();fill(c,col)
        c.restore()
    # coqueiro (esquerda)
    c.save();c.translate(90,780)
    c.move_to(-18,0);c.curve_to(-10,-150,20,-300,70,-420);c.line_to(96,-412);c.curve_to(50,-290,22,-150,22,0);c.close_path();fill(c,'#A8743F')
    for k in range(8):y=-50*k;line(c,[(-14+k*7,y-10),(20+k*8,y-14)],4,(.5,.3,.15,.5))
    for a in(-2.6,-2.1,-1.5,-.9,-.35,.2):
        c.save();c.translate(82,-420);c.rotate(a);c.move_to(0,0);c.curve_to(60,-40,150,-30,210,30);c.curve_to(140,0,70,0,0,14);c.close_path();fill(c,'#3FA34A');c.restore()
    for dx in(-14,14,0):ell(c,82+dx,-400+abs(dx)//2,17,17,'#8A5A2B')
    c.restore()
    # guarda-sol (direita, atrás)
    c.save();c.translate(1830,720)
    line(c,[(0,-260),(0,40)],10,'#FFFFFF')
    c.move_to(-170,-230);c.curve_to(-120,-330,120,-330,170,-230);c.close_path();fill(c,'#FF6B6B')
    for k in(-1,1):c.move_to(k*60,-300);c.curve_to(k*65,-280,k*80,-250,k*95,-232);c.line_to(k*30,-232);c.close_path();fill(c,'#FFFFFF')
    c.restore()
def castelo(c,x,y,s=1,jk=0):
    """castelo de areia; a janela quadrada fica em (x, y-150*s), lado 90*s. jk=brilho da janela"""
    c.save();c.translate(x,y);c.scale(s,s)
    shadow(c,0,4,200)
    areia=rg(0,-150,220,'#FFE2A0','#E8B465')
    for tx in(-130,130):
        rrf(c,tx-55,-300,110,300,10,areia)
        for k in range(3):rrf(c,tx-55+k*40,-330,30,34,6,areia)
    rrf(c,-100,-250,200,250,10,areia)
    for k in range(4):rrf(c,-100+k*55,-282,34,36,6,areia)
    # janela quadrada
    rrf(c,-52,-202,104,104,8,'#C98E45');c.rectangle(-45,-195,90,90);fill(c,'#3C6FD1' if jk<=0 else '#5BA8F5')
    if jk>0:c.rectangle(-45,-195,90,90);fill(c,(1,.95,.5,.6*jk))
    line(c,[(0,-195),(0,-105)],5,'#C98E45');line(c,[(-45,-150),(45,-150)],5,'#C98E45')
    # porta e bandeira
    c.move_to(-30,0);c.line_to(-30,-50);c.arc(0,-50,30,pi,2*pi);c.line_to(30,0);c.close_path();fill(c,'#C98E45')
    line(c,[(130,-330),(130,-420)],5,'#8A5A2B');c.move_to(130,-420);c.line_to(190,-402);c.line_to(130,-384);c.close_path();fill(c,'#FF6B88')
    for a,b in((-130,-200),(130,-200),(-70,-60),(70,-40)):ell(c,a,b,8,8,(.8,.6,.3,.4))
    c.restore()
def barquinho(c,x,y,s,t,vk=0):
    """barquinho de vela triangular; vk=brilho da vela"""
    c.save();c.translate(x,y+6*sin(t*2));c.rotate(.04*sin(t*1.7));c.scale(s,s)
    line(c,[(0,-20),(0,-250)],8,'#8A5A2B')
    c.move_to(8,-240);c.line_to(8,-40);c.line_to(150,-40);c.close_path();fill(c,'#FFFFFF' if vk<=0 else '#FFF4B0')
    c.move_to(-8,-220);c.line_to(-8,-40);c.line_to(-110,-40);c.close_path();fill(c,'#FF6B6B')
    c.move_to(-160,-30);c.line_to(170,-30);c.line_to(120,30);c.line_to(-115,30);c.close_path();fill(c,'#FFC03A')
    rrf(c,-140,-12,290,12,6,'#FF8A3C')
    for k in(-60,0,60):ell(c,k,8,9,9,'#FFFFFF')
    c.restore()
def estrela_mar(c,x,y,s,t,happy=True,rot=0):
    if s<=.01:return
    c.save();c.translate(x,y);c.rotate(rot+.05*sin(t*2));c.scale(s,s)
    def path(R,r):
        for k in range(10):
            a=-pi/2+k*pi/5;rr_=R if k%2==0 else r;c.line_to(cos(a)*rr_,sin(a)*rr_)
        c.close_path()
    c.set_line_join(1);path(100,46);c.set_source_rgba(*h('#E86A3A'));c.set_line_width(26);c.stroke_preserve();c.set_source(rg(0,0,100,'#FFB36B','#FF8A4A'));c.fill()
    for k in range(5):
        a=-pi/2+k*2*pi/5
        for d in(40,62,82):ell(c,cos(a)*d,sin(a)*d,5,5,'#FFE0B0')
    eye(c,-18,-6,11,blinkf(t,.9),happy=happy);eye(c,18,-6,11,blinkf(t,.9),happy=happy)
    c.arc(0,10,12,.2*pi,.8*pi);c.set_line_width(4);c.set_line_cap(1);c.set_source_rgba(*h('#8A3A1A'));c.stroke()
    ell(c,-30,10,8,5,(1,.45,.45,.5));ell(c,30,10,8,5,(1,.45,.45,.5))
    c.restore()
def toalha_praia(c,x,y,s,rot=0):
    if s<=.01:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rrf(c,-110,-110,220,220,10,'#5BA8F5')
    for k in range(4):c.rectangle(-110,-110+k*55+14,220,27);fill(c,'#FFFFFF')
    for k in range(-100,110,20):line(c,[(k,110),(k,124)],4,'#5BA8F5');line(c,[(k,-110),(k,-124)],4,'#5BA8F5')
    c.restore()
FCOL={'circulo':'#FFB628','quadrado':'#3C8BF0','triangulo':'#FF4A6A','estrela':'#B05CE8'}
def forma_pts(tipo,x,y,r,rot=0):
    if tipo=='circulo':return [(x+r*cos(-pi/2+k*2*pi/72),y+r*sin(-pi/2+k*2*pi/72)) for k in range(73)]
    if tipo=='quadrado':return [(x-r*.85,y-r*.85),(x+r*.85,y-r*.85),(x+r*.85,y+r*.85),(x-r*.85,y+r*.85),(x-r*.85,y-r*.85)]
    if tipo=='triangulo':return [(x+r*cos(-pi/2+k*2*pi/3),y+r*.15+r*sin(-pi/2+k*2*pi/3)) for k in range(4)]
    return [(x+(r if k%2==0 else r*.45)*cos(-pi/2+k*pi/5),y+(r if k%2==0 else r*.45)*sin(-pi/2+k*pi/5)) for k in range(11)]
def vertices(tipo,x,y,r):
    p=forma_pts(tipo,x,y,r)
    if tipo=='estrela':return p[0:10:2]
    return p[:-1]
def segf(p,u):
    """pontos da polilinha até a fração u do comprimento; devolve (pontos, ponta)"""
    ds=[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(p,p[1:])];T=sum(ds);L_=T*max(0,min(1,u));out=[p[0]]
    for a,b,d in zip(p,p[1:],ds):
        if L_>=d:out.append(b);L_-=d
        else:
            f=L_/d if d else 0;out.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));break
    return out,out[-1]
def forma(c,tipo,x,y,r,prog=1,fk=0,k=1,lw=22,col=None,t=0):
    """contorno da forma desenhado até prog (0..1); fk=preenchimento; k=escala de entrada"""
    if k<=.02 or prog<=0:return None
    col=col or FCOL[tipo];c.save();c.translate(x,y);c.scale(k,k);c.translate(-x,-y)
    p=forma_pts(tipo,x,y,r)
    if fk>0:
        c.move_to(*p[0])
        for q in p[1:]:c.line_to(*q)
        c.close_path();c.set_source_rgba(*h(col,.35*fk));c.fill()
    pts,tip=segf(p,prog)
    c.set_line_join(1);c.set_line_cap(1)
    c.move_to(*pts[0])
    for q in pts[1:]:c.line_to(*q)
    if prog>=1:c.close_path()
    c.set_source_rgba(1,1,1,1);c.set_line_width(lw+14);c.stroke_preserve();c.set_source_rgba(*h(col));c.set_line_width(lw);c.stroke()
    c.restore();return tip
def interroga(c,x,y,s,t):
    if s<=.02:return
    c.save();c.translate(x,y+8*sin(t*5));c.scale(s,s)
    ell(c,0,0,70,70,(1,1,1,.95));c.select_font_face('Poppins',0,1);c.set_font_size(100);e=c.text_extents('?')
    c.move_to(-e[4]/2-e[0],e[3]/2-4);c.set_source_rgba(*h('#4A2A9A'));c.show_text('?');c.restore()
def brilho_mar(c,t):
    r=random.Random(21)
    for _ in range(14):
        x=r.uniform(0,1920);y=r.uniform(HOR+15,HOR+120);ph=r.uniform(0,6);a=max(0,sin(t*2+ph))
        if a>.2:star(c,x,y,10*a,a,'#FFFFFF')

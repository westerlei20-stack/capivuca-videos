# Música 5 (Vamos Guardar os Brinquedos): quarto de brinquedos e os brinquedos.
from art4 import *
import art as _A
_A.ROUPA='verde'  # Nino de macacão verde e camiseta amarela neste vídeo (de dia, brincando)
def bg_brinquedos(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,820,'#EDE4FF','#DCCEFF'))
    r=random.Random(4)
    for i in range(-1,17):
        for j in range(7):ell(c,i*125+(j%2)*62,j*120+20,9,9,(1,1,1,.45))
    c.rectangle(-100,815,2120,400);fill(c,lg(815,1080,'#E0A46A','#C7844C'))
    for k in range(-1,12):line(c,[(k*190+40,815),(k*190-20,1090)],4,(.55,.33,.18,.25))
    rrf(c,-100,795,2120,30,4,'#FFFFFF')
    # bandeirinhas
    pts=[(k,60+28*sin(k/1920*pi*3)) for k in range(-20,1960,10)];line(c,pts,5,'#8E5A2C')
    for k,x in enumerate(range(40,1920,120)):
        y=60+28*sin(x/1920*pi*3);c.move_to(x-34,y);c.line_to(x+34,y);c.line_to(x,y+70);c.close_path();fill(c,('#FF6B88','#FFD84A','#5BA8F5','#6CC56A','#B07CFF')[k%5])
    # janela
    rrf(c,120,150,460,400,40,'#FFFFFF');c.save();rr(c,145,175,410,350,22);c.clip();c.rectangle(140,170,420,360);fill(c,lg(175,525,'#8FDCFF','#FFF0C0'))
    ell(c,450,280,56,56,'#FFD84A');ell(c,450,280,90,90,(1,.9,.4,.3));ell(c,250,540,200,120,'#6CC56A');ell(c,470,560,200,130,'#4FAE5B')
    for a,b in((230,260),(270,245),(310,265)):ell(c,a,b,38,26,'#FFFFFF')
    c.restore();c.rectangle(342,175,16,350);fill(c,'#FFFFFF');rrf(c,95,535,510,30,14,'#FFFFFF')
    # quadro com desenho de criança
    rrf(c,760,170,240,180,14,'#FFFFFF');rrf(c,775,185,210,150,8,'#FFF8E6')
    ell(c,830,240,30,30,'#FFD84A');line(c,[(800,320),(860,270),(910,310),(960,260)],8,'#6CC56A');ell(c,930,225,26,18,'#FF8FA3')
    # prateleira
    rrf(c,1430,430,440,26,10,'#B5783F');rrf(c,1440,456,20,40,6,'#8E5A2C');rrf(c,1840,456,20,40,6,'#8E5A2C')
    for k,(x,hh,col) in enumerate(((1690,110,'#5BA8F5'),(1730,96,'#FF8FA3'),(1764,120,'#FFC03A'),(1800,90,'#6CC56A'))):rrf(c,x,430-hh,32,hh,6,col)
    rrf(c,1440,300,40,40,8,'#FFFFFF')  # vasinho
    ell(c,1460,300,26,12,'#8E5A2C');ell(c,1445,270,20,32,'#4FAE5B',-.4);ell(c,1478,265,18,30,'#6CC56A',.4)
    # tapete
    ell(c,960,975,560,80,'#FFB86B');ell(c,960,975,470,62,'#FFD27A');ell(c,960,975,380,46,'#FFB86B')
def bola(c,x,y,r,rot=0,sq=0):
    if r<=1:return
    c.save();c.translate(x,y);c.scale(1+sq*.4,1-sq);c.rotate(rot)
    cols=('#FF5C5C','#FFFFFF','#FFD84A','#FFFFFF','#5BA8F5','#FFFFFF')
    for k in range(6):
        c.move_to(0,0);c.arc(0,0,r,k*pi/3,(k+1)*pi/3);c.close_path();fill(c,cols[k])
    ell(c,0,0,r*.22,r*.22,'#FF5C5C');ell(c,-r*.35,-r*.4,r*.22,r*.13,(1,1,1,.55),-.6)
    c.arc(0,0,r,0,2*pi);c.set_source_rgba(*h('#4A2A9A',.35));c.set_line_width(4);c.stroke();c.restore()
BLC=('#FF6B88','#5BA8F5','#FFD84A','#6CC56A')
def bloco(c,x,y,s,k=0,rot=0):
    if s<=.01:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    col=BLC[k%4];rrf(c,-50,-100,100,100,14,col);rrf(c,-38,-88,76,76,10,(1,1,1,.35))
    if k%4==0:star(c,0,-50,26,1,'#FFFFFF')
    elif k%4==1:coracao(c,0,-48,26,'#FFFFFF')
    elif k%4==2:ell(c,0,-50,22,22,'#FFFFFF')
    else:c.move_to(0,-76);c.line_to(24,-30);c.line_to(-24,-30);c.close_path();fill(c,'#FFFFFF')
    c.restore()
URC='#C9A0E8';URD='#A877D6'
def ursinho(c,x,y,s,t,happy=False,rot=0,blink=None):
    if s<=.01:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for d in(-1,1):ell(c,d*48,-18,36,26,URD)
    ell(c,0,-80,78,80,URC);ell(c,0,-70,46,50,'#F2E2FF')
    for d in(-1,1):ell(c,d*80,-100,24,40,URD,d*.5)
    for d in(-1,1):ell(c,d*58,-232,30,30,URD);ell(c,d*58,-232,16,16,'#F2E2FF')
    ell(c,0,-185,74,66,URC);ell(c,0,-165,32,24,'#F2E2FF');ell(c,0,-176,11,8,'#4A2A9A')
    bl=blinkf(t,1.3) if blink is None else blink
    for d in(-1,1):
        if happy:line(c,[(d*26-12,-202),(d*26,-212),(d*26+12,-202)],6,'#4A2A9A')
        else:ell(c,d*26,-205,9,10*(1-bl)+1,'#4A2A9A')
        ell(c,d*46,-178,12,8,(1,.5,.6,.5))
    line(c,[(-10,-156),(0,-150),(10,-156)],4,'#4A2A9A')
    ell(c,0,-120,0.1,0.1,URC)
    rrf(c,-30,-128,60,14,7,'#FF6B88');ell(c,0,-121,10,10,'#FF6B88')  # lacinho
    c.restore()
def cesto_fundo(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,-150,130,30,'#9A6234');c.restore()
def cesto_frente(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,4,140)
    c.move_to(-130,-150);c.line_to(130,-150);c.line_to(105,0);c.line_to(-105,0);c.close_path();fill(c,'#E0A458')
    for k in range(4):line(c,[(-125+k*2,-120+k*34),(125-k*2,-120+k*34)],8,(.65,.4,.18,.6))
    for k in range(-3,4):line(c,[(k*36,-148),(k*30,-4)],6,(.65,.4,.18,.45))
    rrf(c,-140,-166,280,30,15,'#C98A45');c.restore()
def garagem(c,x,y,s=1,porta=0):
    c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,4,170)
    rrf(c,-150,-200,300,200,14,'#FFF3DE');c.move_to(-180,-190);c.line_to(0,-300);c.line_to(180,-190);c.close_path();fill(c,'#FF6B6B')
    rr(c,-100,-150,200,150,30);c.set_source_rgba(.25,.2,.4,1);c.fill()
    ell(c,0,-245,26,26,'#FFD84A');c.restore()
def garagem_porta(c,x,y,s,k):
    """porta de enrolar descendo (k 0..1)"""
    if k<=0:return
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-100,-150,200,150,30);c.clip()
    hh=150*k;c.rectangle(-100,-150,200,hh);fill(c,'#FFC03A')
    for j in range(int(hh/25)):line(c,[(-100,-150+j*25+20),(100,-150+j*25+20)],4,(.8,.5,.1,.6))
    c.restore()
def caixa_fundo(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);rrf(c,-120,-150,240,40,10,'#3D8FD8');c.restore()
def caixa_frente(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,4,140)
    rrf(c,-130,-120,260,120,18,'#5BA8F5');rrf(c,-130,-120,260,26,12,'#86C1FA')
    star(c,-60,-55,24,1,'#FFFFFF');coracao(c,0,-50,22,'#FFFFFF');ell(c,60,-55,18,18,'#FFFFFF');c.restore()

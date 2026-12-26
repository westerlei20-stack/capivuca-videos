from art2 import *
K='#3A2418'
def boca(c,y,op,w=1,col='#6B1F2A'):
    if op>.1:ell(c,0,y,(24+14*op)*w,(8+28*op),col);ell(c,0,y+12*op,18*w,9*op+1,'#F0788A')
    else:c.set_line_cap(1);c.arc(0,y-20,30*w,.15*pi,.85*pi);c.set_line_width(8);c.set_source_rgba(*h(col));c.stroke()
def bracos(c,col,mao,up,sh=-185,wd=40):
    for d in(-1,1):
        hx,hy=d*(150+10*up),-110-240*up;line(c,[(d*88,sh),(d*152,-120-60*up),(hx,hy)],wd,col);ell(c,hx,hy,wd*.66,wd*.64,mao)
def vaca(c,x,y,s,t,op=0,sq=0,up=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq));Wt,P='#FFFFFF','#3A3A48'
    line(c,[(95,-70),(200,-60),(190,-170)],14,'#D8D8E0');ell(c,190,-180,16,22,P)
    for d in(-1,1):rrf(c,d*58-30,-40,60,44,16,'#5A4A44')
    ell(c,0,-130,118,128,rg(0,-130,125,Wt,'#E4E4EE'));ell(c,-60,-170,40,34,P,.4);ell(c,70,-95,36,30,P,-.3)
    ell(c,0,-80,60,46,'#FFB8C8')
    for d in(-1,1):
        c.save();c.translate(d*120,-405);c.rotate(d*.5);ell(c,0,0,46,22,'#F4D9A8');c.restore()
        c.save();c.translate(d*70,-445);c.rotate(-d*.3);rrf(c,-10,-40,20,46,10,'#F4E2B8');c.restore()
    ell(c,0,-320,140,122,rg(0,-320,140,Wt,'#E8E8F2'));ell(c,70,-380,46,40,P,.5)
    ell(c,0,-262,98,62,'#FFB8C8');ell(c,-34,-262,11,14,'#D9768C');ell(c,34,-262,11,14,'#D9768C')
    ell(c,-40,-436,24,14,P);ell(c,10,-440,30,16,P)
    for d in(-1,1):eye(c,d*55,-345,30,blinkf(t,.4));ell(c,d*110,-300,18,12,(1,.45,.45,.4))
    c.save();c.translate(0,0);
    if op>.1:ell(c,0,-236,(24+12*op),(6+20*op),'#6B1F2A');ell(c,0,-228+8*op,16,7*op+1,'#F0788A')
    else:c.set_line_cap(1);c.arc(0,-258,26,.2*pi,.8*pi);c.set_line_width(7);c.set_source_rgba(*h('#6B1F2A'));c.stroke()
    c.restore()
    ell(c,0,-182,24,22,'#FFD84A');ell(c,0,-180,9,9,'#C99A1A')
    bracos(c,'#F2F2F8','#5A4A44',up)
    c.restore()
def porco(c,x,y,s,t,op=0,sq=0,up=0,lama=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq));Pk,Pd='#FFB0C4','#F28AA8'
    c.save();c.translate(105,-90);c.set_line_width(9);c.set_source_rgba(*h(Pd));c.set_line_cap(1)
    for k in range(18):
        a=k*.7;r=5+k*1.2;(c.move_to if k==0 else c.line_to)(r*cos(a)+k*2,r*sin(a)-k*1.5)
    c.stroke();c.restore()
    for d in(-1,1):rrf(c,d*58-30,-40,60,44,16,'#C9607E')
    ell(c,0,-125,125,122,rg(0,-125,125,'#FFC8D6',Pk));ell(c,0,-90,72,56,'#FFD8E2')
    for d in(-1,1):
        c.save();c.translate(d*95,-425);c.rotate(d*.4);c.move_to(-34,30);c.line_to(0,-44);c.line_to(34,30);c.close_path();fill(c,Pd);c.restore()
    ell(c,0,-315,146,126,rg(0,-315,145,'#FFC8D6',Pk))
    ell(c,0,-285,58,42,'#F28AA8');ell(c,-20,-285,11,15,'#B84A6C');ell(c,20,-285,11,15,'#B84A6C')
    for d in(-1,1):eye(c,d*62,-350,28,blinkf(t,1.1));ell(c,d*110,-290,20,13,(1,.35,.45,.45))
    boca(c,-222,op)
    if lama:
        r=random.Random(4)
        for _ in range(9):ell(c,r.uniform(-110,110),r.uniform(-200,-40),r.uniform(14,30)*lama,r.uniform(10,22)*lama,'#9A6236')
        ell(c,-80,-380,22*lama,16*lama,'#9A6236')
    bracos(c,'#FFB8CA','#C9607E',up)
    c.restore()
def galinha(c,x,y,s,t,op=0,sq=0,up=0,bica=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq));Y,Yd='#FFE27A','#F5B82E'
    for d in(-1,1):line(c,[(d*40,-60),(d*40,-8)],12,'#F08A1E');line(c,[(d*40,-8),(d*40-22,4)],9,'#F08A1E');line(c,[(d*40,-8),(d*40+22,4)],9,'#F08A1E')
    for k in range(3):ell(c,-120-k*8,-200+k*32,44,18,Yd,-.6+k*.5)
    c.save();c.translate(0,-140*0);c.rotate(.35*bica)
    ell(c,0,-150,120,105,rg(0,-150,120,'#FFF0A8',Y))
    ell(c,0,-300,100,100,rg(0,-300,100,'#FFF0A8',Y))
    for a,r in((-30,22),(0,28),(30,22)):ell(c,a,-400+abs(a)*.4,r,r,'#FF4A4A')
    for d in(-1,1):eye(c,d*40,-315,26,blinkf(t,2.3));ell(c,d*72,-275,16,11,(1,.45,.45,.45))
    o=op*16
    c.move_to(-28,-278);c.line_to(0,-262-o*.3);c.line_to(28,-278);c.line_to(0,-246);c.close_path();fill(c,'#FF9A1E')
    if o>1:c.move_to(-24,-266);c.line_to(24,-266);c.line_to(0,-238+o);c.close_path();fill(c,'#E07A10')
    ell(c,0,-232+(o if o>1 else 0),12,18,'#FF4A4A')
    c.restore()
    for d in(-1,1):
        c.save();c.translate(d*105,-170);c.rotate(d*(-.3-1.1*up));ell(c,d*30,0,52,26,Yd);c.restore()
    c.restore()
def ovelha(c,x,y,s,t,op=0,sq=0,up=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq));D='#4A4458'
    for d in(-1,1):rrf(c,d*55-18,-60,36,64,14,D)
    r=random.Random(3)
    for k in range(14):
        a=k/14*2*pi;ell(c,cos(a)*105,-150+sin(a)*95,48,48,'#E6E2F0')
    ell(c,0,-150,112,100,'#FFFFFF')
    for k in range(10):a=k/10*2*pi;ell(c,cos(a)*96,-150+sin(a)*86,40,40,'#FFFFFF')
    for k in range(9):
        a=pi+k/8*pi;ell(c,cos(a)*86,-345+sin(a)*60,36,36,'#FFFFFF')
    for d in(-1,1):
        c.save();c.translate(d*112,-325);c.rotate(d*.7);ell(c,0,0,46,20,D);c.restore()
    ell(c,0,-300,90,98,rg(0,-300,95,'#6A6278',D))
    for k in range(5):ell(c,-50+25*k,-392+abs(k-2)*6,30,30,'#FFFFFF')
    for d in(-1,1):eye(c,d*38,-315,24,blinkf(t,.9));ell(c,d*66,-272,14,10,(1,.5,.6,.55))
    ell(c,0,-282,9,6,'#2A2433')
    if op>.1:ell(c,0,-240,(18+12*op),(6+22*op),'#2A1418');ell(c,0,-230+10*op,13,7*op+1,'#F0788A')
    else:c.set_line_cap(1);c.arc(0,-262,22,.2*pi,.8*pi);c.set_line_width(6);c.set_source_rgba(1,1,1,.9);c.stroke()
    for d in(-1,1):
        hx,hy=d*(140+10*up),-120-220*up;line(c,[(d*80,-180),(d*140,-120-60*up),(hx,hy)],32,'#FFFFFF');ell(c,hx,hy,18,18,D)
    c.restore()
BICHOF={'vaca':vaca,'porco':porco,'galinha':galinha,'ovelha':ovelha}
def milho(c,x,y,k=1):
    if k<=.02:return
    ell(c,x,y,11*k,14*k,'#FFC93A');ell(c,x-3*k,y-4*k,4*k,5*k,(1,1,1,.6))
def lama(c,x,y,rx,ry):
    ell(c,x,y,rx,ry,'#8A5530');ell(c,x-rx*.2,y-ry*.2,rx*.6,ry*.45,'#A86E40')
def respingo(c,x,y,t,t0):
    u=(t-t0)/.6
    if not 0<=u<1:return
    for k in range(7):
        a=pi+k/6*pi;ell(c,x+cos(a)*140*u,y+sin(a)*170*u+260*u*u,16*(1-u*.6),16*(1-u*.6),'#9A6236')
def som(c,x,y,tx,k,size=150,col='#FF4A6A'):
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k);c.rotate(-.08)
    c.select_font_face('Poppins',0,1);c.set_font_size(size);e=c.text_extents(tx)
    c.move_to(-e[4]/2-e[0],e[3]/2);c.text_path(tx);c.set_line_join(1)
    c.set_source_rgba(1,1,1,1);c.set_line_width(size*.3);c.stroke_preserve();c.set_source_rgba(*h(ROXO));c.set_line_width(size*.12);c.stroke_preserve()
    c.set_source_rgba(*h(col));c.fill();c.restore()
def orelha(c,x,y,s=1):
    """maozinha em concha perto da orelha (escutando)"""
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,34,40,'#C88B50');ell(c,6,0,20,28,'#EFC795');c.restore()
def celeiro(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-230,-260);c.line_to(0,-430);c.line_to(230,-260);c.close_path();fill(c,'#B83A3A')
    rrf(c,-210,-270,420,270,6,'#E04848')
    c.move_to(-250,-250);c.line_to(0,-440);c.line_to(250,-250);c.set_line_width(26);c.set_line_join(1);c.set_source_rgba(1,1,1,1);c.stroke()
    rrf(c,-90,-190,180,190,6,'#FFFFFF');rrf(c,-74,-176,148,176,4,'#A82E2E')
    line(c,[(-74,-176),(74,0)],12,'#FFFFFF');line(c,[(74,-176),(-74,0)],12,'#FFFFFF')
    ell(c,0,-320,40,40,'#FFFFFF');ell(c,0,-320,30,30,'#FFD84A')
    c.restore()
def cerca(c,y,x0=-40,x1=1960,col='#FFFFFF'):
    for x in range(x0,x1,120):rrf(c,x,y-110,30,130,10,col);c.move_to(x,y-110);c.line_to(x+15,y-130);c.line_to(x+30,y-110);fill(c,col)
    rrf(c,x0,y-90,x1-x0,22,8,col);rrf(c,x0,y-40,x1-x0,22,8,col)
def bg_fazenda(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,800,'#8FE0FF','#E8FBE0'))
    for a,b in((300,170),(360,150),(430,175),(1050,120),(1115,105),(1180,125)):ell(c,a,b,62,38,(1,1,1,.92))
    for x,yy,rx,ry,f in((250,760,520,260,'#A6DE8C'),(1000,780,560,220,'#93D47E'),(1700,760,520,280,'#A6DE8C')):ell(c,x,yy,rx,ry,f)
    celeiro(c,1560,700,.85)
    rnd=random.Random(2)
    for x,s in((150,1.1),):
        rrf(c,x-26*s,420,52*s,330,18,'#9A6236')
        for a,b,r in((-90,0,95),(80,10,100),(0,-80,115),(-40,40,90),(50,50,85)):ell(c,x+a*s,400+b*s,r*s,r*s,rg(x+a*s,400+b*s,r*s,'#6ACB62','#3C9A4B'))
        for _ in range(5):ell(c,x+rnd.uniform(-110,110)*s,400+rnd.uniform(-90,70)*s,13,13,'#FF6B5A')
    c.rectangle(-100,740,2120,500);fill(c,lg(740,1080,'#6CC56A','#3F9E52'))
    cerca(c,790)
    for _ in range(90):
        x,yy=rnd.uniform(0,1920),rnd.uniform(830,1070);line(c,[(x,yy),(x+4,yy-20)],5,'#8ADB7C')
    for _ in range(22):
        x,yy=rnd.uniform(0,1920),rnd.uniform(835,1070);f=rnd.choice(('#FF8FA3','#FFFFFF','#FFE27A'))
        for k in range(5):ell(c,x+9*cos(k*1.257),yy+9*sin(k*1.257),7,7,f)
        ell(c,x,yy,6,6,'#F5A623')

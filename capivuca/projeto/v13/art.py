import cairocffi as ca,math,json,random
from math import sin,cos,pi
from song import *
W,H=1920,1080
def h(x,a=1):x=x.lstrip('#');return tuple(int(x[i:i+2],16)/255 for i in(0,2,4))+(a,)
def rg(x,y,r,c1,c2,dx=-.3,dy=-.35):
    g=ca.RadialGradient(x+dx*r,y+dy*r,r*.1,x,y,r*1.15);g.add_color_stop_rgba(0,*h(c1));g.add_color_stop_rgba(1,*h(c2));return g
def ell(c,x,y,rx,ry,f,rot=0):
    if abs(rx)<.05 or abs(ry)<.05:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.arc(0,0,1,0,2*pi);c.restore();fill(c,f)
def fill(c,f):
    if isinstance(f,str):c.set_source_rgba(*h(f))
    elif isinstance(f,tuple):c.set_source_rgba(*f)
    else:c.set_source(f)
    c.fill()
def rr(c,x,y,w,hh,r):
    r=min(r,w/2,hh/2);c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+hh-r,r,0,pi/2);c.arc(x+r,y+hh-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def rrf(c,x,y,w,hh,r,f):rr(c,x,y,w,hh,r);fill(c,f)
def line(c,pts,w,col):
    c.set_line_cap(1);c.set_line_join(1);c.set_line_width(w);c.move_to(*pts[0])
    if len(pts)==3:
        (x0,y0),(x1,y1),(x2,y2)=pts;c.curve_to(x0+(x1-x0)*2/3,y0+(y1-y0)*2/3,x2+(x1-x2)*2/3,y2+(y1-y2)*2/3,x2,y2)
    else:
        for p in pts[1:]:c.line_to(*p)
    c.set_source_rgba(*h(col) if isinstance(col,str) else col);c.stroke()
def star(c,x,y,r,a=1,col='#FFF6B0'):
    if r<=0:return
    c.save();c.translate(x,y);c.move_to(0,-r)
    for k in range(4):
        c.rotate(pi/2);c.curve_to(r*.12 if 0 else -r*.12,-r*.12-0,-r*.12,-r*.12,0,-r)
    c.restore();c.set_source_rgba(*h(col,a));c.fill()
def bubble(c,x,y,r,a=.8):
    g=ca.RadialGradient(x,y,r*.55,x,y,r);g.add_color_stop_rgba(0,1,1,1,.08*a);g.add_color_stop_rgba(.85,.72,.92,1,.4*a);g.add_color_stop_rgba(1,1,.85,1,.7*a)
    ell(c,x,y,r,r,g);ell(c,x-r*.38,y-r*.42,r*.2,r*.12,(1,1,1,.9*a),-.7)
def foam(c,blobs):
    blobs=[q for q in blobs if q[2]>.5]
    for x,y,r in blobs:ell(c,x,y+r*.12,r,r,'#CFE8F5')
    for x,y,r in blobs:ell(c,x,y,r,r*.97,'#FFFFFF')
def brush(c,x,y,ang,col,s=1,flip=1):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s*flip)
    rrf(c,-34,-12,250,24,12,col);rrf(c,110,-15,95,30,15,(1,1,1,.35))
    for k in range(5):rrf(c,-30+k*14,-44,12,34,5,'#FFFFFF' if k%2 else '#BFE9FF')
    c.restore()
def eye(c,x,y,r,blink,look=(0,0),happy=False):
    if happy or blink>.85:
        c.set_line_cap(1);c.set_line_width(r*.28);c.set_source_rgba(*h('#3A2418'))
        if happy:c.arc(x,y+r*.35,r*.75,1.12*pi,1.88*pi)
        else:c.arc(x,y-r*.3,r*.75,.15*pi,.85*pi)
        c.stroke();return
    k=1-blink;ell(c,x,y,r,r*1.12*k,'#FFFFFF');px,py=x+look[0]*r*.3,y+look[1]*r*.3*k
    ell(c,px,py,r*.66,r*.76*k,'#3A2418');ell(c,px-r*.2,py-r*.28*k,r*.24,r*.26*k,'#FFFFFF');ell(c,px+r*.22,py+r*.25*k,r*.1,r*.11*k,(1,1,1,.8))
def leaf(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.move_to(-12,0);c.curve_to(-5,-10,6,-9,13,0);c.curve_to(6,9,-5,10,-12,0);c.restore();fill(c,'#BFEBA0')
def shadow(c,x,y,r):ell(c,x,y,r,r*.16,(.1,.1,.25,.18))
def blinkf(t,o=0):
    u=(t+o)%3.4;return max(0,1-abs(u-.1)/.09) if u<.2 else 0
BR='#B5783F';BD='#8E5A2C'
def mouth(c,m,op,t):
    y=-318
    if m=='sing':
        o=max(.12,op);ell(c,0,y,30+16*o,10+36*o,'#6B1F2A')
        c.save();c.scale(1,1);ell(c,0,y+20*o,20+6*o,14*o,'#F0788A');c.restore()
        rrf(c,-17,y-10-33*o+3,16,20*min(1,o+.4),5,'#FFFFFF');rrf(c,1,y-10-33*o+3,16,20*min(1,o+.4),5,'#FFFFFF')
    elif m=='smile':
        c.move_to(-62,y-22);c.curve_to(-45,y+46,45,y+46,62,y-22);c.curve_to(25,y-8,-25,y-8,-62,y-22);c.close_path();fill(c,'#6B1F2A')
        c.save();c.move_to(-62,y-22);c.curve_to(-45,y+46,45,y+46,62,y-22);c.curve_to(25,y-8,-25,y-8,-62,y-22);c.clip()
        ell(c,0,y+32,34,20,'#F0788A');rrf(c,-26,y-20,25,32,7,'#FFFFFF');rrf(c,1,y-20,25,32,7,'#FFFFFF');c.restore()
    elif m=='o':
        ell(c,0,y,20,24,'#6B1F2A');ell(c,0,y+8,11,9,'#F0788A')
    elif m=='teeth':
        rrf(c,-74,y-36,148,68,32,'#6B1F2A');c.save();rr(c,-68,y-31,136,58,28);c.clip();c.set_source_rgba(1,1,1,1);c.paint()
        c.set_source_rgba(*h('#CBDCE8'));c.set_line_width(3.5)
        for k in range(-2,3):c.move_to(k*27,y-40);c.line_to(k*27,y+40)
        c.move_to(-80,y-2);c.line_to(80,y-2);c.stroke();c.restore()
ROUPA='pijama'
def nino(c,x,y,s,t,m='smile',op=0,hl=(-165,-150),hr=(165,-150),look=(0,0),happy=False,tilt=0,sq=0,foamk=0,stache=0,br=None,blink=None,legs=True,sleepy=0):
    """br=(x,y,ang) cabeca da escova em coords locais; a mao direita segura o cabo"""
    c.save();c.translate(x,y)
    if legs:shadow(c,0,4,170*s)
    c.scale(s*(1+sq*.5),s*(1-sq))
    if legs:
        for d in(-1,1):
            if ROUPA=='capa':rrf(c,d*58-46,-58,92,60,22,'#E8404A');ell(c,d*58,-10,58,24,'#C42E38')
            else:ell(c,d*58,-12,56,26,BD)
    if ROUPA=='verde':
        ell(c,0,-150,138,152,rg(0,-150,150,'#FFE27A','#F0B53A'))
        c.save();ell(c,0,-150,138,152,(0,0,0,0));c.restore()
        c.save();c.arc(0,-150,138,0,2*pi);c.clip();c.rectangle(-140,-175,280,200);fill(c,rg(0,-100,150,'#8EE08A','#3FA84A'));rrf(c,-60,-215,120,70,18,'#5CC45E');rrf(c,-36,-190,72,36,10,'#3FA84A');c.restore()
        for d in(-1,1):line(c,[(d*58,-178),(d*78,-286)],18,'#3FA84A');ell(c,d*58,-182,10,10,'#FFD84A')
    elif ROUPA=='capa':
        # capa de chuva amarela com botões (música 8)
        ell(c,0,-150,142,156,rg(0,-150,150,'#FFE86A','#F5B82A'))
        line(c,[(0,-290),(0,-20)],6,(.85,.55,.1,.6))
        for k in(-230,-170,-110):ell(c,22,k,11,11,'#E8404A')
        c.save();c.arc(0,-150,142,0,2*pi);c.clip();c.rectangle(-150,-40,300,40);fill(c,(1,1,1,.25));c.restore()
    elif ROUPA=='praia':
        # regata listrada de praia (música 7)
        ell(c,0,-150,138,152,rg(0,-150,150,'#FFFFFF','#E8F4FF'))
        c.save();c.arc(0,-150,138,0,2*pi);c.clip()
        for k in range(-6,3):c.rectangle(-150,-150+k*44,300,22);fill(c,'#FF7A59')
        c.restore()
        ell(c,0,-75,120,28,(1,1,1,0))
    else:
        ell(c,0,-150,138,152,rg(0,-150,150,'#7CC0FF','#2F7FD8'))
        for a,b,r in((-70,-190,.4),(60,-120,1.2),(-40,-90,2.2),(78,-215,-.5),(0,-160,.1),(-95,-120,1)):star(c,a,b,17,1,'#E6F4FF')
        for k in(-235,-180):ell(c,0,k,7,7,'#FFE27A')
    c.save();c.translate(0,-260);c.rotate(tilt);c.translate(0,260)
    for d in(-1,1):
        ell(c,d*118,-556,29,34,BD,d*.35);ell(c,d*118,-550,15,20,'#E8A58C',d*.35)
    rrf(c,-185,-560,370,310,140,rg(0,-420,220,'#CC9055',BR))
    c.save();rr(c,-185,-560,370,310,140);c.clip()
    rrf(c,-138,-436,276,230,88,rg(0,-345,170,'#EFC795','#DDAA73'));c.restore()
    for d in(-1,1):
        ell(c,d*150,-382,28,20,(1,.45,.45,.42))
        line(c,[(d*84,-526),(d*106,-537),(d*132,-522)],9,BD)
        eye(c,d*108,-474,34,max(sleepy,blinkf(t) if blink is None else blink),look,happy)
    rrf(c,-74,-432,148,62,30,'#7A4A2B');ell(c,-36,-400,13,9,'#3A2418',.35);ell(c,36,-400,13,9,'#3A2418',-.35);ell(c,-10,-420,34,6,(1,1,1,.28))
    # topete
    for a,r in((-18,-.5),(0,0),(18,.5)):ell(c,a,-566,9,24,BD,r)
    mouth(c,m,op,t)
    if foamk>0:
        rnd=random.Random(5);foam(c,[(rnd.uniform(-85,85),-318+rnd.uniform(8,44),foamk*rnd.uniform(12,24)) for _ in range(11)])
    if stache>0:
        k=stache;foam(c,[(d*a*k,-356+b*k,r*k) for d in(-1,1) for a,b,r in((18,0,24),(48,5,27),(80,2,23),(106,-10,17),(124,-26,11))])
    c.restore()
    # bracos
    if br:
        bx,by,ba=br;L_=170;hr=(bx+cos(ba)*L_,by+sin(ba)*L_);brush(c,bx,by,ba,'#2F8DE4',1)
    for d,(hx,hy) in((-1,hl),(1,hr)):
        sx,sy=d*104,-222;mx,my=(sx+hx)/2+d*34,(sy+hy)/2+38
        ac=('#E8A93A','#FFD27A') if ROUPA=='verde' else ('#E8A52A','#FFE070') if ROUPA=='capa' else (BD,'#CC9055') if ROUPA=='praia' else ('#2F7FD8','#5BA8F5')
        line(c,[(sx,sy),(mx,my),(hx,hy)],52,ac[0]);line(c,[(sx,sy),(mx,my),(hx,hy)],40,ac[1])
        ell(c,hx,hy,31,31,rg(hx,hy,31,'#CC9055',BR))
    c.restore()
NV='#2B3560'
def pipa(c,x,y,s,t,dir=-1,op=0,wing=0,br=None,happy=False,tilt=0,sq=0,foamk=0,fly=0,look=(0,0),wb=None,sleepy=0):
    """olha para dir; br=(x,y,ang) escova local (bico)"""
    c.save();c.translate(x,y)
    if not fly:shadow(c,0,4,110*s)
    c.scale(dir*s*(1+sq*.5),s*(1-sq))
    for d in(0,1):
        fx=-30+d*58
        line(c,[(fx,-40),(fx,-8)],12,'#F08A24')
        for a in(-20,0,20):line(c,[(fx,-8),(fx+a+6,0)],11,'#F08A24')
    c.move_to(-60,-120);c.curve_to(-150,-60,-190,-20,-205,10);c.curve_to(-150,20,-80,-10,-20,-60);fill(c,'#1F2748')
    w2=wing if not fly else fly
    def wingd(px,py,a,cl):
        c.save();c.translate(px,py);c.rotate(a);c.move_to(0,-20);c.curve_to(-70,-10,-150,30,-185,85);c.curve_to(-120,95,-40,80,15,35);c.close_path();fill(c,cl);c.restore()
    if fly:wingd(-10,-225,w2+.35,'#1F2748')
    ell(c,0,-165,112,140,rg(0,-165,140,'#445092',NV));ell(c,34,-165,76,108,rg(34,-165,100,'#FFF6DC','#F6DFA6'))
    c.save();c.translate(0,-250);c.rotate(tilt);c.translate(0,250)
    for a,r in((-22,-.7),(-4,-.3),(14,.1)):ell(c,a,-452,11,32,NV,r)
    # bico inferior
    c.save();c.translate(80,-325);c.rotate(.34*op);c.move_to(-10,-18);c.curve_to(80,-10,160,0,205,14);c.curve_to(150,42,60,44,-10,26);c.close_path();fill(c,'#E5701C');c.restore()
    if op>.15:ell(c,120,-322+16*op,48,10*op+2,'#B8324A',.17*op)
    ell(c,10,-350,104,102,rg(10,-350,104,'#445092',NV))
    ell(c,52,-358,60,66,rg(52,-358,62,'#FFF6DC','#FFE39A'))
    c.save();c.translate(80,-330);c.rotate(-.1*op)
    g=ca.LinearGradient(0,-70,0,20);g.add_color_stop_rgba(0,*h('#FFC03A'));g.add_color_stop_rgba(1,*h('#F58220'))
    c.move_to(-12,-58);c.curve_to(80,-92,200,-70,242,28);c.curve_to(190,8,90,4,-12,8);c.close_path();p=c.copy_path();c.set_source(g);c.fill()
    c.save();c.append_path(p);c.clip();ell(c,240,20,62,60,'#3A2418');ell(c,80,-62,90,12,(1,1,1,.35),.08);c.restore();c.restore()
    eye(c,52,-372,30,max(sleepy,blinkf(t,1.3)),look,happy);ell(c,20,-318,20,13,(1,.45,.45,.45))
    if foamk>0:
        rnd=random.Random(8);foam(c,[(rnd.uniform(110,290),-352+rnd.uniform(-30,30),foamk*rnd.uniform(12,24)) for _ in range(11)])
    c.restore()
    # lenco
    c.move_to(-82,-278);c.curve_to(-30,-235,60,-235,98,-272);c.curve_to(105,-250,95,-232,80,-225);c.curve_to(30,-200,-50,-205,-88,-246);c.close_path();fill(c,'#8E4FD0')
    c.move_to(-60,-240);c.line_to(-125,-205);c.line_to(-78,-190);c.close_path();fill(c,'#7539B5')
    for a,b in((-40,-240),(0,-228),(42,-232),(72,-246)):ell(c,a,b,6,6,'#FFE27A')
    if br:
        bx,by,ba=br;hx,hy=bx+cos(ba)*170,by+sin(ba)*170;brush(c,bx,by,ba,'#FF5C8A',1)
        line(c,[(-40,-215),((hx-40)/2+10,max(hy,-215)+50),(hx,hy)],46,'#1F2748');ell(c,hx,hy,30,26,'#35407A')
    elif wb:
        hx,hy=wb;line(c,[(-30,-215),((hx-30)/2,hy+70),(hx,hy)],46,'#1F2748');ell(c,hx,hy,28,24,'#35407A')
    else:wingd(-30,-225,w2,'#35407A')
    c.restore()
def sapo(c,x,y,s,t,op=0,sq=0,br=0):
    c.save();c.translate(x,y);shadow(c,0,4,120*s);c.scale(s*(1+sq*.5),s*(1-sq))
    for d in(-1,1):ell(c,d*90,-25,62,30,'#3C9A4B');ell(c,d*62,-222,48,48,rg(d*62,-222,48,'#8BE07A','#55B85A'))
    ell(c,0,-110,130,118,rg(0,-110,130,'#8BE07A','#4BAF57'));ell(c,0,-75,82,70,'#D9F5B8')
    for d in(-1,1):eye(c,d*62,-226,32,blinkf(t,2.2));ell(c,d*92,-135,20,13,(1,.45,.45,.45))
    if br is not None:
        rrf(c,-62,-162,124,44,22,'#6B1F2A');rrf(c,-55,-156,110,32,16,'#FFFFFF');bx=br*36
        brush(c,bx,-118,.25,'#FFB400',.8);line(c,[(100,-90),(150,-30),(bx+135,-84)],30,'#4BAF57');ell(c,bx+135,-84,20,20,'#55B85A')
        foam(c,[(-40,-122,12),(-18,-116,15),(8,-118,12),(40,-124,11)])
    c.restore()
# ---------- cenarios
def lg(y0,y1,a,b):
    g=ca.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,*h(a));g.add_color_stop_rgba(1,*h(b));return g
def bg_quarto(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,800,'#FFE3B8','#FFCFA0'))
    for k in range(-1,17):c.rectangle(k*125,-100,60,930);fill(c,(1,1,1,.16))
    c.rectangle(-100,815,2120,400);fill(c,lg(815,1080,'#C98A5A','#A86B42'));rrf(c,-100,795,2120,30,4,'#FFF3DE')
    # janela
    rrf(c,1180,120,520,470,40,'#FFFFFF');c.save();rr(c,1210,150,460,410,22);c.clip();c.rectangle(1200,140,500,440);fill(c,lg(150,560,'#7FD3FF','#FFF0C0'))
    ell(c,1330,290,70,70,'#FFD84A');ell(c,1330,290,110,110,(1,.9,.4,.3))
    ell(c,1290,600,200,130,'#6CC56A');ell(c,1560,610,230,160,'#4FAE5B')
    for a,b in((1500,240),(1545,225),(1590,245)):ell(c,a,b,42,28,'#FFFFFF')
    c.restore();c.rectangle(1432,150,16,410);fill(c,'#FFFFFF');rrf(c,1150,575,580,34,14,'#FFF3DE')
    for d,x in((1,1140),(-1,1740)):
        c.move_to(x,90);c.curve_to(x+d*130,200,x+d*60,420,x+d*10,620);c.line_to(x-d*50,620);c.line_to(x-d*50,90);c.close_path();fill(c,'#FF8FA3')
    rrf(c,1080,78,720,24,12,'#B5783F')
    # quadro e estante
    rrf(c,820,170,210,170,16,'#B5783F');rrf(c,838,188,174,134,8,'#D6F1FF');ell(c,925,300,70,40,'#6CC56A');ell(c,960,225,18,18,'#FFD84A')
    c.save();rr(c,838,188,174,134,8);c.restore()
    # tapete
    ell(c,1250,960,470,84,'#7CC9E8');ell(c,1250,960,390,64,'#A7E0F5')
    # cama
    rrf(c,60,420,60,480,28,'#8E5A2C');rrf(c,70,640,700,230,36,'#B5783F');rrf(c,90,590,680,130,50,'#FFFFFF');rrf(c,110,520,240,130,60,'#FFFFFF');rrf(c,110,520,240,130,60,(.6,.8,1,.25))
    rrf(c,735,560,60,330,28,'#8E5A2C')
def cobertor(c):
    rrf(c,300,610,475,230,50,'#5B8DEF')
    for k in range(6):
        for j in range(3):star(c,350+k*75+(j%2)*30,655+j*62,20,.9,'#FFE27A')
    rrf(c,300,600,475,56,28,'#86ADF7')
def bg_banho(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,820,'#BDEFF2','#8FDCE6'))
    for i in range(-1,17):
        for j in range(4,7):rrf(c,i*125+4,j*125-50+4,117,117,12,(1,1,1,.42 if (i+j)%2 else .25))
    rrf(c,-100,436,2120,22,6,'#FF9DB0')
    c.rectangle(-100,815,2120,400);fill(c,lg(815,1080,'#8C7BD8','#6F5FC0'))
    for k in range(-2,18):
        c.move_to(960+(k-8)*130,815);c.line_to(960+(k-8)*230,1090);c.set_source_rgba(1,1,1,.16);c.set_line_width(5);c.stroke()
    rrf(c,-100,800,2120,24,4,'#FFFFFF')
    # espelho e pia ao centro
    ell(c,960,250,250,215,'#FFC03A');ell(c,960,250,222,188,lg(60,440,'#E9FBFF','#B9E8F7'))
    line(c,[(860,330),(1000,130)],26,(1,1,1,.55));line(c,[(930,350),(1040,190)],12,(1,1,1,.5))
    rrf(c,780,560,360,70,30,'#FFFFFF');c.move_to(800,615);c.curve_to(820,720,1100,720,1120,615);c.close_path();fill(c,lg(600,700,'#FFFFFF','#D5E8F2'));rrf(c,915,690,90,130,16,'#E6F2F8')
    rrf(c,948,470,24,95,10,'#9FB4C6');line(c,[(960,480),(1000,465),(1010,505)],20,'#9FB4C6')
    rrf(c,1060,490,52,74,10,'#FF8FA3');rrf(c,815,500,44,62,8,'#7BD88F')
    # banheira a esquerda, prateleira a direita
    rrf(c,-60,600,420,210,90,'#FFFFFF');rrf(c,-90,585,470,46,23,'#F3F8FC')
    for a,b,r in((40,580,44),(100,560,52),(170,575,46),(240,570,50),(300,585,36)):ell(c,a,b,r,r,'#FFFFFF');ell(c,a-8,b-10,r*.5,r*.4,(.75,.9,1,.4))
    ell(c,185,520,44,34,'#FFD84A');ell(c,215,490,26,25,'#FFD84A');ell(c,243,494,14,7,'#F58220');ell(c,220,484,4,4,'#3A2418')
    rrf(c,1500,380,330,22,10,'#B5783F');rrf(c,1530,290,60,90,14,'#8E4FD0');rrf(c,1610,310,70,70,14,'#FFC03A');rrf(c,1705,280,50,100,14,'#57B862')
    rrf(c,1560,560,210,24,12,'#9FB4C6');rrf(c,1580,572,170,190,14,'#FF8FA3');rrf(c,1580,700,170,22,0,'#FFFFFF')
def bg_mata(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,800,'#8FE0FF','#E8FBE0'))
    ell(c,1600,170,90,90,'#FFD84A');ell(c,1600,170,135,135,(1,.9,.4,.28))
    for a,b in((300,170),(360,150),(430,175),(1050,120),(1115,105),(1180,125)):ell(c,a,b,62,38,(1,1,1,.92))
    for x,y,rx,ry,f in((250,760,520,260,'#A6DE8C'),(1000,780,560,220,'#93D47E'),(1700,760,520,280,'#A6DE8C')):ell(c,x,y,rx,ry,f)
    rnd=random.Random(2)
    for x,s in((90,1.2),(330,.8),(1560,.85),(1840,1.25)):
        rrf(c,x-26*s,420,52*s,430,18,'#9A6236')
        for a,b,r in((-90,0,95),(80,10,100),(0,-80,115),(-40,40,90),(50,50,85)):ell(c,x+a*s,400+b*s,r*s,r*s,rg(x+a*s,400+b*s,r*s,'#6ACB62','#3C9A4B'))
        for _ in range(5):ell(c,x+rnd.uniform(-110,110)*s,400+rnd.uniform(-90,70)*s,13,13,'#FF6B5A')
    c.rectangle(-100,810,2120,400);fill(c,lg(810,1080,'#6CC56A','#3F9E52'))
    for _ in range(90):
        x,y=rnd.uniform(0,1920),rnd.uniform(830,1070);line(c,[(x,y),(x+4,y-20)],5,'#8ADB7C')
    for _ in range(26):
        x,y=rnd.uniform(0,1920),rnd.uniform(835,1070);f=rnd.choice(('#FF8FA3','#FFFFFF','#FFE27A'))
        for k in range(5):ell(c,x+9*cos(k*1.257),y+9*sin(k*1.257),7,7,f)
        ell(c,x,y,6,6,'#F5A623')

def face(c,x,y,s,t,o=0):
    for d in(-1,1):eye(c,x+d*34*s,y,17*s,blinkf(t,x*.01));ell(c,x+d*62*s,y+26*s,15*s,10*s,(1,.4,.4,.45))
    if o>.1:ell(c,x,y+34*s,(12+6*o)*s,(6+16*o)*s,'#6B1F2A')
    else:
        c.set_line_cap(1);c.arc(x,y+20*s,18*s,.12*pi,.88*pi);c.set_line_width(6*s);c.set_source_rgba(*h('#6B1F2A'));c.stroke()
def banana(c,x,y,s,t,o=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-150,-120);c.curve_to(-150,60,-20,170,160,110);c.curve_to(185,100,180,70,160,66);c.curve_to(60,60,-40,-10,-92,-140);c.curve_to(-105,-165,-150,-160,-150,-120);c.close_path();fill(c,lg(-150,160,'#FFE14D','#FFC21A'))
    c.move_to(-128,-110);c.curve_to(-120,50,-10,140,150,94);c.set_line_width(9);c.set_source_rgba(*h('#E8A800',.7));c.stroke()
    rrf(c,-142,-182,36,46,10,'#8A6A2A');ell(c,166,88,16,20,'#8A6A2A');face(c,-18,30,.8,t,o);c.restore()
def morango(c,x,y,s,t,o=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(0,160);c.curve_to(-70,140,-160,10,-135,-70);c.curve_to(-110,-130,-40,-120,0,-100);c.curve_to(40,-120,110,-130,135,-70);c.curve_to(160,10,70,140,0,160);c.close_path();fill(c,rg(0,0,170,'#FF6B6B','#E0263C'))
    for a,b in((-95,-50),(-45,-70),(45,-70),(95,-50),(-100,25),(100,25),(-50,85),(50,85),(0,120),(0,-45)):ell(c,a,b,6,9,'#FFE27A')
    for k in range(5):
        c.save();c.translate(0,-108);c.rotate((k-2)*.75);ell(c,0,-34 if abs(k-2)<1 else -44,18,46,'#4CAF50');c.restore()
    face(c,0,5,1,t,o);c.restore()
def limao(c,x,y,s,t,o=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ell(c,-138,0,34,26,'#6DBE3B');ell(c,138,0,34,26,'#6DBE3B');ell(c,0,0,142,112,rg(0,0,145,'#B5E655','#62B332'));ell(c,-50,-60,36,14,(1,1,1,.35),-.4)
    c.save();c.translate(150,-14);c.rotate(-.6);ell(c,36,0,44,18,'#3C9A4B');c.restore()
    face(c,0,0,1.1,t,o);c.restore()
def nuvem(c,x,y,s,t,o=0,rot=0,col='#FFFFFF',rosto=True):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for a,b,r in((-120,30,70),(120,30,72),(-55,-30,88),(50,-40,96),(0,40,92)):ell(c,a,b+6,r,r,('#2F7FD0' if col=='#4FA8F5' else '#CFE3F5') if rosto or col=='#FFFFFF' else '#A9B4C2')
    for a,b,r in((-120,30,70),(120,30,72),(-55,-30,88),(50,-40,96),(0,40,92)):ell(c,a,b,r,r*.96,col)
    if rosto:face(c,0,6,1.2,t,o)
    c.restore()
def pote(c,x,y,s,col,nivel=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rrf(c,-44,-96,88,96,16,(1,1,1,.75))
    if nivel>0:c.save();rr(c,-38,-90,76,84,12);c.clip();c.rectangle(-40,-6-76*nivel,80,90);fill(c,col);c.restore()
    rrf(c,-50,-108,100,22,9,'#8E5A2C');c.restore()
def splat(c,x,y,r,col,seed,a=1):
    rn=random.Random(seed);f=h(col,a);ell(c,x,y,r,r*.8,f)
    for k in range(10):
        an=k*.628+rn.uniform(-.2,.2);d=r*rn.uniform(.85,1.35);q=r*rn.uniform(.14,.34);ell(c,x+cos(an)*d,y+sin(an)*d*.8,q,q*.9,f)
def lupa(c,x,y,s,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);line(c,[(0,62),(0,150)],24,'#8E4FD0');ell(c,0,0,66,66,'#FFC03A');ell(c,0,0,52,52,(.85,.96,1,.75));line(c,[(-24,8),(8,-28)],9,(1,1,1,.9));c.restore()
def arbusto(c,x,y,s,col='#4FAE5B'):
    for a,b,r in((-80,0,70),(80,0,72),(0,-45,88),(-35,10,70),(40,10,70)):ell(c,x+a*s,y+b*s,r*s,r*s,rg(x+a*s,y+b*s,r*s,'#7AD06E',col))
CORES=('#FFD21F','#F0384A','#5DBB3A','#2F8DE4')


def macaco(c,x,y,s,t,op=0,sq=0,up=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq));M,K='#8A5534','#6B3D22'
    line(c,[(90,-70),(210,-60),(200,-190)],20,K)
    for d in(-1,1):ell(c,d*55,-14,50,24,K)
    ell(c,0,-125,108,122,rg(0,-125,120,'#A8693F',M));ell(c,0,-105,66,82,'#F3CFA0')
    for d in(-1,1):ell(c,d*138,-315,46,48,M);ell(c,d*138,-313,27,30,'#F3CFA0')
    ell(c,0,-315,132,118,rg(0,-315,130,'#A8693F',M))
    for d in(-1,1):ell(c,d*44,-335,56,58,'#F3CFA0')
    ell(c,0,-275,92,62,'#F3CFA0')
    for a,r in((-14,-.5),(0,0),(14,.5)):ell(c,a,-434,9,24,K,r)
    for d in(-1,1):eye(c,d*44,-335,29,blinkf(t,.7));ell(c,d*80,-285,18,12,(1,.45,.45,.45))
    ell(c,-9,-298,5,4,K);ell(c,9,-298,5,4,K)
    if op>.1:ell(c,0,-258,(24+14*op),(8+28*op),'#6B1F2A');ell(c,0,-246+12*op,18,9*op+1,'#F0788A')
    else:c.set_line_cap(1);c.arc(0,-278,34,.15*pi,.85*pi);c.set_line_width(8);c.set_source_rgba(*h('#6B1F2A'));c.stroke()
    for d in(-1,1):
        hx,hy=d*(150+10*up),-120-230*up;line(c,[(d*85,-185),(d*150,-120-60*up),(hx,hy)],34,M);ell(c,hx,hy,23,23,'#F3CFA0')
    c.restore()
def onca(c,x,y,s,t,op=0,sq=0,up=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq));O,P,K='#FFC04A','#F2992E','#4A2C18'
    line(c,[(95,-60),(220,-40),(215,-170)],26,P);ell(c,215,-172,16,20,K)
    for d in(-1,1):ell(c,d*60,-14,54,26,P)
    ell(c,0,-130,118,128,rg(0,-130,125,O,P));ell(c,0,-105,68,86,'#FFF1D6')
    def rosa(a,b,r):
        for k in range(4):ell(c,a+cos(k*1.57+.5)*r,b+sin(k*1.57+.5)*r*.9,r*.48,r*.4,K,k)
        ell(c,a,b,r*.5,r*.45,'#D97F22')
    for a,b in((-88,-170),(90,-160),(-92,-100),(92,-95)):rosa(a,b,12)
    for d in(-1,1):ell(c,d*100,-420,42,42,P);ell(c,d*100,-416,24,25,'#FFD9C0')
    ell(c,0,-320,150,122,rg(0,-320,145,O,P))
    for a,b in((-112,-345),(112,-345),(-60,-408),(60,-408),(0,-420),(-122,-295),(122,-295)):rosa(a,b,11)
    for d in(-1,1):ell(c,d*38,-272,50,42,'#FFF1D6')
    for d in(-1,1):
        eye(c,d*62,-340,31,blinkf(t,1.9));ell(c,d*104,-290,20,13,(1,.45,.45,.45))
        for q in(-8,6):line(c,[(d*70,-268+q),(d*135,-272+q*2.2)],3.5,(1,1,1,.9))
    rrf(c,-20,-305,40,24,12,'#E5707A')
    if op>.1:
        ell(c,0,-250,(26+16*op),(8+30*op),'#6B1F2A');ell(c,0,-238+14*op,20,10*op+1,'#F0788A')
        for d in(-1,1):
            c.move_to(d*18-7,-250-22*op);c.line_to(d*18+7,-250-22*op);c.line_to(d*18,-250-2*op);c.close_path();fill(c,'#FFFFFF')
    else:
        for d in(-1,1):c.set_line_cap(1);c.arc(d*17,-274,17,.1*pi,.9*pi);c.set_line_width(7);c.set_source_rgba(*h('#6B1F2A'));c.stroke()
    for d in(-1,1):
        hx,hy=d*(150+10*up),-110-240*up;line(c,[(d*90,-190),(d*155,-120-60*up),(hx,hy)],42,P);ell(c,hx,hy,28,27,O)
    c.restore()
def sapo2(c,x,y,s,t,op=0,sq=0,up=0):
    c.save();c.translate(x,y);c.scale(s*(1+sq*.5),s*(1-sq))
    for d in(-1,1):ell(c,d*90,-25,62,30,'#3C9A4B');ell(c,d*62,-222,48,48,rg(d*62,-222,48,'#8BE07A','#55B85A'))
    ell(c,0,-110,130,118,rg(0,-110,130,'#8BE07A','#4BAF57'));ell(c,0,-70,82+10*op,66+12*op,'#D9F5B8')
    for d in(-1,1):eye(c,d*62,-226,32,blinkf(t,2.2));ell(c,d*98,-150,20,13,(1,.45,.45,.45))
    if op>.1:ell(c,0,-142,46+14*op,8+30*op,'#6B1F2A');ell(c,0,-128+12*op,32,10*op+1,'#F0788A')
    else:c.set_line_cap(1);c.arc(0,-190,62,.2*pi,.8*pi);c.set_line_width(8);c.set_source_rgba(*h('#2C6E38'));c.stroke()
    for d in(-1,1):
        hx,hy=d*160,-60-170*up;line(c,[(d*105,-110),(d*160,-70-40*up),(hx,hy)],28,'#4BAF57');ell(c,hx,hy,21,20,'#8BE07A')
    c.restore()
def roda(c,x,y,r,a,col='#4A4F6A'):
    ell(c,x,y,r,r,'#2B2F45');ell(c,x,y,r*.82,r*.82,col)
    for k in range(6):line(c,[(x,y),(x+cos(a+k*pi/3)*r*.74,y+sin(a+k*pi/3)*r*.74)],r*.12,'#FFD84A')
    ell(c,x,y,r*.24,r*.24,'#FFD84A')
def vagao_frente(c,x,col,col2,a,bob,n):
    y=690+bob
    rrf(c,x-160,y,320,150,22,lg(y,y+150,col,col2));rrf(c,x-172,y-12,344,26,12,'#FFF3DE')
    rrf(c,x-60,y+30,120,120,12,(1,1,1,.22));star(c,x,y+88,34,1,'#FFE27A')
    for d in(-1,1):ell(c,x+d*112,y+76,22,22,(1,1,1,.35))
    for d in(-1,1):roda(c,x+d*95,852,46,a)
def loco_fundo(c,bob):
    rrf(c,1172,380+bob,22,330,6,'#8E5A2C');rrf(c,1428,380+bob,22,330,6,'#8E5A2C')
def loco_frente(c,a,bob,t):
    y=bob
    rrf(c,1395,600+y,350,190,70,lg(600,790,'#FF6B5E','#D93A3A'));rrf(c,1395,660+y,350,22,8,'#FFD84A')
    rrf(c,1640,505+y,62,110,10,'#3A4060');c.move_to(1622,470+y);c.line_to(1720,470+y);c.line_to(1700,520+y);c.line_to(1642,520+y);c.close_path();fill(c,'#FFC03A')
    ell(c,1500,600+y,46,38,'#FFC03A');rrf(c,1454,598+y,92,18,8,'#E8A020')
    ell(c,1745,690+y,42,78,'#B52E30');ell(c,1752,690+y,30,60,'#FFE9A8')
    rrf(c,1165,690+y,290,135,18,lg(690,825,'#4FA3F0','#2F73C8'));rrf(c,1155,676+y,310,26,12,'#FFF3DE')
    rrf(c,1132,345+y,360,48,22,lg(345,393,'#FF6B5E','#D93A3A'))
    c.select_font_face('Poppins',0,1);c.set_font_size(50);c.move_to(1208,775+y);c.set_source_rgba(1,1,1,1);c.show_text('Nino')
    rrf(c,1150,800+y,640,34,12,'#2B2F45')
    c.move_to(1745,800+y);c.line_to(1860,885);c.line_to(1745,885);c.close_path();fill(c,'#FFC03A')
    for x in(1245,1400):roda(c,x,838,62,a,'#C8413E')
    for x in(1545,1670):roda(c,x,856,44,a)
    xx,yy=cos(a)*34,sin(a)*34;line(c,[(1245+xx,838+yy),(1400+xx,838+yy)],13,'#D5DCE8')

def sujinho(c,x,y,s,t,medo=False):
    if abs(s)<.02:return
    c.save();c.translate(x,y+sin(t*6+x)*4);c.scale(s,s)
    for k in range(7):
        a=k*.9+sin(t*3)*.1;line(c,[(cos(a)*34,sin(a)*30),(cos(a)*56,sin(a)*50)],9,'#6E8F33');ell(c,cos(a)*58,sin(a)*52,8,8,'#6E8F33')
    ell(c,0,0,44,40,rg(0,0,46,'#B7D46A','#7FA23A'))
    for d in(-1,1):eye(c,d*16,-8,13,0,(sin(t*5),0))
    if medo:ell(c,0,18,9,11,'#4A5E1E')
    else:c.arc(0,10,12,.1*pi,.9*pi);c.set_line_width(5);c.set_source_rgba(*h('#4A5E1E'));c.stroke()
    c.restore()
def mao(c,x,y,s,flip=1,rot=0,sujo=0,abre=.5,dorso=False):
    """pata da capivara; dedos para cima, polegar do lado flip"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s)
    rrf(c,-88,60,176,460,70,'#2F7FD8');rrf(c,-74,60,148,460,60,'#5BA8F5');rrf(c,-100,92,200,46,23,'#E6F4FF')
    for k in range(4):
        c.save();c.translate(-66+k*44,-40);c.rotate((k-1.5)*.16*abre*2);L_=(112,138,134,104)[k]
        rrf(c,-25,-L_,50,L_+70,25,BR);rrf(c,-19,-L_+6,38,L_+60,19,'#C88B50')
        if not dorso:rrf(c,-13,-L_+14,26,52,13,'#EFC795')
        else:rrf(c,-12,-L_+4,24,20,9,'#8E5A2C')
        c.restore()
    c.save();c.translate(82,20);c.rotate(.75+.2*abre);rrf(c,-27,-104,54,150,27,BR);rrf(c,-20,-98,40,130,20,'#C88B50')
    if not dorso:rrf(c,-14,-90,28,48,14,'#EFC795')
    c.restore()
    ell(c,0,20,106,104,rg(0,20,106,'#CC9055',BR))
    if not dorso:ell(c,0,30,70,64,'#EFC795')
    if sujo>0:
        rn=random.Random(4)
        for _ in range(9):ell(c,rn.uniform(-80,80),rn.uniform(-120,85),rn.uniform(12,30),rn.uniform(10,22),h('#6B4423',.85*sujo))
    c.restore()
def bichespuma(c,x,y,s,t,tipo=0,op=0):
    """bichinho de espuma: 0 coelho 1 peixe 2 patinho"""
    if abs(s)<.02:return
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(sin(t*2.4+x)*.08)
    if tipo==0:B_=[(-34,-92,24),(-40,-128,20),(34,-92,24),(40,-128,20),(-46,20,44),(46,20,44),(0,-20,62),(0,36,52)]
    elif tipo==1:B_=[(-95,-26,30),(-95,28,30),(-60,0,34),(-10,-18,52),(-10,20,52),(44,0,56),(0,-64,24)]
    else:B_=[(-70,18,36),(-100,-8,22),(-20,28,54),(34,22,46),(44,-46,46)]
    foam(c,B_)
    fx,fy=((0,-14),(44,-6),(50,-50))[tipo]
    if tipo==2:ell(c,fx+48,fy+6,26,11,'#FFB03A')
    face(c,fx,fy,.62 if tipo!=2 else .5,t,op if tipo!=2 else 0)
    c.restore()

def bg_noite(c):
    bg_quarto(c)
    c.rectangle(-100,-100,2120,1300);fill(c,(.07,.09,.3,.5))
    c.save();rr(c,1210,150,460,410,22);c.clip();c.rectangle(1200,140,500,440);fill(c,lg(150,560,'#16224F','#3A4C93'))
    r=random.Random(4)
    for _ in range(26):star(c,r.uniform(1220,1660),r.uniform(160,540),r.uniform(5,12),.9,'#FFF3B0')
    ell(c,1290,640,200,130,'#22405A');ell(c,1560,650,230,160,'#1C3550');c.restore()
    c.rectangle(1432,150,16,410);fill(c,'#C9CFE8');rrf(c,1150,575,580,34,14,'#C9C2D8')
    for d,x in((1,1140),(-1,1740)):
        c.move_to(x,90);c.curve_to(x+d*130,200,x+d*60,420,x+d*10,620);c.line_to(x-d*50,620);c.line_to(x-d*50,90);c.close_path();fill(c,'#B0607A')
    rrf(c,1080,78,720,24,12,'#7A5638')
    # criado-mudo e abajur
    rrf(c,830,640,170,250,20,'#8E5A2C');rrf(c,845,660,140,24,10,'#A86B42');rrf(c,905,540,20,110,8,'#E8D7B8')
    c.move_to(860,545);c.line_to(970,545);c.line_to(945,460);c.line_to(885,460);c.close_path();fill(c,'#FFD27A')
    g=ca.RadialGradient(915,520,10,915,520,420);g.add_color_stop_rgba(0,1,.85,.5,.45);g.add_color_stop_rgba(1,1,.85,.5,0);c.rectangle(0,0,1920,1080);c.set_source(g);c.fill()
def lua(c,x,y,r,t,sono=0):
    g=ca.RadialGradient(x,y,r*.8,x,y,r*2.2);g.add_color_stop_rgba(0,1,.95,.6,.35);g.add_color_stop_rgba(1,1,.95,.6,0);ell(c,x,y,r*2.2,r*2.2,g)
    ell(c,x,y,r,r,rg(x,y,r,'#FFF6C8','#FFD84A'));ell(c,x-r*.35,y+r*.3,r*.16,r*.12,(.9,.75,.3,.5));ell(c,x+r*.4,y-r*.35,r*.11,r*.09,(.9,.75,.3,.5))
    for d in(-1,1):
        c.set_line_cap(1);c.set_line_width(r*.07);c.set_source_rgba(*h('#7A5A20'));c.arc(x+d*r*.32,y-r*.05,r*.13,.15*pi,.85*pi);c.stroke()
        ell(c,x+d*r*.5,y+r*.22,r*.12,r*.08,(1,.5,.5,.45))
    c.set_line_width(r*.07);c.arc(x,y+r*.18,r*.18,.2*pi,.8*pi);c.stroke()
def carrinho(c,x,y,s,a=0):
    c.save();c.translate(x,y);c.scale(s,s);rrf(c,-90,-70,180,60,22,'#FF5C5C');rrf(c,-50,-110,100,50,18,'#FF7A7A');rrf(c,-35,-100,70,32,10,'#BFE9FF')
    for d in(-1,1):roda(c,d*55,-10,24,a)
    c.restore()
def coracao(c,x,y,r,col='#FF6B88',a=1):
    if r<1:return
    c.save();c.translate(x,y);c.scale(r/30,r/30);c.move_to(0,30);c.curve_to(-60,-10,-30,-50,0,-20);c.curve_to(30,-50,60,-10,0,30);c.restore();c.set_source_rgba(*h(col,a));c.fill()

def bg_banheira(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,820,'#BDEFF2','#8FDCE6'))
    for i in range(-1,17):
        for j in range(3,7):rrf(c,i*125+4,j*125-50+4,117,117,12,(1,1,1,.42 if (i+j)%2 else .25))
    rrf(c,-100,310,2120,22,6,'#FF9DB0')
    c.rectangle(-100,815,2120,400);fill(c,lg(815,1080,'#8C7BD8','#6F5FC0'))
    for k in range(-2,18):
        c.move_to(960+(k-8)*130,815);c.line_to(960+(k-8)*230,1090);c.set_source_rgba(1,1,1,.16);c.set_line_width(5);c.stroke()
    rrf(c,-100,800,2120,24,4,'#FFFFFF')
    # janelinha redonda e prateleira
    ell(c,250,190,120,120,'#FFFFFF');ell(c,250,190,100,100,lg(90,290,'#8FE0FF','#E8FBE0'));ell(c,215,160,30,18,(1,1,1,.9))
    rrf(c,1500,330,330,22,10,'#B5783F');rrf(c,1530,240,60,90,14,'#8E4FD0');rrf(c,1610,260,70,70,14,'#FFC03A');rrf(c,1705,230,50,100,14,'#57B862')
    # toalha pendurada
    rrf(c,1580,430,230,16,8,'#9FB4C6');rrf(c,1600,440,190,260,16,'#FF8FA3');for_=[rrf(c,1600,640,190,18,0,'#FFFFFF')]
    # torneira e parte de tras da banheira
    rrf(c,940,430,40,90,12,'#9FB4C6');line(c,[(960,440),(1010,420),(1030,470)],22,'#9FB4C6')
    rrf(c,420,520,1080,120,60,'#E6F2F8')
def banheira_frente(c,agua=1):
    if agua>0:
        rrf(c,440,560-30*agua,1040,90,40,(.55,.85,1,.75))
    rrf(c,400,560,1120,300,120,'#FFFFFF');rrf(c,380,540,1160,50,25,'#F3F8FC')
    c.move_to(470,640);c.curve_to(520,760,700,800,960,800);c.set_source_rgba(.75,.9,1,.35);c.set_line_width(14);c.stroke()
    for x in(520,1400):rrf(c,x-30,840,60,40,16,'#FFC03A')
def espuma_borda(c,t,k=1,x0=430,x1=1490,y=545):
    r=random.Random(7);n=int(16*k)
    for i in range(n):
        x=x0+(x1-x0)*i/max(1,n-1)+r.uniform(-20,20);rr_=r.uniform(36,62)*k*(1+.06*sin(t*3+i))
        ell(c,x,y-r.uniform(0,20),rr_,rr_*.85,'#FFFFFF');ell(c,x-rr_*.3,y-rr_*.35,rr_*.35,rr_*.25,(.75,.9,1,.5))
def patinho(c,x,y,s,t,op=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ell(c,0,0,70,48,'#FFD84A');ell(c,38,-52,40,38,'#FFD84A');ell(c,-30,-12,34,20,'#FFC23A',-.3)
    o=op*14;ell(c,80,-48+o*.2,28,9+o*.3,'#F58220');ell(c,80,-40+o,24,7,'#E06A10')
    ell(c,46,-62,7,8,'#3A2418');ell(c,48,-65,2.5,2.5,'#FFFFFF');ell(c,30,-36,10,6,(1,.5,.5,.5))
    c.restore()
def esponja(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rrf(c,-55,-35,110,70,20,'#FFE066')
    for a,b in((-30,-10),(0,8),(25,-15),(-15,15),(35,12)):ell(c,a,b,6,5,'#E6C040')
    c.restore()
def gota(c,x,y,r,a=.9):
    c.move_to(x,y-r*1.6);c.curve_to(x+r,y-r*.4,x+r,y+r,x,y+r);c.curve_to(x-r,y+r,x-r,y-r*.4,x,y-r*1.6);c.set_source_rgba(.45,.78,1,a);c.fill()
def fedor(c,x,y,t,a=1):
    for k in range(3):
        c.move_to(x+k*30,y)
        for j in range(6):c.line_to(x+k*30+14*sin(t*6+j+k),y-j*22)
        c.set_source_rgba(.45,.7,.3,.7*a);c.set_line_width(8);c.set_line_cap(1);c.stroke()

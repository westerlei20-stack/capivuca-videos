from art import *
ROXO='#4A2A9A';AMA='#FFD84A'
def numero(c,x,y,n,size,k=1,col=AMA):
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k)
    c.select_font_face('Poppins',0,1);c.set_font_size(size);tx=str(n);e=c.text_extents(tx)
    c.move_to(-e[4]/2-e[0],-e[1]/2-e[3]/2-e[1]);c.text_path(tx);c.set_line_join(1)
    c.set_source_rgba(*h(ROXO));c.set_line_width(size*.14);c.stroke_preserve();c.set_source_rgba(*h(col));c.fill()
    c.restore()
def sol(c,x,y,r,t,happy=False):
    c.save();c.translate(x,y)
    for k in range(12):
        a=k*pi/6+t*.4;L=r*(1.45+.08*sin(t*4+k))
        c.save();c.rotate(a);c.move_to(r*1.05,-r*.13);c.line_to(L,0);c.line_to(r*1.05,r*.13);c.close_path();c.set_source_rgba(*h('#FFB628'));c.fill();c.restore()
    ell(c,0,0,r*1.08,r*1.08,(1,.85,.3,.35));ell(c,0,0,r,r,rg(0,0,r,'#FFF07A','#FFC22A'))
    eye(c,-r*.32,-r*.12,r*.13,blinkf(t,.7),happy=happy);eye(c,r*.32,-r*.12,r*.13,blinkf(t,.7),happy=happy)
    ell(c,-r*.55,r*.18,r*.14,r*.09,(1,.45,.4,.45));ell(c,r*.55,r*.18,r*.14,r*.09,(1,.45,.4,.45))
    c.arc(0,r*.12,r*.32,.15*pi,.85*pi);c.set_line_width(r*.07);c.set_line_cap(1);c.set_source_rgba(*h('#A0521D'));c.stroke()
    c.restore()
def borboleta(c,x,y,s,t,col='#FF7BB0',col2='#8E4FD0',ph=0):
    c.save();c.translate(x,y);c.scale(s,s);f=.25+.75*abs(cos(t*9+ph))
    for d in(-1,1):
        c.save();c.scale(d*f,1)
        ell(c,40,-28,48,40,col,-.4);ell(c,34,30,32,28,col,.4);ell(c,48,-30,16,14,col2);ell(c,36,30,10,9,'#FFFFFF')
        c.restore()
    rrf(c,-8,-45,16,90,8,'#3A2418')
    line(c,[(-3,-44),(-14,-72),(-22,-78)],4,'#3A2418');line(c,[(3,-44),(14,-72),(22,-78)],4,'#3A2418')
    ell(c,-22,-78,5,5,'#3A2418');ell(c,22,-78,5,5,'#3A2418')
    c.restore()
def joaninha(c,x,y,s,t,ph=0,dir=1):
    c.save();c.translate(x,y+3*abs(sin(t*10+ph)));c.scale(s*dir,s)
    for k in range(3):line(c,[(-20+k*20,10),(-26+k*20+6*sin(t*14+k+ph),30)],6,'#3A2418')
    ell(c,52,-6,26,24,'#2A2A2A');ell(c,60,-12,7,8,'#FFFFFF');ell(c,62,-12,4,5,'#2A2A2A')
    ell(c,0,-10,58,44,rg(0,-10,58,'#FF5A4A','#D8281E'))
    c.move_to(0,-54);c.line_to(0,34);c.set_line_width(4);c.set_source_rgba(*h('#2A2A2A'));c.stroke()
    for a,b,r in((-30,-24,10),(-22,10,9),(24,-26,10),(28,8,9),(0,-38,7)):ell(c,a,b,r,r,'#2A2A2A')
    ell(c,-20,-34,12,7,(1,1,1,.5),-.4)
    c.restore()
def peixe(c,x,y,s,t,col='#FF9A3A',dir=1,ph=0):
    c.save();c.translate(x,y);c.scale(s*dir,s);c.rotate(.15*sin(t*5+ph))
    w=sin(t*12+ph)*12
    c.move_to(-50,0);c.line_to(-95,-30+w);c.line_to(-88,0);c.line_to(-95,30+w);c.close_path();c.set_source_rgba(*h(col));c.fill()
    ell(c,0,0,62,40,rg(0,0,62,'#FFE08A',col))
    c.move_to(-10,-36);c.curve_to(0,-62,25,-58,30,-34);c.set_source_rgba(*h(col));c.fill()
    eye(c,30,-8,12,blinkf(t,ph))
    c.arc(42,12,10,.1*pi,.8*pi);c.set_line_width(4);c.set_line_cap(1);c.set_source_rgba(*h('#A0521D'));c.stroke()
    c.restore()
def passarinho(c,x,y,s,t,col='#5AB8F0',op=0,ph=0,dir=1,fly=0):
    c.save();c.translate(x,y);c.scale(s*dir,s)
    ell(c,0,0,42,38,rg(0,0,42,'#FFFFFF',col));ell(c,4,12,26,20,(1,1,1,.6))
    wa=sin(t*14+ph)*.9 if fly else .2*sin(t*3+ph)
    c.save();c.translate(-6,-2);c.rotate(-.6-wa);ell(c,-22,0,30,14,col);c.restore()
    ell(c,-40,6,16,8,col,.5)
    eye(c,16,-10,9,blinkf(t,ph*3))
    o=op*8;c.move_to(34,-8);c.line_to(56,-4+o*.3);c.line_to(34,2);c.close_path();c.set_source_rgba(*h('#FFA62B'));c.fill()
    if o>0:c.move_to(34,2);c.line_to(52,6+o);c.line_to(34,6);c.close_path();c.set_source_rgba(*h('#E88A10'));c.fill()
    if not fly:
        for d in(-8,8):line(c,[(d,36),(d,50)],4,'#E88A10')
    c.restore()
def galho(c,x0,x1,y):
    line(c,[(x0,y),((x0+x1)/2,y+16),(x1,y)],22,'#8A5530')
    for k in range(6):leaf(c,x0+(x1-x0)*k/5,y-14,3.2,(-1)**k*.6)
def mao_conta(c,x,y,s,n,t=0,flip=1):
    """mao aberta com n dedos levantados (0 a 5), dedos dobrados sao curtos"""
    c.save();c.translate(x,y);c.scale(s*flip,s)
    rrf(c,-88,60,176,460,70,'#2F7FD8');rrf(c,-74,60,148,460,60,'#5BA8F5');rrf(c,-100,92,200,46,23,'#E6F4FF')
    # dedos: 0=polegar,1..4 = indicador..minimo. ordem de contagem: indicador,medio,anelar,minimo,polegar
    ordem=[1,2,3,4,0];up=[False]*5
    for i in range(min(5,max(0,int(n)))):up[ordem[i]]=True
    for k in range(4):
        u=up[k+1];c.save();c.translate(66-k*44,-40);c.rotate((1.5-k)*.14 if u else 0);L_=(112,138,134,104)[k] if u else 30
        rrf(c,-25,-L_,50,L_+70,25,BR);rrf(c,-19,-L_+6,38,L_+60,19,'#C88B50')
        if u:rrf(c,-13,-L_+14,26,52,13,'#EFC795')
        c.restore()
    c.save();c.translate(-82,20);c.rotate(-.75 if up[0] else -.1);L_=104 if up[0] else 40
    rrf(c,-27,-L_,54,L_+46,27,BR);rrf(c,-20,-L_+6,40,L_+26,20,'#C88B50')
    if up[0]:rrf(c,-14,-L_+14,28,48,14,'#EFC795')
    c.restore()
    ell(c,0,20,106,104,rg(0,20,106,'#CC9055',BR));ell(c,0,30,70,64,'#EFC795')
    c.restore()
def bg_rio(c):
    bg_mata2(c)
    c.move_to(-100,700);c.curve_to(500,660,1400,740,2020,690);c.line_to(2020,900);c.curve_to(1400,950,500,880,-100,920);c.close_path()
    c.set_source(lg(680,930,'#7FD3F5','#3E9FE0'));c.fill()
    r=random.Random(9)
    for _ in range(14):
        x=r.uniform(0,1900);y=r.uniform(730,880);line(c,[(x,y),(x+40,y-6),(x+80,y)],5,(1,1,1,.45))
    for x in(160,620,1250,1760):ell(c,x,905,60,28,'#9AA6B8');ell(c,x-12,898,30,12,(1,1,1,.35))

def bg_mata2(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,800,'#8FE0FF','#E8FBE0'))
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


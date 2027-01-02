from art3 import *
def bg_cozinha(c):
    c.rectangle(-100,-100,2120,1000);fill(c,lg(0,800,'#FFF3C8','#FFE3A0'))
    for i in range(-1,17):
        for j in range(3,6):rrf(c,i*125+4,j*125-80+4,117,117,10,(1,1,1,.35 if (i+j)%2 else .18))
    c.rectangle(-100,815,2120,400);fill(c,lg(815,1080,'#E89A5A','#C9783E'));rrf(c,-100,795,2120,30,4,'#FFF3DE')
    # janela com sol da manha
    rrf(c,140,110,480,400,40,'#FFFFFF');c.save();rr(c,165,135,430,350,22);c.clip();c.rectangle(160,130,440,360);fill(c,lg(135,485,'#8FDCFF','#FFF0C0'))
    ell(c,300,260,62,62,'#FFD84A');ell(c,300,260,98,98,(1,.9,.4,.3));ell(c,300,520,220,120,'#6CC56A');ell(c,520,520,200,130,'#4FAE5B')
    for a,b in((470,220),(510,205),(550,225)):ell(c,a,b,38,26,'#FFFFFF')
    c.restore();c.rectangle(372,135,16,350);fill(c,'#FFFFFF')
    for d,x in((1,120),(-1,640)):
        c.move_to(x,80);c.curve_to(x+d*110,180,x+d*50,380,x+d*10,540);c.line_to(x-d*40,540);c.line_to(x-d*40,80);c.close_path();fill(c,'#7BD88F')
    rrf(c,70,70,640,22,11,'#B5783F')
    # prateleira com potes e relogio
    rrf(c,1300,300,460,22,10,'#B5783F');rrf(c,1330,210,70,90,16,'#FF8FA3');rrf(c,1420,230,80,70,16,'#5BA8F5');rrf(c,1520,200,60,100,16,'#FFC03A')
    ell(c,1660,230,60,60,'#FFFFFF');ell(c,1660,230,50,50,'#FFF6DC');line(c,[(1660,230),(1660,195)],8,'#4A2A9A');line(c,[(1660,230),(1688,240)],8,'#4A2A9A')
    rrf(c,1240,420,600,380,30,'#FFFFFF');rrf(c,1260,440,270,340,18,'#7CC9E8');rrf(c,1550,440,270,340,18,'#7CC9E8')
    for x in(1500,1580):rrf(c,x,580,14,70,7,'#FFFFFF')
def mesa_frente(c):
    rrf(c,380,720,1160,50,22,'#C98A5A');rrf(c,360,700,1200,40,20,'#FFFFFF')
    for k in range(12):rrf(c,360+k*100,700,50,40,0,(1,.45,.5,.55)) if k%2==0 else None
    for x in(440,1440):rrf(c,x,760,40,330,14,'#A86B42')
def copo(c,x,y,s,nivel=1):
    if s<=.01:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-48,-150);c.line_to(48,-150);c.line_to(38,0);c.line_to(-38,0);c.close_path();fill(c,(.85,.95,1,.75))
    hh=140*nivel;c.move_to(-46+10*(1-nivel)*.07,-hh-5);c.line_to(46,-hh-5);c.line_to(38,-3);c.line_to(-38,-3);c.close_path();fill(c,'#FFFFFF')
    line(c,[(-30,-130),(-24,-20)],8,(1,1,1,.8));c.restore()
def pao(c,x,y,s,mordida=0):
    if s<=.01:return
    c.save();c.translate(x,y);c.scale(s,s)
    ell(c,0,-40,95,52,'#E8A55A');ell(c,0,-50,80,38,'#F6C27A')
    for k in(-40,0,40):line(c,[(k-14,-72),(k+14,-50)],7,'#D98A3E')
    if mordida>0:
        for k in range(3):ell(c,90,-58+k*22,24*mordida,20*mordida,'#FFE3A0')
    c.restore()
def maca(c,x,y,s,t=0,mordida=0):
    if s<=.01:return
    c.save();c.translate(x,y);c.scale(s,s)
    ell(c,-24,-55,52,56,'#FF4A4A');ell(c,24,-55,52,56,'#FF4A4A');ell(c,-30,-75,14,18,(1,1,1,.45),-.4)
    line(c,[(0,-100),(6,-128)],9,'#8E5A2C');ell(c,26,-124,22,11,'#5FC45A',-.4)
    if mordida>0:
        for k in range(3):ell(c,-76,-80+k*26,26*mordida,22*mordida,'#FFF3C8')
    c.restore()
def banana2(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-80,-20);c.curve_to(-40,30,50,30,90,-40);c.curve_to(60,10,-30,10,-70,-36);c.close_path();fill(c,'#FFD84A')
    line(c,[(88,-40),(98,-52)],10,'#8E5A2C');c.restore()
def escovinha(c,x,y,s,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);brush(c,-100,0,0,'#2F8DE4',1);c.restore()
def toalha(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);rrf(c,-80,-60,160,120,18,'#FF8FA3');rrf(c,-80,20,160,16,0,'#FFFFFF');c.restore()
def splash(c,x,y,t,t0,k=1):
    """gotas espirrando para os lados a partir de (x,y)"""
    u=(t-t0)/.55
    if not 0<=u<1:return
    for j in range(8):
        a=-pi*(.1+.8*j/7);r=200+200*u
        gota(c,x+cos(a)*r,y+sin(a)*r*.8+160*u*u,(12+5*(j%3))*k,.9*(1-u))
def zzz(c,x,y,t,a=1):
    if a<=.02:return
    c.select_font_face('Poppins',0,1)
    for k in range(3):
        u=(t*.6+k/3)%1;c.set_font_size(40+26*k);c.move_to(x+k*40+10*sin(t*2+k),y-u*120-k*30)
        c.text_path('z');c.set_source_rgba(.29,.16,.6,a*sin(u*pi));c.fill()

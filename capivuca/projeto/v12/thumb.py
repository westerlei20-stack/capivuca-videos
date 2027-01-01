from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.save();cam(c,1.08,960,600);c.set_source_surface(bg());c.paint()
sol(c,330,170,82,3.0,happy=True);barquinho(c,1700,612,.6,1.0);estrela_mar(c,1000,930,.7,2.0)
nino(c,560,1060,1.1,t,'sing',op=.85,hl=(-215,-480),hr=(250,-300),happy=True,tilt=.1)
pipa(c,1430,1010,.98,t,-1,op=.8,wing=1.4,happy=True,tilt=-.1)
for tp,x,y,r in(('circulo',900,470,90),('quadrado',1120,450,85),('triangulo',1340,480,95)):forma(c,tp,x,y,r,1,1,lw=20)
for k in range(6):star(c,300+260*k,440+60*sin(k*2),26,1,'#FFE27A')
c.restore()
c.select_font_face('Poppins',0,1)
for tx,y,sz in(("As Formas",230,200),):
    c.set_font_size(sz);w=c.text_extents(tx)[4];c.move_to((W-w)/2,y);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(48);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/formas.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

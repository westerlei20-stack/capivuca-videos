from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.set_source_surface(bg());c.paint();ceu(c,3.0)
vaca(c,330,960,.55,t,op=.6);ursinho(c,1660,980,.7,t,happy=True);patinho(c,1480,960,.8,t);bola(c,560,940,60,.4)
nino(c,800,1040,.95,t,'sing',op=.85,hl=(-205,-480),hr=(205,-480),happy=True)
pipa(c,1180,1000,.85,t,-1,op=.8,wing=1.4,happy=True)
for k in range(6):star(c,300+260*k,520+60*sin(k*2),30,1,'#FFE27A')
c.select_font_face('Poppins',0,1)
for tx,y,sz in(("11 Minutos",190,170),("de Músicas!",360,160)):
    c.set_font_size(sz);w=c.text_extents(tx)[4];c.move_to((W-w)/2,y);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/coletanea2.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

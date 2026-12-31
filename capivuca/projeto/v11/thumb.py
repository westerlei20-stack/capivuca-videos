from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.save();cam(c,1.1,960,600);c.set_source_surface(bg());c.paint();ceu(c,3.0)
nino(c,690,1060,1.1,t,'sing',op=.85,hl=(-215,-480),hr=(230,-110),happy=True,tilt=.1)
pipa(c,1240,1010,.98,t,-1,op=.8,wing=1.4,happy=True,tilt=-.1)
som(c,380,620,'PLÁ!',1,120,'#FF4A6A');som(c,1580,600,'PÁ!',1,120,'#FF4A6A')
for k in range(6):star(c,300+260*k,470+60*sin(k*2),30,1,'#FFE27A')
c.restore()
c.select_font_face('Poppins',0,1)
for tx,y,sz in(("Mexe o",190,170),("Corpinho!",360,170)):
    c.set_font_size(sz);w=c.text_extents(tx)[4];c.move_to((W-w)/2,y);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/corpinho.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

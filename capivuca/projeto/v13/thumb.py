from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.save();cam(c,1.08,960,600)
ceu(c,.55);arco_iris(c,960,CHAO+60,700,1);sol(c,1700,170,80,3.0,happy=True)
c.set_source_surface(bg());c.paint()
nuvem_chuva(c,330,190,.8,2.0,op=.3);chuva(c,1.0,.35,x0=-100,x1=800,y1=700)
poca(c,980,1010,260,50,1.0)
nino(c,560,1060,1.1,t,'sing',op=.85,hl=(-215,-480),hr=(215,-480),happy=True,tilt=.1)
pipa(c,1430,1010,.98,t,-1,op=.8,wing=1.4,happy=True,tilt=-.1)
respingo(c,980,1000,1.2,1.0,1.6)
for k in range(6):star(c,380+240*k,420+50*sin(k*2),24,1,'#FFF6B0')
c.restore()
c.select_font_face('Poppins',0,1)
for tx,y,sz in(("Chuvinha!",220,190),):
    c.set_font_size(sz);w=c.text_extents(tx)[4];c.move_to((W-w)/2,y);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(48);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/chuvinha.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

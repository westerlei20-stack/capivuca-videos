from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.set_source_surface(bg('f'));c.paint()
nino(c,330,1060,.95,t,'sing',op=.8,hr=(190,-380),happy=True)
pipa(c,1780,1060,.85,t,-1,op=.8,wing=.9,happy=True)
vaca(c,700,1010,.85,t,op=1,up=.8);porco(c,1060,1030,.75,t,op=1,up=.8);galinha(c,1280,1050,.6,t,op=1,up=.8)
ovelha(c,1490,1060,.6,t,op=1,up=.8)
som(c,560,470,'MU!',1,120);som(c,1240,440,'ÓINC!',1,110)
c.select_font_face('Poppins',0,1);tx="Na Fazendinha!";c.set_font_size(170);w=c.text_extents(tx)[4]
c.move_to((W-w)/2,200);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/Fazendinha - miniatura.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

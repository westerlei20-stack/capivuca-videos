from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.set_source_surface(bg('m'));c.paint();sol(c,1720,170,90,t,happy=True)
nino(c,520,1110,1.0,t,'sing',op=.8,hr=(190,-380),happy=True)
pipa(c,1430,1110,.95,t,-1,op=.8,wing=.9,happy=True)
cols=['#FF6B88','#FFB628','#7BD36A','#5AB8F0','#B58AF0']
for j in range(5):numero(c,330+315*j,370+30*(j%2),j+1,210,1,cols[j])
c.select_font_face('Poppins',0,1);tx="Vamos Contar!";c.set_font_size(175);w=c.text_extents(tx)[4]
c.move_to((W-w)/2,200);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/Os Numeros - miniatura.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

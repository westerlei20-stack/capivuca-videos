from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.set_source_surface(bg('q'));c.paint();sol(c,1330,330,120,t,happy=True)
nino(c,640,1060,1.05,t,'sing',op=.85,hl=(-205,-480),hr=(205,-480),happy=True)
pipa(c,1350,1060,.95,t,-1,op=.8,wing=1,happy=True)
for j,(x,y) in enumerate(((180,560),(1760,560))):badge(c,x,y,.9,j*2)
c.select_font_face('Poppins',0,1);tx="Bom Dia!";c.set_font_size(200);w=c.text_extents(tx)[4]
c.move_to((W-w)/2,220);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(48);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/bomdia.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

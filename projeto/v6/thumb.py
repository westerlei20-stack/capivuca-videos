from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.save();cam(c,1.15,900,330);c.set_source_surface(bg('b'));c.paint();nabanheira(c,t,op=.8,splash=1,happy=False,foam=1.4,wing=.8)
bolhas(c,t,10);c.restore()
patinho(c,1600,840,1.8,t,op=1,rot=-.1)
c.select_font_face('Poppins',0,1);tx="Hora do Banho!";c.set_font_size(180);w=c.text_extents(tx)[4]
c.move_to((W-w)/2,200);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/Hora do Banho - miniatura.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=30
c.rectangle(0,0,W,H);fill(c,lg(0,H,'#16224F','#4A5BA8'))
r=random.Random(3)
for _ in range(40):star(c,r.uniform(0,W),r.uniform(260,1080),r.uniform(8,20),.9,'#FFF3B0')
lua(c,1620,420,150,t)
c.save();c.translate(10,-370);c.scale(1.6,1.6);rrf(c,110,540,260,130,60,"#E8ECFF")
pipa(c,640,830,.72,t,1,sleepy=1,happy=True,tilt=.15);nino(c,300,850,.8,t,'smile',legs=False,happy=True,tilt=.18);cobertor(c);c.restore()
for q,(x,y) in enumerate(((1180,600),(1270,500),(1370,390))):
    c.select_font_face('Poppins',0,1);c.set_font_size(70+q*25);c.move_to(x,y);c.text_path('z');c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(16);c.stroke_preserve();c.set_source_rgba(1,1,1,1);c.fill()
c.select_font_face('Poppins',0,1);tx="Hora de Dormir!";c.set_font_size(190);w=c.text_extents(tx)[4]
c.move_to((W-w)/2,215);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(46);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/Hora de Dormir - miniatura.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

from film import *
import numpy as np,cv2
s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);t=20.3
c.save();cam(c,1.12,960,640);c.set_source_surface(bg());c.paint()
cesto_fundo(c,*CESTO);bola(c,CESTO[0],772,62,.3);cesto_frente(c,*CESTO)
caixa_fundo(c,*CAIXA)
for k in range(2):bloco(c,CAIXA[0],stack_y(k),.62,k)
caixa_frente(c,*CAIXA);garagem(c,GAR[0],GAR[1],.9);carrinho(c,GAR[0],893,.8)
ursinho(c,PRAT[0],PRAT[1],.62,t,happy=True)
nino(c,700,1110,1.05,t,'sing',op=.85,hl=(-205,-480),hr=(205,-480),happy=True)
pipa(c,1180,1100,.95,t,-1,op=.8,wing=1,happy=True)
bola(c,470,670,70,.6);bloco(c,1420,600,.8,1,.3)
for k in range(6):star(c,300+260*k,420+60*sin(k*2),30,1,'#FFE27A')
c.restore()
c.select_font_face('Poppins',0,1)
for tx,y,sz in(("Vamos Guardar",190,170),("os Brinquedos!",360,150)):
    c.set_font_size(sz);w=c.text_extents(tx)[4];c.move_to((W-w)/2,y);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
cv2.imwrite('../out/brinquedos.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])

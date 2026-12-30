# Final dos Shorts (29/12/2026): Nino "Quer ver a música completa?", Pipa "Vem pro nosso canal!". Uso: python3 outro_short.py vozes | python3 outro_short.py v saida.mp4
import sys,json,subprocess,random
import numpy as np,soundfile as sf
from math import sin,cos,pi
FALAS=[("nino",0.35,"Quer ver a música completa?"),("pipa",2.45,"Vem pro nosso canal!")]
DUR=5.0;SR=48000
if sys.argv[1]=='vozes':
    from kk import gen
    from scipy.signal import resample_poly
    o=np.zeros(int(DUR*SR));tm=[]
    for w,t,tx in FALAS:
        r={'nino':1.2,'pipa':1.36}[w];x=np.array(gen(tx,42,1.0),float);i=np.where(np.abs(x)>.012)[0];x=x[max(0,i[0]-400):i[-1]+900]
        y=resample_poly(x,480,int(240*r));y=y/np.abs(y).max()*.55;p=int(t*SR);o[p:p+len(y)]+=y;tm.append([w,t,len(y)/SR,tx])
    # bloop alegre no comeco e no fim
    def bl(f0,d=.16):
        tt=np.arange(int(d*SR))/SR;f=f0*(1+3*tt/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*22)*.25
    for t0,f0 in((0.05,520),(0.17,700),(4.5,600),(4.62,800)):p=int(t0*SR);b=bl(f0);o[p:p+len(b)]+=b
    sf.write('outro_short.wav',np.stack([o,o],1),SR);json.dump(tm,open('outro_short.json','w'),ensure_ascii=False);print(tm);sys.exit()
from art import *
TM=json.load(open('outro_short.json'))
def fal(w,t):
    for ww,a,d,_ in TM:
        if ww==w and a<=t<a+d:return .35+.6*abs(sin((t-a)*15))
    return 0
def fundo(c,VW,VH,t):
    g=ca.LinearGradient(0,0,0,VH);g.add_color_stop_rgba(0,*h('#7FD3FF'));g.add_color_stop_rgba(1,*h('#FFE9A8'));c.rectangle(0,0,VW,VH);c.set_source(g);c.fill()
    r=random.Random(2)
    for _ in range(18):star(c,r.uniform(0,VW),r.uniform(0,VH*.6),r.uniform(10,22)*(.7+.3*sin(t*3+r.random()*6)),.9,'#FFFFFF')
    for k in range(5):coracao(c,VW*(.12+.19*k)+30*sin(t+k),VH*.75-((t*120+k*150)%(VH*.6)),26,'#FF6B88',.8)
def caixa(c,VW,y,tx,fs):
    c.select_font_face('Poppins',0,1);c.set_font_size(fs);w=c.text_extents(tx)[4]
    rrf(c,(VW-w)/2-40,y-fs*1.1,w+80,fs*1.6,fs*.8,(.29,.16,.6,.92));c.move_to((VW-w)/2,y);c.set_source_rgba(1,1,1,1);c.show_text(tx)
def joia(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.15*sin(t*6))
    rrf(c,-60,-10,120,110,28,'#FFD84A');rrf(c,-24,-96,52,104,24,'#FFD84A');rrf(c,-96,0,40,100,16,'#FF8FA3');c.restore()
def play(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.08*sin(t*5))
    for k in range(3):
        u=(t*.9+k/3)%1;ell(c,0,0,130+110*u,130+110*u,(1,.85,.3,.45*(1-u)))
    ell(c,0,0,128,128,'#4A2A9A');ell(c,0,0,112,112,'#FFD84A')
    c.move_to(-36,-58);c.line_to(64,0);c.line_to(-36,58);c.close_path();c.set_source_rgba(.29,.16,.6,1);c.fill()
    for k,(dx,col) in enumerate(((-190,'#FF5C8A'),(190,'#8E4FD0'))):
        yy=-60+18*sin(t*4+k*2);ell(c,dx,yy+40,26,20,col,-.35);line(c,[(dx+22,yy+34),(dx+22,yy-40)],9,col);line(c,[(dx+22,yy-40),(dx+46,yy-22)],9,col)
    c.restore()
def frame(c,t,VW,VH):
    fundo(c,VW,VH,t);k=max(.02,min(1,t/.35))
    vert=VH>VW;s=(1.15 if vert else 1.0)*k;yb=VH*(.72 if vert else .9)
    xn,xp=(VW*.25,VW*.76) if vert else (VW*.26,VW*.74)
    fn,fp=fal('nino',t),fal('pipa',t)
    nino(c,xn,yb,s,t,'sing' if fn else 'smile',op=fn,happy=not fn and t>4,hl=(-200,-430+30*sin(t*9)),hr=(165,-150),look=(.5,0))
    pipa(c,xp,yb,s*1.05,t,-1,op=fp,happy=not fp and t>4,wing=.8+.4*sin(t*9))
    play(c,VW*(.5 if vert else .5),VH*(.31 if vert else .38),(1.3 if vert else 1.4)*k*(1+.08*sin(t*8)),t)
VW,VH=(1920,1080) if sys.argv[1]=='h' else (1080,1920)
if len(sys.argv)>3:
    import cv2;ts=[float(x) for x in sys.argv[3:]];im=[]
    for t in ts:
        s=ca.ImageSurface(ca.FORMAT_RGB24,VW,VH);frame(ca.Context(s),t,VW,VH);im.append(cv2.resize(np.frombuffer(bytes(s.get_data()),np.uint8).reshape(VH,VW,4)[:,:,:3],(VW//3,VH//3)))
    cv2.imwrite(sys.argv[2],np.hstack(im));sys.exit()
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {VW}x{VH} -r 30 -i - -i outro_short.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -ac 2 -shortest {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
for k in range(int(DUR*30)):
    s=ca.ImageSurface(ca.FORMAT_RGB24,VW,VH);frame(ca.Context(s),k/30,VW,VH);p.stdin.write(s.get_data())
p.stdin.close();assert p.wait()==0

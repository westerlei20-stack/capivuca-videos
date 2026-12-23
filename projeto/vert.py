import sys,subprocess,os
import film as F
from film import *
VW,VH=1080,1920
def titulo(c,ls,y0=215):
    c.select_font_face('Poppins',0,1)
    for r,tx in enumerate(ls):
        sz=104;c.set_font_size(sz);w=c.text_extents(tx)[4]
        if w>920:sz*=920/w;c.set_font_size(sz);w=920
        c.move_to((VW-w)/2,y0+r*118);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(30);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
def corta(txt):
    ks=[i+1 for i,ch in enumerate(txt) if ch==' '];pr=[k for k in ks if txt[k-2] in ',?!']
    m=len(txt)/2;k=min(pr,key=lambda k:abs(k-m)) if pr else 0
    return k if pr and abs(k-m)<len(txt)*.22 else min(ks,key=lambda k:abs(k-m))
def letra(c,t,t0,t1,y0):
    cs=[x for x in LN if t0-1<=x[0]<t1-.6]
    for j,(a,e,txt,tm) in enumerate(cs):
        nx=cs[j+1][0]-.25 if j+1<len(cs) else 1e9
        if a-.4<=t<min(nx,e+.6):
            k=corta(txt);pos=0
            for q in tm:
                if t>=q[0]:pos=q[2]
            if t>=tm[-1][0]:pos=len(txt)
            c.select_font_face('Poppins',0,1);c.set_font_size(68)
            for r,(i0,i1) in enumerate(((0,k),(k,len(txt)))):
                p=txt[i0:i1].strip();w=c.text_extents(p)[4];x=(VW-w)/2;yy=y0+r*104
                rrf(c,x-36,yy-70,w+72,96,48,(.12,.12,.35,.88));c.move_to(x,yy);c.set_source_rgba(1,1,1,1);c.show_text(p)
                d=txt[i0:max(i0,min(i1,pos))]
                if d.strip():c.move_to(x,yy);c.set_source_rgba(*h('#FFD84A'));c.show_text(d.rstrip())
            return
def run(S):
    import numpy as np,cv2
    def dr(fn,t):
        s=ca.ImageSurface(ca.FORMAT_RGB24,VW,VH);fn(ca.Context(s),t);return s
    if sys.argv[1]=='s':
        rows=[]
        for nm,(fn,a,d) in S.items():rows.append(np.hstack([np.frombuffer(bytes(dr(fn,a+d*x).get_data()),np.uint8).reshape(VH,VW,4)[::3,::3,:3] for x in(.1,.3,.45,.6,.74,.92)]))
        cv2.imwrite('sh.jpg',np.vstack(rows))
    else:
        nm=sys.argv[1];fn,T0,DUR=S[nm]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {VW}x{VH} -r 30 -i - -ss {T0} -t {DUR} -i mix.wav -af afade=t=in:d=0.1,afade=t=out:st={DUR-.4}:d=0.4 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "../out/{nm}.mp4"',shell=True,stdin=subprocess.PIPE)
        for k in range(int(DUR*30)):p.stdin.write(dr(fn,T0+k/30).get_data())
        p.stdin.close();assert p.wait()==0

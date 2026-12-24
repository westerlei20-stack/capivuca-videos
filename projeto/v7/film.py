import sys,subprocess,os
from art2 import *
FPS=30;NF=int(TOTAL*FPS)
S0={n:(b*BAR,(b+l)*BAR) for n,b,l in SECT}
SY=[];LN=[]
for n,i,t0,g in lines():
    key=n if n in DISP else 'r';txt=DISP[key][i];sy=[q for _,s in g for q in s]
    SY+=[(t,d) for _,t,d,_ in sy]
    let=[k for k,ch in enumerate(txt) if ch.isalpha()];cum=0;tm=[]
    for s,t,d,_ in sy:
        L_=len(s.replace('_',''));tm.append((t,let[cum],let[cum+L_-1]+1,d));cum+=L_
    assert cum==len(let),(txt,cum,len(let))
    LN.append((sy[0][1],sy[-1][1]+sy[-1][2],txt,tm))
SP=json.load(open('fala.json'))
def sing(t):
    o=0
    for a,d in SY:
        if a-.04<=t<a+d:
            u=(t-a+.04)/d;o=max(o,min(1,(t-a+.04)/.07)*(1-.75*u**2))
    return o
def fal(who,t):
    for w,a,d,_ in SP:
        if w==who and a<=t<a+d:return .35+.6*abs(sin((t-a)*15))
    return 0
def talking(t):return next((x for _,a,d,x in SP if a-.1<=t<a+d+.5),None)
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def back(u):u=max(0,min(1,u));return 1+2.7*(u-1)**3+1.7*(u-1)**2
BG={}
def bg(name):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);{'q':bg_quarto,'b':bg_banho,'m':bg_mata}[name](c);BG[name]=s
    return BG[name]
def cap(c,t):
    for k,(a,b,txt,tm) in enumerate(LN):
        nx=LN[k+1][0] if k+1<len(LN) else 1e9
        st=a-.35 if k==0 or LN[k-1][1]<a-.7 else max(a-.2,LN[k-1][1]-.02) if 0 else a-.2
        if st<=t<min(b+.6,nx-.2):break
    else:return
    c.select_font_face('Poppins',ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD);c.set_font_size(62)
    w=c.text_extents(txt)[4];x=(W-w)/2;y=1022
    rrf(c,x-46,y-70,w+92,100,50,(.12,.12,.35,.82))
    c.move_to(x,y);c.set_source_rgba(1,1,1,1);c.show_text(txt)
    px=0
    for a,i0,i1,d in tm:
        if t>=a:
            p0=c.text_extents(txt[:i0])[4];p1=c.text_extents(txt[:i1])[4];px=p0+(p1-p0)*min(1,(t-a)/min(d,.2))
    if t>=tm[-1][0]+.2:px=w
    c.save();c.rectangle(x-5,y-80,px+5,120);c.clip();c.move_to(x,y);c.set_source_rgba(*h('#FFD84A'));c.show_text(txt);c.restore()
def bubbles(c,t,n,seed,a=.8,rmax=46):
    r=random.Random(seed)
    for _ in range(n):
        x0=r.uniform(0,W);v=r.uniform(60,150);R=r.uniform(12,rmax);ph=r.uniform(0,9);y=H+60-((t*v+r.uniform(0,1300))%1300)
        bubble(c,x0+sin(t*1.3+ph)*35,y,R,a)
def sparks(c,t,x,y,R,n=5,s=34):
    for k in range(n):
        u=(t*1.4+k/n)%1;a=k*2.4+1;star(c,x+cos(a)*R,y+sin(a)*R*.7,s*sin(u*pi),1,'#FFFFFF' if k%2 else '#FFF09A')
def note(c,x,y,s,col,a):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,17,13,h(col,a),-.35);line(c,[(14,-4),(14,-62)],6,h(col,a));line(c,[(14,-62),(30,-48),(34,-34)],6,h(col,a));c.restore()
def notes(c,t,x,y,d=1):
    for k in range(3):
        u=(t/2.2+k/3)%1;note(c,x+d*(u*150+sin(u*9+k)*18),y-u*210,.9,('#FF5C8A','#8E4FD0','#FFC03A')[k],sin(u*pi)*.95)
def cam(c,z,cx=960,cy=540):
    z=max(1,z);cx=max(960/z,min(W-960/z,cx));cy=max(540/z,min(H-540/z,cy));c.translate(960,540);c.scale(z,z);c.translate(-cx,-cy)
def dance(t):
    b=t/B;return abs(sin(b*pi)),sin(b*pi/2) # pulo por batida, balanco a cada 2
def lerp(a,b,u):return a+(b-a)*u

NOCAP=False;SIDE=(260,1700)
BG_F={'m':bg_mata2,'r':bg_rio}
def bg(name):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);BG_F[name](c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
CN=[0,1,2,3,5]  # silabas que caem nos numeros em "um, dois, tres, qua-tro, cin-co"
BCOL=['#5AB8F0','#FF8FA3','#7BD36A','#FFB628','#B58AF0']
FCOL=['#FF9A3A','#FF6B88','#FFD84A','#6BC6FF']
def duo(c,t,op=0,f=0,g=0,xn=620,xp=1300,s=1.0,happy=False,wave=0,look=(0,0),dancing=True):
    b=t/B*pi;sw=sin(b);up=abs(sin(b)) if dancing else 0
    hr=(190,-420+40*sin(t*9)) if wave else (165,-150-140*up)
    hl=(-165,-150-140*abs(cos(b))) if dancing else (-165,-150)
    nino(c,xn,905-18*up*s,s,t,'sing' if (op or f) else 'smile',op=max(op,f),hl=hl,hr=hr,happy=happy,tilt=sw*.05,look=look)
    pipa(c,xp,905-14*abs(cos(b))*s if dancing else 905,s*.88,t,-1,op=max(op,g),wing=.5+.4*sw if (dancing or wave) else 0,happy=happy,look=look)
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR;ln=min(3,int(u/L2));lu=(u-ln*L2)/L2
    b=t/B*pi;sw=sin(b);f=fal('nino',t);g=fal('pipa',t);c.save()
    if n=='intro':
        cam(c,lerp(1.2,1.0,ease(u/3)),960,560);c.set_source_surface(bg('m'));c.paint()
        e=ease(u/1.8);nino(c,lerp(-200,700,e),905-25*abs(sin(t*7))*(1-e),1.0,t,'sing' if f else 'smile',op=f,hr=(190,-420+40*sin(t*9)) if e>=1 else (165,-150),hl=(-165,-150),look=(.6,0))
        e2=ease((u-1.2)/1.6);pipa(c,lerp(2150,1250,e2),lerp(500,905,e2),.88,t,-1,op=g,fly=1 if e2<1 else 0,wing=sin(t*12) if e2<1 else .6,happy=u>3)
        for j in range(5):
            numero(c,360+300*j,110+15*sin(t*3+j),j+1,140,ease((u-2.4-j*.25)/.3)*.8)
    elif n[0]=='r':
        k=int(n[1]);c.set_source_surface(bg('m'));c.paint();sol(c,1700,150,70,t) if ln!=2 else None
        S=SYL[(n,ln)]
        if ln==0:
            duo(c,t,op=op)
            for j in range(5):numero(c,360+300*j,115+10*sin(t*4+j),j+1,170,pop(t,S[CN[j]]))
        elif ln==1:
            duo(c,t,op=op,wave=1,happy=lu>.6)
            for j in range(5):numero(c,360+300*j,110+15*sin(t*5+j),j+1,120,.8)
        elif ln==2:
            c.rectangle(0,0,W,H);fill(c,(1,1,1,.35))
            nn=sum(1 for x in S[:5] if t>=x) if lu<.75 else 5
            mao_conta(c,800,640,1.45,nn,t,1)
            if nn:numero(c,1350,430,nn,330,back((t-S[nn-1])/.25))
            if lu>.75:sparks(c,t,800,380,300,6,44)
        else:
            cl=abs(cos(b))**6;xn=760
            nino(c,xn,905,1.0,t,'sing' if op else 'smile',op=op,hl=(-45-120*(1-cl),-200),hr=(45+120*(1-cl),-200),happy=True,tilt=sw*.04)
            pipa(c,1260,905,.88,t,-1,op=op,wing=sin(t*12),happy=True)
            if cl>.5:sparks(c,t,xn,560,150,5,40)
            if k==3 or lu>.55:
                for j in range(6):star(c,200+300*j,180+40*sin(t*3+j),40*(.6+.4*sin(t*5+j)),1,'#FFE27A')
    elif n=='v1':
        c.set_source_surface(bg('m'));c.paint();S=SYL[(n,ln)]
        if ln==0:
            e=ease(lu/.4);sol(c,960,lerp(640,330,e),170,t,happy=lu>.6)
            numero(c,1380,300,1,260,pop(t,S[0]+.05))
            duo(c,t,xn=420,xp=1520,s=.85,look=(0,-1),dancing=False,happy=lu>.6)
        elif ln==1:
            sol(c,1650,190,80,t)
            for j in range(2):
                borboleta(c,760+400*j+120*sin(t*1.3+j*2),430+90*sin(t*1.9+j),1.3,t,['#FF7BB0','#6BC6FF'][j],['#8E4FD0','#FFD84A'][j],ph=j)
            numero(c,960,200,2,260,pop(t,S[0]))
            duo(c,t,xn=300,xp=1640,s=.8,look=(0,-1),dancing=False,happy=True)
        elif ln==2:
            sol(c,1650,190,80,t)
            for j in range(2):borboleta(c,300+1320*j+60*sin(t*1.3+j*2),360+50*sin(t*1.9+j),.8,t,['#FF7BB0','#6BC6FF'][j],['#8E4FD0','#FFD84A'][j],ph=j)
            for j in range(3):joaninha(c,lerp(520,760,lu)+330*j,860,1.15,t,ph=j)
            numero(c,960,330,3,260,pop(t,S[0]))
        else:
            sol(c,1650,190,90,t,happy=True)
            for j in range(2):borboleta(c,820+300*j+50*sin(t*1.3+j*2),330+40*sin(t*1.9+j),1.0,t,['#FF7BB0','#6BC6FF'][j],['#8E4FD0','#FFD84A'][j],ph=j)
            for j in range(3):joaninha(c,1050+210*j,870,.95,t,ph=j)
            nino(c,560,905,.85,t,'sing' if op else 'smile',op=op,hr=(170,-330),look=(0,-.5),happy=lu>.7)
            numero(c,1650,380,1,170,pop(t,S[4]));numero(c,970,170,2,170,pop(t,S[5]));numero(c,1260,680,3,170,pop(t,S[6]))
    elif n=='v2':
        S=SYL[(n,ln)]
        if ln==0:
            c.set_source_surface(bg('r'));c.paint()
            for j in range(4):
                ph=j*1.6;jy=max(0,sin(t*2.6-ph));x=380+390*j
                if jy>0:peixe(c,x+40*cos(t*2.6-ph),830-380*jy,1.35,t,FCOL[j],dir=1 if j%2 else -1,ph=j)
                else:ell(c,x,815,70,14,(1,1,1,.5))
            numero(c,960,200,4,260,pop(t,S[0]))
        else:
            c.set_source_surface(bg('m'));c.paint()
            if ln in(1,2):
                galho(c,430,1580,300)
                for j in range(5):
                    cnt=ln==2 and t>=S[CN[j]];hop=back((t-S[CN[j]])/.3) if cnt else 0
                    piu=ln==1 and any(0<=t-x<.25 for x in S[-2:])
                    x=560+240*j
                    if ln==1:
                        e=ease((lu-j*.08)/.3);x=lerp(-150+j*120,x,e);y=lerp(60,265,e)
                        passarinho(c,x,y,1.35,t,BCOL[j],op=1 if piu else 0,ph=j,fly=e<1)
                    else:
                        passarinho(c,x,250-40*sin(min(1,hop)*pi),1.35,t,BCOL[j],op=1 if cnt and t-S[CN[j]]<.3 else 0,ph=j)
                        if cnt:numero(c,x,95,j+1,120,pop(t,S[CN[j]]))
                if ln==1:numero(c,960,560,5,260,pop(t,S[0]))
                duo(c,t,xn=SIDE[0],xp=SIDE[1],s=.8,look=(0,-1),dancing=ln==2,op=op if ln==2 else 0)
            else:
                cam(c,lerp(1.0,1.2,ease(lu/.5)),960,600)
                duo(c,t,op=op,xn=720,xp=1220,wave=1,happy=lu>.5,dancing=False)
                for j in range(5):
                    numero(c,360+300*j,130+15*sin(t*4+j),j+1,150,back((lu-.1-j*.08)/.15))
    else:
        cam(c,1.05,960,560);c.set_source_surface(bg('m'));c.paint()
        talk=u<5.5;duo(c,t,f=f,g=g,wave=1,happy=not talk,dancing=not talk)
        for j in range(5):numero(c,360+300*j,110+15*sin(t*3+j),j+1,120,.8)
        dk=ease((u-7.4)/1.8)
        if dk>0:c.restore();c.save();c.rectangle(0,0,W,H);fill(c,(.56,.88,1,dk))
    c.restore()
    if NOCAP:return
    if n in L:cap(c,t)
    tx=talking(t)
    if tx:
        c.select_font_face('Poppins',0,1);c.set_font_size(62);w=c.text_extents(tx)[4];rrf(c,(W-w)/2-46,952,w+92,100,50,(.12,.12,.35,.82));c.move_to((W-w)/2,1022);c.set_source_rgba(1,1,1,1);c.show_text(tx)
    r=None
    for _,b_,_l in SECT[1:]:
        if abs(t-b_*BAR)<.3:r=abs(t-b_*BAR)/.3
    if t<.4:r=t/.4
    if r is not None and r<1:
        c.rectangle(0,0,W,H);c.new_sub_path();c.arc(960,560,max(.1,1150*ease(r)),0,2*pi);c.set_fill_rule(1);fill(c,'#7FD36A');c.set_fill_rule(0)
def draw(t):
    s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);frame(c,t);return s
if __name__=='__main__':
    if sys.argv[1]=='still':
        import numpy as np,cv2
        im=[]
        for t in map(float,sys.argv[3:]):
            s=draw(t);im.append(np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3])
        sm=[cv2.resize(i,(960,540),interpolation=cv2.INTER_AREA) for i in im]
        while len(sm)%2:sm.append(sm[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(sm[k:k+2]) for k in range(0,len(sm),2)]))
    else:
        out,f0,f1=sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -threads 1 -pix_fmt yuv420p {out}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for k in range(f0,f1):p.stdin.write(draw(k/FPS).get_data())
        p.stdin.close();assert p.wait()==0;os.rename(out+'.tmp.mp4',out)

import sys,subprocess,os
from art3 import *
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

NOCAP=False;SIDE=(260,1700);SOMPOS=((560,300),(1360,280),(960,170));SOM4=(760,400)
BG_F={'f':bg_fazenda}
def bg(name):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);BG_F[name](c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
def on(t,ts,d=.4):return any(0<=t-x<d for x in ts)
ORD=['vaca','porco','galinha','ovelha'];SONS=['MU!','ÓINC!','CÓ!','MÉ!']
def duo(c,t,op=0,f=0,g=0,xn=620,xp=1300,s=1.0,happy=False,wave=0,look=(0,0),dancing=True,ear=0):
    b=t/B*pi;sw=sin(b);up=abs(sin(b)) if dancing else 0
    hr=(190,-420+40*sin(t*9)) if wave else (165,-150-140*up)
    if ear:hr=(120,-330)
    hl=(-165,-150-140*abs(cos(b))) if dancing else (-165,-150)
    nino(c,xn,905-18*up*s,s,t,'sing' if (op or f) else 'smile',op=max(op,f),hl=hl,hr=hr,happy=happy,tilt=sw*.05,look=look)
    pipa(c,xp,905-14*abs(cos(b))*s if dancing else 905,s*.88,t,-1,op=max(op,g),wing=.5+.4*sw if (dancing or wave or ear) else 0,happy=happy,look=look)
def turma(c,t,xs,y,s,op=None,up=None,jump=True):
    b=t/B*pi
    for j,x in enumerate(xs):
        jy=abs(sin(b+j*.8))*25*s if jump else 0
        BICHOF[ORD[j]](c,x,y-jy,s,t,op=(op[j] if op else 0),up=(up[j] if up else .3+.3*abs(sin(b+j))))
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR;ln=min(3,int(u/L2));lu=(u-ln*L2)/L2
    b=t/B*pi;sw=sin(b);f=fal('nino',t);g=fal('pipa',t);c.save()
    if n=='intro':
        cam(c,lerp(1.2,1.0,ease(u/3)),960,560);c.set_source_surface(bg('f'));c.paint()
        for j in range(4):
            e=back((u-1.5-j*.5)/.4);
            if e>0:BICHOF[ORD[j]](c,230+480*j,lerp(1250,960,min(1.2,e)),.55,t,up=.6)
        e=ease(u/1.8);nino(c,lerp(-200,700,e),905-25*abs(sin(t*7))*(1-e),1.0,t,'sing' if f else 'smile',op=f,hr=(190,-420+40*sin(t*9)) if e>=1 else (165,-150),hl=(-165,-150),look=(.6,0))
        e2=ease((u-1.2)/1.6);pipa(c,lerp(2150,1250,e2),lerp(500,905,e2),.88,t,-1,op=g,fly=1 if e2<1 else 0,wing=sin(t*12) if e2<1 else .6,happy=u>3)
    elif n[0]=='r':
        c.set_source_surface(bg('f'));c.paint();S=SYL[(n,ln)]
        if ln in(0,1):
            turma(c,t,(150,400,1520,1770),975,.55,op=[op]*4 if ln==1 else None,up=[1]*4 if ln==1 else None)
            duo(c,t,op=op,xn=690,xp=1230,s=.95)
            if ln==1:notes(c,t,960,420)
        elif ln==2:
            ps=[S[0],S[2],S[4],S[6]];xs=(300,740,1180,1620)
            turma(c,t,xs,960,.78,op=[1 if on(t,[p],.45) else 0 for p in ps],up=[.9 if t>=p else .2 for p in ps],jump=False)
            for j,p in enumerate(ps):som(c,xs[j],230,SONS[j],pop(t,p)*.75,120)
        else:
            cam(c,lerp(1.0,1.15,ease(lu/.6)),960,620)
            turma(c,t,(150,400,1520,1770),975,.55,up=[1]*4)
            duo(c,t,op=op,xn=690,xp=1230,s=.95,wave=1,happy=lu>.6)
            for j in range(6):star(c,200+300*j,180+40*sin(t*3+j),40*(.6+.4*sin(t*5+j)),1,'#FFE27A')
    elif n[0]=='v':
        bi=BICHO[n];A=BICHOF[bi];sm=SOM[n];S=SYL[(n,ln)];c.set_source_surface(bg('f'));c.paint()
        if ln==0:
            e=ease(lu/.45);x=lerp(2200,960,e);hop=abs(sin(t*8))*30*(1-e)
            A(c,x,960-hop,1.1,t,op=0,up=.2+.6*(e>=1)*abs(sin(b)))
            duo(c,t,xn=SIDE[0],xp=SIDE[1],s=.8,look=(.6,0),dancing=False,happy=e>=1)
        elif ln==1:
            if bi=='vaca':
                for k in range(5):
                    gx=700+130*k;line(c,[(gx,965),(gx-14,900)],10,'#4FB04A');line(c,[(gx,965),(gx+16,905)],10,'#5FC45A');line(c,[(gx,965),(gx,890)],10,'#3E9A42')
                A(c,960,960,1.15,t,op=.5+.5*sin(t*14) if lu<.85 else 0,up=.25)
                if lu>.6:sparks(c,t,960,500,260,5,36)
            elif bi=='porco':
                lama(c,960,995,400,85)
                sq=max(0,sin(t/B*pi*2))*.08
                A(c,960+30*sin(t*3),985,1.15,t,sq=sq,up=.5+.4*abs(sin(b)),lama=min(1,lu*2))
                for x in S:respingo(c,960,900,t,x)
            elif bi=='galinha':
                bk=max(0,sin(t/B*pi*2))
                A(c,960,950,1.15,t,bica=bk,up=.1)
                for k in range(12):milho(c,600+66*k,922+10*(k%3),0 if (lu>.3 and k%2 and t>S[min(len(S)-1,k//2)]) else 1.3)
            else:
                k=1+.05*sin(t*6)
                A(c,960,960,1.15*k,t,up=.3+.4*abs(sin(b)))
                for j in range(5):coracao(c,700+130*j+30*sin(t+j),560-((t*90+j*90)%300),24,'#FF8FB0',.85)
            duo(c,t,xn=SIDE[0],xp=SIDE[1],s=.8,dancing=True,happy=True)
        elif ln==2:
            ss=S[:3];o=1 if on(t,ss,.42) else 0
            A(c,960,965,1.25,t,op=o,sq=.05*o,up=.4+.5*o)
            pos=SOMPOS
            for j,p in enumerate(ss):som(c,*pos[j],sm,pop(t,p)*(1 if t<p+1.6 or lu>.85 else 0),130)
            duo(c,t,xn=SIDE[0],xp=SIDE[1],s=.8,dancing=lu>.55,happy=True)
        else:
            cam(c,lerp(1.0,1.12,ease(lu/.5)),960,560)
            ss=S[-2:];o=1 if on(t,ss,.42) else 0
            A(c,960,965,1.2,t,op=o,up=.9 if lu>.4 else .3)
            for j,p in enumerate(ss):som(c,SOM4[0]+SOM4[1]*j,230,sm,pop(t,p),140,'#FFB628')
            duo(c,t,op=op if lu<.45 else 0,xn=SIDE[0]+60,xp=SIDE[1]-60,s=.8,dancing=False,ear=lu>.15,happy=lu>.85)
    else:
        cam(c,1.05,960,560);c.set_source_surface(bg('f'));c.paint()
        talk=u<5.5
        turma(c,t,(170,420,1500,1750),975,.55,up=[1]*4)
        duo(c,t,f=f,g=g,xn=690,xp=1230,s=.95,wave=1,happy=not talk,dancing=not talk)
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

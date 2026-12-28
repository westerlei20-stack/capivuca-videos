import sys,subprocess,os
from art4 import *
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

NOCAP=False;SOMK=1;SIDE=(260,1700);SOMPOS=((560,300),(1360,280),(960,170));SOM4=(760,400)
BG_F={'q':bg_quarto,'b':bg_banho,'k':bg_cozinha}
def bg(name):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);BG_F[name](c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
def on(t,ts,d=.4):return any(0<=t-x<d for x in ts)
def duo(c,t,op=0,f=0,g=0,xn=620,xp=1300,s=1.0,happy=False,wave=0,look=(0,0),dancing=True,ear=0):
    b=t/B*pi;sw=sin(b);up=abs(sin(b)) if dancing else 0
    hr=(190,-420+40*sin(t*9)) if wave else (165,-150-140*up)
    if ear:hr=(120,-330)
    hl=(-165,-150-140*abs(cos(b))) if dancing else (-165,-150)
    nino(c,xn,905-18*up*s,s,t,'sing' if (op or f) else 'smile',op=max(op,f),hl=hl,hr=hr,happy=happy,tilt=sw*.05,look=look)
    pipa(c,xp,905-14*abs(cos(b))*s if dancing else 905,s*.88,t,-1,op=max(op,g),wing=.5+.4*sw if (dancing or wave or ear) else 0,happy=happy,look=look)
def cama_nino(c,t,sleepy,op=0,f=0,wave=0,x=520):
    nino(c,x,800,.75,t,'sing' if (op or f) else 'smile',op=max(op,f),legs=False,sleepy=sleepy,hr=(190,-420+40*sin(t*9)) if wave else (150,-120),hl=(-150,-120),happy=False)
    cobertor(c)
def badge(c,x,y,k,j):
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,110,110,'#FFFFFF');ell(c,0,0,96,96,'#FFF3C8')
    if j==0:escovinha(c,0,0,.62,-.5)
    elif j==1:gota(c,0,10,46,1)
    elif j==2:copo(c,0,70,.8)
    else:maca(c,0,60,.9)
    c.restore()
def agua(c,t,x=1010,y0=512,y1=640,a=1):
    for k in range(3):line(c,[(x+k*6-6+3*sin(t*20+k),y0),(x+k*6-6+5*sin(t*17+k*2),y1)],9,(.55,.82,1,.7*a))
    for k in range(4):
        u=(t*2+k/4)%1;gota(c,x+30*sin(k*2.1)*u,y1-10+20*u,8,.8*a*(1-u))
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR;ln=min(3,int(u/L2));lu=(u-ln*L2)/L2
    b=t/B*pi;sw=sin(b);f=fal('nino',t);g=fal('pipa',t);c.save()
    if n=='intro':
        cam(c,lerp(1.35,1.0,ease((u-2.6)/1.6)),lerp(620,960,ease((u-2.6)/1.6)),lerp(560,540,ease((u-2.6)/1.6)))
        c.set_source_surface(bg('q'));c.paint();sol(c,1330,290,72,t,happy=u<2)
        sl=1-ease((u-1.7)/.4)
        cama_nino(c,t,sl,f=f,wave=u>2.3)
        zzz(c,640,400,t,sl)
        e2=ease(u/1.5);pipa(c,lerp(1450,1030,e2),lerp(330,905,e2),.8,t,-1,op=g,fly=1 if e2<1 else 0,wing=sin(t*12) if e2<1 else .6,happy=u>3.4)
    elif n[0]=='r':
        c.set_source_surface(bg('q'));c.paint();sol(c,1330,290,72,t,happy=True);S=SYL[(n,ln)]
        if ln in(0,1):
            duo(c,t,op=op,xn=690,xp=1230,s=.95)
            if ln==1:notes(c,t,960,420)
        elif ln==2:
            ps=[S[0],S[3],S[5],S[7]];xs=(330,750,1170,1590)
            duo(c,t,op=op,xn=690,xp=1230,s=.95,dancing=False,look=(0,-.6))
            for j,p in enumerate(ps):badge(c,xs[j],230,pop(t,p)*.95,j)
        else:
            cam(c,lerp(1.0,1.15,ease(lu/.6)),960,620)
            duo(c,t,op=op,xn=690,xp=1230,s=.95,wave=1,happy=lu>.6)
            for j in range(6):star(c,200+300*j,180+40*sin(t*3+j),40*(.6+.4*sin(t*5+j)),1,'#FFE27A')
    elif n=='v1':
        S=SYL[(n,ln)];sm=SOM[n];c.set_source_surface(bg('q'));c.paint();sol(c,1330,290,72,t,happy=True)
        if ln==0:
            cam(c,1.3,640 if SIDE[0]<400 else 760,560);sl=1-ease(lu/.8)
            cama_nino(c,t,sl,op=op)
            zzz(c,640,400,t,1-ease(lu/.3))
            pipa(c,1030,905,.8,t,-1,op=op*.5,sleepy=sl,wing=0)
        else:
            if ln==1:
                e=ease(lu/.5);hl=(-165-40*e,-150-330*e);hr=(165+40*e,-150-330*e);o=op;hp=False
            elif ln==2:
                ss=S[:3];o=1 if on(t,ss,.42) else 0;hl=(-205,-480);hr=(205,-480);hp=o>0
            else:
                ss=S[-2:];o=1 if on(t,ss,.42) else op*(lu<.45);hl=(-205,-480) if o else (-165,-150);hr=(120,-330) if (lu>.15 and not o) else (205,-480) if o else (165,-150);hp=lu>.85
                cam(c,lerp(1.0,1.12,ease(lu/.5)),960,560)
            nino(c,960,905,1.05,t,'sing' if o else 'smile',op=o,hl=hl,hr=hr,happy=hp,sq=-.04*o)
            pipa(c,SIDE[1],905,.8,t,-1,op=o if ln>1 else 0,wing=1 if ln>=1 else 0,happy=True)
            if ln==2:
                for j,p in enumerate(S[:3]):som(c,*SOMPOS[j],sm,pop(t,p)*(1 if t<p+1.6 or lu>.85 else 0),130*SOMK)
            if ln==3:
                for j,p in enumerate(S[-2:]):som(c,SOM4[0]+SOM4[1]*j,230,sm,pop(t,p),140*SOMK,'#FFB628')
    elif n=='v2':
        S=SYL[(n,ln)];sm=SOM[n];c.set_source_surface(bg('b'));c.paint()
        if ln==3:cam(c,lerp(1.0,1.12,ease(lu/.5)),960,560)
        w=sin(t*14) if ln>=1 else 0;fk=min(1,lu*2) if ln==1 else 1 if ln>1 else 0
        if ln==0 and lu<.45:
            nino(c,760,905,1.0,t,'sing' if op else 'smile',op=op,hr=(150+ease(lu/.4)*80,-150-ease(lu/.4)*150),look=(.6,.2))
            pipa(c,1240,905,.9,t,-1,op=op,wing=.3,look=(-.6,.2))
            escovinha(c,1000-60*ease(lu/.4),620-60*ease(lu/.4),.8,-.3*ease(lu/.4))
        else:
            if ln==2:o=on(t,S[:3],.42);w=sin(t*(22 if o else 14))
            nino(c,760,905,1.0,t,'smile',br=(-20+w*20,-330,-.1),look=(.5,0),foamk=fk,happy=ln>=2 and lu>.5)
            pipa(c,1240,905,.9,t,-1,op=op if ln<2 else 0,br=(150+w*15,-330,3.0),foamk=fk*.8)
        if ln==2:
            for j,p in enumerate(S[0:6:2]):som(c,*SOMPOS[j],sm,pop(t,p)*(1 if t<p+1.6 or lu>.85 else 0),110*SOMK)
            for k in range(6):bubble(c,700+120*k+30*sin(t*2+k),520-((t*80+k*70)%300),16+6*(k%3),.7)
        if ln==3:
            for j,p in enumerate(S[-4::2]):som(c,SOM4[0]+SOM4[1]*j,230,sm,pop(t,p),120*SOMK,'#FFB628')
    elif n=='v3':
        S=SYL[(n,ln)];sm=SOM[n];c.set_source_surface(bg('b'));c.paint()
        if ln==0:
            cam(c,lerp(1.35,1.15,ease(lu)),960,560);agua(c,t)
            nino(c,560 if SIDE[0]<400 else 740,905,.95,t,'sing' if op else 'smile',op=op,look=(.7,.3))
            pipa(c,1400 if SIDE[1]>1500 else 1200,905,.85,t,-1,op=op,wing=.4,look=(-.7,.3))
        else:
            if ln>=2:cam(c,lerp(1.0,1.12,ease(lu/.5)) if ln==3 else 1.0,960,560)
            agua(c,t,a=.6)
            ss=S[:3] if ln==2 else S[-2:] if ln==3 else S
            o=on(t,ss,.42)
            hand=(-140,-400) if (o or ln==1) else (-165,-150);hand2=(140,-400) if (o or ln==1) else (165,-150)
            nino(c,960,905,1.05,t,'sing' if op and not o else 'smile',op=op if not o else 0,hl=hand,hr=hand2,happy=o or ln==1)
            pipa(c,SIDE[1],905,.8,t,-1,op=0,wing=.9 if o else .3,happy=True)
            for p in ss:splash(c,960,600,t,p,1.2)
            if ln==2:
                for j,p in enumerate(S[:3]):som(c,*SOMPOS[j],sm,pop(t,p)*(1 if t<p+1.6 or lu>.85 else 0),130*SOMK)
            if ln==3:
                for j,p in enumerate(S[-2:]):som(c,SOM4[0]+SOM4[1]*j,230,sm,pop(t,p),140*SOMK,'#FFB628')
    elif n=='v4':
        S=SYL[(n,ln)];sm=SOM[n];c.set_source_surface(bg('k'));c.paint()
        if ln==3:cam(c,lerp(1.0,1.12,ease(lu/.5)),960,560)
        it=[S0['v4'][0]+.2,S0['v4'][0]+.6,S0['v4'][0]+1.0]
        L1=SYL[('v4',1)];hit={0:L1[0],1:L1[1],2:L1[5]}
        nn=[x for x in SYL[('v4',2)][:3]]+SYL[('v4',3)][-2:]
        mord=sum(1 for x in nn if t>=x)
        ss=S[:3] if ln==2 else S[-2:] if ln==3 else []
        o=on(t,ss,.3)
        eat=ln>=2
        nino(c,700,905,.95,t,'sing' if (op and not eat) or o else 'smile',op=(1 if o else 0) if eat else op,hr=(120,-300) if eat else (165,-150),happy=eat and not o)
        pipa(c,1400 if SIDE[1]>1500 else 1330,905,.85,t,-1,op=(1 if o and ln==3 else 0) if eat else op,wing=.4,happy=eat)
        mesa_frente(c)
        def bump(j):return 1+.25*max(0,1-abs(t-hit[j]-.15)/.3) if ln==1 else 1
        e=[min(1.1,back((t-x)/.35)) if t>=x else 0 for x in it]
        copo(c,850,700,.9*e[0]*bump(1),nivel=max(.2,1-.15*mord))
        if eat:pao(c,790,560,.7,min(1,mord/2.5))
        else:pao(c,970,700,.9*e[1]*bump(0))
        maca(c,1090,700,.9*e[2]*bump(2),mordida=min(1,max(0,mord-3)/2))
        if ln==2:
            for j,p in enumerate(S[:3]):som(c,*SOMPOS[j],sm,pop(t,p)*(1 if t<p+1.6 or lu>.85 else 0),130*SOMK)
        if ln==3:
            for j,p in enumerate(S[-2:]):som(c,SOM4[0]+SOM4[1]*j,230,sm,pop(t,p),140*SOMK,'#FFB628')
    else:
        cam(c,1.05,960,560);c.set_source_surface(bg('q'));c.paint();sol(c,1330,290,72,t,happy=True)
        talk=u<5.5
        duo(c,t,f=f,g=g,xn=690,xp=1230,s=.95,wave=1,happy=not talk,dancing=not talk)
        dk=ease((u-7.4)/1.8)
        if dk>0:c.restore();c.save();c.rectangle(0,0,W,H);fill(c,(1,.93,.7,dk))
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
        c.rectangle(0,0,W,H);c.new_sub_path();c.arc(960,560,max(.1,1150*ease(r)),0,2*pi);c.set_fill_rule(1);fill(c,'#FFD84A');c.set_fill_rule(0)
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

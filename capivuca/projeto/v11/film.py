import sys,subprocess,os
from art6 import *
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
NOCAM=False
def cam(c,z,cx=960,cy=540):
    if NOCAM:return
    z=max(1,z);cx=max(960/z,min(W-960/z,cx));cy=max(540/z,min(H-540/z,cy));c.translate(960,540);c.scale(z,z);c.translate(-cx,-cy)
def dance(t):
    b=t/B;return abs(sin(b*pi)),sin(b*pi/2) # pulo por batida, balanco a cada 2
def lerp(a,b,u):return a+(b-a)*u



# ---------- Mexe o Corpinho (música 6) ----------
NOCAP=False;SOMK=1
SOMPOS=[(560,250),(970,150),(1400,250)]
def bg(name='p'):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);bg_parque(c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
def on(t,ts,d=.4):return any(0<=t-x<d for x in ts)
def bump(t,ts,d=.35):return max([max(0,1-abs(t-x-.06)/d) for x in ts]+[0])
def frozen(t):
    for F in FREEZE:
        if F<=t<F+BAR:return F
    return None
def linhas_vel(c,t,x,y,a=1):
    for k in range(5):
        u=(t*3+k/5)%1;line(c,[(x-120-200*u,y-60+k*28),(x-40-200*u,y-60+k*28)],8,(1,1,1,.8*a*(1-u)))
XN,XP,Y0=700,1240,905
# onde fica cada parte do corpo (coordenadas do Nino, escala 1)
PART={'v1':((0,-405),215,190),'v2':((0,-430),300,120),'v3':((0,-150),165,140),'v4':((0,-14),170,60)}
PPART={'v1':((-20,-350),150,130),'v2':((0,-230),200,90),'v3':((-30,-165),120,120),'v4':((0,-14),110,45)}
def nino_pose(t,n,ln,lu,op,f):
    """devolve parâmetros do Nino para o tempo t"""
    b=t/B*pi;sw=sin(b);up=abs(sin(b))
    P=dict(x=XN,y=Y0,hl=(-165,-150-140*abs(cos(b))),hr=(165,-150-140*up),look=(0,0),happy=False,tilt=sw*.05,sq=0,m='sing' if op else 'smile',op=op,spin=1,blink=None,jump=0)
    dancing=True
    if n=='intro':
        dancing=False;P['hr']=(190,-420+40*sin(t*9));P['op']=f;P['m']='sing' if f else 'smile';P['look']=(.4,.2)
    elif n[0]=='r':
        if ln==1:
            dancing=False;e=ease(lu*1.15);y=lerp(-500,-60,e);P['hl']=(lerp(-160,-120,e),y);P['hr']=(lerp(160,120,e),y);P['sq']=.12*e;P['look']=(0,.3+.5*e)
        elif ln==2:
            if lu<.5:
                dancing=False;P['spin']=cos(lu*2*pi*2);P['hl']=(-220,-420);P['hr']=(220,-420)
            else:
                v=(lu-.5)/.5;P['jump']=200*sin(pi*min(1,v*1.25));dancing=False;P['hl']=(-210,-480);P['hr']=(210,-480);P['happy']=True
    elif n[0]=='v':
        (px,py),rx,ry=PART[n];S=SYL[(n,ln)]
        if ln==0:
            dancing=False;P['look']=(-.4,.7 if n in('v3','v4') else -.5 if n=='v1' else -.2)
            if n=='v2':k=ease(lu*2);P['hl']=(-165-40*k,-150-300*k);P['hr']=(165+40*k,-150-300*k)
        elif ln==1:
            dancing=False;P['happy']=True;bp=bump(t,S[::2],.25);P['jump']=40*bp
            P['hl'],P['hr']={'v1':((-165,-505),(165,-505)),'v2':((-215,-470+30*sin(t*14)),(215,-470+30*sin(t*14+2))),'v3':((-75,-175),(75,-160)),'v4':((-125,-80),(125,-80))}[n]
            if n=='v4':P['sq']=.12
        elif ln==2:
            dancing=False;P['happy']=lu>.5
            if n=='v1':P['hl']=(-165,-505);P['hr']=(165,-505);P['tilt']=.2*sin(t/B*pi)
            elif n=='v2':
                d=1-bump(t,S[1:],.18);P['hl']=(-(30+190*d),-330);P['hr']=((30+190*d),-330)
            elif n=='v3':P['hl']=(-60+40*cos(t*7),-165+30*sin(t*7));P['hr']=(60+40*cos(t*7+pi),-165+30*sin(t*7+pi));P['happy']=True
            elif n=='v4':
                k=bump(t,S[1:],.3);P['jump']=60*k;P['hl']=(-170,-190);P['hr']=(170,-190);P['sq']=.08*(1-k)
        elif ln==3:
            S6=S[:6];k=bump(t,S6,.25)
            if n=='v1':
                dancing=False;P['hl']=(-165,-505);P['hr']=(165,-505)
                if t<S6[3]-.2:P['look']=(0,.8*k-.3);P['sq']=-.05*k;P['happy']=False
                else:j=sum(1 for x in S6[3:] if t>=x);P['tilt']=(.2 if j%2 else -.2)*min(1,k*2+.3);P['look']=(.5 if j%2 else -.5,0)
            elif n=='v2':
                dancing=False;d=1-bump(t,S6,.16);P['hl']=(-(30+190*d),-360);P['hr']=((30+190*d),-360);P['happy']=k>.3
            elif n=='v3':
                dancing=False;P['hl']=(-80,-190+40*k);P['hr']=(80,-190+40*k);P['sq']=.08*k;P['happy']=True
            elif n=='v4':
                dancing=False
                j=[x for x in S6 if x-.45<=t<x+.05]
                if j:v=(t-(j[0]-.45))/.45;P['jump']=150*sin(pi*v)*(1 if v<1 else 0)
                P['hl']=(-210,-460);P['hr']=(210,-460);P['happy']=True;P['sq']=.1*bump(t,S6,.15)
    elif n=='po':
        if ln<2:dancing=False;P['tilt']=.14*sin(t*1.6);P['hl']=(-200,-260+60*sin(t*1.6));P['hr']=(200,-260-60*sin(t*1.6));P['look']=(.3*sin(t*1.6),0)
        else:
            dancing=False;bb=t/B*2*pi;P['jump']=30*abs(sin(bb));P['hl']=(-200,-300+150*sin(bb));P['hr']=(200,-300-150*sin(bb));P['tilt']=.08*sin(bb);P['happy']=True
    elif n=='fim':
        dancing=False;P['hr']=(190,-420+40*sin(t*9));P['op']=f;P['m']='sing' if f else 'smile';P['happy']=t-S0['fim'][0]>5
    if dancing:P['jump']=18*up
    return P
def pipa_pose(t,n,ln,lu,op,g):
    b=t/B*pi;sw=sin(b)
    P=dict(x=XP,y=Y0,wing=.5+.4*sw,happy=False,tilt=sw*.05,fly=0,look=(0,0),op=op,wb=None,jump=14*abs(cos(b)),spin=1,sq=0)
    if n=='intro':
        u=t;e2=ease(u/1.4);P['x']=lerp(1500,XP,e2);P['y']=lerp(330,Y0,e2);P['fly']=1 if e2<1 else 0;P['wing']=sin(t*12) if e2<1 else .5;P['op']=g;P['jump']=0;P['look']=(0,.4)
    elif n[0]=='r':
        if ln==1:e=ease(lu*1.15);P['wb']=(-60,lerp(-420,-40,e));P['jump']=0;P['sq']=.1*e
        elif ln==2:
            if lu<.5:P['spin']=cos(lu*2*pi*2)
            else:v=(lu-.5)/.5;P['jump']=180*sin(pi*min(1,v*1.25));P['wing']=1.3;P['happy']=True
    elif n[0]=='v':
        S=SYL[(n,ln)]
        if ln==0:
            # a Pipa aponta para a parte do corpo do Nino
            P['jump']=0;yy={'v1':-300,'v2':-250,'v3':-180,'v4':-90}[n];P['wb']=(170,yy+30*sin(t*8));P['look']=(.6,.2)
        elif ln==1:P['happy']=True;P['jump']=30*bump(t,S[::2],.25);P['wing']=1.2 if n=='v2' else .5
        elif ln==2:
            if n=='v1':P['tilt']=-.2*sin(t/B*pi);P['jump']=0
            elif n=='v2':P['wing']=.2+1.2*bump(t,S[1:],.18);P['jump']=0
            elif n=='v3':P['wb']=(-40+30*cos(t*7),-170+25*sin(t*7));P['happy']=True;P['jump']=0
            elif n=='v4':P['jump']=50*bump(t,S[1:],.3)
        elif ln==3:
            S6=S[:6];k=bump(t,S6,.25)
            if n=='v1':
                P['jump']=0
                if t>=S6[3]-.2:j=sum(1 for x in S6[3:] if t>=x);P['tilt']=(-.2 if j%2 else .2)
                else:P['sq']=-.05*k
            elif n=='v2':P['wing']=.2+1.3*bump(t,S6,.16);P['jump']=0
            elif n=='v3':P['wb']=(-30,-180+40*k);P['sq']=.08*k;P['jump']=0;P['happy']=True
            elif n=='v4':
                j=[x for x in S6 if x-.45<=t<x+.05];P['jump']=0
                if j:v=(t-(j[0]-.45))/.45;P['jump']=130*sin(pi*v)
                P['wing']=1.2
    elif n=='po':
        if ln<2:P['tilt']=-.14*sin(t*1.6);P['wing']=.6+.5*sin(t*1.6);P['jump']=0
        else:bb=t/B*2*pi;P['jump']=30*abs(cos(bb));P['wing']=sin(t*14);P['happy']=True
    elif n=='fim':P['op']=g;P['wing']=.8+.5*sin(t*8)
    return P
FREEZEN=dict(hl=(-215,-470),hr=(235,-110),tilt=.12,look=(-.3,-.2),happy=False,sq=0,jump=0,spin=1)
FREEZEP=dict(wing=1.5,tilt=-.12,jump=0,spin=1,wb=None,sq=0)
def desenha_nino(c,P,t,blink=None):
    c.save();c.translate(P['x'],P['y']);c.scale(P['spin'] if abs(P['spin'])>.08 else .08,1)
    nino(c,0,-P['jump'],1.0,t,P['m'],op=P['op'],hl=P['hl'],hr=P['hr'],happy=P['happy'],tilt=P['tilt'],look=P['look'],sq=P['sq'],blink=blink)
    c.restore()
def desenha_pipa(c,P,t):
    c.save();c.translate(P['x'],P['y']);c.scale(P['spin'] if abs(P['spin'])>.08 else .08,1)
    pipa(c,0,-P['jump'],.88,t,-1,op=P['op'],wing=P['wing'],happy=P['happy'],fly=P['fly'],look=P['look'],tilt=P['tilt'],wb=P['wb'],sq=P['sq'])
    c.restore()
def ceu(c,t):
    sol(c,250,150,70,t,happy=True)
    for k,(y,v,s) in enumerate(((120,14,1.0),(230,9,.8),(90,6,.7))):
        x=(k*700+t*v)%2400-240;nuvenzinha(c,x,y,s)
    borboleta(c,1300+120*sin(t*.7),560+50*sin(t*1.3),.5,t)
    borboleta(c,420+100*sin(t*.6+2),600+40*sin(t*1.1),.45,t,'#FFD84A','#FF8A3C',1)
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR
    ln=min(len(L[n][0])-1 if n in L else 0,int(u/L2));lu=(u-ln*L2)/L2
    f=fal('nino',t);g=fal('pipa',t);fz=frozen(t);tc=fz if fz is not None else t
    c.save()
    # câmera
    if fz is not None:cam(c,1.0+.12*ease((t-fz)/.25),960,560)
    elif n=='intro':cam(c,lerp(1.25,1.0,ease((u-2.0)/1.8)),lerp(800,960,ease((u-2.0)/1.8)),600)
    elif n[0]=='v' and ln==0:
        (px,py),_,_=PART[n];cam(c,lerp(1.0,1.15,ease(lu/.5)),lerp(960,XN+200,ease(lu/.5)),lerp(560,Y0+py+60,ease(lu/.5)))
    elif n[0]=='v' and ln==1:
        (px,py),_,_=PART[n];cam(c,lerp(1.15,1.0,ease(lu/.4)),lerp(XN+200,960,ease(lu/.4)),lerp(Y0+py+60,560,ease(lu/.4)))
    elif n=='po' and ln>=2:cam(c,1.05+.02*sin(t*20),960,560)
    elif n=='fim':cam(c,1.05,960,580)
    c.set_source_surface(bg());c.paint();ceu(c,tc)
    # ponte: tartaruga (devagar) e coelho (rapidinho)
    if n=='po':
        if ln<2:tartaruga(c,lerp(-150,660,u/(4*BAR)),850,1.3,t)
        else:
            v=(u-4*BAR)/(4*BAR);bb=t/B*2*pi;coelho(c,lerp(-150,2100,v),850,1.2,t,70*abs(sin(bb)))
    # personagens
    PN=nino_pose(t,n,ln,lu,op,f);PP=pipa_pose(t,n,ln,lu,op,g)
    if fz is not None:
        PN.update(FREEZEN);PP.update(FREEZEP);PN['op']=f;PN['m']='sing' if f else 'smile';PP['op']=g
    # anel em volta da parte do corpo (versos, linha 0 e 1)
    if n[0]=='v' and ln<=1:
        k=min(1,pop(t,S0[n][0]+.1))*(1 if ln==0 or lu<.8 else max(0,1-(lu-.8)/.2))
        (px,py),rx,ry=PART[n];anel(c,XN+px,Y0+py-PN['jump'],rx,ry,t,k)
        (qx,qy),rx,ry=PPART[n];anel(c,XP+qx*.88,Y0+qy*.88-PP['jump'],rx*.88,ry*.88,t+1,k,'#FF8FB0')
    desenha_nino(c,PN,tc,blink=0 if fz is not None else None);desenha_pipa(c,PP,tc)
    # efeitos
    if n[0]=='v':
        S=SYL[(n,ln)]
        if ln==3:
            S6=S[:6];s1,s2=SOM[n];col='#5DBB3A' if n=='v1' else '#FF4A6A'
            for j,p in enumerate(S6):
                vis=pop(t,p) if (j<3 and t<S6[3]-.05) or j>=3 else 0
                if j>=3 and n=='v1':col='#F0384A'
                if j>=3 and t>S0[n][1]-.25:vis*=max(0,(S0[n][1]-t)/.25)
                som(c,*SOMPOS[j%3],s1 if j<3 else s2,vis,130*SOMK,col if n!='v1' or j<3 else '#F0384A')
            if n=='v2':
                for p in S6:sparks(c,t,XN,Y0-360-PN['jump'],90*bump(t,[p],.3)+1,6,30*bump(t,[p],.3)) if bump(t,[p],.3)>0 else None
            if n=='v4':
                for p in S6:
                    poeira(c,XN,Y0,(t-p)/.5);poeira(c,XP,Y0,(t-p)/.5,.7)
            if n=='v3':
                for p in S6:
                    if 0<=t-p<.8:coracao(c,XN+lerp(0,120,(t-p)/.8),Y0-200-160*(t-p)/.8,26,'#FF6B88',1-(t-p)/.8)
        if ln==2 and n=='v2':
            for p in S[1:]:
                k=bump(t,[p],.3)
                if k>0:sparks(c,t,XN,Y0-330,80*k+1,5,26*k)
        if ln==2 and n=='v4':
            for p in S[1:]:poeira(c,XN,Y0,(t-p)/.5,.8)
        if ln==2 and n=='v3':
            for j in range(3):
                q=(t*.8+j/3)%1;coracao(c,XN+60+80*j-80,Y0-260-200*q,20+10*sin(pi*q),'#FF8FB0',sin(pi*q))
    if n[0]=='r':
        if ln==0:notes(c,tc,960,420)
        if ln==2 and lu>=.5 and fz is None:
            for j in range(7):sparks(c,t+j*.3,160+270*j,300+180*(j%2),60,4,28)
        if n=='r3' and ln==3 and fz is None:
            for j in range(7):sparks(c,t+j*.3,160+270*j,300+180*(j%2),60,4,28)
    if n=='po' and ln>=2:
        linhas_vel(c,t,XN-120,Y0-220,.7);linhas_vel(c,t,XP-100,Y0-200,.7)
    if fz is not None:
        # tudo parado: estrelinhas paradas em volta e uma moldura
        for j in range(8):a=j*pi/4;star(c,960+cos(a)*700,560+sin(a)*380,30,1,'#FFFFFF')
    if n=='fim':
        dk=ease((u-7.0)/1.2)
        if dk>0:c.restore();c.save();c.rectangle(0,0,W,H);fill(c,(1,.93,.7,dk))
    c.restore()
    if fz is not None:
        k=ease((t-fz)/.2);c.set_line_width(26*k);rr(c,13,13,W-26,H-26,30);c.set_source_rgba(*h('#FFD84A'));c.stroke()
    if NOCAP:return
    if n in L:cap(c,t)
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

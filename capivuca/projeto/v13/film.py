import sys,subprocess,os
from art8 import *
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






# ---------- Chuvinha e Arco-íris (música 8) ----------
NOCAP=False;SOMK=1
def bg(name='jardim'):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H);c=ca.Context(s);bg_jardim(c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
WST={}
for n_,i_,t0_,g_ in lines():WST[(n_,i_)]=[ss[0][1] for _,ss in g_]
SEND={}
for n_,i_,t0_,g_ in lines():SEND[(n_,i_)]=[(s,t,d) for _,ss in g_ for s,t,d,m in ss]
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
def bump(t,ts,d=.35):return max([max(0,1-abs(t-x-.06)/d) for x in ts]+[0])
XN,XP,Y0=600,1330,905
TREE=(230,800,1.0);CLOUD=(1250,215,1.0);POCA=(960,930);SUNP=(1650,170,88);RAIN=(960,CHAO+60,660)
L2=2*BAR
def lt(n,ln):return S0[n][0]+ln*L2   # início da linha
def wx(t):
    """0 = céu de chuva, 1 = céu de sol"""
    a=lt('ar',0);return ease((t-a-.5)/(1.6*L2))
def rain(t,n,ln,lu):
    if n=='intro':return .5*ease(t/3)
    if n=='v1':return .15
    if n=='v2':return .95 if ln<3 else .5
    if n=='v4':return .3
    if n=='ar':return .5*(1-ease(((ln+lu)*L2-.5)/(.6*L2)))
    if n=='r3':return .18
    if n=='fim':return 0
    return .6
def cloud_x(t,n):
    if n=='intro':return lerp(2250,CLOUD[0],ease((t-.2)/2.6))
    a=lt('ar',0);return lerp(CLOUD[0],2500,ease((t-a-.3)/(1.5*L2)))
def umb(t,n,ln):
    """abertura dos guarda-chuvas: refrão linha 1 e todo o verso da chuva"""
    if n[0]=='r':a=lt(n,1)-.15;b=lt(n,2)
    elif n=='v2':a=S0['v2'][0]+.1;b=S0['v2'][1]
    else:return 0
    return ease((t-a)/.3)*(1-ease((t-(b-.3))/.3))
SOMTX={'v1':'FIU!','v2':None,'v3':'BUM!','v4':'TCHIBUM!'}
VERT=False
def somxy(n,j):
    if VERT:return (960 if n=='v4' else (720,1200)[j%2],230)
    return ((1000,1520,1000,1520)[j%4] if n=='v3' else (420,1520,420)[j%3] if n=='v4' else (560,1360,760,1160)[j%4],420 if n=='v3' else 330 if n=='v4' else 200)
def sons(n):
    """inícios das palavras de som (linha 3)"""
    return WST[(n,3)]
def nino_pose(t,n,ln,lu,op,f):
    b=t/B*pi;sw=sin(b);up=abs(sin(b))
    P=dict(x=XN,y=Y0,hl=(-165,-150-140*abs(cos(b))),hr=(165,-150-140*up),look=(0,0),happy=False,tilt=sw*.05,sq=0,m='sing' if op else 'smile',op=op,spin=1,jump=0)
    dancing=True
    if n=='intro':
        dancing=False;P['hr']=(190,-420+40*sin(t*9));P['op']=f;P['m']='sing' if f else 'smile';P['look']=(.5,-.5)
    elif n[0]=='r':
        if ln==1 or (n=='r1' and ln==1):dancing=False;P['hr']=(150,-330);P['hl']=(-165,-160);P['happy']=lu>.6;P['look']=(.2,-.6)
        elif ln==2:
            dancing=False;ws=WST[(n,ln)];j=max(0,sum(1 for x in ws if t>=x-.1)-1)
            P['hr']=(150+60*j,-440-40*bump(t,ws,.3));P['look']=(-.5+.5*j,-.6);P['jump']=30*bump(t,ws,.3)
        elif ln==3 and lu>.2:dancing=False;P['hl']=(-210,-470);P['hr']=(210,-470);P['happy']=True;P['jump']=60*abs(sin(t/B*pi))
    elif n[0]=='v':
        S=sons(n)
        if n=='v2':P['hr']=(150,-330);P['hl']=(-200,-300+20*sin(t*6))
        if ln==0:
            dancing=False;P['look']=(-.6,-.3) if n=='v1' else (.5,.6) if n=='v4' else (.5,-.7)
            if n=='v1':P['hl']=(-200,-420)
            elif n=='v4':P['hr']=(200,-300)
            elif n=='v3':P['hr']=(190,-470)
        elif ln==1:
            dancing=False
            if n=='v1':P['look']=(.4,-.6);P['hl']=(-210,-300+30*sin(t*5));P['hr']=(210,-300-30*sin(t*5))
            elif n=='v2':P['look']=(0,-.7);P['happy']=lu>.5
            elif n=='v3':P['hl']=(-175,-470);P['hr']=(175,-470);P['happy']=lu>.45;P['sq']=.04*(lu<.45)
            else:P['look']=(.5,.5);P['hr']=(200,-300);P['happy']=True
        elif ln==2:
            dancing=False;P['happy']=lu<.3;P['look']=(0,.1)
            ws=WST[(n,ln)]
            if n!='v2':P['hl']=(-165,-160)
            if t>=ws[1]-.1:P['hr']=(150,-300) if n=='v2' else (180,-480)   # mão na orelha: "agora é a sua vez"
            else:P['hr']=(150,-330) if n=='v2' else (230,-250)
            if n=='v4':P['x']=lerp(XN,POCA[0]-40,ease(lu/.8))
        elif ln==3:
            dancing=False;k=bump(t,S,.32)
            if n=='v1':P['m']='o' if op>.1 else 'smile';P['look']=(.6,0);P['hr']=(120,-260);P['hl']=(-200,-300)
            elif n=='v2':P['happy']=True;P['jump']=20*k
            elif n=='v3':P['jump']=50*k;P['hl']=(-210,-460-40*k);P['hr']=(210,-460-40*k);P['happy']=True
            else:P['x']=POCA[0]-40;P['jump']=130*abs(sin(min(1,max(0,(t-S[0]+.2))/(2*B))*pi*2));P['hl']=(-210,-450);P['hr']=(210,-450);P['happy']=True;P['sq']=.12*k
    elif n=='ar':
        dancing=False
        if ln==0:P['look']=(.3,-.8);P['hl']=(-200,-300);P['hr']=(200,-300)
        elif ln==1:P['look']=(.7,-.8);P['hr']=(200,-500);P['happy']=lu>.5
        elif ln==2:P['look']=(0,-.9);P['hr']=(150,-540);P['hl']=(-160,-160)
        else:P['happy']=True;P['jump']=70*bump(t,WST[(n,ln)],.45);P['hl']=(-220,-480);P['hr']=(220,-480)
        if ln==0:P['x']=lerp(POCA[0]-40,XN,ease(lu/.5))
    elif n=='fim':
        dancing=False;P['hr']=(190,-420+40*sin(t*9));P['op']=f;P['m']='sing' if f else 'smile';P['happy']=t-S0['fim'][0]>5
    if dancing:P['jump']=18*up
    return P
def pipa_pose(t,n,ln,lu,op,g):
    b=t/B*pi;sw=sin(b)
    P=dict(x=XP,y=Y0,wing=.5+.4*sw,happy=False,tilt=sw*.05,fly=0,look=(0,0),op=op,wb=None,jump=14*abs(cos(b)),spin=1,sq=0)
    if n=='intro':
        e2=ease(t/1.4);P['x']=lerp(1600,XP,e2);P['y']=lerp(330,Y0,e2);P['fly']=1 if e2<1 else 0;P['wing']=sin(t*12) if e2<1 else .5;P['op']=g;P['jump']=0;P['look']=(.4,-.5)
    elif n[0]=='r':
        if ln==1:P['wb']=(-125,-300);P['jump']=0;P['look']=(-.3,-.6)
        if ln==3 and lu>.2:P['jump']=60*abs(cos(t/B*pi));P['wing']=1.3;P['happy']=True
    elif n[0]=='v':
        S=sons(n)
        if n=='v2':P['wb']=(-125,-300);P['jump']=0
        if ln==0:P['jump']=0;P['look']=(.6,-.3) if n=='v1' else (.6,.6) if n=='v4' else (-.3,-.7)
        elif ln==1:
            if n=='v3':P['wing']=1.2;P['sq']=.05*(lu<.45);P['happy']=lu>.45
            elif n=='v1':P['wing']=.8+.5*sin(t*9);P['tilt']=.12*sin(t*5)
        elif ln==3:
            k=bump(t,S,.32);P['happy']=True;P['jump']=30*k;P['wing']=1.2 if k>.2 else .6
            if n=='v1':P['tilt']=-.15*k
    elif n=='ar':
        P['jump']=0;P['look']=(-.2,-.8)
        if ln==3:P['happy']=True;P['jump']=60*bump(t,WST[(n,ln)],.45);P['wing']=1.3
    elif n=='fim':P['op']=g;P['wing']=.8+.5*sin(t*8)
    return P
def desenha_nino(c,P,t,blink=None):
    c.save();c.translate(P['x'],P['y']);c.scale(P['spin'] if abs(P['spin'])>.08 else .08,1)
    nino(c,0,-P['jump'],1.0,t,P['m'],op=P['op'],hl=P['hl'],hr=P['hr'],happy=P['happy'],tilt=P['tilt'],look=P['look'],sq=P['sq'],blink=blink)
    c.restore()
def desenha_pipa(c,P,t):
    c.save();c.translate(P['x'],P['y']);c.scale(P['spin'] if abs(P['spin'])>.08 else .08,1)
    pipa(c,0,-P['jump'],.88,t,-1,op=P['op'],wing=P['wing'],happy=P['happy'],fly=P['fly'],look=P['look'],tilt=P['tilt'],wb=P['wb'],sq=P['sq'])
    c.restore()
def icone(c,tp,x,y,k,t):
    """ícones do refrão: vento, chuva, trovão"""
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,95,95,(1,1,1,.9))
    if tp==0:
        for j in range(3):c.move_to(-60,-30+j*30);c.curve_to(-20,-50+j*30,20,-10+j*30,50,-30+j*30);c.set_line_width(10);c.set_line_cap(1);c.set_source_rgba(*h('#4FA8F5'));c.stroke()
        folha_voa(c,t,40,30,.9)
    elif tp==1:gotao(c,0,10,42)
    else:nuvem_chuva(c,0,-15,.38,t,happy=True);raio(c,-5,10,.32)
    c.restore()
def cenario(c,t,n,ln,lu,u):
    w=wx(t);ceu(c,w)
    # sol (espia no fim do refrão; nasce na ponte e fica)
    sx,sy,sr=SUNP;a=lt('ar',1)
    if t>=a-.2:sol(c,sx,lerp(CHAO+150,sy,ease((t-a+.2)/(.7*L2))),sr,t,happy=True)
    elif n[0]=='r' and ln==3:
        k=ease((lu-.05)/.2)*(1-ease((lu-.85)/.15));sol(c,sx,lerp(CHAO+150,sy+120,k),sr,t,happy=True)
    # arco-íris (ponte linha 2 em diante)
    a2=lt('ar',2)
    if t>=a2-.1:ax,ay,aR=RAIN;arco_iris(c,ax,ay,aR,prog=ease((t-a2+.1)/(.8*L2)))
    # nuvenzinhas brancas quando o céu abre
    if w>0:
        for k,(y,v,s) in enumerate(((120,14,1.0),(250,9,.8),(90,6,.7))):
            c.save();c.push_group();nuvenzinha(c,(k*700+t*v+300)%2400-240,y,s);c.pop_group_to_source();c.paint_with_alpha(w);c.restore()
    c.set_source_surface(bg());c.paint()
    # árvore (vento balança)
    sway=1.6 if n=='v1' else .3+.3*rain(t,n,ln,lu)
    if n=='v1' and ln==3:sway=1.6+2*bump(t,sons('v1'),.4)
    arvore(c,TREE[0],TREE[1],TREE[2],t,sway)
    # poça (aparece no verso da poça e fica)
    p0=S0['v4'][0]
    if t>=p0:poca(c,POCA[0],POCA[1],240,46,t,min(1,pop(t,p0+.15)))
    # nuvem de chuva
    cx=cloud_x(t,n)
    if cx<2300:
        sq=0;op=0
        if n=='v3':
            sq=bump(t,sons('v3'),.3) if ln==3 else (1-ease(lu/.4)) if ln==0 else 0
            op=sq
        cxx=cx if n!='v3' else lerp(cx,980,ease(u/(.6*L2)) if ln<3 else 1)
        nuvem_chuva(c,cxx,CLOUD[1],CLOUD[2],t,op=op,happy=not(n=='v3' and ln==0 and lu<.4),sq=sq)
        if n=='v3':
            k=sq if ln==3 else max(0,1-abs(lu-.15)/.15) if ln==0 else 0
            raio(c,cxx-40,CLOUD[1]+70,.9,k)
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t)
    ln=min(len(L[n][0])-1 if n in L else 0,int(u/L2));lu=(u-ln*L2)/L2
    f=fal('nino',t);g=fal('pipa',t)
    c.save()
    if n=='intro':cam(c,lerp(1.25,1.0,ease((u-2.6)/2.2)),lerp(1100,960,ease((u-2.6)/2.2)),520)
    elif n[0]=='v' and ln==0:
        ox,oy={'v1':(TREE[0]+80,560),'v2':(CLOUD[0],330),'v3':(1050,330),'v4':(POCA[0],860)}[n];e=ease(lu/.45);cam(c,lerp(1.0,1.3,e),lerp(960,ox,e),lerp(540,oy,e))
    elif n[0]=='v' and ln==1:
        ox,oy={'v1':(TREE[0]+80,560),'v2':(CLOUD[0],330),'v3':(1050,330),'v4':(POCA[0],860)}[n];e=ease(lu/.4);cam(c,lerp(1.3,1.0,e),lerp(ox,960,e),lerp(oy,540,e))
    elif n=='fim':cam(c,1.05,960,560)
    cenario(c,t,n,ln,lu,u)
    PN=nino_pose(t,n,ln,lu,op,f);PP=pipa_pose(t,n,ln,lu,op,g)
    desenha_nino(c,PN,t);desenha_pipa(c,PP,t)
    # guarda-chuvas
    k=umb(t,n,ln)
    if k>.01:
        guarda_chuva(c,PN['x']+150,PN['y']-330-PN['jump'],1.0,.08,k,'#FF5C8A')
        guarda_chuva(c,PP['x']+110,PP['y']-264-PP['jump'],.8,-.08,k,'#4FA8F5')
    # chuva por cima de tudo
    dens=rain(t,n,ln,lu);ang=.55 if n=='v1' else .18
    if n=='v1' and ln==3:ang=.55+.4*bump(t,sons('v1'),.4)
    chuva(c,t,dens,ang=ang)
    # efeitos por seção
    if n=='v1':
        if ln==0:
            for j in range(4):vento_linhas(c,t+j*.3,-200,200+j*40,.8,1400,seed=j)
        if ln>=1:
            for j in range(6):
                uu=(t*.35+j/6)%1;folha_voa(c,t+j,lerp(-80,2000,uu),300+140*sin(uu*6+j)+j*40,1.3,seed=j,col=('#5CC467','#8CD66A','#FFB23A')[j%3])
        if ln==3:
            for x_ in sons('v1'):
                uu=(t-x_)/.9
                if 0<=uu<1:vento_linhas(c,t,PN['x']+60,PN['y']-520,1-uu,900,seed=int(x_*10))
    if n=='v2':
        if ln==0:
            for j in range(8):
                uu=((t-a0)*1.2+j/8)%1;gotao(c,CLOUD[0]-160+45*j,CLOUD[1]+90+uu*500,16,1-uu)
        if ln==3:
            for j,x_ in enumerate(sons('v2')):
                tx=(PN['x']+150+60*.08*0) if j%2==0 else PP['x']+110;ty=(PN['y']-330-130) if j%2==0 else (PP['y']-264-110)
                uu=(t-(x_-.35))/.35
                if 0<=uu<1:gotao(c,tx,lerp(-60,ty,uu*uu),36)
                respingo(c,tx,ty,t,x_,1.2)
    if n=='v3' and ln==3:
        k=bump(t,sons('v3'),.25)
        if k>0:c.rectangle(0,0,W,H);fill(c,(1,1,.85,.22*k))
    if n=='v4':
        if ln==1:
            k=min(1,pop(t,lt('v4',1)+.2))*(1-ease((lu-.85)/.15))
            for d in(-1,1):botinha(c,960+d*80,520+10*sin(t*8+d),1.1*k)
        if ln==3:
            for x_ in sons('v4'):respingo(c,POCA[0],POCA[1],t,x_+.05,1.6)
    # palavra do som
    if n[0]=='v' and ln==3:
        S=sons(n)
        for j,x_ in enumerate(S):
            k=min(1,pop(t,x_-.05))*max(0,1-max(0,t-x_-.9)/.2)
            if k>0:
                tx=SOMTX[n] or ('PLIC!','PLOC!')[j%2]
                som(c,*somxy(n,j),tx,k,130 if n=='v4' else 150,('#4FA8F5','#FF5C8A','#FFB628','#5CC467')[j%4])
    # refrão linha 2: ícones vento, chuva, trovão
    if n[0]=='r':
        if ln==0:notes(c,t,960,420)
        if ln==2:
            ws=WST[(n,ln)]
            for j,x in enumerate((700,960,1220) if VERT else (380,640,900)):
                if t>=ws[j]-.05:icone(c,j,x,200,min(1,pop(t,ws[j]-.05)),t)
    if n=='ar' and ln==3:
        for j in range(8):sparks(c,t+j*.3,RAIN[0]+RAIN[2]*cos(pi+j*pi/7),RAIN[1]+RAIN[2]*sin(pi+j*pi/7)*.98,50,4,30)
        k=min(1,pop(t,lt('ar',3)))
        if k>0:som(c,960,300 if not VERT else 260,'UAU!',k*(1+.05*sin(t*8)),170,'#FF5C8A')
    if n=='fim':
        dk=ease((u-9.6)/1.2)
        if dk>0:c.restore();c.save();c.rectangle(0,0,W,H);fill(c,(1,.93,.7,dk))
    c.restore()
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

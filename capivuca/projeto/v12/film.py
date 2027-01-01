import sys,subprocess,os
from art7 import *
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






# ---------- As Formas (música 7) ----------
NOCAP=False;SOMK=1
def bg(name='praia'):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);bg_praia(c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
WST={}
for n_,i_,t0_,g_ in lines():WST[(n_,i_)]=[ss[0][1] for _,ss in g_]   # início de cada palavra/grupo
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
def bump(t,ts,d=.35):return max([max(0,1-abs(t-x-.06)/d) for x in ts]+[0])
XN,XP,Y0=600,1330,905
SUN=(330,170,82);CAST=(1640,870,.85);BOAT=(960,612,.62);STAR=(960,800,.62)
CX,CY,CR=960,300,150   # forma grande no centro
def obj_pos(n):
    if n=='v1':return SUN[0],SUN[1],130
    if n=='v2':x,y,s=CAST;return x,y-150*s,70
    if n=='v3':x,y,s=BOAT;return x+55*s,y-115*s,95
    x,y,s=STAR;return x,y,105
TIPO={'v1':'circulo','v2':'quadrado','v3':'triangulo','v4':'estrela'}
def lado_mao(tipo,u,cx=230,cy=-430,r=105):
    """posição da mão (coords locais do Nino) percorrendo a forma em miniatura"""
    _,tip=segf(forma_pts(tipo,cx,cy,r),u);return tip
def nino_pose(t,n,ln,lu,op,f):
    b=t/B*pi;sw=sin(b);up=abs(sin(b))
    P=dict(x=XN,y=Y0,hl=(-165,-150-140*abs(cos(b))),hr=(165,-150-140*up),look=(0,0),happy=False,tilt=sw*.05,sq=0,m='sing' if op else 'smile',op=op,spin=1,jump=0)
    dancing=True
    if n=='intro':
        dancing=False;P['hr']=(190,-420+40*sin(t*9));P['op']=f;P['m']='sing' if f else 'smile';P['look']=(.4,.2)
    elif n[0]=='r':
        if ln==2:
            dancing=False;ws=WST[(n,ln)];j=sum(1 for x in ws if t>=x-.1)-1;j=max(0,j)
            P['hr']=((-60,150,330)[j]*0+150+60*j,-420-40*bump(t,ws,.3));P['look']=(-.5+.5*j,-.5);P['jump']=30*bump(t,ws,.3)
        elif ln==3:
            if lu>.3:dancing=False;P['hl']=(-210,-470);P['hr']=(210,-470);P['happy']=True;P['jump']=60*abs(sin(t/B*pi))
    elif n[0]=='v':
        tipo=TIPO[n];S=SYL[(n,ln)];ox,oy,_=obj_pos(n)
        if ln==0:
            dancing=False;P['look']=(.5 if ox>XN else -.5,-.6 if oy<600 else .3)
            P['hr']=(200,-380) if ox>XN else (120,-470)
            if n=='v1':P['hl']=(-200,-470)
        elif ln==1:
            dancing=False;P['happy']=True;P['jump']=40*bump(t,WST[(n,ln)],.3);P['hl']=(-200,-440);P['hr']=(200,-440)
        elif ln==2:
            dancing=False;u=min(1,max(0,(lu-.05)/.8));P['hr']=lado_mao(tipo,u);P['look']=(.5,-.6);P['happy']=lu>.9
        elif ln==3:
            dancing=False
            if tipo=='circulo':a=(t-S[0])*2*pi/(4*B);P['hr']=(230+110*cos(a),-430+110*sin(a));P['hl']=(-230-110*cos(a),-430+110*sin(a));P['happy']=True
            elif tipo=='estrela':k=bump(t,S[::2],.3);P['hl']=(-200-40*k,-420-60*k);P['hr']=(200+40*k,-420-60*k);P['happy']=True;P['jump']=30*k
            else:
                j=sum(1 for x in S[:4] if t>=x-.05);k=bump(t,S[:4],.3);P['hr']=(200,-480-40*k) if j%2 else (160,-300);P['hl']=(-160,-300) if j%2 else (-200,-480-40*k)
                P['jump']=30*k;P['happy']=j>=3
    elif n=='ad':
        S=SYL[(n,ln)]
        if ln in(0,2):
            dancing=False;q=t>=S[-1]-.1;P['look']=(.6,-.4);P['hr']=(170,-250);P['hl']=(-120,-330) if q else (-165,-160);P['tilt']=.12 if q else 0
        else:dancing=False;P['happy']=True;P['jump']=50*bump(t,WST[(n,ln)],.3);P['hl']=(-210,-470);P['hr']=(210,-470)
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
        if ln==3 and lu>.3:P['jump']=60*abs(cos(t/B*pi));P['wing']=1.3;P['happy']=True
    elif n[0]=='v':
        S=SYL[(n,ln)];ox,oy,_=obj_pos(n)
        if ln==0:
            P['jump']=0;P['look']=(.6 if ox<XP else -.6,-.5 if oy<600 else .3)
            P['wb']=(170,-380+20*sin(t*8)) if ox<XP else (-60,-420+20*sin(t*8))
        elif ln==1:P['happy']=True;P['jump']=30*bump(t,WST[(n,ln)],.3);P['wing']=1.2
        elif ln==2:
            u=min(1,max(0,(lu-.05)/.8));x,y=lado_mao(TIPO[n],u,170,-420,80);P['wb']=(x,y);P['jump']=0;P['look']=(.6,-.5)
        elif ln==3:P['happy']=True;P['jump']=30*bump(t,S[:4] if TIPO[n] in('quadrado','triangulo') else S[::2],.3);P['wing']=1.2
    elif n=='ad':
        S=SYL[(n,ln)]
        if ln in(0,2):q=t>=S[-1]-.1;P['jump']=0;P['look']=(.6,-.4);P['tilt']=-.12 if q else 0;P['wing']=.3
        else:P['happy']=True;P['jump']=40*bump(t,WST[(n,ln)],.3);P['wing']=1.3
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
def cenario(c,t,n,ln,lu,u):
    """objetos da praia (desenhados sobre o fundo)"""
    hl=lambda m:1 if (n==m and ln<=3) else 0
    for k,(y,v,s) in enumerate(((120,14,1.0),(230,9,.8),(90,6,.7))):
        x=(k*700+t*v+600)%2400-240;nuvenzinha(c,x,y,s)
    sol(c,SUN[0],SUN[1],SUN[2],t,happy=True)
    brilho_mar(c,t)
    bx,by,bs=BOAT;barquinho(c,bx,by,bs,t,1 if n=='v3' and ln<=1 else 0)
    x,y,s=CAST;castelo(c,x,y,s,1 if n=='v2' and ln<=1 else 0)
    # estrela-do-mar: aparece no verso 4 (sai da areia) e fica até o fim
    st0=S0['v4'][0]
    if t>=st0:
        k=min(1,pop(t,st0+.2));x,y,s=STAR;estrela_mar(c,x,y,s*k,t,rot=.2*sin(t*3) if n=='v4' and ln==0 else 0)
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR
    ln=min(len(L[n][0])-1 if n in L else 0,int(u/L2));lu=(u-ln*L2)/L2
    f=fal('nino',t);g=fal('pipa',t)
    c.save()
    if n=='intro':cam(c,lerp(1.25,1.0,ease((u-2.0)/1.8)),lerp(800,960,ease((u-2.0)/1.8)),600)
    elif n[0]=='v' and ln==0:
        ox,oy,_=obj_pos(n);e=ease(lu/.45);cam(c,lerp(1.0,1.3,e),lerp(960,ox,e),lerp(560,oy+120,e))
    elif n[0]=='v' and ln==1:
        ox,oy,_=obj_pos(n);e=ease(lu/.4);cam(c,lerp(1.3,1.0,e),lerp(ox,960,e),lerp(oy+120,560,e))
    elif n=='fim':cam(c,1.05,960,580)
    c.set_source_surface(bg());c.paint();cenario(c,t,n,ln,lu,u)
    PN=nino_pose(t,n,ln,lu,op,f);PP=pipa_pose(t,n,ln,lu,op,g)
    # anel no objeto (linha 0) e contorno da forma no objeto (linha 1)
    if n[0]=='v':
        tipo=TIPO[n];ox,oy,orr=obj_pos(n)
        if ln==0:anel(c,ox,oy,orr*1.15,orr*1.15,t,min(1,pop(t,a0+.15)))
        if ln==1:forma(c,tipo,ox,oy,orr,prog=min(1,lu/.5),fk=min(1,max(0,(lu-.5)/.2)),lw=16,t=t)
    desenha_nino(c,PN,t);desenha_pipa(c,PP,t)
    # forma grande no centro (linhas 2 e 3 dos versos)
    if n[0]=='v' and ln>=2:
        tipo=TIPO[n];S=SYL[(n,ln)]
        if ln==2:
            pr=min(1,max(0,(lu-.05)/.8));tip=forma(c,tipo,CX,CY,CR,prog=pr,fk=1 if pr>=1 else 0,t=t)
            if tip and pr<1:sparks(c,t,tip[0],tip[1],30,5,26);star(c,tip[0],tip[1],22,1,'#FFFFFF')
        else:
            fo=1 if lu<.9 else max(0,1-(lu-.9)/.1)
            if tipo=='circulo':
                forma(c,tipo,CX,CY,CR,1,1,k=fo,t=t);a=(t-S[0])*2*pi/(4*B)-pi/2
                for j in range(3):sparks(c,t,CX+CR*cos(a-j*.5),CY+CR*sin(a-j*.5),20,4,26-6*j)
                star(c,CX+CR*cos(a),CY+CR*sin(a),30*fo,1,'#FFF09A')
            elif tipo=='estrela':
                k=1+.15*bump(t,S[::2],.3);forma(c,tipo,CX,CY,CR*k,1,1,k=fo,t=t)
                for j,(vx,vy) in enumerate(vertices(tipo,CX,CY,CR*k)):
                    if bump(t,S[::2],.3)>0:sparks(c,t+j*.2,vx,vy,30,4,30*bump(t,S[::2],.3))
            else:
                forma(c,tipo,CX,CY,CR,1,1,k=fo,t=t);vs=vertices(tipo,CX,CY,CR);nv=len(vs)
                for j,(vx,vy) in enumerate(vs):
                    if j<len(S) and t>=S[j]-.05:
                        kk=min(1,pop(t,S[j]-.05))*fo;ell(c,vx,vy,26*kk+1,26*kk+1,'#FFFFFF')
                        dx,dy=vx-CX,vy-CY;dd=math.hypot(dx,dy) or 1
                        numero(c,vx+dx/dd*70,vy+dy/dd*70,j+1,90,kk)
    # refrão: formas pequenas palavra por palavra e estrela grande no fim
    if n[0]=='r':
        if ln==0:notes(c,t,960,420)
        if ln==2:
            ws=WST[(n,ln)]
            for j,(tp,x) in enumerate((('circulo',560),('quadrado',960),('triangulo',1360))):
                if t>=ws[j]-.05:forma(c,tp,x,190,80,1,1,k=min(1,pop(t,ws[j]-.05)),lw=16)
        if ln==3:
            k=min(1,pop(t,SYL[(n,ln)][0]-.05));forma(c,'estrela',960,300,170*(1+.06*sin(t*8)),1,1,k=k)
            if k>.5:
                for j in range(7):sparks(c,t+j*.3,160+270*j,300+180*(j%2),60,4,28)
    # adivinha: bola e toalha no centro, interrogação, contorno da resposta
    if n=='ad':
        S=SYL[(n,ln)]
        if ln<=1:
            e=ease(u/(.6*L2));yb=lerp(-150,330,e)-abs(sin(u*5))*60*(1-e);bola(c,CX,yb,110,rot=u*2*(1-e)+.2)
            if ln==1:
                forma(c,'circulo',CX,330,150,prog=min(1,lu/.3),fk=min(1,max(0,(lu-.3)/.15)),lw=18)
                if lu<.6:
                    for j in range(6):sparks(c,t+j*.4,CX+220*cos(j),330+160*sin(j),40,4,26)
        else:
            e=ease((u-2*L2)/(.5*L2));toalha_praia(c,CX,lerp(-200,330,e),.95,rot=(1-e)*1.5)
            if ln==3:
                forma(c,'quadrado',CX,330,150,prog=min(1,lu/.3),fk=min(1,max(0,(lu-.3)/.15)),lw=18)
                if lu<.6:
                    for j in range(6):sparks(c,t+j*.4,CX+220*cos(j),330+160*sin(j),40,4,26)
        if ln in(0,2) and t>=S[-1]-.1:
            k=min(1,pop(t,S[-1]-.1));interroga(c,XN+40,Y0-700,k,t);interroga(c,XP-60,Y0-560,k*.8,t+1)
    if n=='fim':
        dk=ease((u-7.0)/1.2)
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

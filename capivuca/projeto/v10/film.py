import sys,subprocess,os
from art5 import *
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


# ---------- Vamos Guardar os Brinquedos ----------
NOCAP=False;SOMK=1;SOMPOS=((560,300),(1360,280),(960,170));SOM4=None
def bg(name='k'):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);bg_brinquedos(c);BG[name]=s
    return BG[name]
SYL={}
for n_,i_,t0_,g_ in lines():SYL[(n_,i_)]=[t for _,ss in g_ for s,t,d,m in ss]
def LT(n,i):return (S0[n][0]+2*i*BAR)
def pop(t,ts):return back((t-ts)/.28) if t>=ts else 0
def on(t,ts,d=.4):return any(0<=t-x<d for x in ts)
def bump(t,ts,d=.35):return max([max(0,1-abs(t-x-.08)/d) for x in ts]+[0])
# casas dos brinquedos
CESTO=(230,905);GAR=(1720,905);CAIXA=(1470,905);PRAT=(1560,432)
MESS={'bola':(530,958),'carro':(1345,968),'urso':(990,985),'b0':(370,962),'b1':(455,948),'b2':(300,955)}
# quando cada brinquedo sai do chão (t_a) e chega em casa (t_b)
TB={'bola':(LT('t1',1),LT('t1',2)),'carro':(LT('t2',1),LT('t2',1)+1.6*BAR),'urso':(LT('t4',1),LT('t4',1)+1.1*BAR)}
def stack_y(k):return 792-62*k
def arc(p,q,u,hh):
    u=ease(u);return lerp(p[0],q[0],u),lerp(p[1],q[1],u)-hh*sin(pi*u)
def hop(t,k=0):return abs(sin((t/B+k*.37)*pi))*16
def bola_pos(t):
    a,b=TB['bola']
    if t<a:return MESS['bola'][0],MESS['bola'][1]-hop(t,0)*1.5,0,'chao'
    if t<b:
        u=(t-a)/(b-a);n=4;k=min(n-1,int(u*n));v=u*n-k
        xs=[lerp(MESS['bola'][0],CESTO[0],j/n) for j in range(n+1)];ys=[lerp(MESS['bola'][1],772,j/n) for j in range(n+1)]
        return lerp(xs[k],xs[k+1],v),lerp(ys[k],ys[k+1],v)-(260-40*k)*sin(pi*v),u*8,'voa'
    return CESTO[0],772,0,'casa'
def carro_pos(t):
    a,b=TB['carro']
    if t<a:return MESS['carro'][0],MESS['carro'][1],0,'chao'
    if t<b:
        u=ease((t-a)/(b-a));p=MESS['carro'];q=(GAR[0],893)
        return lerp(p[0],q[0],u),lerp(p[1],q[1],u),u*40,'voa'
    return GAR[0],893,0,'casa'
def bloco_t(k):
    """bloco k: sobe no verso t3 linha 1, cai na pilha em cada TOC (linha 2)"""
    return LT('t3',1)+k*.35,SYL[('t3',2)][k]
def bloco_pos(k,t):
    a,b=bloco_t(k);p=MESS['b%d'%k];q=(CAIXA[0],stack_y(k))
    hv=(CAIXA[0]+(k-1)*115,600+25*sin(t*4+k))
    if t<a:return p[0],p[1]-hop(t,k+1),(-.3,.25,-.15)[k],'chao',1
    if t<a+1.2:x,y=arc(p,hv,(t-a)/1.2,180);return x,y,0,'voa',1
    if t<b:return hv[0],hv[1],.1*sin(t*5+k),'voa',1
    if t<b+.18:u=(t-b)/.18;return lerp(hv[0],q[0],u*u),lerp(hv[1],q[1],u*u),0,'voa',1
    sq=max(0,1-(t-b-.18)/.25);return q[0],q[1],0,'casa',1+.0*sq
def urso_pos(t):
    a,b=TB['urso']
    if t<a:return MESS['urso'][0],MESS['urso'][1],0,'chao'
    if t<b:x,y=arc(MESS['urso'],(PRAT[0],PRAT[1]+10),(t-a)/(b-a),140);return x,y,.2*sin(t*6),'voa'
    return PRAT[0],PRAT[1],0,'casa'
def icone(c,x,y,k,j):
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,82,82,'#FFFFFF');ell(c,0,0,70,70,'#FFF3C8')
    if j==0:bola(c,0,0,42,.4)
    elif j==1:carrinho(c,0,30,.55)
    elif j==2:bloco(c,-18,40,.42,0);bloco(c,22,40,.42,1);bloco(c,2,0,.42,2)
    else:ursinho(c,0,52,.36,0,happy=True)
    c.restore()
def icones(c,t,n):
    """linha que acumula: ícones aparecem nas sílabas das palavras (Bo, car, blo, ur)"""
    k=int(n[1]);S=SYL[(n,3)]
    idx={1:[1],2:[0,2],3:[0,2,4],4:[0,2,4,6]}[k]
    ts=[S[i] for i in idx];xs=[960+(j-(k-1)/2)*190 for j in range(k)]
    for j,(x,ts_) in enumerate(zip(xs,ts)):icone(c,x,215,min(1,pop(t,ts_))*(1+.15*bump(t,[ts_])),j)
def coracoes(c,t,ts,x0,y0,x1,y1):
    for k,a in enumerate(ts):
        u=(t-a)/1.1
        if 0<=u<1:
            x,y=arc((x0,y0),(x1+30*k-30,y1),u,120);coracao(c,x,y,22+14*sin(pi*u),'#FF6B88',1-u*u*.6)
def linhas_vel(c,t,x,y,a=1):
    for k in range(5):
        u=(t*3+k/5)%1;line(c,[(x-120-200*u,y-60+k*28),(x-40-200*u,y-60+k*28)],8,(1,1,1,.8*a*(1-u)))
def personagens(c,t,n,ln,lu,op,f,g,u):
    """posição e jeito do Nino e da Pipa em cada parte"""
    b=t/B*pi;sw=sin(b);up=abs(sin(b))
    xn,xp=760,1150;yn=yp=905;hl=(-165,-150-140*abs(cos(b)));hr=(165,-150-140*up);look=(0,0);happy=False;wing=.5+.4*sw;fly=0;tilt=sw*.05
    pk=None  # urso nas asas da Pipa
    dancing=True;mo=op;po=op
    if n=='intro':
        dancing=False;hl=(-150,-470) if u<2.2 else (-165,-150);hr=(150,-470) if u<2.2 else (190,-420+40*sin(t*9))
        e2=ease(u/1.4);xp=lerp(1500,1150,e2);yp=lerp(330,905,e2);fly=1 if e2<1 else 0;wing=sin(t*12) if e2<1 else .5
        mo=f;po=g;look=(0,.4)
    elif n[0]=='t':
        S=SYL[(n,ln)];ss=S[:3] if ln==2 else []
        if ln==0:
            dancing=False;tgt={'t1':MESS['bola'],'t2':MESS['carro'],'t3':MESS['b1'],'t4':MESS['urso']}[n]
            look=(.6 if tgt[0]>xn else -.6,.7);hr=(200,-300) if tgt[0]>xn else (165,-150);hl=(-200,-300) if tgt[0]<xn else (-165,-150)
        elif ln==2:
            bp=bump(t,ss,.3);happy=bp>.2;mo=1 if on(t,ss,.35) else 0;po=mo
            if n=='t1':yn-=90*bp;yp-=80*bp;hl=(-205,-480);hr=(205,-480);dancing=False
            elif n=='t2':dancing=False;hl=(-90,-330+25*sin(t*30));hr=(90,-330+25*sin(t*30+1));tilt=.06*sin(t*20)
            elif n=='t3':dancing=False;hr=(200,-260+120*bp);hl=(-165,-150);look=(.4,.2)
            else:
                dancing=False;k=bump(t,ss,.45);hr=(lerp(60,260,1-k),lerp(-330,-430,1-k));hl=(-165,-150);look=(.8,-.6);happy=True
        elif ln==3:happy=True
        if n=='t4' and ln==1:
            a,bb=TB['urso'];
            if a<=t<bb+1.2:
                x,y,_,_=urso_pos(min(t,bb));up_=1.0 if t<bb else 1-ease((t-bb)/1.2)
                if t<bb:xp,yp=x+150,y+30;fly=1;wing=sin(t*12);pk=True
                else:
                    xp,yp=lerp(PRAT[0]+150,1150,ease((t-bb)/1.2)),lerp(PRAT[1]+30,905,ease((t-bb)/1.2));fly=1;wing=sin(t*12)
            if t<a+.3:
                e=ease((t-a+.3)/.3) if t>a else 0
    elif n=='po':
        dancing=False;S=[x for x in SYL[(n,0)]][:4]
        if ln==0:
            k=sum(1 for x in S if t>=x)-1;tg=[CESTO,GAR,CAIXA,PRAT][max(0,k)]
            look=(.8 if tg[0]>xn else -.8,-.2 if tg is PRAT else .3);hr=(205,-480) if tg[0]>xn else (165,-150);hl=(-205,-480) if tg[0]<xn else (-165,-150)
        else:hl=(-205,-480);hr=(205,-480);happy=lu>.4
    elif n=='fim':
        dancing=u>5.6;hr=(190,-420+40*sin(t*9));happy=u>5.6;mo=f;po=g
    if not dancing and n!='intro':
        if n[0]!='t' or ln!=2 or n=='t3' or n=='t4':pass
    yb=18*up if dancing else 0
    nino(c,xn,yn-yb,1.0,t,'sing' if mo else 'smile',op=mo,hl=hl,hr=hr,happy=happy,tilt=tilt,look=look)
    pipa(c,xp,yp-(14*abs(cos(b)) if dancing else 0),.88,t,-1,op=po,wing=wing,happy=happy,fly=fly,look=look)
    return xp,yp,pk
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR
    ln=min(len(L[n][0])-1 if n in L else 0,int(u/L2));lu=(u-ln*L2)/L2
    f=fal('nino',t);g=fal('pipa',t);c.save()
    # câmera
    if n=='intro':cam(c,lerp(1.25,1.0,ease((u-2.0)/1.8)),lerp(800,960,ease((u-2.0)/1.8)),600)
    elif n[0]=='r' and ln==3:cam(c,lerp(1.0,1.1,ease(lu/.6)),960,600)
    elif n=='t1' and ln==1:cam(c,lerp(1.0,1.18,ease(lu)),lerp(900,560,ease(lu)),640)
    elif n=='t2' and ln==1:cam(c,lerp(1.0,1.15,ease(lu)),lerp(1000,1380,ease(lu)),640)
    elif n=='t3' and ln==2:cam(c,1.06,1200,560)
    elif n=='t4' and ln==1:cam(c,lerp(1.0,1.12,ease(lu)),lerp(1000,1300,ease(lu)),lerp(600,480,ease(lu)))
    elif n=='fim':cam(c,1.05,960,580)
    c.set_source_surface(bg());c.paint()
    # casas (fundo) e brinquedos guardados
    cesto_fundo(c,*CESTO);caixa_fundo(c,*CAIXA)
    bx,by,br,bst=bola_pos(t)
    if bst=='casa':bola(c,bx,by-6*bump(t,SYL[('t1',2)][:3] if n=='t1' else [],.3)*8,62,.3)
    for k in range(3):
        x,y,r,st,_=bloco_pos(k,t)
        if st=='casa':
            a,bb=bloco_t(k);sq=max(0,1-(t-bb-.18)/.25) if t>=bb+.18 else 0
            c.save();c.translate(x,y);c.scale(1+.15*sq,1-.15*sq);bloco(c,0,0,.62,k,(k-1)*.05);c.restore()
    cesto_frente(c,*CESTO);caixa_frente(c,*CAIXA)
    garagem(c,GAR[0],GAR[1],.9)
    cx_,cy_,cr,cst=carro_pos(t)
    if cst=='casa':
        sh=6*sin(t*40) if (n=='t2' and ln==2 and on(t,SYL[('t2',2)][:3],.45)) else 0
        carrinho(c,cx_+sh,cy_,.8,t*20 if sh else 0)
    if n=='t2' and ln==3 or t>=S0['t2'][0]+7.6*BAR:garagem_porta(c,GAR[0],GAR[1],.9,min(1,max(0,(t-(S0['t2'][0]+6.6*BAR))/(1.0*BAR)))*.55)
    ux,uy,ur,ust=urso_pos(t)
    if ust=='casa':ursinho(c,ux,uy,.62,t,happy=(n=='t4' and ln>=2) or n in('po','r3','fim'))
    # personagens
    xp,yp,pk=personagens(c,t,n,ln,lu,op,f,g,u)
    # brinquedos no chão (frente) e voando
    if bst!='casa':bola(c,bx,by,58 if bst=='chao' else 60,br)
    if cst!='casa':carrinho(c,cx_,cy_,.8,cr)
    if cst=='voa':linhas_vel(c,t,cx_,cy_-60)
    for k in range(3):
        x,y,r,st,_=bloco_pos(k,t)
        if st!='casa':bloco(c,x,y+40 if st=='chao' else y,.62,k,r)
    if ust!='casa':ursinho(c,ux,uy,.6,t,rot=ur,happy=ust=='voa')
    # efeitos por parte
    if n[0]=='t':
        S=SYL[(n,ln)];sm=SOM[n]
        if ln==2:
            for j,p in enumerate(S[:3]):som(c,*SOMPOS[j],sm,pop(t,p)*(1 if t<p+1.6 or lu>.85 else 0),130*SOMK)
            if n=='t2':linhas_vel(c,t,GAR[0]-40,GAR[1]-60,.8)
            if n=='t4':coracoes(c,t,S[:3],1000,520,PRAT[0],PRAT[1]-120)
        if ln==3:
            icones(c,t,n)
            if lu>.75:sparks(c,t,{'t1':CESTO,'t2':GAR,'t3':CAIXA,'t4':PRAT}[n][0],{'t1':CESTO,'t2':GAR,'t3':CAIXA,'t4':PRAT}[n][1]-140,120,6,30)
    if n=='po':
        S=SYL[(n,0)][:4]
        for j,(p,(x,y)) in enumerate(zip(S,(CESTO,GAR,CAIXA,PRAT))):
            k=pop(t,p)
            if k>.02:numero(c,x,y-(330 if j<3 else 260),j+1,150,min(1.2,k))
        if ln==1:
            for j in range(6):star(c,200+300*j,180+40*sin(t*3+j),40*(.6+.4*sin(t*5+j)),1,'#FFE27A')
    if n[0]=='r':
        if ln==1:notes(c,t,960,420)
        if ln==3 or n=='r3':
            for j in range(7):sparks(c,t+j*.3,160+270*j,300+180*(j%2),60,4,28)
    if n=='fim':
        dk=ease((u-7.0)/1.8)
        if dk>0:c.restore();c.save();c.rectangle(0,0,W,H);fill(c,(1,.93,.7,dk))
    c.restore()
    if NOCAP:return
    if n in L:cap(c,t)
    tx=talking(t)
    if tx and not NOCAP and False:pass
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

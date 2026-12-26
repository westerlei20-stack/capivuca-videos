import sys,subprocess,os
from art import *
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


BG_F={'b':bg_banheira}
def bg(name):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);BG_F[name](c);BG[name]=s
    return BG[name]
def bolhas(c,t,n=10,a=.7,x0=300,x1=1600,seed=3):
    r=random.Random(seed)
    for k in range(n):
        ph=r.uniform(0,1);x=r.uniform(x0,x1);e=(t*.22+ph)%1;bubble(c,x+30*sin(t*2+k),560-520*e,16+10*(k%3),a*sin(e*pi))
def gotas(c,t,x,y,on=1):
    if on<=0:return
    for k in range(7):
        e=(t*1.4+k/7)%1;dx=(k-3)*70*e;gota(c,x+dx,y-260*e*(1-e)*4+60*e,10+3*(k%3),.85*(1-e)*on)
def nabanheira(c,t,op=0,sk=1,splash=0,happy=False,foam=1,esp=None,duck_op=0,pipa_op=0,wing=0,clean=0):
    b=t/B*pi;sw=sin(b);up=abs(sin(b))*splash
    nino(c,840,735+20*abs(sw)*.3,1.0,t,'sing' if op else 'smile',op=op,legs=False,happy=happy,tilt=sw*.05,
         hl=(-170,-330-120*up),hr=(170,-330-120*abs(cos(b))*splash) if esp is None else esp)
    if foam>0.02:
        for k,(a,bb,r) in enumerate(((-70,-520,46),(0,-560,58),(70,-520,46),(-30,-600,40),(40,-610,36),(5,-650,30))):
            rr_=r*foam*(1+.05*sin(t*3+k));y0=735+bb-(foam-1)*40;ell(c,840+a*(.7+.3*foam),y0,rr_,rr_*.85,'#FFFFFF');ell(c,840+a*(.7+.3*foam)-rr_*.3,y0-rr_*.3,rr_*.35,rr_*.25,(.75,.9,1,.55))
    pipa(c,1430,545,.82,t,-1,op=pipa_op,wing=wing,happy=happy)
    banheira_frente(c)
    patinho(c,620+40*sin(t*.9),560+8*sin(t*2.3),.8,t,op=duck_op,rot=.08*sin(t*2))
    espuma_borda(c,t,1)
    gotas(c,t,840,430,splash)
    if clean>0:sparks(c,t,840,450,260,7,48)
NOCAP=False
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR;ln=min(3,int(u/L2));lu=(u-ln*L2)/L2
    b=t/B*pi;sw=sin(b);bob=abs(sin(b))*.4;f=fal('nino',t);g=fal('pipa',t);c.save()
    if n=='intro':
        cam(c,lerp(1.25,1.0,ease(u/3)),960,560);c.set_source_surface(bg('b'));c.paint()
        banheira_frente(c,ease(u/3));espuma_borda(c,t,ease(u/3.5));bolhas(c,t,8,ease(u/2))
        nino(c,1330,905,.92,t,'sing' if f else 'smile',op=f,hl=(-170,-160),hr=(190,-420) if u<2 else (165,-150),look=(-.6,0))
        pipa(c,1790,905,.82,t,-1,op=g,wing=.8 if u>2 else 0,happy=u>2.6)
    elif n[0]=='r':
        k=int(n[1]);cam(c,1.05+.05*ease((u%L2)/1.5),960,560);c.set_source_surface(bg('b'));c.paint()
        tchi=ln in(0,3) and lu>.45
        nabanheira(c,t,op=op,splash=1 if tchi else .35,happy=(k==3 and ln==3) or tchi,foam=1 if k<3 else 1-ease(u/(4*BAR)),
                   esp=(150+50*sin(b*2),-380,) if ln==2 else None,wing=.6+.3*sw,clean=(ln==2 and k>1) or k==3)
        if ln==2:esponja(c,840+150+50*sin(b*2),735-380-20,1.1,.3*sin(b*2))
        bolhas(c,t,12)
    elif n=='v1':
        cam(c,1.05,960,560);c.set_source_surface(bg('b'));c.paint()
        if ln==0:
            banheira_frente(c);espuma_borda(c,t);bolhas(c,t,6)
            nino(c,1560,905,1.0,t,'smile',happy=lu>.5,hl=(-170,-330),hr=(170,-330-60*abs(sw)),look=(-.4,0))
            for q in range(2):
                e=ease((lu-.2-q*.3)/.35)
                if 0<e<1:ell(c,lerp(1700,1950,e),lerp(620,900,e)-260*sin(e*pi),40,26,['#FF6B6B','#6BB6FF'][q])
            rrf(c,1780,760,150,140,20,'#C9A06A');rrf(c,1780,760,150,26,12,'#B5884F')
        elif ln==1:
            banheira_frente(c);espuma_borda(c,t);bolhas(c,t,6)
            e=ease(lu/.7);x=lerp(1850,700,e);y=lerp(420,520,e)-120*sin(e*pi)
            pipa(c,x,y+300,.9,t,-1,op=op,fly=1,wing=sin(t*12))
            patinho(c,x-110,y+260,.8,t) if e<1 else patinho(c,700,540,.8,t,rot=.1*sin(t*3))
            nino(c,1720,905,1.0,t,'smile',hl=(-170,-160),hr=(165,-160),look=(-.7,-.2))
        elif ln==2:
            e=ease(lu/.8);x=lerp(1500,840,e);y=lerp(905,735,e)-140*sin(e*pi)
            nino(c,x,y,1.0,t,'smile',legs=e<.6,hl=(-190,-360),hr=(190,-360),look=(-.4,.3))
            banheira_frente(c);patinho(c,620+40*sin(t*.9),560,.8,t);espuma_borda(c,t);gotas(c,t,840,520,1 if e>.95 and lu<.95 else 0)
            pipa(c,1430,545,.82,t,-1,op=op)
        else:
            nabanheira(c,t,op=0,foam=lerp(1,2.2,ease(lu/.7)),happy=lu>.5,pipa_op=op,wing=.7)
            sparks(c,t,840,200,200,6,40)
    elif n=='v2':
        cam(c,1.1,960,560);c.set_source_surface(bg('b'));c.paint()
        if ln==0:
            nabanheira(c,t,op=0,pipa_op=op,esp=(165,-560) if lu<.5 else (165,-150))
            if lu<.5:esponja(c,840+150,735-560,1.0,.5*sin(b*2))
            else:
                ell(c,1180,560,70,42,'#C68A52',.3);esponja(c,1180+30*sin(b*2),510,.9,.2)
        elif ln==1:
            nabanheira(c,t,op=0,pipa_op=op,happy=False)
            ell(c,1180,560,70,42,'#C68A52',.3);fedor(c,1150,500,t,ease(lu/.3))
            if lu>.4:
                c.select_font_face('Poppins',0,1);c.set_font_size(90);c.move_to(1250,300);c.text_path('Eca!');c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(18);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
        elif ln==2:
            c.restore();c.save();c.set_source_surface(bg('b'));cam(c,1.0,960,540);c.paint()
            c.rectangle(0,0,W,H);fill(c,(.55,.85,1,.6))
            for q in range(3):
                e=back((lu-.25-q*.2)/.15)
                if e>.02:
                    c.select_font_face('Poppins',0,1);c.set_font_size(130*e);tx='QUÁ!';w=c.text_extents(tx)[4];x=[420,960,1500][q]
                    c.move_to(x-w/2,250);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(24*e);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
            qq=1 if (lu>.25 and (lu-.25)%.2<.1) else 0
            patinho(c,960,700+15*sin(t*3),3.2,t,op=qq,rot=.06*sin(t*2));bolhas(c,t,14,.8,100,1800,5)
        else:
            nabanheira(c,t,op=op,happy=True,foam=1-ease(lu/.5),clean=1,splash=.3)
    else:
        cam(c,1.05,960,560);c.set_source_surface(bg('b'));c.paint()
        talk=u<5.5;nabanheira(c,t,op=f,pipa_op=g,happy=not talk,foam=0,clean=1,wing=sin(t*8) if talk else 0,esp=(170,-470+40*sin(t*8)) if talk else None)
        bolhas(c,t,14)
        dk=ease((u-6.6)/1.8)
        if dk>0:c.restore();c.save();c.rectangle(0,0,W,H);fill(c,(.55,.85,1,dk))
    c.restore()
    if NOCAP:return
    if n in L:cap(c,t)
    tx=talking(t)
    if tx:
        c.select_font_face('Poppins',0,1);c.set_font_size(62);w=c.text_extents(tx)[4];rrf(c,(W-w)/2-46,952,w+92,100,50,(.12,.12,.35,.82));c.move_to((W-w)/2,1022);c.set_source_rgba(1,1,1,1);c.show_text(tx)
    r=None
    for T1 in(2*BAR,10*BAR,18*BAR,26*BAR,34*BAR,42*BAR):
        if abs(t-T1)<.3:r=abs(t-T1)/.3
    if t<.4:r=t/.4
    if r is not None and r<1:
        c.rectangle(0,0,W,H);c.new_sub_path();c.arc(960,560,max(.1,1150*ease(r)),0,2*pi);c.set_fill_rule(1);fill(c,'#6FD3E8');c.set_fill_rule(0)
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

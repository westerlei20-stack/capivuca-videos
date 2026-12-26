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

def estrelas(c,t,n=14,seed=2,a=1):
    r=random.Random(seed)
    for _ in range(n):
        x,y,ph=r.uniform(40,1880),r.uniform(30,500),r.uniform(0,9);star(c,x,y+8*sin(t*.7+ph),r.uniform(10,22)*(.6+.4*sin(t*2+ph)),a*.9,'#FFF3B0')
def bg_n():return bg('n')
BG_F={'n':bg_noite}
def bg(name):
    if name not in BG:
        s=ca.ImageSurface(ca.FORMAT_RGB24,W,H);c=ca.Context(s);(BG_F.get(name) or {'q':bg_quarto}[name])(c);BG[name]=s
    return BG[name]
def nacama(c,t,sl=0,fe=0,wave=0,op_n=0,op_p=0):
    """Nino e Pipa deitados na cama, debaixo do cobertor"""
    w=sin(t*9)
    pipa(c,640,830,.72,t,1,op=op_p,sleepy=max(sl,fe),happy=fe>.9,tilt=.15)
    nino(c,300,850,.8,t,'sing' if op_n else 'smile',op=op_n,legs=False,sleepy=sl if fe<.9 else 0,happy=fe>.9,tilt=.18,hl=(-160,-150),hr=(180,-470+40*w) if wave else (165,-150))
    cobertor(c)
NOCAP=False
def frame(c,t):
    n=next(k for k,(a,b) in S0.items() if a<=t<b or k=='fim');a0,b0=S0[n];u=t-a0;op=sing(t);L2=2*BAR;ln=min(3,int(u/L2));lu=(u-ln*L2)/L2
    sw=sin(t/B*pi/2);bob=abs(sin(t/B*pi))*.4;f=fal('nino',t);g=fal('pipa',t);c.save()
    if n=='intro':
        cam(c,lerp(1.3,1.05,ease(u/4)),lerp(1300,1150,ease(u/4)),560);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62,t)
        pipa(c,1560,905,1.05,t,-1,op=g if u<2.2 else 0,sleepy=.55 if u<2.2 else .3,tilt=-.12+.05*sw,wb=(150,-330) if u<2.2 else None)
        nino(c,1100,905,1.0,t,'sing' if f else 'smile',op=f,hl=(-165,-160),hr=(190,-400) if u>2.4 else (165,-150),look=(.6,0),tilt=sw*.03)
        estrelas(c,t,8,7,ease(u/2))
    elif n[0]=='r':
        k=int(n[1])
        if k<3:
            cam(c,1.04+.05*ease(u%L2/1.5),1150,560);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62,t)
            sl=(.25,.3,.7,.55)[ln]
            nino(c,860+sw*30,905-bob*20,1.0,t,'smile',sleepy=sl,happy=ln==3 and lu>.4,tilt=sw*.06,hl=(-170,-330+20*sw),hr=(170,-330-20*sw),look=(sw*.4,0))
            pipa(c,1640+sw*30,905-bob*20,1.05,t,-1,op=op,sleepy=sl,happy=ln==3 and lu>.4,tilt=sw*.06,wing=.5+.2*sw)
            estrelas(c,t,10+4*k,k)
            if ln==2:
                for q in range(3):
                    e=((t*.5+q/3)%1);c.select_font_face('Poppins',0,1);c.set_font_size(70+40*e);c.move_to(1250+q*40+60*e,560-280*e);c.set_source_rgba(1,1,1,.8*sin(e*pi));c.show_text('z')
        else:
            cam(c,1.0+.25*ease(u/(8*BAR)),520,620);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62,t)
            fe=ease((u-6*BAR)/BAR);nacama(c,t,sl=.45+.35*ease(u/(6*BAR)),fe=fe,op_p=op*(1-fe))
            estrelas(c,t,16,9)
            for q in range(3):
                e=((t*.45+q/3)%1);c.select_font_face('Poppins',0,1);c.set_font_size(60+40*e);c.move_to(560+q*30+70*e,440-260*e);c.set_source_rgba(1,1,1,.85*sin(e*pi)*fe);c.show_text('z')
    elif n=='v1':
        cam(c,1.08,1150,580);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62,t)
        if ln==0:
            yw=abs(sin(min(1,lu*1.6)*pi))
            pipa(c,1620,905,1.15,t,-1,op=max(op,yw*.9),sleepy=.6,tilt=-.1-.1*yw,wb=(150,-320))
            nino(c,820,905,1.0,t,'smile',look=(.8,0),sleepy=.2,hl=(-165,-160),hr=(165,-160))
            for q in range(3):
                e=((t*.5+q/3)%1);c.select_font_face('Poppins',0,1);c.set_font_size(60+40*e);c.move_to(1600+q*40+60*e,450-250*e);c.set_source_rgba(1,1,1,.8*sin(e*pi));c.show_text('z')
        elif ln==1:
            rrf(c,1380,760,300,170,24,'#FFB84A');rrf(c,1380,760,300,40,20,'#FF9A3A');star(c,1530,860,30,1,'#FFFFFF')
            e=ease((lu-.2)/.5);cx=lerp(1080,1530,e);cy=lerp(760,760-220*sin(e*pi),e) if e<1 else 800
            nino(c,1060,905,1.05,t,'smile',hl=(-165,-160),hr=(cx-1060,cy-905-40) if e<.95 else (200,-300),look=(.8,0),sleepy=.25)
            if lu<.85:carrinho(c,cx,cy,1.0,t*3*(1-e))
            pipa(c,1750,905,.95,t,-1,op=op,sleepy=.35)
        elif ln==2:
            w=sin(t/B*pi*2)
            nino(c,820,905,1.05,t,'smile',br=(-20+w*20,-330,-.1),look=(.5,0),foamk=1)
            pipa(c,1640,905,1.05,t,-1,op=op,br=(150+w*15,-330,3.0),foamk=.8)
            for k in range(8):bubble(c,700+k*160+30*sin(t+k),700-((t*90+k*90)%600),18+6*(k%3),.7)
        else:
            nino(c,820,905-bob*20,1.05,t,'smile',happy=True,hl=(-200,-420),hr=(200,-420),tilt=sw*.05)
            pipa(c,1640,905-bob*20,1.05,t,-1,op=op,happy=True,wing=1.1,tilt=sw*.05)
            sparks(c,t,820,600,260,7,50);sparks(c,t,1640,600,240,6,46)
    elif n=='v2':
        if ln==0:
            cam(c,lerp(1.2,1.9,ease(lu)),1440,360);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62+6*sin(t*2),t)
            nino(c,1050,905,1.0,t,'smile',look=(.6,-.8),hl=(-165,-160),hr=(170,-420))
        elif ln==1:
            c.rectangle(0,0,W,H);fill(c,lg(0,1080,'#16224F','#3A4C93'));estrelas(c,t,30,3,.6)
            for q in range(3):
                e=back((lu-.08-q*.22)/.18);x=480+q*480
                if e>.02:
                    star(c,x,430,150*e,1,'#FFE27A');ell(c,x,430,70*e,70*e,(1,1,1,.0))
                    c.select_font_face('Poppins',0,1);c.set_font_size(150*e);tx=str(q+1);w=c.text_extents(tx)[4];c.move_to(x-w/2,700);c.text_path(tx);c.set_line_join(1);c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(24*e);c.stroke_preserve();c.set_source_rgba(*h('#FFD84A'));c.fill()
        else:
            cam(c,1.12,520,600);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62,t)
            nacama(c,t,sl=.3,op_p=op)
            if ln==3:
                for q in range(5):
                    e=((t*.35+q/5)%1);coracao(c,480+q*60+40*sin(t+q),620-330*e,28*sin(e*pi),'#FF6B88',.9)
            estrelas(c,t,12,5)
    else:
        z=1.15-.1*ease(u/3);cam(c,z,560,600);c.set_source_surface(bg_n());c.paint();lua(c,1330,290,62,t)
        talk=u>.5 and u<6;nacama(c,t,sl=0 if talk else .9,fe=ease((u-7.6)/1.2),wave=talk,op_n=f,op_p=g)
        estrelas(c,t,18,11)
        dk=ease((u-8)/2);c.restore();c.save()
        if dk>0:c.rectangle(0,0,W,H);fill(c,(.03,.04,.15,.85*dk))
    c.restore()
    if NOCAP:return
    if n in L:cap(c,t)
    tx=talking(t)
    if tx:
        c.select_font_face('Poppins',0,1);c.set_font_size(62);w=c.text_extents(tx)[4];rrf(c,(W-w)/2-46,952,w+92,100,50,(.12,.12,.35,.82));c.move_to((W-w)/2,1022);c.set_source_rgba(1,1,1,1);c.show_text(tx)
    r=None
    for T1 in(2*BAR,10*BAR,18*BAR,26*BAR,34*BAR,42*BAR):
        if abs(t-T1)<.35:r=abs(t-T1)/.35
    if t<.4:r=t/.4
    if r is not None and r<1:
        c.rectangle(0,0,W,H);c.new_sub_path();c.arc(960,560,max(.1,1150*ease(r)),0,2*pi);c.set_fill_rule(1);fill(c,'#1B2A5E');c.set_fill_rule(0)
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

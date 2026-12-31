import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,lfilter,resample_poly,fftconvolve
from song import *
SR=48000;N=int(TOTAL*SR)+SR
rng=np.random.default_rng(5)
def hz(m):return 440*2**((m-69)/12)
bus={k:np.zeros((N,2)) for k in("uke","bass","box","pad","fx","drum")}
def put(b,t,y,pan=0,g=1):
    p=int(t*SR)
    if p<0: y=y[-p:];p=0
    y=y[:N-p];bus[b][p:p+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4);bus[b][p:p+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
C1={}
def pluck(m,d=1.4):
    if m in C1:return C1[m]
    f=hz(m);P=SR/f;n=int(P);x=np.zeros(int(d*SR));e=rng.uniform(-1,1,n);e=np.convolve(e,np.ones(9)/9,'same');x[:n]=e-e.mean()
    fr=P-.5-int(P-.5);L_=int(P-.5);a=np.zeros(L_+3);a[0]=1;g=.992
    a[L_]-=g*.5*(1-fr);a[L_+1]-=g*.5;a[L_+2]-=g*.5*fr
    y=lfilter([1],a,x);y=y/np.abs(y).max()*np.exp(-np.arange(len(y))/SR*2.2);y[-500:]*=np.linspace(1,0,500);C1[m]=y;return y
def box(m,d=1.6):
    t=np.arange(int(d*SR))/SR;f=hz(m)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*3)+.25*np.sin(2*np.pi*f*4.2*t)*np.exp(-t*12)+.08*np.sin(2*np.pi*f*7.1*t)*np.exp(-t*25))*.5
def bass(m,d):
    t=np.arange(int(d*SR))/SR;f=hz(m);y=np.sin(2*np.pi*f*t)+.2*np.sin(4*np.pi*f*t)
    return y*np.minimum(1,t/.02)*np.exp(-t*1.2)*np.minimum(1,(d-t)/.05)
def pad(ms,d):
    t=np.arange(int(d*SR))/SR;y=sum(np.sin(2*np.pi*hz(m)*t*(1+k*.0015))+.3*np.sin(4*np.pi*hz(m)*t) for k,m in enumerate(ms))
    e=np.minimum(1,t/.6)*np.minimum(1,(d-t)/.6);return y*e/len(ms)
def kick():
    tt=np.arange(int(.25*SR))/SR;return np.sin(2*np.pi*(50+90*np.exp(-tt*30))*tt)*np.exp(-tt*14)
def clap():
    tt=np.arange(int(.2*SR))/SR;x=rng.normal(size=len(tt));x=sosfilt(butter(2,[900,4000],'band',fs=SR,output='sos'),x);return x*np.exp(-tt*22)*1.5
def shk():
    tt=np.arange(int(.08*SR))/SR;x=rng.normal(size=len(tt));x=sosfilt(butter(2,5000,'high',fs=SR,output='sos'),x);return x*np.exp(-tt*50)
CH={"F":[57,60,65,69],"Bb":[58,62,65,70],"C":[55,60,64,67],"Dm":[57,62,65,69],"Gm":[55,62,67,70]}
RT={"F":41,"Bb":34,"C":36,"Dm":38,"Gm":43}
bars=[]
for n,b,l in SECT:
    c=" ".join(L[n][2]).split() if n in L else {"intro":"F C","fim":"Bb C F F"}[n].split()
    bars+=[(n,x) for x in c]
assert len(bars)==NB
PO0=S0po=[b for n,b,l in SECT if n=='po'][0]
for i,(n,c) in enumerate(bars):
    t=i*BAR;last=i>=NB-2
    if c=='X':
        put("fx",t,box(96,1.2),0,.25);put("fx",t+.05,box(103,1.0),.2,.15)   # "plim" da estátua
        continue
    put("pad",t,pad(CH[c][:3],BAR+.6),0,.16 if not last else .2)
    if last:
        if i==NB-1:
            for k,m in enumerate(CH["F"]):put("uke",t+k*.06,pluck(m,2.5),-.25,.4)
        put("bass",t,bass(RT[c],BAR),0,.45);continue
    ms=CH[c];slow=n=='po' and i<PO0+4;fast=n=='po' and i>=PO0+4
    if slow:
        for e in (0,4):
            for j,m in enumerate(ms[1:]):put("uke",t+e*E8+j*.05,pluck(m,1.4),-.3,.22)
        put("bass",t,bass(RT[c],BAR*.95),0,.4);continue
    for e in ((1,3,5,7) if not fast else range(8)):
        for j,m in enumerate(ms[1:]):put("uke",t+e*E8+j*.012+rng.normal()*.003,pluck(m,.4),-.3,.2 if not fast else .15)
    for e in (0,4):put("box",t+e*E8,box(ms[0]+12,.5),-.5,.12)
    if n!='intro':
        for q in range(4):
            put("drum",t+q*B,kick() if q%2==0 else clap(),0,.55 if q%2==0 else .3)
            put("drum",t+q*B+E8,shk(),.3,.12)
            if fast:put("drum",t+q*B+E8/2,shk(),-.3,.1);put("drum",t+q*B+1.5*E8,shk(),-.3,.1)
    put("bass",t,bass(RT[c],BAR*.95),0,.45)
for n,i,t0,g in lines():
    if n[0]=='r':
        for tx,sy in g:
            for s,t,d,m in sy:put("box",t,box(m+12),.35,.16)
# caixinha de musica na intro e no fim
for k,m in enumerate((77,81,84,89,84,81,84,89)):put("box",k*E8*2,box(m),.3,.35)
for k,m in enumerate((89,84,81,77,72,77)):put("box",66*BAR+k*E8*2,box(m,2.2),.3,.3)
# efeitos dos sons dos brinquedos (pum, vrum, toc, muá)
def ding(m=88,d=.5):return box(m,d)*1.4
def plah(d=.18):
    tt=np.arange(int(d*SR))/SR;x=rng.normal(size=len(tt));x=sosfilt(butter(2,[1200,5000],'band',fs=SR,output='sos'),x);return x*np.exp(-tt*30)*1.2
def tum(d=.35):
    tt=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(90+60*np.exp(-tt*25))*tt)*np.exp(-tt*10)*1.1
def pah(d=.3):
    tt=np.arange(int(d*SR))/SR;x=np.sin(2*np.pi*(60+80*np.exp(-tt*30))*tt)*np.exp(-tt*12);n=rng.normal(size=len(tt))*np.exp(-tt*40)*.3;return (x+n)*1.1
for n,i,t0,g in lines():
    if n[0]=='v' and i==3:
        for j,(tx,sy) in enumerate(g[:6]):
            t=sy[0][1]+.01
            if n=='v1':put("fx",t,ding(84 if j<3 else 79),rng.uniform(-.4,.4),.7)
            else:put("fx",t,{'v2':plah,'v3':tum,'v4':pah}[n](),rng.uniform(-.3,.3),.9)
    if n in('v2','v4') and i==2:
        for s_,t,d,m in g[0][1][1:]:put("fx",t+.01,plah() if n=='v2' else pah(),0,.5)
# brilhinhos de estrela
for s0 in range(2,66,8):
    for k in range(3):put("fx",s0*BAR+3*B+k*.12,box(96+k*3,.8),rng.uniform(-.7,.7),.06)
def up(f):
    x,r=sf.read(f);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,480,r//100);return np.pad(x,(0,max(0,N-len(x))))[:N]
def hp(x,f=130):return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
le,co,fa=hp(up("solo.wav")),hp(up("harm.wav")),hp(up("fala2.wav"))
def comp(x,th=.12,r=.4):
    e=np.sqrt(sosfilt(butter(1,12,'low',fs=SR,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(-r),1)
nrm=lambda x:x/np.sqrt(np.mean(x[np.abs(x)>.01]**2))*.1
le=comp(nrm(le));co=comp(nrm(co))
voc=np.stack([le,le],1)*1.85
dl=int(.017*SR);voc[:,0]+=co*.3;voc[dl:,1]+=co[:-dl]*.3
voc+=np.stack([fa,fa],1)*.9
ir=rng.normal(size=(int(1.4*SR),2))*np.exp(-np.arange(int(1.4*SR))/SR*4.5)[:,None];ir=sosfilt(butter(2,[300,6000],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
send=voc*.28+bus["box"]*.35+bus["uke"]*.15+bus["fx"]*.5
rev=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
env=np.sqrt(sosfilt(butter(1,5,'low',fs=SR,output='sos'),voc.mean(1)**2).clip(0));duck=1-.2*np.clip(env/.12,0,1)
inst=sum(bus.values())*.62*duck[:,None]
mix=inst+voc+rev;mix=np.tanh(mix*1.05)
mix=mix[:int(TOTAL*SR)];f=int(1.2*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
sf.write("mix0.wav",mix/np.abs(mix).max()*.9,SR)
print("voz/inst dB",20*np.log10(np.sqrt((voc**2).mean())/np.sqrt((inst**2).mean())))
subprocess.run("ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 mix.wav",shell=True,check=True)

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
CH={"A":[57,61,64,69],"D":[57,62,66,69],"E":[56,59,64,68],"Fsm":[57,61,66,69],"Bm":[59,62,66,71]}
RT={"A":45,"D":38,"E":40,"Fsm":42,"Bm":35}
def steel(m,d=.9):
    t=np.arange(int(d*SR))/SR;f=hz(m)
    return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2*t)*np.exp(-t*3)+.25*np.sin(2*np.pi*f*3.02*t)*np.exp(-t*6))*np.exp(-t*3.2)*np.minimum(1,t/.004)*.45
def bongo(m=62,d=.18):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*hz(m)*(1+.15*np.exp(-t*40))*t)*np.exp(-t*22)
def mari(m,d=.6):
    t=np.arange(int(d*SR))/SR;f=hz(m)
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*20))*np.exp(-t*7)*np.minimum(1,t/.002)*.5
def pingo(m=90,d=.12):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*hz(m)*(1-.25*t/d)*t)*np.exp(-t*45)
def chuvam(d):
    x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,[1500,9000],'band',fs=SR,output='sos'),x)*.18
    e=np.minimum(1,np.arange(len(x))/SR/.8);e=e*np.minimum(1,(len(x)-np.arange(len(x)))/SR/.8);return x*e
def piu():
    t=np.arange(int(.18*SR))/SR;f=2800+900*np.sin(t*60);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)*np.minimum(1,t/.01)
def trovaozinho(d=.9):
    t=np.arange(int(d*SR))/SR;x=sosfilt(butter(2,120,'low',fs=SR,output='sos'),rng.normal(size=len(t)))*6
    return (x+np.sin(2*np.pi*55*t)*.8)*np.exp(-t*4)*np.minimum(1,t/.03)
def tchibum(d=.6):
    t=np.arange(int(d*SR))/SR;x=sosfilt(butter(2,[400,5000],'band',fs=SR,output='sos'),rng.normal(size=len(t)))
    return x*np.exp(-t*7)*np.minimum(1,t/.005)*.9+np.sin(2*np.pi*(90+200*np.exp(-t*20))*t)*np.exp(-t*10)*.5
def onda(d):
    x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,[200,2500],'band',fs=SR,output='sos'),x)
    t=np.arange(len(x))/SR;return x*(.35+.65*np.sin(np.pi*t/3.2)**2)*.25
bars=[]
for n,b,l in SECT:
    c=" ".join(L[n][2]).split() if n in L else {"intro":"A E","fim":"D E A A"}[n].split()
    bars+=[(n,x) for x in c]
assert len(bars)==NB
for i,(n,c) in enumerate(bars):
    t=i*BAR;last=i>=NB-2
    put("pad",t,pad(CH[c][:3],BAR+.6),0,.16 if not last else .2)
    if last:
        if i==NB-1:
            for k,m in enumerate(CH["A"]):put("uke",t+k*.06,pluck(m,2.5),-.25,.4)
        put("bass",t,bass(RT[c],BAR),0,.45);continue
    ms=CH[c]
    if n[0]=='v' or n=='ar':
        # versos: marimba em gotinhas (chuva), sobe e desce
        arp=[ms[0],ms[2],ms[1],ms[3],ms[2],ms[1],ms[3],ms[2]]
        for e in range(8):put("box",t+e*E8,mari(arp[e]+12),.25*(1 if e%2 else -1),.16)
        for e in (1,3,5,7):
            for j,m in enumerate(ms[1:]):put("uke",t+e*E8+j*.012+rng.normal()*.003,pluck(m,.3),-.3,.12)
    else:
        for e in (0,1.5,3,4,5.5,7):
            for j,m in enumerate(ms[1:]):put("uke",t+e*E8+j*.012+rng.normal()*.003,pluck(m,.4),-.3,.2)
        for e in (0,4):put("box",t+e*E8,box(ms[0]+12,.5),-.5,.12)
    if n!='intro':
        for q in range(4):
            put("drum",t+q*B,kick() if q%2==0 else clap(),0,.55 if q%2==0 else .3)
            put("drum",t+q*B+E8,shk(),.3,.12)
        for e,m in ((3,93),(6,88),(7,91)):put("drum",t+e*E8,pingo(m),-.4,.1)
    put("bass",t,bass(RT[c],BAR*.45),0,.45);put("bass",t+2*B,bass(RT[c]+7,BAR*.45),0,.38)
for n,i,t0,g in lines():
    if n[0]=='r':
        for tx,sy in g:
            for s_,t,d,m in sy:put("box",t,box(m+12,.6),.35,.12)
# caixinha de música na intro e no fim, e ondas do mar
for k,m in enumerate((69,73,76,81,76,73,76,81)):put("box",k*E8*2,box(m),.3,.35)
for k,m in enumerate((81,76,73,69,64,69)):put("box",66*BAR+k*E8*2,box(m,2.2),.3,.3)
# chuva de fundo: forte nos versos de chuva, some na ponte; passarinhos no fim
for nn,b0,l in SECT:
    g={'intro':.5,'v1':.2,'v2':1,'v4':.4,'r3':.15,'fim':0}.get(nn,.6)
    if nn=='ar':put("fx",b0*BAR,chuvam(2*BAR)*np.linspace(1,0,int(2*BAR*SR)),0,.5*.6)
    elif g>0:put("fx",b0*BAR,chuvam(l*BAR),0,.5*g)
for k in range(10):put("fx",66*BAR+.7*k+rng.uniform(0,.3),piu(),rng.uniform(-.7,.7),.12)
# efeitos: contagem (ding que sobe), roda (vuuush), brilha (plim), respostas (fanfarrinha)
def ding(m=88,d=.5):return box(m,d)*1.4
def vush(d=.5):
    tt=np.arange(int(d*SR))/SR;x=rng.normal(size=len(tt));y=np.zeros_like(x)
    for k in range(0,len(x),480):
        f=600+2400*(k/len(x));seg=x[k:k+480];y[k:k+480]=sosfilt(butter(2,[f*.7,f*1.3],'band',fs=SR,output='sos'),seg)
    return y*np.sin(np.pi*tt/d)*1.2
for n,i,t0,g in lines():
    if n[0]=='v' and i==3:
        S=[sy[0][1] for tx,sy in g]
        for j,t in enumerate(S):
            if n=='v1':put("fx",t,vush(.5),rng.uniform(-.5,.5),.55)
            elif n=='v2':put("fx",t+.01,pingo(96 if j%2==0 else 86,.25),rng.uniform(-.4,.4),.5)
            elif n=='v3':put("fx",t+.02,trovaozinho(),0,.45)
            else:put("fx",t+.03,tchibum(),rng.uniform(-.3,.3),.5)
    if n[0]=='v' and i==1:put("fx",g[-1][1][0][1],ding(93,.8),0,.3)
    if n=='ar' and i==2:
        t=g[-1][1][0][1]
        for k,m in enumerate((81,83,85,86,88,90)):put("fx",t-.6+k*.12,box(m,1.0),-.6+k*.24,.25)
    if n=='ar' and i==3:
        t=g[0][1][0][1]
        for k,m in enumerate((81,85,88,93)):put("fx",t+k*.08,box(m,.9),rng.uniform(-.4,.4),.3)
# brilhinhos
for s0 in range(2,66,8):
    if s0 in(10,18,34,42):continue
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

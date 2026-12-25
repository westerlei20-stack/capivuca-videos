BPM=104; B=60/BPM; E8=B/2; BAR=4*B
R=["na fazendinha|Na:-2:1 fa:-1:1 zen:0:2 di:2:2 nha:4:2; que alegria|que_a:6:2 le:8:2 gri:10:2 a:12:3",
"tem|tem:-1:1; bichinho|bi:0:2 chi:2:2 nho:4:2; pra|pra:6:2; cantar|can:8:2 tar:10:4",
"cada|ca:0:2 da:2:2; um|um:4:2; com|com:6:2; sua|su:8:2 a:10:1; voz|voz:11:4",
"vem|vem:0:2; comigo|co:2:1 mi:3:1 go:4:2; imitar|i:6:2 mi:8:2 tar:10:4"]
def bicho(l1,l2,som,s3,pr='ela'):
    s=s3.lower()
    return [l1,l2,
    f"{som}|{s3}:0:2; {som}|{s}:2:2; {som}|{s}:4:2; {pr}|{pr[0].replace('e','e')}:6:1 {pr[1:]}:7:1; diz|diz:8:2; assim|as:10:1 sim:11:4",
    f"agora|A:-1:1 go:0:1 ra:1:1; você|vo:2:2 cê:4:2; {som}|{s}:8:2; {som}|{s}:10:4"]
VACA=bicho("a vaquinha|A:-2:1 va:-1:1 qui:0:2 nha:2:2; malhada|ma:4:2 lha:6:2 da:8:4",
 "mora|mo:0:2 ra:2:2; lá|lá:4:2; no|no:6:2; curral|cur:8:2 ral:10:4","mu","Mu")
PORCO=bicho("o porquinho|O:-2:1 por:-1:1 qui:0:2 nho:2:2; rosado|ro:4:2 sa:6:2 do:8:4",
 "rola|ro:0:2 la:2:1; na|na:3:1; lama|la:4:2 ma:6:2; que legal|que:8:1 le:9:1 gal:10:4","óinc","Óinc","ele")
GALI=bicho("a galinha amarela|A:-2:1 ga:-1:1 li:0:2 nha_a:2:2 ma:4:2 re:6:2 la:8:4",
 "come|co:0:2 me:2:2; milho|mi:4:2 lho:6:2; no|no:8:2; chão|chão:10:4","có","Có")
OVE=bicho("a ovelhinha|A_o:-2:1 ve:-1:1 lhi:0:2 nha:2:2; fofinha|fo:4:2 fi:6:2 nha:8:4",
 "de|de:0:2; lã|lã:2:2; bem|bem:4:2; quentinha|quen:6:2 ti:8:2 nha:10:4","mé","Mé")
C,D,E,F,G,A,H,C5=60,62,64,65,67,69,71,72
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("-2=G 0=C5 2=A 4=G 6=E 8=G 10=A 12=G"),mk("-1=F 0=F 2=A 4=G 6=F 8=E 10=D"),mk("0=E 2=G 4=C5 6=A 8=G 10=F 11=E"),mk("0=D 2=E 3=F 4=G 6=A 8=H 10=C5")]
VM=[mk("-2=G 0=C5 2=A 4=G 6=E 8=G"),mk("0=F 2=F 3=A 6=G 8=E 10=D"),mk("0=G 2=G 4=G 6=E 7=F 8=G 10=A 11=G"),mk("-1=G 0=A 1=G 2=E 4=D 8=G 10=C5")]
RC=["C C","F G","C F","G C"];VC=["C C","F G","C C","G C"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("v2",18,8),("r2",26,8),("v3",34,8),("v4",42,8),("r3",50,8),("fim",58,4)]
NB=62;TOTAL=NB*BAR
L={k:(R,RM,RC) for k in("r1","r2","r3")};L.update(v1=(VACA,VM,VC),v2=(PORCO,VM,VC),v3=(GALI,VM,VC),v4=(OVE,VM,VC))
BICHO={'v1':'vaca','v2':'porco','v3':'galinha','v4':'ovelha'}
SOM={'v1':'MU!','v2':'ÓINC!','v3':'CÓ!','v4':'MÉ!'}
DISP={"r":["Na fazendinha, que alegria","Tem bichinho pra cantar","Cada um com sua voz","Vem comigo imitar!"],
"v1":["A vaquinha malhada","Mora lá no curral","Mu, mu, mu, ela diz assim","Agora você: mu, mu!"],
"v2":["O porquinho rosado","Rola na lama, que legal","Óinc, óinc, óinc, ele diz assim","Agora você: óinc, óinc!"],
"v3":["A galinha amarela","Come milho no chão","Có, có, có, ela diz assim","Agora você: có, có!"],
"v4":["A ovelhinha fofinha","De lã bem quentinha","Mé, mé, mé, ela diz assim","Agora você: mé, mé!"]}
def lines():
    for n,b0,_ in SECT:
        if n not in L: continue
        T,M,_c=L[n]
        for i,l in enumerate(T):
            t0=(b0+2*i)*BAR; g=[]
            for w in l.split(';'):
                tx,s=w.strip().split('|'); sy=[]
                for q in s.split():
                    a,p,d=q.rsplit(':',2);p=int(p);sy.append((a,t0+p*E8,float(d)*E8,M[i][p]))
                g.append((tx,sy))
            yield n,i,t0,g

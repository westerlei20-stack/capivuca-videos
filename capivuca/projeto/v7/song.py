BPM=100; B=60/BPM; E8=B/2; BAR=4*B
R=["um|Um:0:2; dois|dois:2:2; três|três:4:2; quatro|qua:6:1 tro:7:1; cinco|cin:8:2 co:10:4",
"conta|Con:0:2 ta:2:1; comigo|co:3:1 mi:4:1 go:5:2; vem|vem:8:2; também|tam:10:2 bém:12:3",
"cinco|Cin:0:2 co:2:2; dedinhos|de:4:2 di:6:2 nhos:8:2; na|na:10:1; mão|mão:11:4",
"bate|Ba:0:2 te:2:1; palminha|pal:3:2 mi:5:1 nha:6:2; muito|mui:8:2 to:10:1; bem|bem:11:4"]
V1=["um|Um:-1:1; solzinho|sol:0:2 zi:2:2 nho:4:2; lá|lá:6:2; no|no:8:2; céu|céu:10:4",
"duas|Du:0:2 as:2:1; borboletas|bor:3:1 bo:4:1 le:5:1 tas:6:2; no|no:8:2; ar|ar:10:4",
"três|Três:0:2; joaninhas|jo:2:1 a:3:1 ni:4:1 nhas:5:1; no|no:6:2; chão|chão:8:6",
"vamos|Va:-1:1 mos:0:1; contar|con:1:1 tar:2:2; um|um:4:2; dois|dois:6:2; três|três:8:5"]
V2=["quatro|Qua:0:2 tro:2:2; peixinhos|pei:4:1 xi:5:1 nhos:6:2; nadando|na:8:1 dan:9:1 do:10:4",
"cinco|Cin:0:2 co:2:2; passarinhos|pas:4:1 sa:5:1 ri:6:1 nhos:7:1; piu|piu:8:2; piu|piu:10:4",
"um|Um:0:2; dois|dois:2:2; três|três:4:2; quatro|qua:6:1 tro:7:1; cinco|cin:8:2 co:10:4",
"agora|A:-1:1 go:0:1 ra:1:1; conta|con:2:2 ta:4:2; você|vo:6:2 cê:8:6"]
C,D,E,F,G,A,H,C5=60,62,64,65,67,69,71,72
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("0=C 2=D 4=E 6=F 7=F 8=G 10=A"),mk("0=E 2=G 3=G 4=A 5=G 8=E 10=F 12=D"),mk("0=A 2=F 4=A 6=G 8=E 10=E 11=C"),mk("0=D 2=D 3=F 5=G 6=F 8=E 10=D 11=C")]
VM=[mk("-1=G 0=C5 2=A 4=G 6=E 8=F 10=A"),mk("0=H 2=A 3=G 4=A 5=G 6=D 8=E 10=C"),mk("0=E 2=A 3=A 4=G 5=G 6=E 8=F"),mk("-1=D 0=E 1=F 2=G 4=G 6=A 8=H")]
VM2=[mk("0=C5 2=A 4=G 5=A 6=G 8=F 9=E 10=F"),mk("0=H 2=A 4=G 5=A 6=G 7=D 8=E 10=C"),mk("0=C 2=D 4=E 6=F 7=F 8=G 10=A"),mk("-1=D 0=E 1=F 2=G 4=A 6=H 8=G")]
RC=["C G","C G","F C","G C"];VC=["C F","G C","Am F","G G"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("r2",18,8),("v2",26,8),("r3",34,8),("fim",42,4)]
NB=46;TOTAL=NB*BAR
L={k:(R,RM,RC) for k in("r1","r2","r3")};L.update(v1=(V1,VM,VC),v2=(V2,VM2,VC))
DISP={"r":["Um, dois, três, quatro, cinco!","Conta comigo, vem também!","Cinco dedinhos na mão","Bate palminha, muito bem!"],
"v1":["Um solzinho lá no céu","Duas borboletas no ar","Três joaninhas no chão","Vamos contar, um, dois, três!"],
"v2":["Quatro peixinhos nadando","Cinco passarinhos, piu, piu!","Um, dois, três, quatro, cinco","Agora conta você!"]}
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

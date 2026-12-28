BPM=100; B=60/BPM; E8=B/2; BAR=4*B
R=["bom dia bom dia o|Bom:-2:1 di:-1:1 a:0:2 bom:2:1 di:3:1 a_o:4:2; sol acordou|sol:6:2 a:8:1 cor:9:1 dou:10:4",
"pula da cama o|Pu:-2:2 la:0:2 da:2:2 ca:4:2 ma_o:6:2; dia chegou|di:8:1 a:9:1 che:10:1 gou:11:4",
"tem tanta coisa|Tem:0:2 tan:2:1 ta:3:1 coi:4:2 sa:6:2; pra fazer|pra:8:1 fa:9:1 zer:10:4",
"bom dia bom dia|Bom:0:1 di:1:1 a:2:2 bom:4:1 di:5:1 a:6:2; pra você|pra:8:1 vo:9:1 cê:10:4"]
def acao(l1,l2,S,s3,v3):
    """S = som (1 ou 2 silabas separadas por espaco); s3 = verbo em silabas (eu ... assim)"""
    sl=S.split();s=[x.lower() for x in sl];n=len(sl);w="".join(s)
    def rep():
        out=[];p=0
        for k in range(3):
            q=sl if k==0 else s
            out.append(f"{w}|{q[0]}:{p}:2" if n==1 else f"{w}|{q[0]}:{p}:1 {q[1]}:{p+1}:1");p+=2
        return out
    vs=s3.split();vp=" ".join(f"{v}:{p}:{d}" for v,(p,d) in zip(vs,[(6,1),(7,1),(8,2)] if len(vs)==3 else [(6,2),(8,2)]))
    l3="; ".join(rep())+f"; {v3}|{vp}; assim|as:10:1 sim:11:4"
    if n==1:l4=f"agora|A:-1:1 go:0:1 ra:1:1; você|vo:2:2 cê:4:2; {w}|{s[0]}:8:2; {w}|{s[0]}:10:4"
    else:l4=f"agora|A:-1:1 go:0:1 ra:1:1; você|vo:2:2 cê:4:2; {w}|{s[0]}:8:1 {s[1]}:9:1; {w}|{s[0]}:10:1 {s[1]}:11:3"
    return [l1,l2,l3,l4]
ACORDA=acao("abro os olhos devagar|A:-2:1 bro_os:-1:1 o:0:2 lhos:2:2 de:4:2 va:6:2 gar:8:4",
 "mãos pra cima|Mãos:-2:2 pra:0:2 ci:2:2 ma:4:2; lá no ar|lá:6:2 no:8:2 ar:10:4","Uá","bo ce jo","bocejo")
ESCOVA=acao("pego a minha escova|Pe:-2:1 go_a:-1:1 mi:0:2 nha_es:2:2 co:4:2 va:6:4",
 "escovo dente por dente|Es:0:1 co:1:1 vo:2:2 den:4:2 te:6:1 por:7:1 den:8:2 te:10:4","Chi que","es co vo","escovo")
ROSTO=acao("água fresquinha na pia|Á:-2:1 gua:-1:1 fres:0:2 qui:2:2 nha:4:2 na:6:2 pi:8:2 a:10:4",
 "lavo o rosto que alegria|La:-2:1 vo_o:-1:1 ros:0:2 to:2:2 que_a:4:2 le:6:2 gri:8:2 a:10:4","Chuá","la vo","lavo")
CAFE=acao("hora do café da manhã|Ho:-2:1 ra:-1:1 do:0:2 ca:2:2 fé:4:2 da:6:2 ma:8:2 nhã:10:4",
 "pão leite e uma maçã|Pão:0:2 lei:2:2 te_e:4:2 u:6:1 ma:7:1 ma:8:2 çã:10:4","Nham","co mo","como")
C,D,E,F,G,A,H,C5=60,62,64,65,67,69,71,72
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("-2=G -1=A 0=G 2=E 3=F 4=G 6=C5 8=H 9=A 10=G"),mk("-1=F 0=A 2=A 4=G 6=F 8=E 9=F 10=E 11=D"),
    mk("0=E 2=G 3=G 4=C5 6=A 8=G 9=A 10=G"),mk("0=C5 1=A 2=G 4=A 5=G 6=E 8=D 9=E 10=C")]
VM=[mk("-2=E -1=F 0=G 2=E 4=G 6=A 8=G 10=E"),mk("0=F 1=F 2=A 4=A 5=G 6=F 7=F 8=E 10=D"),
    mk("0=C5 1=C5 2=A 3=A 4=C5 5=C5 6=G 7=A 8=G 9=F 10=E 11=D"),mk("-1=E 0=F 1=E 2=D 4=G 8=E 9=G 10=C 11=C")]
RC=["C C","F G","C G","F C"];VC=["C C","F G","C G","G C"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("v2",18,8),("r2",26,8),("v3",34,8),("v4",42,8),("r3",50,8),("fim",58,4)]
NB=62;TOTAL=NB*BAR
L={k:(R,RM,RC) for k in("r1","r2","r3")};L.update(v1=(ACORDA,VM,VC),v2=(ESCOVA,VM,VC),v3=(ROSTO,VM,VC),v4=(CAFE,VM,VC))
ACAO={'v1':'acorda','v2':'escova','v3':'rosto','v4':'cafe'}
SOM={'v1':'UÁ!','v2':'CHIQUE!','v3':'CHUÁ!','v4':'NHAM!'}
DISP={"r":["Bom dia, bom dia, o sol acordou","Pula da cama, o dia chegou","Tem tanta coisa pra fazer","Bom dia, bom dia pra você!"],
"v1":["Abro os olhos devagar","Mãos pra cima, lá no ar","Uá, uá, uá, bocejo assim","Agora você: uá, uá!"],
"v2":["Pego a minha escova","Escovo dente por dente","Chique, chique, chique, escovo assim","Agora você: chique, chique!"],
"v3":["Água fresquinha na pia","Lavo o rosto, que alegria","Chuá, chuá, chuá, lavo assim","Agora você: chuá, chuá!"],
"v4":["Hora do café da manhã","Pão, leite e uma maçã","Nham, nham, nham, como assim","Agora você: nham, nham!"]}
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

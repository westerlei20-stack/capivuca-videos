BPM=92; B=60/BPM; E8=B/2; BAR=4*B
R=["hora|Ho:0:2 ra:2:2; de|de:4:1; dormir|dor:5:1 mir:6:2; a|a:8:1; lua|lu:9:1 a:10:1; já|já:11:1; chegou|che:12:1 gou:13:3",
"pijama|Pi:0:1 ja:1:1 ma:2:1; quentinho|quen:3:1 ti:4:2 nho:6:1; o|o:7:1; sol|sol:8:2; foi|foi:10:1; deitar|dei:11:1 tar:12:3",
"fecha|Fe:0:2 cha:2:1; o|o:3:1; olhinho|o:4:1 lhi:5:1 nho:6:2; devagarinho|de:8:1 va:9:1 ga:10:2 ri:12:1 nho:13:3",
"dorme|Dor:0:2 me:2:2; dorme|dor:4:2 me:6:2; até|a:8:1 té:9:1; amanhã|a:10:1 ma:11:1 nhã:12:3"]
V1=["a|A:-1:1; Pipa|Pi:0:2 pa:2:1; boceja|bo:3:1 ce:4:2 ja:6:1; que|que:7:1; soninho|so:8:2 ni:10:2 nho:12:3",
"o|O:-1:1; Nino|Ni:0:2 no:2:2; guarda|guar:4:2 da:6:1; o|o:7:1; carrinho|car:8:2 ri:10:2 nho:12:3",
"escova|Es:-1:1 co:0:2 va:2:1; os|os:3:1; dentes|den:4:2 tes:6:2; toma|to:8:1 ma:9:1; banho|ba:10:2 nho:12:3",
"veste|Ves:0:1 te:1:1; o|o:2:1; pijama|pi:3:1 ja:4:2 ma:6:1; de|de:7:1; bichinho|bi:8:2 chi:10:2 nho:12:3"]
V2=["na|Na:-1:1; janela|ja:0:2 ne:2:1 la:3:1; a|a:4:2; lua|lu:6:1 a:7:1; brilha|bri:8:2 lha:10:4",
"uma|U:0:2 ma:2:1; estrela|es:3:1 tre:4:2 la:6:2; duas|du:8:1 as:9:1; três|três:10:4",
"um|Um:0:1; cobertor|co:1:1 ber:2:1 tor:3:1; bem|bem:4:2; quentinho|quen:6:1 ti:7:1 nho:8:4",
"e|E:-1:1; um|um:0:2; beijinho|bei:2:1 ji:3:1 nho:4:2; de|de:6:2; carinho|ca:8:2 ri:10:2 nho:12:3"]
C,D,E,F,G,A,H,C5=60,62,64,65,67,69,71,72
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("0=G 1=E 2=G 3=A 4=G 6=E 7=F 8=E 9=D 10=E 12=C"),mk("0=G 1=E 2=G 3=A 4=G 6=E 7=E 8=F 10=E 11=D 12=D"),mk("0=A 1=A 2=G 3=F 4=A 6=G 8=F 9=E 10=D 11=E 12=F"),mk("0=G 2=E 4=G 6=E 8=F 9=D 10=E 11=D 12=C")]
VM=[mk("-1=E 0=E 1=A 3=G 4=A 6=E 7=F 8=G 10=F 12=E"),mk("0=D 1=F 2=F 3=E 4=F 6=D 7=E 8=F 10=E 12=D"),mk("-1=E 0=A 2=A 3=G 4=A 6=E 7=F 8=A 10=C5 12=A"),mk("0=H 2=A 3=G 4=A 6=G 7=F 8=E 10=D 12=C")]
RC=["C Am","F G","F C","G C"];VC=["Am F","Dm G","Am F","G C"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("r2",18,8),("v2",26,8),("r3",34,8),("fim",42,4)]
NB=46;TOTAL=NB*BAR
L={k:(R,RM,RC) for k in("r1","r2","r3")};L.update(v1=(V1,VM,VC),v2=(V2,VM,VC))
DISP={"r":["Hora de dormir, a lua já chegou","Pijama quentinho, o sol foi deitar","Fecha o olhinho, devagarinho","Dorme, dorme, até amanhã"],
"v1":["A Pipa boceja, que soninho!","O Nino guarda o carrinho","Escova os dentes, toma banho","Veste o pijama de bichinho"],
"v2":["Na janela a lua brilha","Uma estrela, duas, três","Um cobertor bem quentinho","E um beijinho de carinho"]}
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

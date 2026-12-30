# Vamos Guardar os Brinquedos (música 5, 30/12/2026). Sol maior, 104 BPM.
# Estrutura nova: refrão curto -> 2 brinquedos -> refrão -> 2 brinquedos -> ponte (contagem) -> refrão -> fim.
# Cada verso de brinquedo termina com a linha que ACUMULA os brinquedos já guardados.
BPM=104; B=60/BPM; E8=B/2; BAR=4*B
SCALE=[0,2,4,6,7,9,11]  # Sol maior (para a segunda voz em final.py)
HARM=['r2','r3']
R=["vamos guardar|Va:-1:1 mos:0:1 guar:1:1 dar:2:3; vamos guardar|va:5:1 mos:6:1 guar:7:1 dar:8:4",
"cada brinquedo|Ca:-1:1 da:0:1 brin:1:2 que:3:1 do:4:2; no seu lugar|no:6:1 seu:7:1 lu:8:1 gar:9:5",
"a bagunça|A:-1:1 ba:0:2 gun:2:2 ça:4:2; vai embora|vai:6:2 em:8:1 bo:9:1 ra:10:4",
"e o quarto|E_o:-1:1 quar:0:2 to:2:2; vai brilhar|vai:4:2 bri:6:2 lhar:8:6"]
P1="-2:2 0:2 2:2 4:2 6:2 8:2 10:4".split();P2="0:1 1:1 2:2 4:1 5:1 6:2 8:2 10:4".split()
def pos(sy,P):return " ".join(f"{s}:{p}" for s,p in zip(sy.split(),P))
def toy(w1,s1,w2,s2,som,w3,s3,l4):
    so=som.split()[0];sl=so.lower()
    l1=f"{w1}|"+pos(s1,P1 if len(s1.split())==7 else "-2:2 0:2 2:2 4:4 8:2 10:4".split());l2=f"{w2}|"+pos(s2,P2)
    q=f"{sl}|{so}:0:2; {sl}|{sl}:2:2; {sl}|{sl}:4:2; {w3}|"+pos(s3,"6:1 7:1 8:2 10:4".split() if len(s3.split())==4 else "6:2 8:2 10:4".split())
    return [l1,l2,q,l4]
BOLA=toy("tem uma bola no chão","Tem u ma bo la no chão","vai pulando pro cestinho","vai pu lan do pro ces ti nho",
 "Pum","lá vai ela","lá vai e la","a bola|A:-1:1 bo:0:2 la:2:2; já|já:4:2; guardei|guar:6:2 dei:8:6")
CARRO=toy("tem um carrinho no chão","Tem um car ri nho no chão","vai correndo pra garagem","vai cor ren do pra ga ra gem",
 "Vrum","lá vai ele","lá vai e le","bola e carrinho|Bo:-2:2 la_e:0:2 car:2:2 ri:4:2 nho:6:2; guardei|guar:8:2 dei:10:4")
BLOCO=toy("tem bloquinhos no chão","Tem blo qui nhos no chão","empilhados na caixinha","em pi lha dos na cai xi nha",
 "Toc","bem certinho","bem cer ti nho","bola|Bo:-2:2 la:0:2; carro|car:2:2 ro:4:2; bloco|blo:6:2 co:8:2; guardei|guar:10:2 dei:12:2")
URSO=toy("tem um ursinho no chão","Tem um ur si nho no chão","vai dormir na prateleira","vai dor mir na pra te lei ra",
 "Muá","um beijinho","um bei ji nho","bola|Bo:-2:2 la:0:2; carro|car:2:2 ro:4:2; bloco|blo:6:2 co:8:2; urso|ur:10:2 so:12:2")
PONTE=["um|Um:0:1; dois|dois:2:1; três|três:4:1; quatro|qua:6:1 tro:7:5",
"tudo no lugar|Tu:-2:2 do:0:2 no:2:2 lu:4:2 gar:6:6"]
D,E,Fs,G,A,H,C5,D5,E5=62,64,66,67,69,71,72,74,76
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("-1=D 0=G 1=G 2=H 5=A 6=H 7=A 8=A"),mk("0=H 1=H 2=C5 3=H 4=A 6=G 7=A 8=H 9=A"),
    mk("-1=D 0=E 2=Fs 4=G 6=H 8=A 9=G 10=E"),mk("-1=D 0=G 2=A 4=H 6=A 8=G")]
TM=[mk("-2=G 0=G 2=A 4=H 6=A 8=G 10=E"),mk("0=D 1=E 2=Fs 4=G 5=G 6=A 8=H 10=A"),
    mk("0=D5 2=H 4=G 6=A 7=A 8=H 10=G"),mk("-2=D -1=E 0=G 2=A 4=H 6=A 8=G 10=A 12=G")]
PM=[mk("0=G 2=A 4=H 6=C5 7=D5"),mk("-2=D5 0=D5 2=H 4=A 6=G")]
RC=["G D","C D","Em C","D G"];TC=["G Em","C D","G D","C D"];PC=["G C","D D"]
SECT=[("intro",0,2),("r1",2,4),("t1",6,8),("t2",14,8),("r2",22,8),("t3",30,8),("t4",38,8),("po",46,4),("r3",50,8),("fim",58,4)]
NB=62;TOTAL=NB*BAR
L={"r1":(R[:2],RM,RC[:2]),"r2":(R,RM,RC),"r3":(R,RM,RC),"t1":(BOLA,TM,TC),"t2":(CARRO,TM,TC),"t3":(BLOCO,TM,TC),"t4":(URSO,TM,TC),"po":(PONTE,PM,PC)}
TOY={'t1':'bola','t2':'carro','t3':'bloco','t4':'urso'}
SOM={'t1':'PUM!','t2':'VRUM!','t3':'TOC!','t4':'MUÁ!'}
DISP={"r":["Vamos guardar, vamos guardar","Cada brinquedo no seu lugar","A bagunça vai embora","E o quarto vai brilhar!"],
"t1":["Tem uma bola no chão","Vai pulando pro cestinho","Pum, pum, pum, lá vai ela","A bola já guardei!"],
"t2":["Tem um carrinho no chão","Vai correndo pra garagem","Vrum, vrum, vrum, lá vai ele","Bola e carrinho, guardei!"],
"t3":["Tem bloquinhos no chão","Empilhados na caixinha","Toc, toc, toc, bem certinho","Bola, carro, bloco, guardei!"],
"t4":["Tem um ursinho no chão","Vai dormir na prateleira","Muá, muá, muá, um beijinho","Bola, carro, bloco, urso!"],
"po":["Um, dois, três, quatro","Tudo no lugar!"]}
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

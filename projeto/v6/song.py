BPM=112; B=60/BPM; E8=B/2; BAR=4*B
R=["hora|Ho:0:2 ra:2:1; do|do:3:1; banho|ba:4:2 nho:6:2; tchibum|tchi:8:1 bum:9:2; tchibum|tchi:12:1 bum:13:3",
"água|Á:0:2 gua:2:2; quentinha|quen:4:1 ti:5:1 nha:6:2; bolhas|bo:8:1 lhas:9:1; de|de:10:1; sabão|sa:11:1 bão:12:3",
"esfrega|Es:0:1 fre:1:1 ga:2:2; esfrega|es:4:1 fre:5:1 ga:6:2; fica|fi:8:1 ca:9:1; cheiroso|chei:10:1 ro:11:1 so:12:3",
"tchau|Tchau:0:2; sujeirinha|su:2:1 jei:3:1 ri:4:1 nha:5:3; tchibum|tchi:8:1 bum:9:2; tchibum|tchi:12:1 bum:13:3"]
V1=["o|O:-1:1; Nino|Ni:0:2 no:2:2; tira|ti:4:2 ra:6:1; a|a:7:1; roupinha|rou:8:2 pi:10:2 nha:12:3",
"a|A:-1:1; Pipa|Pi:0:2 pa:2:2; traz|traz:4:3; o|o:7:1; patinho|pa:8:2 ti:10:2 nho:12:3",
"entra|En:0:1 tra:1:1; na|na:2:1; banheira|ba:3:1 nhei:4:1 ra:5:1; devagar|de:6:2 va:8:2 gar:10:4",
"espuma|Es:-1:1 pu:0:1 ma:1:1; na|na:2:1; cabeça|ca:3:1 be:4:1 ça:5:1; que|que:6:2; legal|le:8:2 gal:10:4"]
V2=["lava|La:0:2 va:2:1; a|a:3:1; orelha|o:4:1 re:5:1 lha:6:2; lava|la:8:1 va:9:1; o|o:10:1; pé|pé:11:4",
"lava|La:0:2 va:2:1; a|a:3:1; barriga|bar:4:1 ri:5:1 ga:6:2; olha|o:8:1 lha:9:1; o|o:10:1; chulé|chu:11:1 lé:12:3",
"o|O:-1:1; patinho|pa:0:1 ti:1:1 nho:2:2; faz|faz:4:2; quá|quá:6:2; quá|quá:8:2; quá|quá:10:4",
"agora|A:-1:1 go:0:1 ra:1:1; tá|tá:2:2; tudo|tu:4:1 do:5:1; cheirosinho|chei:6:2 ro:8:1 si:9:1 nho:10:4"]
C,D,E,F,G,A,H,C5=60,62,64,65,67,69,71,72
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("0=C5 2=A 3=G 4=A 6=G 8=E 9=G 12=E 13=C"),mk("0=G 2=E 4=G 5=A 6=G 8=F 9=F 10=E 11=D 12=E"),mk("0=A 1=A 2=F 4=A 5=A 6=F 8=G 9=G 10=A 11=H 12=C5"),mk("0=C5 2=H 3=A 4=G 5=E 8=E 9=G 12=D 13=C")]
VM=[mk("-1=G 0=G 2=E 3=G 4=A 5=G 6=E 8=F 10=D"),mk("-1=G 0=G 2=E 3=G 5=A 6=G 8=F 10=E"),mk("-1=E 0=F 1=F 2=F 3=A 4=A 5=G 6=F 8=E 10=C"),mk("-1=G 0=E 1=F 2=G 3=A 4=G 5=F 6=E 8=D 10=C")]
RC=["C F","C G","F G","F C"];VC=["C Am","F G","C Am","F G"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("r2",18,8),("v2",26,8),("r3",34,8),("fim",42,4)]
NB=46;TOTAL=NB*BAR
L={k:(R,RM,RC) for k in("r1","r2","r3")};L.update(v1=(V1,VM,VC),v2=(V2,VM,VC))
DISP={"r":["Hora do banho, tchibum, tchibum!","Água quentinha, bolhas de sabão","Esfrega, esfrega, fica cheiroso","Tchau, sujeirinha, tchibum, tchibum!"],
"v1":["O Nino tira a roupinha","A Pipa traz o patinho","Entra na banheira, devagar","Espuma na cabeça, que legal!"],
"v2":["Lava a orelha, lava o pé","Lava a barriga, olha o chulé!","O patinho faz quá, quá, quá","Agora tá tudo cheirosinho"]}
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

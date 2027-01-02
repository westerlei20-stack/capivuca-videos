# Chuvinha e Arco-íris (o tempo) — música 8, 02/01/2027. Lá maior, 88 BPM.
# Estrutura nova: intro (trovãozinho) -> refrão -> vento -> chuva -> refrão -> trovão -> poça
#                 -> ponte em Fá# menor (a chuva para, o sol sai, arco-íris) -> refrão -> fim.
# Cada verso: "Lá vem o/a ..." / o que ele faz / "faz assim, agora é a sua vez" / som x4 (a criança imita).
BPM=88; B=60/BPM; E8=B/2; BAR=4*B
SCALE=[1,2,4,6,8,9,11]  # Lá maior (segunda voz em final.py)
HARM=['r2','r3']
VEZ="faz assim|faz:-1:1 as:0:1 sim:1:3; agora|a:5:1 go:6:1 ra:7:1; é a|é_a:8:2; sua|su:10:1 a:11:1; vez|vez:12:4"
R=["chuvinha|Chu:0:1 vi:1:1 nha:2:2; chuvinha|chu:4:1 vi:5:1 nha:6:2; pode|po:8:2 de:10:1; cair|ca:11:1 ir:12:3",
"abro o|a:-1:1 bro_o:0:2; guarda-chuva|guar:2:2 da:4:1 chu:5:1 va:6:1; e fico|e:7:1 fi:8:1 co:9:1; aqui|a:10:1 qui:11:4",
"vento|Ven:0:2 to:2:2; chuva|chu:4:2 va:6:1; e|e:7:1; trovão|tro:8:2 vão:10:5",
"depois|de:-1:1 pois:0:1; o|o:1:1; sol|sol:2:2; vai|vai:4:2; sorrir|sor:6:2 rir:8:6"]
VEN=["lá vem o vento|Lá:0:2 vem:2:1 o:3:1 ven:4:2 to:6:2; ventinho|ven:8:1 ti:9:1 nho:10:4",
"balança|ba:-1:1 lan:0:2 ça:2:2; a folha|a:4:1 fo:5:1 lha:6:2; no ar|no:8:1 ar:9:5",
VEZ,
"fiu|Fiu:0:3; fiu|fiu:4:3; fiu|fiu:8:3; fiu|fiu:12:3"]
CHU=["lá vem a chuva|Lá:0:2 vem:2:1 a:3:1 chu:4:2 va:6:2; chuvinha|chu:8:1 vi:9:1 nha:10:4",
"cai|cai:-1:1; gotinha|go:0:2 ti:2:1 nha:3:1; sem|sem:4:2; parar|pa:6:2 rar:8:6",
VEZ,
"plic|Plic:0:2; ploc|ploc:4:2; plic|plic:8:2; ploc|ploc:12:2"]
TRO=["lá no céu|Lá:0:2 no:2:2 céu:4:2; ronca|ron:5:1 ca:6:1; o trovão|o:7:1 tro:8:2 vão:10:4",
"é|é:-1:1; barulho|ba:0:1 ru:1:1 lho:2:2; não|não:4:2; faz|faz:6:2; mal|mal:8:6",
VEZ,
"bum|Bum:0:2; bum|bum:4:2; bum|bum:8:2; bum|bum:12:2"]
POC=["olha a poça|O:0:1 lha_a:1:1 po:2:2 ça:4:2; lá no chão|lá:6:2 no:8:2 chão:10:4",
"com a|com:-1:1 a:0:1; botinha|bo:1:1 ti:2:1 nha:3:1; vem|vem:4:2; pular|pu:6:2 lar:8:6",
VEZ,
"tchibum|Tchi:0:1 bum:1:3; tchibum|tchi:5:1 bum:6:3; tchibum|tchi:10:1 bum:11:4"]
ARC=["a chuva|A:-1:1 chu:0:2 va:2:1; parou|pa:3:1 rou:4:3; olha lá|o:8:1 lha:9:1 lá:10:5",
"o sol|o:-1:1 sol:0:2; saiu|sa:2:1 iu:3:2; pra brincar|pra:5:1 brin:6:2 car:8:6",
"no céu|no:-1:1 céu:0:2; tem um|tem:2:1 um:3:1; arco-íris|ar:4:2 co:6:1 í:7:1 ris:8:6",
"uau|U:0:2 au:2:4; que lindo|que:8:1 lin:9:2 do:11:5"]
E4,Fs,Gs,A,Bn,Cs,D5,E5,Fs5=64,66,68,69,71,73,74,76,78
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("0=Cs 1=Cs 2=A 4=Cs 5=Cs 6=A 8=Fs 10=A 11=Bn 12=A"),mk("-1=E4 0=A 2=A 3=Bn 4=Cs 6=Bn 7=A 8=A 9=Gs 10=A 11=Bn"),
    mk("0=Fs 2=A 4=Fs 6=A 7=A 8=Bn 10=Gs"),mk("-1=E4 0=A 2=Cs 4=E5 6=Cs 8=A")]
VM=[mk("0=A 2=Bn 4=Cs 6=A 8=E5 9=D5 10=Cs"),mk("-1=Cs 0=D5 2=Cs 4=A 5=A 6=Fs 8=Gs 9=Bn"),
    mk("-1=E4 0=A 1=A 5=Bn 6=Cs 7=D5 8=Cs 10=Gs 11=A 12=Bn"),mk("0=A 1=A 4=Cs 5=Cs 6=Cs 8=E5 10=E5 11=E5 12=A")]
AM=[mk("-1=Cs 0=Fs 2=Fs 3=Gs 4=A 8=Bn 9=A 10=Gs"),mk("-1=Cs 0=D5 2=D5 3=Cs 5=Bn 6=A 8=Bn"),
    mk("-1=Cs 0=Fs 2=A 3=Cs 4=E5 6=D5 7=Cs 8=Bn"),mk("0=Cs 2=E5 8=E5 9=Cs 11=A")]
RC=["A D","A E","D E","A A"];VC=["A Fsm","D E","A E","A A"];AC=["Fsm E","D E","Fsm E","A A"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("v2",18,8),("r2",26,8),("v3",34,8),("v4",42,8),("ar",50,8),("r3",58,8),("fim",66,4)]
NB=70;TOTAL=NB*BAR
L={"r1":(R,RM,RC),"r2":(R,RM,RC),"r3":(R,RM,RC),"v1":(VEN,VM,VC),"v2":(CHU,VM,VC),"v3":(TRO,VM,VC),"v4":(POC,VM,VC),"ar":(ARC,AM,AC)}
TEMPO={'v1':'vento','v2':'chuva','v3':'trovao','v4':'poca'}
VZ="Faz assim, agora é a sua vez!"
DISP={"r":["Chuvinha, chuvinha, pode cair!","Abro o guarda-chuva e fico aqui","Vento, chuva e trovão...","Depois o sol vai sorrir!"],
"v1":["Lá vem o vento, ventinho","Balança a folha no ar",VZ,"Fiu, fiu, fiu, fiu!"],
"v2":["Lá vem a chuva, chuvinha","Cai gotinha sem parar",VZ,"Plic, ploc, plic, ploc!"],
"v3":["Lá no céu ronca o trovão","É barulho, não faz mal",VZ,"Bum, bum, bum, bum!"],
"v4":["Olha a poça lá no chão","Com a botinha, vem pular!",VZ,"Tchibum, tchibum, tchibum!"],
"ar":["A chuva parou, olha lá","O sol saiu pra brincar","No céu tem um arco-íris","Uau! Que lindo!"]}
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

# As Formas (Formas na Praia) — música 7, 01/01/2027. Ré maior, 108 BPM.
# Estrutura nova: intro -> círculo -> quadrado -> refrão -> triângulo -> estrela -> refrão
#                 -> adivinha (pergunta, pausa para a criança responder, resposta) -> refrão -> fim.
# Cada forma: "Olha o/a ..." (objeto da praia) / "é um ..." / desenha ou conta os lados / gesto.
BPM=108; B=60/BPM; E8=B/2; BAR=4*B
SCALE=[1,2,4,6,7,9,11]  # Ré maior (segunda voz em final.py)
HARM=['r2','r3']
R=["formas formas|For:0:2 mas:2:2 for:4:2 mas:6:2; vamos achar|va:8:1 mos:9:1 a:10:2 char:12:4",
"na areia da praia vem brincar|Na_a:-1:1 rei:0:2 a:2:1 da:3:1 prai:4:2 a:6:1 vem:7:1 brin:8:2 car:10:5",
"redondo|Re:-1:1 don:0:2 do:2:1; quadrado|qua:3:1 dra:4:2 do:6:2; triângulo|tri:8:2 ân:10:2 gu:12:1 lo:13:3",
"e a estrela vai brilhar|E_a:-1:1 es:0:1 tre:1:2 la:3:1 vai:4:2 bri:6:2 lhar:8:6"]
CIR=["olha o sol lá no céu|O:0:2 lha_o:2:2 sol:4:2 lá:6:2 no:8:2 céu:10:4",
"é redondo|é:-1:1 re:0:2 don:2:2 do:4:1; é um círculo|é:6:1 um:7:1 cír:8:2 cu:10:1 lo:11:4",
"desenha no ar comigo|de:-1:1 se:0:1 nha:1:2 no_ar:3:2 co:5:1 mi:6:2 go:8:6",
"roda|Ro:0:2 da:2:2; roda|ro:4:2 da:6:2; roda|ro:8:2 da:10:2; roda|ro:12:2 da:14:2"]
QUA=["olha a janela do castelo|O:0:1 lha_a:1:1 ja:2:1 ne:3:1 la:4:2 do:6:2 cas:8:1 te:9:1 lo:10:4",
"é quadrada|é:-1:1 qua:0:2 dra:2:2 da:4:1; é um quadrado|é:6:1 um:7:1 qua:8:2 dra:10:1 do:11:4",
"quatro ladinhos iguais|qua:-1:1 tro:0:1 la:1:2 di:3:1 nhos:4:1 i:5:1 guais:6:8",
"um|Um:0:2; dois|dois:4:2; três|três:8:2; quatro|qua:12:2 tro:14:2"]
TRI=["olha a vela do barquinho|O:0:1 lha_a:1:1 ve:2:2 la:4:2 do:6:2 bar:8:1 qui:9:1 nho:10:4",
"é um triângulo|é:-2:1 um:-1:1 tri:0:2 ân:2:2 gu:4:1 lo:5:2; olha só|o:8:1 lha:9:1 só:10:5",
"tem três pontinhas assim|tem:-1:1 três:0:2 pon:2:1 ti:3:1 nhas:4:1 as:5:1 sim:6:8",
"um|Um:0:2; dois|dois:4:2; três|três:8:2; olha só|o:11:1 lha:12:1 só:13:3"]
EST=["olha na areia|O:0:1 lha:1:1 na_a:2:2 rei:4:2 a:6:2; quem é|quem:8:2 é:10:4",
"é a estrela do mar|é:-2:1 a:-1:1 es:0:2 tre:2:2 la:4:1 do:5:2 mar:8:6",
"cinco pontinhas pra brilhar|cin:-1:1 co:0:1 pon:1:2 ti:3:1 nhas:4:2 pra:6:2 bri:8:1 lhar:9:5",
"brilha|Bri:0:2 lha:2:2; brilha|bri:4:2 lha:6:2; brilha|bri:8:2 lha:10:2; brilha|bri:12:2 lha:14:2"]
ADV=["a bola de praia é|A:0:1 bo:1:2 la:3:1 de:4:1 prai:5:2 a:7:1 é:8:4",
"redonda|re:-1:1 don:0:2 da:2:2; um círculo|um:6:1 cír:7:2 cu:9:1 lo:10:4",
"a toalha na areia é|A:0:1 to:1:1 a:2:1 lha:3:2 na_a:5:1 rei:6:1 a:7:1 é:8:4",
"quadrada|qua:-1:1 dra:0:2 da:2:2; um quadrado|um:6:1 qua:7:1 dra:8:2 do:10:4"]
D4,E4,Fs,G,A,Bn,Cs,D5,E5=62,64,66,67,69,71,73,74,76
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("0=A 2=Fs 4=A 6=Fs 8=G 9=A 10=Bn 12=A"),mk("-1=D4 0=Fs 2=Fs 3=G 4=A 6=G 7=Fs 8=E4 10=E4"),
    mk("-1=A 0=D5 2=Bn 3=A 4=Bn 6=A 8=G 10=A 12=G 13=Fs"),mk("-1=A 0=A 1=Bn 3=A 4=G 6=E4 8=D4")]
VM=[mk("0=D4 1=D4 2=Fs 4=A 6=A 8=Bn 10=A"),mk("-1=A 0=G 2=Fs 4=E4 6=Fs 8=G 10=Fs 11=E4"),
    mk("-1=Fs 0=G 1=A 3=Bn 5=A 6=G 8=Fs"),mk("0=D4 4=Fs 8=A 11=Bn 12=D5 14=A")]
AM=[mk("0=Fs 1=A 3=A 4=Bn 5=A 7=G 8=E4"),mk("-1=D5 0=D5 2=A 6=Fs 7=G 9=Fs 10=D4"),
    mk("0=Fs 1=G 2=A 3=A 5=Bn 6=A 7=G 8=E4"),mk("-1=D5 0=D5 2=A 6=Fs 7=G 8=A 10=D5")]
RC=["D G","D A","G D","A D"];VC=["D G","Bm A","G A","D D"];AC=["D A","G D","D A","G D"]
SECT=[("intro",0,2),("v1",2,8),("v2",10,8),("r1",18,8),("v3",26,8),("v4",34,8),("r2",42,8),("ad",50,8),("r3",58,8),("fim",66,4)]
NB=70;TOTAL=NB*BAR
L={"r1":(R,RM,RC),"r2":(R,RM,RC),"r3":(R,RM,RC),"v1":(CIR,VM,VC),"v2":(QUA,VM,VC),"v3":(TRI,VM,VC),"v4":(EST,VM,VC),"ad":(ADV,AM,AC)}
FORMA={'v1':'circulo','v2':'quadrado','v3':'triangulo','v4':'estrela'}
DISP={"r":["Formas, formas, vamos achar!","Na areia da praia, vem brincar!","Redondo, quadrado, triângulo...","E a estrela vai brilhar!"],
"v1":["Olha o sol lá no céu","É redondo, é um círculo!","Desenha no ar comigo","Roda, roda, roda, roda!"],
"v2":["Olha a janela do castelo","É quadrada, é um quadrado!","Quatro ladinhos iguais","Um, dois, três, quatro!"],
"v3":["Olha a vela do barquinho","É um triângulo, olha só!","Tem três pontinhas assim","Um, dois, três, olha só!"],
"v4":["Olha na areia, quem é?","É a estrela-do-mar!","Cinco pontinhas pra brilhar","Brilha, brilha, brilha, brilha!"],
"ad":["A bola de praia é...","Redonda! Um círculo!","A toalha na areia é...","Quadrada! Um quadrado!"]}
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

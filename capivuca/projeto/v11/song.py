# Mexe o Corpinho! (Cabeça e Corpo) — música 6, 31/12/2026. Fá maior, 116 BPM.
# Estrutura nova: intro -> refrão inteiro com "estátua" -> cabeça -> mãos -> refrão -> barriga -> pés
#                 -> ponte devagar/rapidinho -> refrão -> fim.
# Cada refrão termina em "parou!" e a banda PARA um compasso inteiro (brincadeira de estátua).
# Cada parte do corpo é pergunta e resposta: "Mostra a ..." / "Tá aqui, tá aqui!" / ação / som x6.
BPM=116; B=60/BPM; E8=B/2; BAR=4*B
SCALE=[0,2,4,5,7,9,10]  # Fá maior (segunda voz em final.py)
HARM=['r2','r3']
R=["mexe mexe mexe o corpinho|Me:0:1 xe:1:1 me:2:1 xe:3:1 me:4:1 xe_o:5:1 cor:6:2 pi:8:2 nho:10:4",
"da cabeça até o pezinho|da:-1:1 ca:0:1 be:1:2 ça:3:1 a:4:1 té_o:5:1 pe:6:2 zi:8:2 nho:10:4",
"gira gira pula bem alto|Gi:0:1 ra:1:1 gi:2:1 ra:3:1 pu:4:1 la:5:1 bem:6:2 al:8:2 to:10:4",
"e agora|E_a:-1:1 go:0:1 ra:1:2; parou|pa:3:2 rou:5:3"]
OK="tá aqui|tá_a:0:2 qui:2:3; tá aqui|tá_a:6:2 qui:8:6"
def parte(l1,l3,som,two=False):
    so=som.lower();S=som
    if two:l4=f"{so}|{S}:0:2; {so}|{so}:2:2; {so}|{so}:4:2; {so}2|{so}:8:2; {so}2|{so}:10:2; {so}2|{so}:12:3"
    else:l4=f"{so}|{S}:0:2; {so}|{so}:2:2; {so}|{so}:4:2; {so}|{so}:8:2; {so}|{so}:10:2; {so}|{so}:12:3"
    return [l1,OK,l3,l4]
CAB=parte("mostra a cabeça|Mos:0:2 tra_a:2:2 ca:4:2 be:6:2 ça:8:6","balança pra lá e pra cá|ba:-2:2 lan:0:2 ça:2:2 pra:4:2 lá_e:6:2 pra:8:2 cá:10:4","Sim")
CAB[3]="sim|Sim:0:2; sim|sim:2:2; sim|sim:4:2; não|não:8:2; não|não:10:2; não|não:12:3"
MAO=parte("mostra as mãozinhas|Mos:0:2 tra_as:2:2 mão:4:2 zi:6:2 nhas:8:6","bate bate palminha|ba:-1:1 te:0:2 ba:2:1 te:3:1 pal:4:2 mi:6:2 nha:8:6","Plá")
BAR_=parte("mostra a barriga|Mos:0:2 tra_a:2:2 bar:4:2 ri:6:2 ga:8:6","faz um carinho gostoso|faz:-1:1 um:0:1 ca:1:1 ri:2:2 nho:4:1 gos:5:1 to:6:2 so:8:6","Tum")
PES=parte("mostra os pezinhos|Mos:0:2 tra_os:2:2 pe:4:2 zi:6:2 nhos:8:6","pisa pisa bem forte|pi:-1:1 sa:0:2 pi:2:1 sa:3:1 bem:4:2 for:6:2 te:8:6","Pá")
PONTE=["bem devagarinho|Bem:0:3 de:3:2 va:5:2 ga:7:2 ri:9:2 nho:11:5",
"mexe devagar|me:0:4 xe:4:2 de:6:2 va:8:2 gar:10:6",
"agora rapidinho rapidinho|A:-1:1 go:0:1 ra:1:1 ra:2:1 pi:3:1 di:4:1 nho:5:3 ra:8:1 pi:9:1 di:10:1 nho:11:4",
"mexe mexe sem parar|me:0:1 xe:1:1 me:2:1 xe:3:1 sem:4:2 pa:6:2 rar:8:6"]
C4,D4,E4,F,G,A,Bb,C5,D5,E5=60,62,64,65,67,69,70,72,74,76
def mk(s):
    d={}
    for t in s.split():
        k,v=t.split('=');d[int(k)]=globals()[v]
    out={};last=d[min(d)]
    for i in range(-2,16):
        last=d.get(i,last);out[i]=last
    return out
RM=[mk("0=C5 1=A 2=C5 3=A 4=C5 5=A 6=G 8=A 10=F"),mk("-1=C4 0=F 1=G 3=A 4=A 5=Bb 6=A 8=G 10=G"),
    mk("0=A 1=C5 2=A 3=C5 4=D5 5=C5 6=A 8=G 10=A"),mk("-1=C4 0=F 1=A 3=C5 5=F")]
VM=[mk("0=F 2=A 4=C5 6=A 8=G"),mk("0=A 2=G 6=A 8=F"),mk("-2=C4 0=F 2=G 4=A 5=A 6=Bb 8=A 10=G"),mk("0=C5 2=C5 4=C5 8=A 10=G 12=F")]
PM=[mk("0=C5 4=A 6=G 8=F 10=G 12=A"),mk("0=A 4=G 6=F 8=E4 10=F"),
    mk("-1=C4 0=F 1=G 2=A 3=A 4=G 5=F 8=A 9=Bb 10=C5 11=A"),mk("0=C5 1=C5 2=D5 3=C5 4=A 6=G 8=F")]
RC=["F C","Bb C","F Dm","C X"];VC=["F Bb","F C","F Bb","C F"];PC=["F Dm","Bb C","F F","C C"]
SECT=[("intro",0,2),("r1",2,8),("v1",10,8),("v2",18,8),("r2",26,8),("v3",34,8),("v4",42,8),("po",50,8),("r3",58,8),("fim",66,4)]
NB=70;TOTAL=NB*BAR
L={"r1":(R,RM,RC),"r2":(R,RM,RC),"r3":(R,RM,RC),"v1":(CAB,VM,VC),"v2":(MAO,VM,VC),"v3":(BAR_,VM,VC),"v4":(PES,VM,VC),"po":(PONTE,PM,PC)}
PARTE={'v1':'cabeca','v2':'maos','v3':'barriga','v4':'pes'}
SOM={'v1':('SIM!','NÃO!'),'v2':('PLÁ!','PLÁ!'),'v3':('TUM!','TUM!'),'v4':('PÁ!','PÁ!')}
FREEZE=[(b+7)*BAR for n,b,l in SECT if n[0]=='r']  # início do compasso parado de cada refrão
DISP={"r":["Mexe, mexe, mexe o corpinho","Da cabeça até o pezinho","Gira, gira, pula bem alto","E agora... parou!"],
"v1":["Mostra a cabeça","Tá aqui, tá aqui!","Balança pra lá e pra cá","Sim, sim, sim! Não, não, não!"],
"v2":["Mostra as mãozinhas","Tá aqui, tá aqui!","Bate, bate palminha","Plá, plá, plá! Plá, plá, plá!"],
"v3":["Mostra a barriga","Tá aqui, tá aqui!","Faz um carinho gostoso","Tum, tum, tum! Tum, tum, tum!"],
"v4":["Mostra os pezinhos","Tá aqui, tá aqui!","Pisa, pisa bem forte","Pá, pá, pá! Pá, pá, pá!"],
"po":["Bem devagarinho","Mexe devagar","Agora rapidinho, rapidinho","Mexe, mexe sem parar!"]}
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
                g.append((tx.rstrip('2'),sy))
            yield n,i,t0,g

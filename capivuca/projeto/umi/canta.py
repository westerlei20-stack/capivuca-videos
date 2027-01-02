import sys,os,json,subprocess,re
sys.path.insert(0,os.getcwd())
from song import *
from kk import B as ESP
OU='/home/claude/umi/cli/OpenUtau.Cli';SG='/home/claude/umi/cli/Singers/Chiaki'
FIX={'plic':'plik','ploc':'plɔk','fiu':'fiu','bum':'bũ','tchibum':'ʧibũ','é a':'ɛa','uau':'uaw','abro o':'abɾu','toc':'tɔk','balança pra lá e pra cá':'balɐ̃sapɾalaɪpɾaka','estico os braços pro ar':'estʃikuzbɾasuspɾuaɾ','lavo o rosto que alegria':'lavuxostukialeɡɾia','bom dia bom dia o':'boŋdʒiaboŋdʒiaw','pula da cama o':'puladakamaw','abro os olhos devagar':'abɾuzɔljuzdevaɡaɾ','óinc':'oɪŋk','mu':'mu','có':'kɔ','mé':'mɛ','ela':'ɛla','ele':'eli','cisca o':'siskaw','a ovelhinha':'ovɛljiɲa','abre a':'abɾa','entre os':'eɪŋtɾus','roar':'xoaɾ','croá':'kɾoa','piuí':'piui','tchu':'ʧu','u':'u','só':'sɔ','e':'i','a':'a','o':'u','em':'eɪŋ','com':'koŋ','com a':'koŋ a','é':'ɛ','mais':'maɪs','mas':'mas','o arco':'u arku'}
VF=os.environ.get('VF','en y').split();VM=os.environ.get('VM','en').split()
MAP=[('Ẽ',VM),('ɐ̃ʊ̃',['an','w']),('eɪŋ',VF),('ɐ̃ŋ',['an']),('ɐ̃',['an']),('u\u0303ŋ',['un']),('oŋ',['on']),('iŋ',['in']),('u\u0303',['un']),('ũ',['un']),('aɪ',['a','y']),('eɪ',['e','y']),('oɪ',['o','y']),('eʊ',['e','w']),('ɛʊ',['eh','w']),('aʊ',['a','w']),('iʊ',['i','w']),('ow',['o','w']),('uw',['u','w']),('lj',['lh']),('ɾə',['r']),('ʧ',['ch']),('ʤ',['dj']),
('ʃ',['sh']),('ʒ',['j']),('ɲ',['nh']),('ɾ',['r']),('x',['h']),('ɡ',['g']),('ɔ',['oh']),('ɛ',['eh']),('æ',['a']),('ʊ',['u']),('y',['i']),('ŋ',[]),('j',['i'])]
VOW={'a','an','e','en','eh','i','in','o','oh','on','u','un'}
def phones(t):
    p=FIX.get(t) or ESP.phonemize([t])[0].strip().replace('^','')
    p=p.replace('tʃ','ʧ').replace('dʒ','ʤ').replace('ˈ','').replace('ˌ','').replace(' ','')
    p=re.sub('eɪŋ(?=[ʧʤtdkgɡpbsʃʒzfvmnlr])','Ẽ',p)
    out=[]
    while p:
        for a,b in MAP:
            if p.startswith(a):out+=b;p=p[len(a):];break
        else:out.append(p[0]);p=p[1:]
    return out
ON2={('p','r'),('b','r'),('t','r'),('d','r'),('k','r'),('g','r'),('f','r'),('p','l'),('k','l'),('b','l')}
def split(ph,n,t):
    v=[i for i,x in enumerate(ph) if x in VOW]
    # junta vogais extras (elisao) ate bater o numero de silabas
    while len(v)>n:
        c=[k for k in range(len(v)-1) if v[k+1]==v[k]+1]
        if not c:break
        k=c[0];a,b=ph[v[k]],ph[v[k+1]]
        if a==b:ph.pop(v[k])
        elif a in('i',):ph[v[k]]='y'
        elif a in('u','o'):ph[v[k]]='w'
        else:ph.pop(v[k])
        v=[i for i,x in enumerate(ph) if x in VOW]
    while len(v)<n:
        k=max((i for i,x in enumerate(ph) if x in('w','y')),default=None)
        if k is None:break
        ph[k]={'w':'u','y':'i'}[ph[k]];v=[i for i,x in enumerate(ph) if x in VOW]
    assert len(v)==n,(t,ph,n)
    cuts=[0]
    for a,b in zip(v,v[1:]):
        m=ph[a+1:b]
        if not m:cuts.append(b)
        elif len(m)>=2 and m[-1] in('y','w') and m[-2] not in('y','w'):cuts.append(b-2)
        elif len(m)>=2 and tuple(m[-2:]) in ON2:cuts.append(b-2)
        elif m[-1] in('y','w') and len(m)==1:cuts.append(b)
        else:cuts.append(b-1)
    cuts.append(len(ph));return [ph[a:b] for a,b in zip(cuts,cuts[1:])]
NM=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def build(out,harm=None,only=None,seed=1,debug=False):
    nt=[]
    for n,i,t0,g in lines():
        if only and n not in only:continue
        for tx,sy in g:
            S=split(phones(tx),len(sy),tx)
            if debug:print(tx,S,end=' | ')
            for (s,t,d,m),p in zip(sy,S):
                a=round(t/E8*240);nt.append([p,m if not harm else harm(m),a,round(d*240/E8)])
    for x,y in zip(nt,nt[1:]):
        gap=y[2]-x[2]-x[3]
        if gap<0:x[3]+=gap
        elif gap<=120:x[3]+=gap
    notes=[];pos=0
    for p,m,a,d in nt:
        notes.append({"lyric":"la["+" ".join("pt/"+q for q in p)+"]","pitch":NM[m%12]+str(m//12-1),"start_ticks":a,"duration_ticks":d})
    return nt,notes

def render(out,harm=None,only=None,seed=1):
    import soundfile as sf,numpy as np
    nt,notes=build(out,harm,only);N=[];pos=0;first=True
    for x in notes:
        N.append({"lyric":x["lyric"],"tone":x["pitch"],"duration":x["duration_ticks"],"position":x["start_ticks"]})
    json.dump({"bpm":BPM,"singer":SG,"phonemizer":"OpenUtau.Core.DiffSinger.DiffSingerPortuguesePhonemizer","notes":N},open(out+'.json','w'),ensure_ascii=False)
    e=dict(os.environ,DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1")
    for c in([OU,'ustx',out+'.json','--out',out+'.ustx'],[OU,'render',out+'.ustx','--singer',SG,'--load-pitch','untuned','--steps','20','--steps-variance','40','--steps-pitch','10','--seed',str(seed),'--out',out]):
        r=subprocess.run(c,capture_output=True,text=True,env=e)
        j=r.stdout.strip();print(c[1],r.returncode,j[-300:] if r.returncode==0 else (j[:1500],r.stderr[-1500:]))
        if r.returncode:return
if __name__=="__main__":
    render(sys.argv[1],only=sys.argv[2].split(',') if len(sys.argv)>2 else None)

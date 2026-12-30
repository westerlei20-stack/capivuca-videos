import sys,os
sys.path.insert(0,os.getcwd());sys.argv=['x',sys.argv[1]]+sys.argv[2:]
src=open('asr.py').read().split("x,sr=sf.read")[0];exec(src)
x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1)
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
for n,i,t0,g in lines():
    if only and n not in only:continue
    a=g[0][1][0][1];e=g[-1][1][-1];k=n if n in DISP else 'r'
    print(n,i,"|",DISP[k][i],"|",rec(x[int(max(0,a-.4)*sr):int((e[1]+e[2]+.2)*sr)],sr))

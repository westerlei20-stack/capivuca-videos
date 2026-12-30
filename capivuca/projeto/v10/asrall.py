import sys,os
sys.path.insert(0,os.getcwd());sys.argv=['x',sys.argv[1]]
src=open('asr.py').read().split("x,sr=sf.read")[0];exec(src)
x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1)
for n,i,t0,g in lines():
    if n[0]!='r':continue
    a=g[0][1][0][1];e=g[-1][1][-1];print(n,i,"|",DISP['r'][i],"|",rec(x[int(max(0,a-.4)*sr):int((e[1]+e[2]+.1)*sr)],sr))

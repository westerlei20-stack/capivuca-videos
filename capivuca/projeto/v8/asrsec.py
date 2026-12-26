import sys,os
sys.path.insert(0,os.getcwd());sys.argv=['x',sys.argv[1]]
src=open('asr.py').read().split("x,sr=sf.read")[0];exec(src)
x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1)
for n,b,l in SECT:
    if n in('intro','fim'):continue
    for h in(0,1):
        a=(b+h*l/2)*BAR-.7;e=(b+(h+1)*l/2)*BAR
        print(n,h,'|',rec(x[int(a*sr):int(e*sr)],sr))

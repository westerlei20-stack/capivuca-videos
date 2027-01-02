import sys,os
sys.path.insert(0,os.getcwd());sys.argv=['x','solo.wav']
src=open('asr.py').read().split("x,sr=sf.read")[0];exec(src)
import numpy as np,subprocess
x,sr=sf.read('solo.wav');x=x if x.ndim==1 else x.mean(1)
def slow(y,f=.8):
    sf.write('/tmp/claude-0/s.wav',y,sr);subprocess.run(f'ffmpeg -v error -y -i /tmp/claude-0/s.wav -af atempo={f} /tmp/claude-0/s2.wav',shell=True);return sf.read('/tmp/claude-0/s2.wav')[0]
only=sys.argv[2:] 
for n,i,t0,g in lines():
    if n in('r2','r3'):continue
    a=g[0][1][0][1];e=g[-1][1][-1];y=x[int(max(0,a-.4)*sr):int((e[1]+e[2]+.2)*sr)]
    print(n,i,"|",DISP[n if n in DISP else 'r'][i],"|",rec(y,sr),"|",rec(slow(y),sr))

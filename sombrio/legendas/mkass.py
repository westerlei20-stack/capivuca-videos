import json,sys,textwrap
# lines: [start,end,text]
data=json.load(open(sys.argv[1])); out=sys.argv[2]
def t(s):
    h=int(s//3600); m=int(s%3600//60); sec=s%60
    return f"{h}:{m:02d}:{sec:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Leg,Poppins ExtraBold,90,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,8,3,2,60,60,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
for i,(a,b,txt) in enumerate(data):
    nxt=data[i+1][0] if i+1<len(data) else 99
    b=min(b+0.7,nxt-0.05)
    wrapped=r"\N".join(textwrap.wrap(txt,18))
    ev.append(f"Dialogue: 0,{t(max(0,a-0.1))},{t(b)},Leg,,0,0,0,,{{\\fad(80,80)}}{wrapped}")
open(out,"w").write(hdr+"\n".join(ev)+"\n")

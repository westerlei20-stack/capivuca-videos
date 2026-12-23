import cairocffi as ca,sys
def h(x,a=1):x=x.lstrip('#');return tuple(int(x[i:i+2],16)/255 for i in(0,2,4))+(a,)
def rr(c,x,y,w,hh,r):
    from math import pi
    c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+hh-r,r,0,pi/2);c.arc(x+r,y+hh-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def joinha(c,x,y,s):
    # maozinha de joinha simples
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-30,-5,60,55,14);c.set_source_rgba(*h('#FFD84A'));c.fill_preserve();c.set_source_rgba(*h('#4A2A9A'));c.set_line_width(5);c.stroke()
    rr(c,-12,-48,26,52,12);c.set_source_rgba(*h('#FFD84A'));c.fill_preserve();c.set_source_rgba(*h('#4A2A9A'));c.stroke()
    rr(c,-48,0,20,50,8);c.set_source_rgba(*h('#FF8FA3'));c.fill_preserve();c.set_source_rgba(*h('#4A2A9A'));c.stroke()
    c.restore()
def faixa(out,W,linhas,fs):
    tmp=ca.ImageSurface(ca.FORMAT_ARGB32,10,10);t=ca.Context(tmp);t.select_font_face('Poppins',0,1);t.set_font_size(fs)
    ws=[t.text_extents(l)[4] for l in linhas];lh=fs*1.25;bw=max(ws)+fs*3.1;bh=lh*len(linhas)+fs*.7
    s=ca.ImageSurface(ca.FORMAT_ARGB32,W,int(bh+30));c=ca.Context(s);x0=(W-bw)/2
    rr(c,x0,10,bw,bh,bh/2 if len(linhas)==1 else 40);c.set_source_rgba(*h('#4A2A9A',.92));c.fill_preserve();c.set_source_rgba(*h('#FFD84A'));c.set_line_width(6);c.stroke()
    joinha(c,x0+fs*1.15,10+bh/2+2,fs/62)
    c.select_font_face('Poppins',0,1);c.set_font_size(fs)
    for i,(l,w) in enumerate(zip(linhas,ws)):
        c.move_to(x0+fs*2.4+(max(ws)-w)/2,10+fs*.35+lh*(i+.8));c.set_source_rgba(1,1,1,1);c.show_text(l)
    s.write_to_png(out)
faixa('h.png',1920,["Não esqueça de deixar seu joinha e seguir nosso canal!"],50)
faixa('v.png',1080,["Não esqueça de deixar seu joinha","e seguir nosso canal!"],48)

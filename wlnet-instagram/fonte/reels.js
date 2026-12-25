// Reel animado da WLNET. Uso: node reels.js   (gera posts/12-reel-fofoca.mp4)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const b64 = f => fs.readFileSync(path.join(__dirname, f)).toString('base64'), OUT = path.join(__dirname, '../posts');
const base = `<meta charset=utf-8><style>@font-face{font-family:IS;src:url(data:font/woff2;base64,${b64('is.woff2')});font-weight:400 700}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#04242e;font-family:IS}svg{display:block}text{font-family:IS}</style><svg id="s" viewBox="0 0 1080 1920" width="1080" height="1920"></svg><script>
const LOGO='data:image/png;base64,${b64('logo.png')}',S=document.getElementById('s');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>1-Math.pow(1-cl(x),3),mix=(a,b,k)=>a+(b-a)*k,vis=(t,a,b)=>ez((t-a)/.3)*(1-ez((t-b+.2)/.2));
const cor=(a,b,k)=>'rgb('+[1,3,5].map(i=>Math.round(mix(parseInt(a.substr(i,2),16),parseInt(b.substr(i,2),16),k)))+')';
const txt=(ls,y,o={})=>'<g opacity="'+(o.op??1)+'" transform="translate(0 '+(1-(o.op??1))*30+')" font-weight="700" letter-spacing="'+(-(o.s||112)*.04)+'" font-size="'+(o.s||112)+'" fill="'+(o.c||'#fff')+'">'+ls.map((l,i)=>'<text x="90" y="'+(y+i*(o.s||112)*1.02)+'">'+l+'</text>').join('')+'</g>';
</script>`;
const fofoca = base + `<script>
const rosto=(o)=>'<g transform="translate('+o.x+' '+o.y+') rotate('+(o.r||0)+')">'+(o.longo?'<path d="M-150-40C-170-230 170-230 150-40L176 190H-176z" fill="'+o.cab+'"/>':'')
 +'<path d="M-170 330C-170 190-80 170 0 170S170 190 170 330z" fill="'+o.roupa+'"/><rect x="-38" y="96" width="76" height="100" rx="34" fill="'+o.pele+'"/><ellipse rx="112" ry="132" fill="'+o.pele+'"/>'
 +(o.longo?'<path d="M-116-20C-110-150 110-150 116-20C60-60 20-90-10-96C-40-70-80-50-116-20z" fill="'+o.cab+'"/>':'<path d="M-118-20C-140-190 140-190 118-20C90-80 40-96 0-92S-90-80-118-20z" fill="'+o.cab+'"/>')
 +[-44,44].map((x,i)=>'<ellipse cx="'+x+'" cy="-6" rx="22" ry="'+Math.max(2,24*o.olho[i])+'" fill="#fff"/><circle cx="'+(x+(o.dx||0))+'" cy="-4" r="'+(o.olho[i]>.35?11:0)+'" fill="#04242e"/><path d="M'+(x-24)+' '+(-44-(o.sob||0))+'q24-14 48 0" stroke="'+o.cab+'" stroke-width="9" fill="none" stroke-linecap="round"/>').join('')
 +(o.boca>0?'<ellipse cx="0" cy="66" rx="'+(o.bw||34)+'" ry="'+o.boca+'" fill="#6b1f2a"/>':'<path d="'+(o.reta?'M-30 68h60':'M-36 58q36 32 72 0')+'" stroke="#6b1f2a" stroke-width="9" fill="none" stroke-linecap="round"/>')+'</g>';
const F=[[0,2.1,'Menino, você não sabe'],[2.1,4,'aí ele virou pra mim'],[4,6.1,'e foi ASSIM que acabou!']];
window.quadro=t=>{const volta=t>7.7,fala=t<6.1,fim=ez((t-10.2)/.35),b=fala?14+16*Math.abs(Math.sin(t*11)*Math.sin(t*4.3)):0,pisca=(t%2.7)>2.58?.08:1;
 let h='<rect width="1080" height="1920" fill="#37d3df"/>'+txt(['Contei a fofoca','inteira e a internet','tinha travado'],345,{s:100,c:'#04242e'});
 h+='<defs><clipPath id="a"><rect x="90" y="590" width="840" height="470" rx="44"/></clipPath><clipPath id="b"><rect x="90" y="1090" width="840" height="470" rx="44"/></clipPath></defs>';
 // amiga (travada)
 h+='<g clip-path="url(#a)"><rect x="90" y="590" width="840" height="470" fill="#ffcd22"/>'+rosto(volta?{x:510,y:810+Math.sin(t*9)*3,pele:'#8d5a3b',cab:'#23130d',roupa:'#fff',olho:[1,1],boca:t<9.6?10+14*Math.abs(Math.sin(t*10)):0,sob:12}:{x:540,y:826,r:9,longo:0,pele:'#8d5a3b',cab:'#23130d',roupa:'#fff',olho:[.16,.6],boca:30,bw:20,dx:9});
 if(!volta){h+='<g fill="#04242e" opacity=".17">'+[...Array(16)].map((_,i)=>'<rect x="'+(90+(i*197)%800)+'" y="'+(600+(i*131)%440)+'" width="'+(60+(i*37)%120)+'" height="18"/>').join('')+'</g>';if(t>6.1)h+='<rect x="90" y="590" width="840" height="470" fill="#04242e" opacity=".55"/><g transform="translate(510 800) rotate('+t*300+')"><circle r="46" fill="none" stroke="#fff" stroke-width="13" stroke-dasharray="190 100" stroke-linecap="round"/></g><text x="510" y="920" text-anchor="middle" font-size="46" font-weight="600" fill="#fff">Reconectando...</text>'}
 h+='</g>';
 // você
 h+='<g clip-path="url(#b)"><rect x="90" y="1090" width="840" height="470" fill="#0b4152"/>'+rosto({x:510+(fala?Math.sin(t*5)*16:0),y:1296+(fala?Math.sin(t*8)*7:0),r:fala?Math.sin(t*4)*5:0,longo:1,pele:'#e0a97e',cab:'#7a3b1d',roupa:'#ffcd22',olho:volta&&t>8.6?[.45,.45]:[pisca,pisca],boca:b,reta:volta&&t>8.6,sob:fala?14:0})+'</g>';
 const leg=(s,y)=>'<rect x="'+(510-s.length*14.5-34)+'" y="'+(y-58)+'" width="'+(s.length*29+68)+'" height="84" rx="20" fill="#04242e"/><text x="510" y="'+y+'" text-anchor="middle" font-size="52" font-weight="700" letter-spacing="-1" fill="#fff">'+s+'</text>';
 for(const [a,c,s] of F)if(t>=a&&t<c)h+=leg(s,1520);if(volta)h+=leg(t<8.7?'Oi? Travou aqui.':'Começa de novo?',1020);
 h+='<g opacity="'+fim+'"><rect width="1080" height="1920" fill="#04242e"/>'+txt(['Fofoca boa','precisa de','internet boa'],520,{s:136})+txt(['Fibra a partir de R$ 79 por mês'],960,{s:54,c:'#37d3df'})+txt(['(62) 4103-5525'],1100,{s:112,c:'#ffcd22'})+'<image href="'+LOGO+'" x="90" y="1190" width="420"/></g>';S.innerHTML=h}</script>`;
(async () => {
 const b = await chromium.launch();
 await Promise.all([['12-reel-fofoca', fofoca, 13.5, 6.5, 'anullsrc=r=44100:cl=stereo', 'anull']].map(async ([n, h, D, capa, som, filtro]) => {
  const q = fs.mkdtempSync('/tmp/reel-'), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on('pageerror', e => console.log(n, e.message));
  await pg.setContent(h); await pg.evaluate(() => { quadro(0); return document.fonts.ready });
  for (let i = 0; i < D * 30; i++) { await pg.evaluate(t => quadro(t), i / 30); await pg.screenshot({ path: `${q}/${String(i).padStart(4, 0)}.jpg`, type: 'jpeg', quality: 92 }); }
  execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${q}/%04d.jpg -f lavfi -t ${D} -i "${som}" -af "${filtro}" -t ${D} -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -movflags +faststart "${OUT}/${n}.mp4"`);
  fs.copyFileSync(`${q}/${String(capa * 30).padStart(4, 0)}.jpg`, `${OUT}/${n}-capa.jpg`); fs.rmSync(q, { recursive: true }); }));
 await b.close();
})();

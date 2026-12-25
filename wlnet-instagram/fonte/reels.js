// Reels animados da WLNET. Uso: node reels.js   (gera posts/12-reel-fofoca.mp4 e posts/13-reel-chuva.mp4)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const b64 = f => fs.readFileSync(path.join(__dirname, f)).toString('base64'), OUT = path.join(__dirname, '../posts');
const base = `<meta charset=utf-8><style>@font-face{font-family:IS;src:url(data:font/woff2;base64,${b64('is.woff2')});font-weight:400 700}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#04242e;font-family:IS}svg{display:block}text{font-family:IS}</style><svg id="s" viewBox="0 0 1080 1920" width="1080" height="1920"></svg><script>
const LOGO='data:image/png;base64,${b64('logo.png')}',S=document.getElementById('s');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>1-Math.pow(1-cl(x),3),mix=(a,b,k)=>a+(b-a)*k,vis=(t,a,b)=>ez((t-a)/.3)*(1-ez((t-b+.2)/.2));
const cor=(a,b,k)=>'rgb('+[1,3,5].map(i=>Math.round(mix(parseInt(a.substr(i,2),16),parseInt(b.substr(i,2),16),k)))+')';
const txt=(ls,y,o={})=>'<g opacity="'+(o.op??1)+'" transform="translate(0 '+(1-(o.op??1))*30+')" font-weight="700" letter-spacing="'+(-(o.s||112)*.04)+'" font-size="'+(o.s||112)+'" fill="'+(o.c||'#fff')+'">'+ls.map((l,i)=>'<text x="90" y="'+(y+i*(o.s||112)*1.02)+'">'+l+'</text>').join('')+'</g>';
</script>`;
const chuva = base + `<script>
const G=1570;
const tecnico=(x,y,b)=>'<g transform="translate('+x+' '+y+')"><g stroke-linecap="round" fill="none">'
 +'<path d="M-24-150L-28'+(b?-40:-6)+'M24-150L'+(b?'34-84':'28-6')+'" stroke="#2b6a7b" stroke-width="42"/>'
 +'</g><rect x="-62" y="-330" width="124" height="196" rx="40" fill="#00a9bd"/><rect x="-62" y="-236" width="124" height="22" fill="#ffcd22"/><path d="M-40-326L-14-236M40-326L14-236" stroke="#ffcd22" stroke-width="12"/>'+(b?'<path d="M56-226Q110-250 62-262" stroke="#04242e" stroke-width="10" fill="none"/>':'')
 +(b?'<path d="M-46-296L-30-400M46-296L62-380" stroke="#00a9bd" stroke-width="36" stroke-linecap="round"/><circle cx="-28" cy="-412" r="20" fill="#c98b5f"/><circle cx="64" cy="-392" r="20" fill="#c98b5f"/>':'<path d="M-50-290L-66-216L10-206M50-290L66-216L-6-196" stroke="#0091a3" stroke-width="34" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
 +'<circle cx="0" cy="-382" r="52" fill="#c98b5f"/><path d="M-60-388a60 60 0 0 1 120 0z" fill="#ffcd22"/><rect x="-74" y="-398" width="148" height="16" rx="8" fill="#e8b400"/>'
 +(b?'':'<circle cx="-18" cy="-368" r="6" fill="#04242e"/><circle cx="18" cy="-368" r="6" fill="#04242e"/><path d="M-14-344h28" stroke="#04242e" stroke-width="6" stroke-linecap="round"/>')+'</g>';
window.quadro=t=>{const sol=ez((t-8.6)/1.4),ch=1-sol,raio=(t>3.7&&t<3.8)||(t>3.95&&t<4.1)?1:0,luz=ez((t-11)/.4),sobe=ez((t-9.6)/1.6);
 let h='<defs><linearGradient id="c" x2="0" y2="1"><stop stop-color="'+cor('#04242e','#0a7f92',sol)+'"/><stop offset="1" stop-color="'+cor('#14505f','#8be3ea',sol)+'"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#c)"/><rect width="1080" height="1920" fill="#fff" opacity="'+raio*.45+'"/>';
 h+='<circle cx="850" cy="'+mix(1300,860,sol)+'" r="90" fill="#ffcd22" opacity="'+sol+'"/>';
 for(const [x,w,a] of [[0,170,260],[180,130,360],[600,150,300],[900,180,380]])h+='<rect x="'+x+'" y="'+(G-a)+'" width="'+w+'" height="'+a+'" fill="'+cor('#0b3a47','#3fa9b7',sol)+'"/>';
 h+='<rect y="'+G+'" width="1080" height="400" fill="'+cor('#06303c','#0b5564',sol)+'"/><ellipse cx="560" cy="'+(G+70)+'" rx="230" ry="20" fill="#37d3df" opacity="'+ch*.25+'"/>';
 // casa
 h+='<rect x="70" y="'+(G-250)+'" width="330" height="250" fill="#edf5f6"/><path d="M40 '+(G-240)+'L235 '+(G-390)+'L430 '+(G-240)+'z" fill="#c2410c"/><rect x="110" y="'+(G-190)+'" width="110" height="90" rx="8" fill="'+cor('#1b4a57','#ffcd22',luz)+'"/><rect x="265" y="'+(G-190)+'" width="85" height="190" rx="8" fill="#00a9bd"/>';
 // poste e fios
 h+='<path d="M0 905Q400 985 820 905T1080 930M0 955Q400 1035 820 955T1080 980" stroke="#021a22" stroke-width="7" fill="none"/><rect x="806" y="850" width="28" height="'+(G-850)+'" fill="#8a9ea3"/><rect x="720" y="895" width="200" height="20" rx="6" fill="#5d7378"/>';
 h+='<path d="M820 1080Q600 1230 300 '+(G-300)+'" stroke="'+cor('#4b6a72','#37d3df',luz)+'" stroke-width="'+(8+luz*4)+'" fill="none"/>'+(luz?'<circle cx="'+mix(820,300,(t*.9)%1)+'" cy="'+mix(1080,G-300,Math.pow((t*.9)%1,.8))+'" r="15" fill="#fff"/>':'');
 // escada
 h+='<g stroke="'+cor('#c5a200','#ffcd22',sol)+'" stroke-width="13" stroke-linecap="round"><path d="M700 '+G+'L786 1080M780 '+G+'L846 1080"/>'+[...Array(9)].map((_,i)=>{const k=i/9+.05;return '<path d="M'+mix(700,786,k)+' '+mix(G,1080,k)+'H'+mix(780,846,k)+'"/>'}).join('')+'</g>';
 h+=sobe>0?tecnico(mix(560,770,cl(sobe*2)),mix(G,G-190,cl(sobe*2-1)),sobe>.5):tecnico(560,G+Math.sin(t*3)*2,0);
 if(t>3.4&&t<8.6){const a=vis(t,3.4,6),b=vis(t,6,8.6);h+='<g opacity="'+a+'"><path d="M880 780l-70 120h52l-30 100 104-140h-56l36-80z" fill="#ffcd22" stroke="#04242e" stroke-width="8" stroke-linejoin="round"/></g><g opacity="'+b+'" fill="#37d3df">'+[0,1,2,3].map(i=>{const k=(t*.8+i*.25)%1;return '<path transform="translate('+mix(786,700,k)+' '+mix(1090,G-20,k)+')" d="M0-24c12 18 16 24 16 32a16 16 0 0 1-32 0c0-8 4-14 16-32z"/>'}).join('')+'</g>'}
 let r='';for(let i=0;i<130;i++){const x=(i*173.3)%1180,y=((i*311.7)+t*1900*(1+(i%5)*.08))%2050-80;r+='M'+x+' '+y+'l-14 62'}h+='<path d="'+r+'" stroke="#bfeef3" stroke-width="4" stroke-linecap="round" opacity="'+ch*.5+'"/>';
 h+=txt(['Choveu e o técnico','não subiu no poste?'],340,{op:t<.4?1:1-ez((t-3.2)/.2),s:104});
 h+=txt(['Poste molhado','aumenta o risco','de choque'],320,{op:vis(t,3.4,6)})+txt(['E a escada','molhada escorrega'],340,{s:102,op:vis(t,6,8.6)});
 h+=txt(['Passou a chuva,','a equipe sobe'],340,{op:vis(t,8.8,11.6)})+txt(['Mande para quem','está esperando','o técnico'],310,{op:ez((t-11.6)/.3)});
 h+='<g opacity="'+ez((t-12)/.4)+'"><rect x="90" y="590" width="390" height="136" rx="26" fill="#fff"/><image href="'+LOGO+'" x="120" y="609" width="330"/></g>';S.innerHTML=h}</script>`;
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
 await Promise.all([['12-reel-fofoca', fofoca, 13.5, 6.5, 'anullsrc=r=44100:cl=stereo', 'anull'], ['13-reel-chuva', chuva, 14.5, 1, 'anoisesrc=c=pink:r=44100:a=0.35', 'highpass=f=500,lowpass=f=6500,afade=t=in:d=0.3,afade=t=out:st=8.6:d=1.4,aformat=channel_layouts=stereo']].map(async ([n, h, D, capa, som, filtro]) => {
  const q = fs.mkdtempSync('/tmp/reel-'), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on('pageerror', e => console.log(n, e.message));
  await pg.setContent(h); await pg.evaluate(() => { quadro(0); return document.fonts.ready });
  for (let i = 0; i < D * 30; i++) { await pg.evaluate(t => quadro(t), i / 30); await pg.screenshot({ path: `${q}/${String(i).padStart(4, 0)}.jpg`, type: 'jpeg', quality: 92 }); }
  execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${q}/%04d.jpg -f lavfi -t ${D} -i "${som}" -af "${filtro}" -t ${D} -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -movflags +faststart "${OUT}/${n}.mp4"`);
  fs.copyFileSync(`${q}/${String(capa * 30).padStart(4, 0)}.jpg`, `${OUT}/${n}-capa.jpg`); fs.rmSync(q, { recursive: true }); }));
 await b.close();
})();

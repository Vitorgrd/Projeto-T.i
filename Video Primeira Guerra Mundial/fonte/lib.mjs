import {createCanvas,GlobalFonts,Path2D} from '@napi-rs/canvas';
import fs from 'fs';
const F='node_modules/@fontsource/';
GlobalFonts.registerFromPath(F+'lilita-one/files/lilita-one-latin-400-normal.woff2','Lilita');
GlobalFonts.registerFromPath(F+'bangers/files/bangers-latin-400-normal.woff2','Bangers');
export {Path2D,createCanvas};
export const INK='#1d1436',CREAM='#fff3d6',RED='#e63946',YEL='#ffc531',TEAL='#22b8a6',BLUE='#3a6ff0',NAVY='#1f1b4d',ORG='#ff7b2e',GRN='#4caf50';
export let g; export const setG=c=>g=c;
export const PI=Math.PI,TAU=PI*2,sin=Math.sin,cos=Math.cos,abs=Math.abs,min=Math.min,max=Math.max;
export const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x;
export const lerp=(a,b,k)=>Array.isArray(a)?a.map((v,i)=>v+(b[i]-v)*k):a+(b-a)*k;
export const E={lin:x=>x,io:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out:x=>1-Math.pow(1-x,3),in:x=>x*x*x,back:x=>1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2),sine:x=>.5-.5*cos(PI*x),
 el:x=>x<=0?0:x>=1?1:Math.pow(2,-9*x)*sin((x*10-.75)*TAU/3)+1,bo:x=>{const n=7.5625,d=2.75;return x<1/d?n*x*x:x<2/d?n*(x-=1.5/d)*x+.75:x<2.5/d?n*(x-=2.25/d)*x+.9375:n*(x-=2.625/d)*x+.984375}};
// keyframes: [t,value,ease]
export const K=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const a=k[i-1],b=k[i];return lerp(a[1],b[1],(b[2]||E.io)((t-a[0])/(b[0]-a[0])))}return k[k.length-1][1]};
export const pr=(t,a,d,e=E.io)=>e(cl((t-a)/d));
export const pop=(t,a,d=.6)=>t<a?0:E.el(cl((t-a)/d));
export const rnd=n=>{const x=sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const at=(x,y,s,r,f)=>{g.save();g.translate(x,y);if(r)g.rotate(r);if(s!==1)Array.isArray(s)?g.scale(s[0],s[1]):g.scale(s,s);f();g.restore()};
export const P=f=>{const p=new Path2D();f(p);return p};
export const S=d=>new Path2D(d);
const cache={};export const sv=d=>cache[d]??=new Path2D(d);
g=null;
export const ol=(p,fill,lw=8,ink=INK)=>{if(typeof p=='string')p=sv(p);g.lineJoin='round';g.lineCap='round';if(fill){g.fillStyle=fill;g.fill(p)}if(lw){g.strokeStyle=ink;g.lineWidth=lw;g.stroke(p)}};
export const shade=(p,dx=16,dy=6,a=.16)=>{if(typeof p=='string')p=sv(p);g.save();g.clip(p);const q=new Path2D();q.rect(-3000,-3000,6000,6000);g.translate(-dx,-dy);q.addPath(p);g.fillStyle=`rgba(29,10,60,${a})`;g.fill(q,'evenodd');g.restore()};
export const sol=(p,fill,lw=8,dx=16,dy=6)=>{if(typeof p=='string')p=sv(p);g.fillStyle=fill;g.fill(p);shade(p,dx,dy);ol(p,null,lw)};
export const ell=(x,y,a,b=a,r=0)=>P(p=>p.ellipse(x,y,max(a,.01),max(b,.01),r,0,TAU));
export const rr=(x,y,w,h,r=16)=>P(p=>p.roundRect(x,y,w,h,r));
export const poly=a=>P(p=>{a.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath()});
export const line=(a,c,w)=>{g.beginPath();a.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke()};
export const rect=(c,x=-200,y=-200,w=2320,h=1480)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};
export const alpha=(a,f)=>{if(a<=.003)return;g.save();g.globalAlpha*=cl(a);f();g.restore()};
export const grad=(y0,y1,...c)=>{const G=g.createLinearGradient(0,y0,0,y1);c.forEach((q,i)=>G.addColorStop(i/(c.length-1),q));return G};
export const rad=(x,y,r,...c)=>{const G=g.createRadialGradient(x,y,0,x,y,max(r,.1));c.forEach((q,i)=>G.addColorStop(i/(c.length-1),q));return G};
export const text=(s,x,y,sz,c=CREAM,o={})=>{g.font=`${sz}px ${o.f||'Lilita'}`;g.textAlign=o.a||'center';g.textBaseline='middle';g.lineJoin='round';
 if(o.sh!==0){g.fillStyle=g.strokeStyle=o.shc||'rgba(20,8,45,.55)';g.lineWidth=o.lw??sz*.2;if(g.lineWidth)g.strokeText(s,x,y+sz*.09);g.fillText(s,x,y+sz*.09)}
 if(o.lw!==0){g.strokeStyle=o.ink||INK;g.lineWidth=o.lw??sz*.2;g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)};
export const big=(s,x,y,sz,t,t0,c,o={})=>{const k=pop(t,t0,.7);if(t<t0)return;const out=o.out?pr(t,o.out,.25,E.in):0;if(out>=1)return;at(x,y,k*(1-out),(o.r||0)+(1-cl((t-t0)*4))*.12,()=>text(s,0,0,sz,c,o))};
// letters dropping one by one
export const drop=(s,x,y,sz,t,t0,c,o={})=>{g.font=`${sz}px ${o.f||'Lilita'}`;const w=[...s].map(q=>g.measureText(q).width),W=w.reduce((a,b)=>a+b,0);let X=x-W/2;[...s].forEach((q,i)=>{const a=t0+i*(o.st||.035);if(t>=a&&q!=' '){const k=pr(t,a,.45,E.back);at(X+w[i]/2,y-(1-k)*120+sin(t*3+i*.6)*sz*.02,[1,.5+.5*k],(1-k)*.5,()=>text(q,0,0,sz,c,o))}X+=w[i]})};
export const cam=(x,y,z,r,f)=>{g.save();g.translate(960,540);g.rotate(r||0);g.scale(z,z);g.translate(-x,-y);f();g.restore()};
export const shake=(t,t0,d=.5,a=26)=>{const k=1-cl((t-t0)/d);return t<t0||k<=0?[0,0]:[sin(t*83)*a*k*k,cos(t*71)*a*k*k]};
export const rays=(x,y,c,n,t,r=1700)=>{g.fillStyle=c;for(let i=0;i<n;i++){const a=i/n*TAU+t*.1;g.beginPath();g.moveTo(x,y);g.lineTo(x+cos(a)*r,y+sin(a)*r);g.lineTo(x+cos(a+PI/n)*r,y+sin(a+PI/n)*r);g.fill()}};
export const star=(x,y,n,r1,r2,rot=0)=>P(p=>{for(let i=0;i<n*2;i++){const r=i%2?r2:r1,a=rot-PI/2+i*PI/n;p[i?'lineTo':'moveTo'](x+cos(a)*r,y+sin(a)*r)}p.closePath()});
export const cloud=(x,y,s,c='#fff',a=1)=>alpha(a,()=>at(x,y,s,0,()=>{g.fillStyle=c;g.beginPath();for(const[u,v,r]of[[-70,0,42],[-20,-28,58],[45,-14,48],[88,8,32]]){g.moveTo(u+r,v);g.arc(u,v,r,0,TAU)}g.rect(-80,0,175,40);g.fill()}));
export const puff=(x,y,t,t0,s=1,c='#fff',d=.8,n=9,sd=1)=>{const k=(t-t0)/d;if(k<0||k>1)return;for(let i=0;i<n;i++){const a=i/n*TAU+rnd(sd+i),r=(40+90*rnd(i+sd*3))*E.out(k)*s;g.fillStyle=c;g.globalAlpha=1;g.beginPath();g.arc(x+cos(a)*r,y+sin(a)*r*.7,(1-k)*36*s*(.6+rnd(i*7+sd)),0,TAU);g.fill()}};
export const boom=(x,y,t,t0,s=1,d=.9)=>{const k=(t-t0)/d;if(k<0||k>1)return;const e=E.out(cl(k*1.6)),f=1-E.in(k);at(x,y,s*f,k*.3,()=>{ol(star(0,0,13,260*e,165*e),RED,10);ol(star(0,0,11,195*e,120*e,.2),ORG,0);ol(star(0,0,9,130*e,75*e,.4),'#fff2b0',0)});puff(x,y,t,t0+.05,s*2,'#6b5a78',d*1.3,10)};
export const spark=(x,y,t,s=1)=>{at(x,y,s,0,()=>{g.fillStyle=rad(0,0,110,'rgba(255,230,120,.8)','rgba(255,150,30,.25)','rgba(255,120,30,0)');g.beginPath();g.arc(0,0,110,0,TAU);g.fill();ol(star(0,0,8,42+sin(t*50)*9,16,t*9),'#fff6c2',0);for(let i=0;i<9;i++){const p=(t*2.2+rnd(i))%1,a=rnd(i*3+Math.floor(t*2.2+rnd(i)))*TAU;g.fillStyle=i%2?YEL:ORG;g.beginPath();g.arc(cos(a)*p*95,sin(a)*p*95+p*p*40,(1-p)*8,0,TAU);g.fill()}})};
// ---------- bandeiras
const hs=(w,h,c)=>c.forEach((q,i)=>{g.fillStyle=q;g.fillRect(-w/2,-h/2+h*i/c.length,w,h/c.length+.5)}),vs=(w,h,c)=>c.forEach((q,i)=>{g.fillStyle=q;g.fillRect(-w/2+w*i/c.length,-h/2,w/c.length+.5,h)});
export const flagIn={DEU:(w,h)=>hs(w,h,['#222','#fff','#d62839']),AUH:(w,h)=>{hs(w,h,['#d62839','#fff','#d62839']);g.fillStyle='#2f8f4e';g.fillRect(0,h/6,w/2,h/3)},FRA:(w,h)=>vs(w,h,['#2546b0','#fff','#e0303f']),RUS:(w,h)=>hs(w,h,['#fff','#2b50c4','#dc2f3c']),ITA:(w,h)=>vs(w,h,['#2a9d4a','#fff','#d62839']),SRB:(w,h)=>hs(w,h,['#d62839','#2b4aa8','#fff']),BEL:(w,h)=>vs(w,h,['#222','#ffd23c','#e0303f']),
GBR:(w,h)=>{g.fillStyle='#23398f';g.fillRect(-w/2,-h/2,w,h);line([[-w/2,-h/2],[w/2,h/2]],'#fff',h*.2);line([[w/2,-h/2],[-w/2,h/2]],'#fff',h*.2);line([[-w/2,-h/2],[w/2,h/2]],'#d62839',h*.07);line([[w/2,-h/2],[-w/2,h/2]],'#d62839',h*.07);g.fillStyle='#fff';g.fillRect(-w*.1,-h/2,w*.2,h);g.fillRect(-w/2,-h*.17,w,h*.34);g.fillStyle='#d62839';g.fillRect(-w*.055,-h/2,w*.11,h);g.fillRect(-w/2,-h*.1,w,h*.2)},
TUR:(w,h)=>{g.fillStyle='#d62839';g.fillRect(-w/2,-h/2,w,h);ol(ell(-w*.08,0,h*.27),'#fff',0);ol(ell(-w*.02,0,h*.21),'#d62839',0);ol(star(w*.16,0,5,h*.14,h*.06,-.3),'#fff',0)},
USA:(w,h)=>{hs(w,h,['#d62839','#fff','#d62839','#fff','#d62839','#fff','#d62839']);g.fillStyle='#2a3f94';g.fillRect(-w/2,-h/2,w*.45,h*.57);for(let i=0;i<6;i++)ol(star(-w/2+w*(.08+.14*(i%3)),-h/2+h*(.15+.26*(i>2)),5,h*.08,h*.035),'#fff',0)},
BRA:(w,h)=>{g.fillStyle='#1f9d4d';g.fillRect(-w/2,-h/2,w,h);ol(poly([[-w*.42,0],[0,-h*.4],[w*.42,0],[0,h*.4]]),'#ffd42e',0);ol(ell(0,0,h*.21),'#2746a6',0);g.beginPath();g.arc(-h*.05,h*.32,h*.36,-2.1,-.95);g.strokeStyle='#fff';g.lineWidth=h*.05;g.stroke()}};
export const flag=(k,x,y,w,o={})=>{const h=w*.64;at(x,y,o.s??1,o.r||0,()=>{const p=rr(-w/2,-h/2,w,h,w*.08);g.save();g.clip(p);flagIn[k](w,h);if(o.t!==undefined){for(let i=0;i<4;i++){g.fillStyle=i%2?'rgba(0,0,40,.10)':'rgba(255,255,255,.14)';g.fillRect(-w/2+((i*w/4+o.t*60)%w),-h/2,w/8,h)}}g.restore();ol(p,null,w*.05)})};
export const waveFlag=(k,x,y,w,t,r=0)=>{at(x,y,1,r,()=>{line([[0,0],[0,w*1.15]],INK,w*.13);line([[0,0],[0,w*1.15]],'#a8683a',w*.06);const h=w*.62,n=12;for(let i=0;i<n;i++){const dy=sin(t*6-i*.55)*w*.045*i/n*1.6;g.save();g.beginPath();g.rect(w*i/n,-h,w/n+.8,h*3);g.clip();g.translate(w/2,h/2+dy);flagIn[k](w,h);g.fillStyle=`rgba(20,0,60,${.1+.1*cos(t*6-i*.55)})`;g.fillRect(-w/2,-h/2,w,h);g.restore()}
 g.beginPath();for(let i=0;i<=n;i++)g.lineTo(w*i/n,sin(t*6-i*.55)*w*.045*i/n*1.6);for(let i=n;i>=0;i--)g.lineTo(w*i/n,h+sin(t*6-i*.55)*w*.045*i/n*1.6);g.closePath();g.lineWidth=w*.045;g.strokeStyle=INK;g.stroke()})};
export const NOME={DEU:'ALEMANHA',AUH:'ÁUSTRIA-HUNGRIA',ITA:'ITÁLIA',FRA:'FRANÇA',RUS:'RÚSSIA',GBR:'REINO UNIDO',SRB:'SÉRVIA',TUR:'IMP. OTOMANO',BEL:'BÉLGICA',USA:'EUA',BRA:'BRASIL'};
export const tag=(s,x,y,t,t0,c=RED,sz=44,o={})=>{const k=pop(t,t0,.6);if(!k||(o.out&&t>o.out+.2))return;const u=o.out?1-pr(t,o.out,.2):1;at(x,y,k*u,o.r??-.03,()=>{g.font=`${sz}px Lilita`;const w=g.measureText(s).width+sz*1.1;ol(rr(-w/2+5,-sz*.72+8,w,sz*1.44,sz*.4),'rgba(20,8,45,.45)',0);ol(rr(-w/2,-sz*.72,w,sz*1.44,sz*.4),c,7);text(s,0,sz*.05,sz,o.tc||'#fff',{lw:0,sh:0})})};
// ---------- personagens
const HAIR={};const H=(p)=>ol(p.d,p.c,p.w??8);
const hats={
 DEU(t,L){at(0,-52,1,L*.6,()=>{sol('M-88 8C-92 -78 -48 -96 0 -96S92 -78 88 8Q0 -18 -88 8Z','#2c2b3e');ol('M-11 -92L0 -172L11 -92Z',YEL,7);ol(ell(0,-94,22,11),YEL,7);ol('M-104 16Q0 -26 104 16Q96 34 0 6Q-96 34 -104 16Z','#1c1b2b',7);ol('M-34 -62L-10 -56L0 -78L10 -56L34 -62L20 -36L0 -18L-20 -36Z',YEL,6)})},
 AUH(t,L){at(0,-56,1,L*.6,()=>{at(66,-66,1,.35+L*1.6+sin(t*3)*.05,()=>ol('M0 20C-26 -20 -30 -80 10 -120C40 -90 40 -20 14 20Z','#3fae6a',7));sol('M-80 10L-72 -78Q0 -100 72 -78L80 10Q0 -16 -80 10Z','#dfe6f5');ol('M-78 -14Q0 -40 78 -14L80 10Q0 -16 -80 10Z',RED,6);ol(ell(0,-54,17),YEL,6)})},
 FRANZ(t,L){at(0,-56,1,L*.6,()=>{for(let i=0;i<4;i++)at(-30+i*22,-70,1,-.5+i*.34+L*1.8+sin(t*4+i)*.06,()=>ol('M-8 14C-34 -20 -30 -66 6 -86C32 -60 28 -12 10 14Z',i%2?'#49c47d':'#2f9e60',6));sol('M-80 10L-70 -70Q0 -90 70 -70L80 10Q0 -16 -80 10Z','#27315f');ol('M-78 -14Q0 -40 78 -14L80 10Q0 -16 -80 10Z',YEL,6)})},
 ITA(t,L){at(0,-50,1,L*.5,()=>{sol('M-70 0C-70 -70 -40 -80 0 -80S70 -70 70 0Z','#23263f');ol('M-116 6Q0 -34 116 6Q60 26 0 10Q-60 26 -116 6Z','#23263f',7);for(let i=0;i<5;i++)at(60,-26,1,.9+i*.36+L*1.8+sin(t*4+i)*.07,()=>ol('M-10 6C-22 -30 -14 -74 4 -92C24 -70 22 -24 10 6Z',i%2?'#2a9d5a':'#1c7a48',6));ol(ell(30,-30,15),RED,6)})},
 FRA(t,L){at(0,-52,1,L*.6,()=>{sol('M-78 8L-66 -66Q0 -92 66 -66L78 8Q0 -18 -78 8Z','#e63946');ol('M-78 8L-76 -16Q0 -42 76 -16L78 8Q0 -18 -78 8Z','#27429c',6);ol('M-84 12Q0 -20 84 12Q70 40 0 16Q-70 40 -84 12Z','#1c1b2b',6);ol(ell(0,-48,13),YEL,5)})},
 RUS(t,L){at(0,-46,1,L*.4,()=>{sol('M-98 14C-112 -30 -92 -92 0 -96S112 -30 98 14Q0 -20 -98 14Z','#5c4434');for(let i=0;i<9;i++)line([[-76+i*19,-20-abs(sin(i*2))*30],[-70+i*19,-38-abs(sin(i*2))*30]],'#7d6049',6);ol('M-26 -58L0 -82L26 -58L18 -26L0 -14L-18 -26Z',YEL,6);ol(ell(0,-48,9),RED,4)})},
 GBR(t,L){at(0,-58,1,L*.7,()=>{sol('M-62 0L-70 -140Q0 -160 70 -140L62 0Z','#2a2747');ol('M-63 -8L-65 -44Q0 -62 65 -44L63 -8Q0 -26 -63 -8Z','#d62839',6);line([[-20,-26],[-20,-48]],'#fff',9);line([[20,-26],[20,-48]],'#fff',9);ol('M-108 4Q0 -40 108 4Q60 26 0 10Q-60 26 -108 4Z','#2a2747',7)})},
 SRB(t,L){at(0,-50,1,L*.6,()=>{sol('M-86 14C-88 -40 -70 -74 -30 -72Q0 -44 30 -72C70 -74 88 -40 86 14Q0 -22 -86 14Z','#7d8b57');line([[0,-54],[0,-10]],INK,5);ol(ell(0,-26,12),RED,5)})},
 TUR(t,L){at(0,-56,1,L*.6,()=>{line([[0,-104],[40+L*60,-96],[62+L*90+sin(t*3)*5,-50]],INK,12);line([[0,-104],[40+L*60,-96],[62+L*90+sin(t*3)*5,-50]],'#ffd23c',5);sol('M-68 6L-54 -98Q0 -112 54 -98L68 6Q0 -20 -68 6Z','#d62839')})},
 BEL(t,L){at(0,-52,1,L*.6,()=>{sol('M-80 10C-84 -40 -60 -66 -62 -78Q0 -100 62 -78C60 -66 84 -40 80 10Q0 -18 -80 10Z','#26346e');line([[-78,-8],[0,-32],[78,-8]],'#ffd23c',8);const a=L*2+sin(t*3)*.08;at(0,-88,1,a,()=>{line([[0,0],[14,34]],'#ffd23c',6);ol(ell(16,42,12),RED,5)})})},
 USA(t,L){at(0,-56,1,L*.7,()=>{const b='M-62 0L-74 -150Q0 -172 74 -150L62 0Z';g.save();g.clip(sv(b));g.fillStyle='#fff';g.fillRect(-90,-180,180,190);for(let i=0;i<4;i++){g.fillStyle=RED;g.fillRect(-74+i*42,-180,21,190)}g.restore();ol(b,null,8);ol('M-63 -4L-66 -52Q0 -70 66 -52L63 -4Q0 -24 -63 -4Z','#2b479f',6);for(const x of[-40,0,40])ol(star(x,-34-(x?0:6),5,13,6),'#fff',0);ol('M-106 4Q0 -38 106 4Q60 26 0 10Q-60 26 -106 4Z','#fff',7)})},
 BRA(t,L){at(0,-52,1,L*.6,()=>{sol('M-80 8L-74 -60Q0 -92 74 -60L80 8Q0 -18 -80 8Z','#1f9d4d');ol('M-80 8L-78 -18Q0 -44 78 -18L80 8Q0 -18 -80 8Z','#ffd42e',6);ol('M-84 12Q0 -20 84 12Q70 40 0 16Q-70 40 -84 12Z','#17306e',6);ol(ell(0,-50,17),'#2746a6',5);ol(star(0,-50,5,11,5),'#fff',0)})},
 BRI(t,L){at(0,-46,1,L*.5,()=>{ol('M-122 8Q0 -34 122 8Q60 30 0 14Q-60 30 -122 8Z','#8b8a55',8);sol('M-78 -2C-78 -60 -40 -72 0 -72S78 -60 78 -2Q0 -26 -78 -2Z','#9c9a62')})},
 SOFIA(t,L){at(0,-46,1,L*.6,()=>{ol('M-128 8Q0 -40 128 8Q60 34 0 14Q-60 34 -128 8Z','#fff',8);sol('M-66 -4C-66 -52 -34 -64 0 -64S66 -52 66 -4Q0 -24 -66 -4Z','#fbe9f2');for(const[x,y,c]of[[-44,-22,'#ff7ba5'],[-14,-32,'#ffd23c'],[18,-32,'#ff7ba5'],[46,-22,'#c98bff']])ol(ell(x,y,17),c,5)})},
 CHOF(t,L){at(0,-50,1,0,()=>{sol('M-92 4C-90 -50 -40 -66 0 -66S90 -50 92 4Q0 -22 -92 4Z','#3f3a56');ol('M-70 2Q0 -26 70 2Q60 26 0 10Q-60 26 -70 2Z','#221f35',6)})},
 PRIN(){ol('M-90 20C-104 -50 -60 -96 10 -92C70 -90 100 -44 88 20Q74 -20 40 -34Q-20 -16 -60 -30Q-82 -10 -90 20Z','#2b1d24',8)},
 POV(t,L){at(0,-46,1,L*.5,()=>{ol('M-104 8Q0 -30 104 8Q60 26 0 10Q-60 26 -104 8Z','#c98d3e',7);sol('M-66 -2C-66 -50 -34 -62 0 -62S66 -50 66 -2Q0 -22 -66 -2Z','#dca250')})}};
hats.GSOL=(t,L)=>{at(0,-50,1,L*.5,()=>{sol('M-92 22C-98 -60 -50 -84 0 -84S98 -60 92 22L72 14Q0 -18 -72 14Z','#6c7a78');line([[-84,0],[-60,-10],[0,-20],[60,-10],[84,0]],'rgba(0,0,0,.25)',6)})};
hats.FSOL=(t,L)=>{at(0,-50,1,L*.5,()=>{ol('M-104 14Q0 -26 104 14Q60 28 0 12Q-60 28 -104 14Z','#5f7fb8',7);sol('M-80 2C-80 -62 -40 -78 0 -78S80 -62 80 2Q0 -22 -80 2Z','#6f92cf');ol('M-10 -86Q0 -98 10 -86L8 -30L-8 -30Z','#5f7fb8',5)})};
const M={
 kaiser:(c='#3b2418')=>ol('M0 14C-18 2 -40 6 -52 22C-66 34 -84 14 -78 -16C-70 0 -58 0 -46 -2C-28 -6 -12 -4 0 6C12 -4 28 -6 46 -2C58 0 70 0 78 -16C84 14 66 34 52 22C40 6 18 2 0 14Z',c,6),
 thick:(c='#231a22')=>ol('M0 2C-20 -12 -58 -8 -70 22C-46 32 -16 28 0 18C16 28 46 32 70 22C58 -8 20 -12 0 2Z',c,6),
 thin:(c='#2b1d24')=>ol('M0 4C-14 -4 -36 2 -56 -10C-46 14 -16 20 0 12C16 20 46 14 56 -10C36 2 14 -4 0 4Z',c,5),
 chops:(c='#f4f1ec')=>{ol('M0 6C-16 -8 -44 -8 -60 6Q-86 -6 -92 -44Q-108 10 -84 44Q-56 62 -40 30Q-14 28 0 16Q14 28 40 30Q56 62 84 44Q108 10 92 -44Q86 -6 60 6C44 -8 16 -8 0 6Z',c,7)}};
hats.MUL=(t,L)=>{at(0,-46,1,L*.5,()=>{sol('M-92 26C-98 -56 -50 -86 0 -86S98 -56 92 26Q60 -26 0 -28Q-60 -26 -92 26Z',RED);for(const[x,y]of[[-50,-32],[-18,-58],[20,-44],[54,-30]])ol(ell(x,y,7),'#fff',0);at(66,-66,1,.3+L,()=>{ol('M0 0Q-10 -44 26 -40Q34 -14 0 0Q40 -6 48 20Q20 34 0 0Z',RED,6)})})};
export const T={
 MUL:{skin:'#f2b78f',coat:'#3f78c9',c2:YEL,pants:'#2f5fa6',hat:'MUL',brow:'#3b2418',lash:1,cheek:1,hair:'#3b2418'},
 DEU:{skin:'#ffc9a3',coat:'#56617a',c2:RED,pants:'#3b435a',m:'kaiser',hat:'DEU',badge:1,brow:'#3b2418',ep:YEL},
 AUH:{skin:'#ffd4b8',coat:'#8fb3e8',c2:RED,pants:'#c2384a',m:'chops',hat:'AUH',badge:1,brow:'#f4f1ec',ep:YEL},
 ITA:{skin:'#f3b98c',coat:'#5f8f5a',c2:'#d6e8c0',pants:'#7ba574',m:'thin',hat:'ITA',badge:1,brow:'#2b1d24'},
 FRA:{skin:'#ffcfae',coat:'#3559c7',c2:YEL,pants:'#e63946',m:'thin',hat:'FRA',badge:1,brow:'#4a2b1d',ep:RED},
 RUS:{skin:'#ffc7a0',coat:'#4f8a5b',c2:YEL,pants:'#33553d',beard:'#8a4f2a',hat:'RUS',badge:1,brow:'#6b3a1d',w:1.16},
 GBR:{skin:'#ffd0b5',coat:'#d5394b',c2:'#fff',pants:'#2a2747',side:'#b5652e',mono:1,hat:'GBR',badge:1,brow:'#b5652e'},
 SRB:{skin:'#f1b88d',coat:'#8a7350',c2:'#d8c08c',pants:'#5b4b38',m:'thick',hat:'SRB',badge:1,brow:'#231a22'},
 TUR:{skin:'#e8a878',coat:'#1e9c93',c2:YEL,pants:'#175e68',m:'thick',hat:'TUR',badge:1,brow:'#231a22',ep:YEL},
 BEL:{skin:'#ffd0b0',coat:'#26346e',c2:YEL,pants:'#6f7ec0',hat:'BEL',badge:1,brow:'#a5672f',cheek:1},
 USA:{skin:'#ffcdab',coat:'#2b479f',c2:'#fff',pants:'#d6394a',stripe:1,goat:'#f4f1ec',hat:'USA',badge:1,brow:'#f4f1ec'},
 BRA:{skin:'#b97a4c',coat:'#ffd42e',c2:'#1f9d4d',pants:'#2746a6',hat:'BRA',badge:1,brow:'#2b1a14',cheek:1},
 FRANZ:{skin:'#ffcfae',coat:'#7fa9e6',c2:YEL,pants:'#27315f',m:'kaiser',hat:'FRANZ',brow:'#3b2418',ep:YEL},
 SOFIA:{skin:'#ffd9c2',coat:'#fff',c2:'#f3b6cf',pants:'#fff',hat:'SOFIA',brow:'#5a3320',lash:1,cheek:1,hair:'#5a3320',dress:1},
 CHOF:{skin:'#f3bd95',coat:'#4a4566',c2:YEL,pants:'#332f4a',hat:'CHOF',m:'thin',brow:'#2b1d24'},
 PRIN:{skin:'#eebb96',coat:'#3a3550',c2:'#d9d3c4',pants:'#2b273d',hat:'PRIN',m:'thin',brow:'#2b1d24',tie:1},
 GSOL:{skin:'#ffd0ac',coat:'#77867f',c2:'#4f5b57',pants:'#5a6661',hat:'GSOL',brow:'#c58a3c',belt:1},
 BRI:{skin:'#ffc9a8',coat:'#a59660',c2:'#6b6038',pants:'#84784a',hat:'BRI',brow:'#7a3f20',belt:1},
 FSOL:{skin:'#f8c49c',coat:'#7f9fd8',c2:'#4b659c',pants:'#6785c2',hat:'FSOL',m:'thin',brow:'#2b1d24',belt:1},
 POV:{skin:'#f0b88e',coat:'#a2603a',c2:'#e8c38a',pants:'#5d4632',hat:'POV',brow:'#4a2b1d'},
 POV2:{skin:'#d99a6a',coat:'#4f7d9c',c2:'#cfe0ea',pants:'#3d4a5c',hat:'PRIN',brow:'#2b1d24',m:'thick'}};
const limb=(a,b,c,col,w)=>{g.lineCap='round';g.lineJoin='round';for(const[q,W]of[[INK,w+14],[col,w]]){g.strokeStyle=q;g.lineWidth=W;g.beginPath();g.moveTo(...a);g.quadraticCurveTo(...b,...c);g.stroke()}};
const ik=(a,h,l,s)=>{let dx=h[0]-a[0],dy=h[1]-a[1],d=Math.hypot(dx,dy)||1;const m=l*2;if(d>m){dx*=m/d;dy*=m/d;d=m}const k=Math.sqrt(max(l*l-d*d/4,0))*1.5;return[[a[0]+dx/2-dy/d*k*s,a[1]+dy/2+dx/d*k*s],[a[0]+dx,a[1]+dy]]};
const blink=(t,s)=>{const p=(t+s*1.7)%3.1;return p<.16?sin(p/.16*PI):0};
export const eyes=(p,t,o)=>{const lx=p.look?.[0]||0,ly=p.look?.[1]||0,lid=max(blink(t,o.seed),p.lid||0),br=p.brow||0;
 for(const s of[-1,1]){const x=s*o.dx+lx*7,y=ly*5;const e=ell(x,y,o.rx,o.ry*(p.wide?1.18:1));ol(e,'#fff',6);g.save();g.clip(e);const r=o.rx*.52*(p.wide?.72:1);ol(ell(x+lx*o.rx*.42,y+ly*o.ry*.4,r),'#20153c',0);ol(ell(x+lx*o.rx*.42+r*.35,y+ly*o.ry*.4-r*.4,r*.34),'#fff',0);
  if(lid>0){g.fillStyle=o.skin;g.fillRect(x-60,y-o.ry*1.3,120,o.ry*2.5*lid);line([[x-60,y-o.ry*1.3+o.ry*2.5*lid],[x+60,y-o.ry*1.3+o.ry*2.5*lid]],INK,6)}g.restore();
  if(o.lash)for(const q of[0,1])line([[x+s*o.rx*.8,y-o.ry*.5+q*9],[x+s*(o.rx+14),y-o.ry*.8+q*10]],INK,5);
  if(o.brow){const by=y-o.ry-15-(p.browUp||0)*14+abs(br)*(br<0?6:-4),a=br*s*-13;line([[x-24,by+br*s*13],[x+24,by-br*s*13]],INK,17);line([[x-24,by+br*s*13],[x+24,by-br*s*13]],o.brow,8)}}};
export const mouth=(p,t,y)=>{const m=p.mouth||'smile',o=p.mo??0,lx=(p.look?.[0]||0)*7;at(lx,y,1,0,()=>{
 if(m=='talk'||m=='shout'){const h=m=='shout'?34+8*sin(t*26):6+26*abs(sin(t*13+(p.seed||0))*sin(t*5.3+1));const w=m=='shout'?34:26;const q=P(k=>{k.moveTo(-w,-4);k.quadraticCurveTo(0,-12,w,-4);k.quadraticCurveTo(w*.8,h,0,h);k.quadraticCurveTo(-w*.8,h,-w,-4);k.closePath()});ol(q,'#7a1530',6);g.save();g.clip(q);ol(ell(0,h+4,w*.7,14),'#ff6f7d',0);g.fillStyle='#fff';g.fillRect(-w,-14,w*2,15);g.restore();ol(q,null,6)}
 else if(m=='grr'){const q=rr(-34,-6,68,28,11);ol(q,'#fff',6);for(let i=-1;i<2;i++)line([[i*17,-4],[i*17,20]],INK,4);line([[-32,8],[32,8]],INK,4)}
 else if(m=='o')ol(ell(0,8,13,17+3*sin(t*9)),'#7a1530',6);
 else if(m=='grin'){const q=sv('M-36 -8Q0 4 36 -8Q30 34 0 34Q-30 34 -36 -8Z');ol(q,'#7a1530',6);g.save();g.clip(q);g.fillStyle='#fff';g.fillRect(-40,-12,80,18);ol(ell(0,32,22,13),'#ff6f7d',0);g.restore();ol(q,null,6)}
 else{const c={smile:14,sad:-13,flat:0}[m]??0;g.beginPath();g.moveTo(-26,c<0?10:0);g.quadraticCurveTo(0,c<0?-12:c*1.7,26,c<0?10:0);g.strokeStyle=INK;g.lineWidth=7;g.lineCap='round';g.stroke()}})};
let seedN=0;
export const POSE={idle:[[-88,-112],[88,-112]],hips:[[-62,-118],[62,-118]],up:[[-112,-318],[112,-318]],ptR:[[-62,-118],[190,-225]],ptL:[[-190,-225],[62,-118]],fist:[[-104,-262],[104,-262]],cross:[[36,-168],[-36,-168]],shrug:[[-150,-210],[150,-210]],rifle:[[-10,-150],[96,-190]],salute:[[-88,-112],[70,-345]],face:[[-52,-300],[52,-300]]};
export const char=(k,t,p)=>{const c=T[k],s=p.s??1,L=p.lag||0,seed=p.seed??k.charCodeAt(0)+k.charCodeAt(1)*.37;const ph=p.walk??0,wa=p.wa??0;
 const br=sin(t*2.6+seed)*.012,sq=(p.sq||0)+br;const bob=wa?-abs(cos(ph))*16*wa:0;const W=c.w||1;
 g.save();g.translate(p.x,p.y);if(p.shadow!==0&&!p.nosh){g.fillStyle='rgba(20,8,45,.25)';g.beginPath();g.ellipse(0,(p.gy||0),98*s*W*(1-(cl((p.gy||0)/400))*.6),15*s,0,0,TAU);g.fill()}
 if(p.rot)g.rotate(p.rot);g.scale(s*(p.flip?-1:1)*(1+sq*.8),s*(1-sq));
 // pernas
 if(!p.noleg)for(const q of[-1,1]){const a=ph+(q>0?PI:0),fx=q*32*W+sin(a)*34*wa,fy=-max(0,cos(a))*26*wa;if(c.dress)continue;limb([q*28*W,-100+bob],[q*34*W+sin(a)*10*wa+8*wa,-52+fy*.5],[fx,-16+fy],c.pants,27);if(c.stripe){g.setLineDash([12,14]);line([[q*28*W,-90],[fx,-24+fy]],'#fff',8);g.setLineDash([])}ol(P(z=>{z.moveTo(fx-22,fy);z.quadraticCurveTo(fx-24,fy-30,fx,fy-28);z.quadraticCurveTo(fx+34,fy-24,fx+36,fy);z.closePath()}),'#2a2036',7)}
 g.translate(0,bob);g.rotate((p.lean||0)-L*.35);
 const pose=typeof p.pose=='string'?POSE[p.pose]:(p.pose||POSE.idle),hl=p.armL||pose[0],hr=p.armR||pose[1];
 const sw=wa?sin(ph)*30*wa:0;const sl=[-54*W,-206],sr=[54*W,-206];
 const arm=(sh,h,sd)=>{const[e,hd]=ik(sh,[h[0]*(1)+(p.pose||p.armL||p.armR?0:sd*0+sw*-sd*sd),h[1]+sin(t*2.6+seed)*3],64,h[1]<-200?-sd:sd*-1);limb(sh,e,hd,c.coat,27);
  const pp=sd<0?p.propL:p.propR;if(pp)at(hd[0],hd[1],1,0,()=>pp(t));ol(ell(hd[0],hd[1],19),p.glove||c.skin,7);return hd};
 if(p.back)arm(sl,hl,-1);
 // tronco
 const bd=c.dress?'M-46 -226C-60 -160 -110 -40 -118 -6Q0 16 118 -6C110 -40 60 -160 46 -226Q0 -240 -46 -226Z':W>1?'M-66 -226C-96 -180 -98 -110 -84 -84Q0 -62 84 -84C98 -110 96 -180 66 -226Q0 -242 -66 -226Z':'M-56 -226C-76 -180 -78 -110 -68 -84Q0 -66 68 -84C78 -110 76 -180 56 -226Q0 -242 -56 -226Z';
 sol(bd,c.coat,8,18,4);
 g.save();g.clip(sv(bd));if(c.stripe||c.tie){ol('M-24 -240L0 -170L24 -240Z','#fff',6);ol('M-8 -226L8 -226L13 -168L0 -150L-13 -168Z',RED,5)}else if(c.dress){ol('M-90 -150Q0 -120 90 -150L90 -128Q0 -98 -90 -128Z',c.c2,5)}else{for(let i=0;i<3;i++)ol(ell(0,-196+i*38,7),c.c2,4)}
 if(c.belt){ol(rr(-100,-124,200,22,2),'#5b3d25',5);ol(rr(-15,-128,30,30,5),YEL,5);line([[-60,-230],[50,-118]],INK,20);line([[-60,-230],[50,-118]],'#7a5636',9)}
 if(k=='AUH'||k=='FRANZ'){line([[-62,-226],[62,-100]],INK,28);line([[-62,-226],[62,-100]],k=='AUH'?RED:'#fff',17)}g.restore();
 if(c.ep)for(const q of[-1,1])ol(P(z=>z.ellipse(q*54*W,-222,24,11,q*.3,0,TAU)),c.ep,5);
 if(c.badge)flag(k,36*W,-178,40,{r:.05});
 // cabeça
 g.save();g.translate(0,-316+(p.hy||0));g.rotate((p.tilt||0)-L*.5+sin(t*1.7+seed)*.012);
 const lx=p.look?.[0]||0,ly=p.look?.[1]||0;
 if(c.hair)ol(ell(0,8,102,92),c.hair,8);
 for(const q of[-1,1])ol(ell(q*88-lx*5,10,17,21),c.skin,7);
 const hd='M-88 0C-90 -58 -52 -86 0 -86S90 -58 88 0C88 52 50 84 0 84S-88 52 -88 0Z';sol(hd,c.skin,8,18,8);
 if(c.cheek||p.blush)for(const q of[-1,1])ol(ell(q*54+lx*7,28,15,10),'rgba(255,90,110,.45)',0);
 if(c.side)for(const q of[-1,1])ol(q<0?'M-92 -26Q-70 -10 -72 20Q-62 44 -78 50Q-104 26 -92 -26Z':'M92 -26Q70 -10 72 20Q62 44 78 50Q104 26 92 -26Z',c.side,6);
 if(c.beard)ol(`M-88 6Q-66 14 -52 22Q0 4 52 22Q66 14 88 6C96 70 56 134 0 138S-96 70 -88 6Z`,c.beard,8);
 eyes({...p,seed},t,{dx:33,rx:21,ry:25,skin:c.skin,brow:c.brow,lash:c.lash,seed});
 mouth({...p,seed},t,c.beard?52:c.m?50:44);
 at(lx*9,(c.m||c.beard?22:18)+ly*5,1,0,()=>{if(c.m)at(0,8+(p.mouth=='talk'||p.mouth=='shout'?-3*abs(sin(t*13)):0),1,0,()=>M[c.m]());if(c.beard)ol('M0 8C-20 -4 -50 4 -58 24Q-20 30 0 20Q20 30 58 24C50 4 20 -4 0 8Z','#a5643a',6);ol(ell(0,2,15,12),c.skin,6)});
 if(c.goat)ol('M-20 74Q0 66 20 74Q18 120 0 136Q-18 120 -20 74Z',c.goat,6);
 if(c.mono){g.beginPath();g.arc(33+lx*7,ly*5,31,0,TAU);g.strokeStyle=YEL;g.lineWidth=7;g.stroke();line([[62+lx*7,10],[74,70]],YEL,3)}
 if(p.sweat)for(const q of[-1,1]){const u=(t*1.6+(q>0?.5:0))%1;at(q*(98+u*20),-20+u*60,1-u*.5,0,()=>ol('M0 -16C12 2 10 14 0 14S-12 2 0 -16Z','#8fd8ff',5))}
 if(p.tear){const u=(t*1.1)%1;at(-36,28+u*50,1,0,()=>ol('M0 -14C11 2 9 12 0 12S-11 2 0 -14Z','#6cc7ff',5))}
 if(!p.nohat){g.translate(lx*3,(p.hatY||0));hats[c.hat](t,L+(p.hatR||0))}
 if(p.steam)for(const q of[-1,1])for(let i=0;i<3;i++){const u=(t*1.8+i/3)%1;ol(ell(q*(105+u*80),-24-u*50,8+u*20),`rgba(255,255,255,${.85-u*.85})`,0)}
 g.restore();
 if(!p.back)arm(sl,hl,-1);arm(sr,hr,1);
 g.restore()};
export const hatOf=(k,t)=>hats[k](t,0);
// ator com inércia automática: fn(t)->params
export const act=(k,t,fn)=>{const p=fn(t),q=fn(t-.07);p.lag=(p.lag||0)+cl(((p.x-q.x)/.07)*(p.flip?-1:1)/3200,-.4,.4);const vy=(p.y-q.y)/.07;p.sq=(p.sq||0)-cl(abs(vy)/9000,0,.14);p.hatY=(p.hatY||0)-cl(vy/60,-4,26);(k=='POMBO'?pombo:char)(k=='POMBO'?t:k,k=='POMBO'?p:t,p)};
// ---------- Cabo Pombo
export const ENV={f:null};export const amp=t=>ENV.f?ENV.f[max(0,Math.round(t*60))]||0:0;
export const pombo=(t,p)=>{const s=p.s??1,L=p.lag||0,fl=p.fly||0,f=sin(t*(p.fs||19)),o=p.mute?0:(p.mo??amp(t));const br=sin(t*2.8)*.014+(p.sq||0)-o*.012;
 g.save();g.translate(p.x,p.y+(fl?sin(t*(p.fs||19)+1.2)*9*fl*s:0));if(!fl&&!p.nosh){g.fillStyle='rgba(20,8,45,.25)';g.beginPath();g.ellipse(0,0,120*s,16*s,0,0,TAU);g.fill()}
 g.rotate((p.rot||0)-L*.6);g.scale(s*(p.flip?-1:1)*(1+br),s*(1-br));
 // rabo
 at(-86,-96,1,.25+sin(t*3)*.05-L,()=>{for(const a of[-.28,0,.28])at(0,0,1,a,()=>ol('M10 -20L-118 -26Q-134 0 -118 26L10 20Z',a?'#5a6a94':'#6f80ad',7))});
 // pernas
 for(const q of[-1,1]){const u=fl?.7*fl:0,ph=(p.walk||0)+(q>0?PI:0),wa=p.wa||0;const fx=q*34-u*40+sin(ph)*30*wa,fy=-max(0,cos(ph))*20*wa-u*20;line([[q*30,-58],[fx,fy-6]],INK,20);line([[q*30,-58],[fx,fy-6]],ORG,9);for(const d of[-20,2,24]){line([[fx,fy-6],[fx+d,fy]],INK,16)}for(const d of[-20,2,24])line([[fx,fy-6],[fx+d,fy]],ORG,7)}
 const wing=(q,z)=>{const h=(q<0?p.wL:p.wR)??0;const a=fl?lerp(h,(-.5+f*.95)*1,fl):h+sin(t*2.8)*.03;at(q*72,-168,[q,1],0,()=>at(0,0,1,-a*1.6,()=>{sol('M-16 -22C20 -46 60 -20 74 30C92 72 96 104 84 132Q70 124 66 108Q64 130 50 142Q38 128 38 110Q32 126 18 128C0 90 -30 30 -16 -22Z',z||'#7d8fc0',8,12,4);line([[34,36],[50,80]],'#5a6a94',6);line([[14,40],[26,84]],'#5a6a94',6);const pp=q<0?p.propL:p.propR;if(pp)at(62,120,[q,1],0,()=>at(0,0,1,a*1.6*q,()=>pp(t)))}))};
 // corpo
 sol('M-104 -110C-110 -196 -66 -240 0 -240S110 -196 104 -110C100 -60 60 -36 0 -36S-100 -60 -104 -110Z','#8fa2d4',8,20,6);
 g.save();g.clip(sv('M-104 -110C-110 -196 -66 -240 0 -240S110 -196 104 -110C100 -60 60 -36 0 -36S-100 -60 -104 -110Z'));ol(ell(6,-90,66,68),'#c8d4f2',0);
 ol('M-120 -222Q0 -150 120 -222L120 -262L-120 -262Z','#8a5cc9',0);ol('M-120 -240Q0 -176 120 -240L120 -272L-120 -272Z','#2fb58c',0);
 line([[-92,-218],[70,-70]],INK,24);line([[-92,-218],[70,-70]],'#8a5a34',12);g.restore();ol('M-104 -110C-110 -196 -66 -240 0 -240S110 -196 104 -110C100 -60 60 -36 0 -36S-100 -60 -104 -110Z',null,8);
 at(76,-74,1,-.1+sin(t*3)*.03+L,()=>{sol(rr(-40,-30,80,60,10),'#a86c3e',7);ol('M-40 -26Q0 22 40 -26Z','#c58450',6);ol(ell(0,-2,8),YEL,5);ol('M-18 -48L30 -52L32 -30L-16 -26Z',CREAM,5)});
 wing(-1);wing(1);
 // cabeça
 g.save();g.translate(0,-286+(p.hy||0)-o*5);g.rotate((p.tilt||0)-L*.5+sin(t*2.1)*.025);const lx=p.look?.[0]??.25,ly=p.look?.[1]||0;
 sol('M-84 0C-86 -56 -48 -80 0 -80S86 -56 84 0C84 50 50 76 0 76S-84 50 -84 0Z','#8fa2d4',8,16,6);
 for(const q of[-1,1])ol(ell(q*56+lx*8,26,15,10),'rgba(255,110,140,.55)',0);
 eyes({...p,look:[lx,ly],seed:3},t,{dx:36,rx:26,ry:30,skin:'#8fa2d4',brow:p.brow||p.browUp?'#3f4d78':null,seed:3});
 at(lx*14,24+ly*6,1,0,()=>{const m=o*34+(p.open||0)*26;ol(P(z=>{z.moveTo(-26,6);z.quadraticCurveTo(0,20+m*1.5,26,6);z.closePath()}),'#7a1530',6);if(m>8)ol(ell(0,12+m*.35,11,m*.22),'#ff6f7d',0);ol(P(z=>{z.moveTo(-26,8+m*.35);z.quadraticCurveTo(0,28+m*1.6,26,8+m*.35);z.quadraticCurveTo(0,18+m,-26,8+m*.35)}),'#f0802a',5);ol(`M-32 8Q-20 -22 0 -24Q20 -22 32 8Q14 16 0 26Q-14 16 -32 8Z`,'#ffa53d',7);ol(ell(-9,-13,8,6),'#fff',4);ol(ell(9,-13,8,6),'#fff',4)});
 at(0,-40+(p.hatY||0),1,L*.6+(p.hatR||0),()=>{ol('M-118 6Q0 -36 118 6Q60 30 0 12Q-60 30 -118 6Z','#5f6e3c',8);sol('M-76 -4C-76 -62 -40 -76 0 -76S76 -62 76 -4Q0 -26 -76 -4Z','#74854a',8);ol(star(0,-42,5,19,9),YEL,5)});
 g.restore();g.restore()};
// ---------- mapa
export const MAP=JSON.parse(fs.readFileSync('map.json'));for(const k of['a','b'])for(const c in MAP[k])MAP[k][c].p=new Path2D(MAP[k][c].d);
export const COL={DEU:'#7c86a3',AUH:'#e9a13b',ITA:'#8cc06a',FRA:'#4d74e0',RUS:'#4fa06a',GBR:'#e35765',SRB:'#c9663f',TUR:'#2fae9f',BEL:'#ffd23c'};
export const NEU='#e9dcb8',SEA='#58b7e6';
export const map=(k,colf,z=1,o={})=>{rect(o.sea||SEA,-1500,-1200,5000,3600);const m=MAP[k];g.lineJoin='round';if(!o.noglow){g.strokeStyle='rgba(255,255,255,.28)';g.lineWidth=22/z;for(const c in m)g.stroke(m[c].p)}g.save();g.translate(0,9/z);g.fillStyle='rgba(20,20,70,.4)';for(const c in m)g.fill(m[c].p);g.restore();g.strokeStyle=INK;g.lineWidth=(o.lw||3.4)/z;for(const c in m){g.fillStyle=colf(c)||NEU;g.fill(m[c].p);g.stroke(m[c].p)}};
export const vig=(a=.4)=>{const G=g.createRadialGradient(960,540,520,960,540,1200);G.addColorStop(0,'rgba(15,5,40,0)');G.addColorStop(1,`rgba(15,5,40,${a})`);g.fillStyle=G;g.fillRect(0,0,1920,1080)};
export const arrow=(pts,k,c,w)=>{if(k<=0)return;const n=40,m=Math.max(1,Math.round(n*k)),q=[];for(let i=0;i<=m;i++){const u=i/n,a=1-u;q.push([a*a*pts[0][0]+2*a*u*pts[1][0]+u*u*pts[2][0],a*a*pts[0][1]+2*a*u*pts[1][1]+u*u*pts[2][1]])}const e=q[m],b=q[max(0,m-3)],r=Math.atan2(e[1]-b[1],e[0]-b[0]);const h=at.bind(0,e[0],e[1],1,r);line(q,INK,w+w*.5);h(()=>ol(poly([[-w*.2,-w*1.25],[w*1.7,0],[-w*.2,w*1.25]]),c,w*.5));line(q,c,w);h(()=>ol(poly([[-w*.2,-w*1.25],[w*1.7,0],[-w*.2,w*1.25]]),c,0))};
// ---------- objetos
export const barrel=(x,y,s,t,o={})=>at(x,y,s,o.r||0,()=>{const b='M-130 -150C-176 -60 -176 60 -130 150Q0 184 130 150C176 60 176 -60 130 -150Q0 -120 -130 -150Z';sol(b,'#b5653a',11,34,6);g.save();g.clip(sv(b));for(const q of[-82,-28,28,82])line([[q*.9,-160],[q*1.24,0],[q*.9,170]],'rgba(60,20,30,.35)',6);for(const y of[-104,96]){line([[-180,y],[0,y+26],[180,y]],INK,44);line([[-180,y],[0,y+26],[180,y]],'#6f7590',28)}g.restore();ol(b,null,11);ol(ell(0,-150,130,30),'#8b4728',10);ol(ell(0,-148,104,20),'#2a2036',0);if(o.txt!==0){ol(rr(-112,-44,224,92,14),CREAM,8);text(o.txt||'PÓLVORA',0,4,o.sz||50,RED,{lw:0,sh:0})}
 if(o.fuse!==undefined){const u=o.fuse,pt=k=>[10+100*k+sin(k*7)*22,-160-150*k];const q=[];for(let i=0;i<=20;i++)q.push(pt(i/20*u));line(q,INK,20);line(q,'#e8d3a0',10);if(o.lit)spark(...pt(u),t,1.2)}if(o.face){at(0,-90,1,0,()=>0)}});
export const crown=(x,y,s,r=0,c=YEL,gm=RED)=>at(x,y,s,r,()=>{sol('M-90 50L-108 -50L-54 -4L0 -80L54 -4L108 -50L90 50Q0 70 -90 50Z',c,9,14,4);for(const[a,b]of[[-108,-54],[0,-84],[108,-54]])ol(ell(a,b,14),gm,6);for(const a of[-46,0,46])ol(ell(a,30,11),a?gm:'#5ad1ff',5)});
export const bomb=(x,y,s,r,t)=>at(x,y,s,r,()=>{line([[0,-40],[14,-74],[36,-82]],INK,14);line([[0,-40],[14,-74],[36,-82]],'#e8d3a0',6);sol(ell(0,0,48),'#2c2b45',8,12,6);ol(rr(-16,-58,32,20,5),'#4a4866',6);ol(ell(-16,-18,10),'rgba(255,255,255,.7)',0);spark(38,-84,t,.6)});
export const ship=(x,y,s,c,k,t,nog)=>at(x,y,s,sin(t*1.5+x)*.025,()=>{for(const[a,h]of[[-5,120],[52,140],[108,120]]){sol(rr(a-22,-90-h,44,h+10,6),'#6b718c',8,10,0);g.fillStyle=RED;g.fillRect(a-18,-90-h+16,36,18);for(let i=0;i<4;i++){const u=(t*.6+i/4+a*.01)%1;ol(ell(a-u*110,-104-h-u*90,14+u*36),`rgba(70,65,95,${.6*(1-u)})`,0)}}sol(rr(-130,-110,260,60,10),'#aab2cc',8,16,0);sol('M-300 -56L290 -56L240 60Q0 84 -230 60Z',c,10,24,4);for(let i=0;i<6;i++)ol(ell(-190+i*76,-10,13),'#ffe9a0',6);for(const[a,d]of nog?[]:[[-190,-1],[190,1]]){line([[a,-84],[a+d*120,-104]],INK,30);line([[a,-84],[a+d*120,-104]],'#8b93b0',16);sol(P(p=>{p.arc(a,-60,44,PI,0);p.closePath()}),'#8b93b0',8,8,0)}if(k)waveFlag(k,258,-190,100,t)});
export const sea=(t,y,c1='#2f86c9',c2='#2470ae',c3='#1b5790')=>[c1,c2,c3].forEach((c,j)=>{g.fillStyle=c;g.beginPath();g.moveTo(-200,1300);for(let x=-200;x<=2120;x+=40)g.lineTo(x,y+j*62+sin(x*.009+t*(1.3+j*.3)+j*2)*(14+j*5));g.lineTo(2120,1300);g.fill()});
export const rifle=(r=0,s=1)=>()=>at(0,0,s,r,()=>{ol('M-86 4L-30 -12L150 -14L150 -2L-20 8L-74 30Z','#8b5530',7);line([[60,-12],[196,-14]],INK,14);line([[60,-12],[196,-14]],'#8b93b0',6)});
export const cannon=(x,y,s,fl,rec=0)=>at(x,y,[s*(fl?-1:1),s],0,()=>{at(-rec*40,-70,1,-.25,()=>{sol('M-70 -34L190 -24L190 24L-70 34Q-96 0 -70 -34Z','#4d5670',9,0,12);ol(rr(180,-32,28,64,8),'#6b7594',8)});sol(ell(0,-50,54),'#a86c3e',10);for(let i=0;i<8;i++)line([[0,-50],[cos(i*PI/4)*46,-50+sin(i*PI/4)*46]],INK,7);ol(ell(0,-50,14),YEL,7)});
export const speech=(x,y,w,h,dir,s,f)=>at(x,y,s,0,()=>{ol(P(p=>{p.roundRect(-w/2,-h/2,w,h,40)}),'#fff',9);ol(poly([[dir*w*.12,h/2-6],[dir*w*.34,h/2+58],[dir*w*.3,h/2-6]]),'#fff',9);g.fillStyle='#fff';g.fillRect(-w/2+30,h/2-24,w-60,19);f()});
export const hill=(y,c,a=40,f=.004,o=0)=>{g.fillStyle=c;g.beginPath();g.moveTo(-300,1400);for(let x=-300;x<=2220;x+=40)g.lineTo(x,y+sin(x*f+o)*a+sin(x*f*2.3+o*2)*a*.4);g.lineTo(2220,1400);g.fill()};
export const poppy=(x,y,s,t)=>at(x,y,s,sin(t*1.6+x*.01)*.07,()=>{line([[0,0],[4,-60]],'#2f6b3c',8);for(const[a,b]of[[-16,-66],[16,-66],[0,-82],[0,-56]])ol(ell(a,b,20,18),'#e63946',4);ol(ell(0,-68,9),'#221a33',0)});

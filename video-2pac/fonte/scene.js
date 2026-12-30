const W=1080,H=1920,K='#120c14';let c,T;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,t)=>a+(b-a)*t,ea=t=>1-Math.pow(1-cl(t),3),
 bk=t=>{t=cl(t);return 1+2.2*Math.pow(t-1,3)+1.2*Math.pow(t-1,2)},rn=i=>{let x=Math.sin(i*127.1+3.7)*43758.5;return x-Math.floor(x)};
const S=(f,g)=>{c.save();f&&f();g();c.restore()};
const at=(x,y,s,g,r=0)=>S(()=>{c.translate(x,y);c.rotate(r);Array.isArray(s)?c.scale(...s):c.scale(s,s)},g);
function P(d,f,st=K,w=7){const p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(st){c.strokeStyle=st;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.stroke(p)}}
function R(x,y,w,h,f,st=null,lw=7,r=0){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}}
function C(x,y,r,f,st=null,lw=7){c.beginPath();c.arc(x,y,Math.max(0,r),0,7);if(f){c.fillStyle=f;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}}
function G(a,b,y0=0,y1=H,m){const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);if(m)g.addColorStop(.5,m);g.addColorStop(1,b);return g}
function X(s,x,y,z,f,o={}){S(()=>{c.font=`${z}px ${o.font||'Anton'}`;c.textAlign=o.al||'center';c.textBaseline='middle';c.lineJoin='round';if(o.max){const m=c.measureText(s).width;if(m>o.max)c.font=`${z*o.max/m}px ${o.font||'Anton'}`}},()=>{
 if(o.glow){c.shadowColor=o.glow;c.shadowBlur=o.gb||40}if(o.st){c.strokeStyle=o.st;c.lineWidth=o.lw||18;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)})}
const glowAt=(x,y,r,col,a=.5)=>S(()=>{c.globalAlpha=a;c.globalCompositeOperation='lighter'},()=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)});
function limb(p,col,w=50){c.lineCap=c.lineJoin='round';for(const [k,l] of [[K,w+13],[col,w]]){c.strokeStyle=k;c.lineWidth=l;c.beginPath();c.moveTo(...p[0]);c.quadraticCurveTo(...p[1],...p[2]);c.stroke()}}
// cabeça (origem = centro). o: skin,hair,band,beard,goat,look,mood,mouth,cap,shades
function head(o){const s=o.skin||'#8a5534',sh=o.shade||'rgba(40,10,20,.28)',L=o.look||0;
 C(-64,6,15,s,K,6);C(64,6,15,s,K,6);
 P('M-62,-20 C-66,-92 66,-92 62,-20 C64,34 46,84 0,88 C-46,84 -64,34 -62,-20Z',s);
 S(()=>c.clip(new Path2D('M-59,-20 C-63,-89 63,-89 59,-20 C61,34 44,81 0,85 C-44,81 -61,34 -59,-20Z')),()=>{P('M22,-100 C40,-20 40,50 6,100 L90,100 L90,-100Z',sh,null);
  if(o.beard)P('M-66,18 C-46,34 -34,30 -22,32 C-10,24 10,24 22,32 C34,30 46,34 66,18 L66,100 L-66,100Z','#1b1216',null);
  if(o.hair)P('M-70,-26 C-50,-52 50,-52 70,-26 L70,-110 L-70,-110Z',o.hair,K,5)});
 const e=o.mood==='dead';
 for(const d of[-1,1]){const x=d*26+L*8;if(e||o.blink){P(`M${x-14},-6 Q${x},4 ${x+14},-6`,null,K,6);continue}
  P(`M${x-17},-8 Q${x},-22 ${x+17},-8 Q${x},7 ${x-17},-8Z`,'#fff',K,5);C(x+L*7,-8,7.5,K);C(x+L*7+2.5,-11,2.4,'#fff')
  const b=o.mood==='mad'?9:o.mood==='shock'?-6:3;P(`M${x-d*18},${-22+b} L${x+d*20},${-28-b*.4}`,null,K,9)}
 P(`M${L*12-2},-2 Q${L*12+14},22 ${L*12-9},24`,null,'rgba(30,8,14,.75)',5);
 if(o.goat){P(`M${L*8-28},37 Q${L*8},24 ${L*8+28},37`,null,'#1b1216',8);P(`M${L*8-16},66 Q${L*8},60 ${L*8+16},66 L${L*8+8},86 L${L*8-8},86Z`,'#1b1216',null)}
 const m=o.mouth||0;if(m>.15)P(`M${L*8-19},44 Q${L*8},40 ${L*8+19},44 Q${L*8},${50+m*24} ${L*8-19},44Z`,'#4a0f18',K,5);else P(`M${L*8-19},46 Q${L*8},${o.mood==='mad'?41:51} ${L*8+20},45`,null,o.beard?'#a86a5a':K,6);
 if(o.shades){P('M-52,-18 L-6,-18 L-12,8 L-44,8Z','#0c0a10');P('M52,-18 L6,-18 L12,8 L44,8Z','#0c0a10');P('M-8,-13 L8,-13',null,K,7)}
 if(o.stud)C(L*12+13,17,4,'#ffe9a0');
 if(o.band){P('M-65,-30 C-40,-50 40,-50 65,-30 C68,-98 -68,-98 -65,-30Z',o.band);
  for(let i=0;i<9;i++)C(-46+rn(i)*92,-52-rn(i+20)*22,3.5,'rgba(255,255,255,.85)');
  P('M-6,-52 C-36,-84 -44,-62 -12,-46Z',o.band,K,6);P('M8,-52 C38,-86 46,-62 14,-46Z',o.band,K,6);C(1,-49,10,o.band,K,6)}
 if(o.cap){P('M-65,-30 C-68,-104 68,-104 65,-30 Q0,-46 -65,-30Z',o.cap);P('M-62,-32 Q0,-52 64,-32 Q92,-20 84,-12 Q0,-36 -62,-32Z',o.cap)}
 if(o.police){P('M-66,-32 L-78,-74 Q0,-122 78,-74 L66,-32 Q0,-50 -66,-32Z','#1d2c52');P('M-60,-34 Q0,-52 60,-34 Q40,-16 0,-18 Q-40,-16 -60,-34Z','#0b1020');P('M0,-88 l7,13 14,2 -10,10 3,15 -14,-7 -14,7 3,-15 -10,-10 14,-2Z','#ffd23f',K,4)}
}
function man(x,y,s,o){at(x,y,s,()=>{const sh=o.shirt||'#333',sk=o.skin||'#8a5534',a=o.L||[[-150,110],[-120,215]],b=o.Rr||[[150,110],[120,215]],w=o.wide||1;
 if(o.legs!==0){const l=o.step||0;limb([[-38,250],[-46-l*30,380],[-46-l*60,520]],o.pants||'#20304f',66);limb([[38,250],[50+l*30,380],[46+l*60,520]],o.pants||'#20304f',66);for(const q of[-46-l*60,46+l*60])P(`M${q-34},520 h62 q24,4 24,34 h-86Z`,'#f3efe6')}
 if(!o.front)limb([[-88*w,40],a[0],a[1]],o.slv||sh);
 P(`M-26,-34 L26,-34 L30,8 L-30,8Z`,sk);
 P(`M${-112*w},46 C${-104*w},8 -50,2 -32,-6 Q0,26 32,-6 C50,2 ${104*w},8 ${112*w},46 L${92*w},282 L${-92*w},282Z`,sh);
 S(()=>c.clip(new Path2D(`M${-108*w},46 C-104,8 -50,2 -32,-6 Q0,26 32,-6 C50,2 104,8 ${108*w},46 L${88*w},278 L${-88*w},278Z`)),()=>{P('M40,-20 L30,300 L160,300 L160,-20Z','rgba(20,6,30,.25)',null);o.deco&&o.deco()});
 if(o.chain){P('M-34,2 Q0,140 34,2',null,'#8a5a10',12);P('M-34,2 Q0,140 34,2',null,'#ffcf3a',7);C(0,80,20,'#ffcf3a',K,5)}
 if(o.jacket){P(`M${-112*w},46 L-32,-6 L-8,282 L${-92*w},282Z`,o.jacket);P(`M${112*w},46 L32,-6 L8,282 L${92*w},282Z`,o.jacket)}
 for(const q of[a,b])if(q===b||!o.front){}
 if(o.front)limb([[-88*w,40],a[0],a[1]],o.slv||sh);
 limb([[88*w,40],b[0],b[1]],o.slv||sh);
 C(a[1][0],a[1][1],29,sk,K,6);C(b[1][0],b[1][1],29,sk,K,6);
 at(o.hx||0,-100+(o.hy||0),1,()=>head(o),o.tilt||0)})}
const PAC={skin:'#9a6240',band:'#c8172b',goat:1,stud:1,shirt:'#f2eee2',slv:'#9a6240',chain:1},
 SUGE={skin:'#7a4a30',beard:1,shirt:'#b3202e',jacket:'#1c1a22',slv:'#1c1a22',wide:1.22},
 ORL={skin:'#8a5534',hair:'#15101a',shirt:'#2d62c4',goat:1},
 KEF={skin:'#6f4329',cap:'#23489c',shirt:'#3a3d4d',beard:1,wide:1.1};
// ---- cenário
function sky(a='#120a2e',b='#e0417a',m='#5b1a66',h=1300){c.fillStyle=G(a,b,0,h,m);c.fillRect(0,0,W,H);for(let i=0;i<60;i++)C(rn(i)*W,rn(i+99)*520,1.5+rn(i+7)*2,`rgba(255,255,255,${.3+.5*Math.abs(Math.sin(T*2+i))})`)}
function skyline(y,off=0,k=1){for(let L=0;L<2;L++)for(let i=-1;i<11;i++){const w=130+rn(i+L*31)*70,h=(230+rn(i*3+L*17)*420)*(L?.7:1),x=i*125-(off*(L?.5:.25))%125,idx=i+Math.floor(off*(L?.5:.25)/125);const hh=(230+rn(idx*3+L*17)*420)*(L?.7:1);
 R(x,y-hh*k,w,hh*k+10,L?'#1a0f30':'#2f1748');for(let r=0;r<hh*k/46-1;r++)for(let q=0;q<4;q++)if(rn(idx*50+r*7+q+L)>.5)R(x+16+q*30,y-hh*k+22+r*46,14,20,L?'#ffc857':'#c65a8a')}}
function neon(s,x,y,z,col,o={}){const f=(Math.sin(T*23+x)>.97)?.45:1;S(()=>c.globalAlpha=f,()=>{X(s,x,y,z,'#fff',{st:col,lw:z*.12,glow:col,gb:60,...o})})}
function palm(x,y,s,sw=0){at(x,y,s,()=>{P('M-12,0 Q10,-200 0,-400 L20,-400 Q34,-200 16,0Z','#1a0d22',null);for(let i=0;i<7;i++){const a=-Math.PI+i*Math.PI/6+Math.sin(T*1.5+i)*.04;const ex=10+Math.cos(a)*190,ey=-400+Math.sin(a)*120+70;P(`M10,-400 Q${10+Math.cos(a)*110},${-400+Math.sin(a)*150-30} ${ex},${ey} Q${10+Math.cos(a)*80},${-400+Math.sin(a)*80} 10,-400Z`,'#1a0d22','#1a0d22',4)}})}
function road(y,sp){c.fillStyle=G('#2b2036','#0e0a16',y,H);c.fillRect(0,y,W,H-y);R(0,y,W,14,'#584469');for(let i=-1;i<6;i++)R(i*260-(sp%260),y+330,150,16,'#ffd23f');for(let i=0;i<5;i++)glowAt(150+i*210,y+120,190,['#ff2d78','#ffb02e','#2de2ff'][i%3],.22)}
// carro lateral, frente p/ direita, ~620 larg
function car(x,y,s,col,o={}){at(x,y+Math.sin(T*18+x)*(o.mv?2.5:0),s,()=>{
 S(()=>c.globalAlpha=.5,()=>{c.beginPath();c.ellipse(0,8,350,26,0,0,7);c.fillStyle='#000';c.fill()});
 const cad=o.cad;
 const body=cad?'M-345,-60 L-345,-132 Q-338,-150 -300,-152 L-190,-158 L-140,-236 Q-132,-250 -110,-250 L90,-250 Q112,-250 124,-236 L186,-158 L318,-144 Q348,-140 350,-110 L350,-56 Z':'M-335,-56 L-332,-128 Q-322,-152 -290,-156 L-205,-164 Q-150,-240 -90,-244 L50,-244 Q100,-240 178,-164 L298,-146 Q336,-138 340,-104 L342,-56 Z';
 P(body,col,K,9);
 const g1=cad?'M-168,-164 L-122,-234 L-20,-234 L-20,-164Z':'M-178,-166 Q-130,-228 -86,-230 L-26,-230 L-26,-166Z',g2=cad?'M0,-164 L0,-234 L86,-234 Q104,-234 112,-222 L156,-164Z':'M-8,-166 L-8,-230 L46,-230 Q86,-226 146,-166Z';
 for(const [g,h,hx] of[[g1,o.back,-72],[g2,o.front,50]]){P(g,o.open&&g===g1?'#050308':'#2a3a5c',K,7);if(h)S(()=>c.clip(new Path2D(g)),()=>at(hx,-176,.58,()=>{R(-80,92,160,60,h.shirt);head(h)}));if(!o.open)S(()=>{c.clip(new Path2D(g));c.globalAlpha=.16},()=>P('M-140,-150 L-70,-250 L-30,-250 L-100,-150Z M20,-150 L90,-250 L112,-250 L42,-150Z','#fff',null))}
 P('M-13,-160 L-13,-66',null,'rgba(0,0,0,.45)',5);P('M-325,-112 L332,-106',null,cad?'#cfd3dc':'rgba(255,255,255,.28)',5);
 R(-60,-138,34,9,'rgba(0,0,0,.5)');R(92,-138,34,9,'rgba(0,0,0,.5)');
 R(312,-134,30,24,'#fff6c0',K,5,6);R(-344,-134,20,30,'#ff2038',K,5,4);R(-346,-66,692,18,'#1b1822',K,5,8);
 for(const w of[-212,214]){C(w,-42,58,'#0d0b12');C(w,-36,49,'#17141d',K,6);C(w,-36,30,'#c9ccd6',K,4);for(let i=0;i<5;i++){const a=(o.mv?T*14:0)+i*1.257;P(`M${w},-36 L${w+Math.cos(a)*27},${-36+Math.sin(a)*27}`,null,'#55586a',7)}}
 if(o.holes)for(let i=0;i<o.holes;i++)C(-10+rn(i+4)*170,-140+rn(i+9)*62,8,'#050308','#c9ccd6',4);
 });if(o.light!==0){S(()=>{c.globalAlpha=.3;c.globalCompositeOperation='lighter'},()=>{const g=c.createLinearGradient(x+330*s,0,x+850*s,0);g.addColorStop(0,'#fff2b0');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.moveTo(x+335*s,y-128*s);c.lineTo(x+850*s,y-190*s);c.lineTo(x+850*s,y+20*s);c.lineTo(x+335*s,y-106*s);c.fill()})}}
function tag(n,s,u){const k=bk(u*3);at(540,250,k,()=>{c.font='64px Anton';const w=Math.max(c.measureText(s).width+80,300);R(-w/2+10,-32,w,110,'rgba(0,0,0,.55)');R(-w/2,-42,w,110,'#ffd23f',K,8);X(s,0,16,64,K);if(n)at(0,-82,1,()=>{R(-112,-32,224,62,'#d3122a',K,7);X(n,0,1,40,'#fff')},-.03)},-.02)}
function pill(s,x,y,u,bg='#fff',fg=K,z=48){if(u<=0)return;at(x,y,bk(u*4),()=>{c.font=z+'px Anton';const w=c.measureText(s).width+46;R(-w/2,-z*.8,w,z*1.6,bg,K,7,10);X(s,0,3,z,fg)})}
function rays(x,y,a,b,n=18,sp=.12){c.fillStyle=a;c.fillRect(0,0,W,H);c.fillStyle=b;for(let i=0;i<n;i++){const q=T*sp+i*2*Math.PI/n;c.beginPath();c.moveTo(x,y);c.arc(x,y,2300,q,q+Math.PI/n);c.fill()}}
function dots(col,a=.2){S(()=>c.globalAlpha=a,()=>{c.fillStyle=col;for(let y=0;y<H;y+=34)for(let x=(y/34%2)*17;x<W;x+=34){const r=11*Math.pow(y/H,1.6);if(r>1){c.beginPath();c.arc(x,y,r,0,7);c.fill()}}})}
function vig(a=.6){const g=c.createRadialGradient(540,900,500,540,960,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,0,${a})`);c.fillStyle=g;c.fillRect(0,0,W,H)}
function lobby(){c.fillStyle=G('#2a0f1e','#7a2f2a',0,1300);c.fillRect(0,0,W,H);for(let i=0;i<5;i++){const x=i*270-40;R(x,330,74,960,'#c98a3a',K,7);R(x+12,330,14,960,'#f0c070');R(x-18,310,110,44,'#e0a850',K,7)}
 for(let i=0;i<4;i++){const x=46+i*270;R(x+24,880,160,390,'#4a1838',K,7,16);R(x+42,920,124,110,'#0e0a18',K,6);for(let q=0;q<3;q++)X('7♦$★'[Math.floor(T*6+i+q)%4],x+66+q*38,977,42,['#ff3b5c','#ffd23f','#2de2ff'][q],{font:'Anton,DejaVu Sans'});R(x+42,1052,124,22,'#ffd23f')}
 neon('MGM GRAND',540,500,120,'#2bd67b');c.fillStyle=G('#8a1c2c','#3a0a18',1270,H);c.fillRect(0,1270,W,H);for(let i=0;i<9;i++)P(`M${540+(i-4)*120},1270 L${540+(i-4)*330},1920`,null,'rgba(255,200,90,.22)',6)}
const vs=(d,f=9)=>Math.max(0,Math.sin(T*f)*.6+Math.sin(T*f*1.7+1)*.4)*d;
// ---- cenas: (t local, d duração, fração por palavra: w(texto) -> t local em que é dita)
const SC={
thumb(t){rays(540,820,'#a30d20','#c8172b');dots('#000',.4);glowAt(540,800,760,'#ff9a2e',.55);
 man(540,1010,2.35,{...PAC,legs:0,mood:'mad',L:[[-150,120],[-60,190]],Rr:[[150,120],[60,190]],front:1});
 c.fillStyle=G('rgba(0,0,0,0)','rgba(8,2,8,.97)',1080,1500);c.fillRect(0,1080,W,H);
 at(540,205,1,()=>X('QUEM MATOU',0,0,205,'#fff',{st:K,lw:40,max:980}),-.025);
 at(540,1330,1,()=>{X('2PAC?',0,0,410,'#ffd23f',{st:K,lw:54,max:980})},-.025);
 if(t<1.6)at(540,1600,1,()=>{R(-440,-66,880,132,'#d3122a','#fff',8);X('A VERDADE 30 ANOS DEPOIS',0,4,78,'#fff',{max:820})},-.025);
 at(900,470,1,()=>{R(-105,-55,210,110,'#ffd23f',K,9,10);X('1996',0,4,88,K)},.12)},
hook(t,d,w,k){if(k===0){const z=t<1.6?1:1+(t-1.6)*.004;at(540,960,z,()=>at(-540,-960,1,()=>SC.thumb(t)));return}
 sky();skyline(1240,T*20);palm(130,1290,1.3);palm(960,1290,1.1);road(1240,0);const a=['LUTA','BRIGA','CARRO','TIROS','JÚRI'];a.forEach((s,i)=>{const u=t-.25-i*.42;if(u>0)at(540+(i%2?120:-120),380+i*165,bk(u*4),()=>{R(-300,-62,600,124,i==3?'#d3122a':'#fff',K,9);C(-300,0,62,'#ffd23f',K,9);X(i+1,-300,3,70,K);X(s,30,4,84,i==3?'#fff':K)},(i%2?.03:-.03))})},
vegas(t,d,w){sky();glowAt(540,1150,800,'#ff7a2e',.5);skyline(1240,t*40);palm(80,1290,1.5);palm(1010,1290,1.35);road(1240,0);
 at(540,560,1,()=>{const u=ea(t*1.6);at(0,lp(-900,0,u),1,()=>{R(-14,150,28,540,'#2a1838',K,6);P('M0,-190 L360,0 L0,190 L-360,0Z','#1c1236','#ffd23f',12);for(let i=0;i<24;i++){const q=i/24*4,a=Math.floor(q),f=q-a,p=[[0,-190],[360,0],[0,190],[-360,0],[0,-190]];C(lp(p[a][0],p[a+1][0],f),lp(p[a][1],p[a+1][1],f),11,(i+Math.floor(T*6))%2?'#fff3b0':'#ff7a2e')}neon('LAS VEGAS',0,-20,120,'#ff2d78',{max:460});X('NEVADA',0,74,48,'#2de2ff')})});
 const u=t-w('Tupac');man(540,lp(2100,1000,ea(u*2)),1.35,{...PAC,legs:1,mouth:vs(.5),tilt:Math.sin(T*2)*.04,L:[[-190,90],[-105,150]],Rr:[[190,60],[165,-70+Math.sin(T*5)*12]]});pill('25 ANOS',830,860,t-w('vinte'),'#d3122a','#fff',62);tag('PASSO 1','7 DE SETEMBRO DE 1996',t)},
luta(t,d,w){c.fillStyle=G('#05030c','#1c1030');c.fillRect(0,0,W,H);for(let i=0;i<4;i++)S(()=>{c.globalAlpha=.16;c.globalCompositeOperation='lighter'},()=>{const x=150+i*260;P(`M${x-20},300 L${x+20},300 L${x+260+Math.sin(T+i)*60},1300 L${x-260+Math.sin(T+i)*60},1300Z`,'#9fc4ff',null)});
 for(let i=0;i<70;i++)C(rn(i)*W,690+rn(i+50)*170+Math.sin(T*6+i)*5,34,['#1d1430','#271a3c','#140d22'][i%3]);if(rn(Math.floor(T*9))>.6)glowAt(rn(Math.floor(T*9)+1)*W,760,180,'#fff',.8);
 P('M-60,1290 L140,1080 L940,1080 L1140,1290Z','#dfe5f2');R(-60,1290,1200,130,'#1d3f91',K,8);
 const ko=w('Tyson',1),u=t-ko-.2,hit=cl(u*5),fall=ea((u-.25)*1.6),b=Math.sin(T*7)*8;
 man(lp(390,460,hit),850+b,1.05,{skin:'#7a4a30',hair:'#15101a',shirt:'#7a4a30',slv:'#7a4a30',pants:'#15101a',mood:'mad',look:1,L:[[-90,150],[20,90]],Rr:[[170,40],[lp(110,235,hit),lp(60,-60,hit)]],front:1});
 at(lp(700,830,fall),lp(850,1180,fall)-b*(1-fall),1.05,()=>man(0,0,1,{skin:'#8f5c3a',hair:'#15101a',shirt:'#8f5c3a',slv:'#8f5c3a',pants:'#f2eee2',look:-1,mood:fall>.2?'dead':'mad',L:[[-140,100],[-80,40]],Rr:[[90,120],[10,70]],mouth:fall*.8}),fall*1.45);
 for(const m of[[0,0]]){}
 if(u>.1&&u<.6)at(720,740,bk((u-.1)*5)*1.3,()=>{P('M0,-150 L34,-52 L140,-90 L66,-8 L150,62 L42,48 L10,150 L-28,50 L-140,84 L-62,-4 L-146,-74 L-34,-54Z','#ffd23f',K,10);X('POW!',0,2,84,'#d3122a',{st:'#fff',lw:12})});
 for(let i=0;i<3;i++)P(`M-20,${1010+i*70} H1100`,null,['#fff','#d3122a','#3b7bff'][i],11);R(20,960,40,400,'#d3122a',K,7);R(1020,960,40,400,'#3b7bff',K,7);
 const s=t-w('lado');if(s>0&&t<ko-.1){c.fillStyle='rgba(8,3,14,.82)';c.fillRect(0,0,W,H);glowAt(540,800,650,'#ff2d78',.35);at(0,0,1,()=>{man(lp(-300,330,ea(s*3)),800,1.3,{...PAC,look:.6,mouth:vs(.4)});man(lp(1400,760,ea(s*3)),770,1.35,{...SUGE,look:-.6,mood:'mad'});pill('TUPAC',320,480,s-.2,'#ffd23f',K,60);pill('SUGE KNIGHT',760,420,t-w('Suge'),'#d3122a','#fff',60);pill('CHEFE DA DEATH ROW',760,1230,t-w('chefao'),'#fff',K,46)})}
 tag('PASSO 2','A LUTA NO MGM',t)},
saguao(t,d,w){lobby();const o=w('Orlando');man(820,960,1.15,{...ORL,look:t>o?-1:.6,mood:'mad',blink:Math.sin(T*2.1)>.98});
 man(210,930,1.15,{skin:'#7a4a30',cap:'#1c1a22',shirt:'#5a1a28',look:1,Rr:[[170,40],[lp(120,250,ea((t-1)*3)),lp(200,0,ea((t-1)*3))]],mouth:t<o?vs(.8,13):0,pants:'#15131c'});
 if(t>.9&&t<o)at(820,640,bk((t-.9)*4),()=>X('!',0,0,190,'#ffd23f',{st:K,lw:26}));
 pill('ORLANDO ANDERSON',745,610,t-o,'#2d62c4','#fff',58);pill('GANGUE CRIPS',800,705,t-w('Crips'),'#fff',K,46);
 const q=t-w('cordao')+.5;if(q>0){at(470,840,bk(q*3)*1.2,()=>{C(0,0,150,'#120c14ee','#ffd23f',8);P('M-70,-90 Q0,90 70,-90',null,'#ffcf3a',14);C(0,24,42,'#ffcf3a',K,7);X('DR',0,26,40,K);X('ROUBADO',0,108,38,'#ff5a6a')},Math.sin(T*3)*.05)}
 tag('PASSO 3','O SAGUÃO',t)},
briga(t,d,w){const g=w('cameras'),cam=t>g;const sk=cam?0:Math.sin(T*50)*7;at(sk,0,1,()=>{lobby();const p=Math.max(0,Math.sin(T*9)),r=ea(t*2.5);
 man(870,980,1.12,{...SUGE,look:-1,mood:'mad',step:.4,L:[[-180,40],[-190-40*p,90]],Rr:[[160,120],[110,190]]});
 at(610,1010+r*60,1.1,()=>man(0,0,1,{...ORL,look:-.6,mood:'shock',mouth:.8,L:[[-130,0],[-70,-60]],Rr:[[130,0],[70,-70]],front:1}),.18*r);
 man(lp(-200,300,r),950,1.18,{...PAC,look:1,mood:'mad',step:.5,mouth:.5,L:[[-150,120],[-30,120]],Rr:[[170,20],[150+90*p,-20]]});
 if(p>.75&&!cam)at(590,800,1,()=>{P('M0,-120 L28,-42 L112,-72 L52,-6 L120,50 L34,38 L8,120 L-22,40 L-112,68 L-50,-4 L-116,-60 L-28,-44Z','#ffd23f',K,9)},T);
 for(let i=0;i<6;i++){const a=T*3+i;C(540+Math.cos(a)*(350+i*20),1330+Math.sin(a*2)*24,50,'rgba(230,200,180,.35)')}});
 if(cam){c.fillStyle='rgba(30,70,60,.42)';c.fillRect(0,0,W,H);c.fillStyle='rgba(0,0,0,.25)';for(let y=0;y<H;y+=9)c.fillRect(0,y,W,4);P('M80,480 V390 H170 M910,390 H1000 V480 M80,1230 V1320 H170 M910,1320 H1000 V1230',null,'#fff',9);if(T%1<.6)C(120,440,17,'#ff2038');X('REC',150,442,46,'#fff',{al:'left'});X('CAM 04',960,442,46,'#fff',{al:'right'})}
 tag('PASSO 4','A BRIGA',t)},
comboio(t,d,w){sky();glowAt(540,1150,800,'#ff2d78',.4);skyline(1080,t*420);for(let i=0;i<3;i++)palm(((i*520-t*560)%1560+1560)%1560-200,1120,1.2);road(1080,t*900);
 const u=ea(t*.9),b=t-w('Atras');const z=b>0?lp(1,.55,ea(b*1.2)):1;at(540,1330,z,()=>at(-540,-1330,1,()=>{for(let i=1;i<4;i++)car(540-i*760,1330,1.05,['#6b7488','#3f5d52','#7a2a3a'][i-1],{mv:1,front:{skin:'#7a4a30',shirt:'#222',shades:1,look:.5},back:{skin:'#8a5534',shirt:'#444',cap:'#222'}});
 car(lp(-500,540,u),1330,1.45,'#17151f',{mv:1,back:0,front:{...PAC,look:.4,mouth:vs(.5)}});}));
 if(t<w('volante')-.4)pill('BMW PRETA',540,820,t-w('preto'),'#ffd23f',K,80);
 if(b<0&&t>w('volante')-.4){const q=t-w('volante')+.4;at(540,690,bk(q*3),()=>{R(-430,-230,860,460,'#241a35',K,10,26);R(-410,-210,820,420,'#3b2b55',null,0,18);man(-190,40,.95,{...SUGE,legs:0,look:.4,L:[[-150,150],[-60,110]],Rr:[[130,150],[60,110]],front:1});P('M-280,175 A92,92 0 0 1 -100,175',null,K,24);man(210,45,.95,{...PAC,legs:0,look:-.4,mouth:vs(.5)});R(-430,205,860,40,'#17111f',K,8);pill('SUGE',-190,-200,t-w('Suge'),'#d3122a','#fff',50);pill('TUPAC',210,-200,t-w('Tupac',1),'#ffd23f',K,50)})}
 const q=t-w('boate');if(q>0)at(540,640,bk(q*3),()=>{R(-300,-160,600,320,'#160d2a','#2de2ff',10,20);neon('CLUB',0,-70,90,'#2de2ff');neon('662',0,60,170,'#ff2d78')});
 tag('PASSO 5','O COMBOIO',t)},
policia(t,d,w){sky('#0a0820','#3a1a5a','#1c1240');skyline(1080,0);palm(930,1120,1.4);road(1080,0);const f=Math.floor(T*6)%2;glowAt(f?180:900,900,800,f?'#ff2038':'#2060ff',.55);
 car(430,1340,1.2,'#17151f',{front:{...PAC,look:.8},back:0});const lib=t-w('liberados');man(910,880,1.02,{skin:'#c98f6a',police:1,shirt:'#2c4076',pants:'#1d2c52',look:-1,mouth:lib>0?0:vs(.8,12),L:lib>0?[[-150,60],[-200,-60]]:[[-150,90],[-190,30]],deco(){P('M30,50 l10,16 18,3 -13,13 3,18 -18,-9 -18,9 3,-18 -13,-13 18,-3Z','#ffd23f',K,4)}});
 for(let i=0;i<4;i++){const q=(T*.7+i/4)%1;if(lib<0)S(()=>c.globalAlpha=1-q,()=>X('♪♫'[i%2],330+i*70+Math.sin(q*8)*30,1000-q*330,100,'#ffd23f',{font:'DejaVu Sans',st:K,lw:12}))}
 pill('SOM ALTO',300,560,t-w('som'),'#d3122a','#fff',68);pill('SEM PLACA VISÍVEL',400,690,t-w('sem'),'#fff',K,54);if(lib>0)at(420,870,bk(lib*4),()=>X('LIBERADOS',0,0,130,'#2bd67b',{st:K,lw:24}),-.08);tag('PASSO 6','A POLÍCIA PARA O CARRO',t)},
tiros(t,d,w){const f=w('abre')+.15,s=t-f,sh=s>0&&s<2?Math.sin(T*80)*16:0;at(sh,sh*.5,1,()=>{sky('#070512','#3a1030','#180a28');skyline(960,0);road(960,0);
 for(let i=0;i<9;i++)R(60+i*120,1560,70,190,'rgba(255,255,255,.35)');
 at(900,470,1,()=>{R(-10,60,22,520,'#1a1422',K,6);R(-62,-170,124,320,'#17131f',K,9,20);C(0,-108,42,'#ff2038',K,6);C(0,-8,42,'#4a3a10',K,6);C(0,92,42,'#0f3a20',K,6)});glowAt(900,362,330,'#ff2038',.75);
 at(300,440,1,()=>{R(-8,60,16,480,'#1a1422',K,5);R(-215,-60,430,84,'#0d7a45','#fff',7,8);X('FLAMINGO RD',0,-15,58,'#fff');R(-170,40,340,76,'#0d7a45','#fff',7,8);X('KOVAL LN',0,81,54,'#fff')});
 car(500,1190,1.12,'#17151f',{front:{...PAC,look:s>0?-1:0,mood:s>0?'shock':0,mouth:s>0?.8:0},back:0,holes:s>0?Math.min(9,Math.floor(s*8)):0});
 const cx=lp(-700,480,ea((t-w('Cadillac')+.3)*.8));car(cx,1490,1.25,'#eef0f5',{cad:1,open:1,mv:t<w('fogo')-.6});
 if(s>0&&s<1.9&&Math.floor(s*14)%2===0){const x=cx-85,y=1230;at(x,y,1+rn(Math.floor(s*14))*.4,()=>P('M0,20 L-34,-40 L-60,-150 L-14,-90 L10,-210 L30,-92 L84,-140 L40,-30Z','#ffd23f','#ff7a2e',9),.1);glowAt(x,y-60,520,'#ffb02e',.9)}
 });if(s>0&&s<.09){c.fillStyle='#fff';c.fillRect(0,0,W,H)}tag('PASSO 7','23H15 • O ATAQUE',t)},
feridas(t,d,w){c.fillStyle='#0d1626';c.fillRect(0,0,W,H);c.strokeStyle='rgba(80,160,255,.14)';c.lineWidth=3;for(let i=0;i<W;i+=72){c.beginPath();c.moveTo(i,0);c.lineTo(i,H);c.stroke()}for(let i=0;i<H;i+=72){c.beginPath();c.moveTo(0,i);c.lineTo(W,i);c.stroke()}
 const g=w('Suge'),q=ea((t-g)*2);at(lp(540,300,q),640,lp(1.25,1,q),()=>{S(()=>c.filter='grayscale(.7) brightness(.8) sepia(.3) hue-rotate(170deg)',()=>man(0,0,1,{...PAC,L:[[-170,110],[-150,230]],Rr:[[170,110],[150,230]]}));
 [[-40,96,'peito'],[36,150,'peito'],[146,140,'braco'],[-50,350,'coxa']].forEach(([x,y,n],i)=>{const u=t-w(n)-(i==1?.25:0);if(u>0){const r=bk(u*4);C(x,y,30*r+Math.sin(T*6)*4,'rgba(255,32,56,.35)','#ff2038',7);C(x,y,10,'#ff2038')}});
 });if(t<g){pill('2 NO PEITO',250,640,t-w('peito'),'#d3122a','#fff',54);pill('1 NO BRAÇO',860,850,t-w('braco'),'#d3122a','#fff',54);pill('1 NA COXA',240,1090,t-w('coxa'),'#d3122a','#fff',54)}
 else{man(lp(1500,770,q),640,1,{...SUGE,mood:'mad',deco(){}});at(lp(1500,770,q),540,1,()=>{P('M-62,-46 Q0,-66 62,-46 L62,-20 Q0,-40 -62,-20Z','#f3efe6');C(30,-40,9,'#d3122a')});pill('SOBREVIVE',770,1240,t-w('sobrevive'),'#2bd67b',K,58)}
 tag('PASSO 8','4 TIROS',t)},
hospital(t,d,w){const m=w('morre'),dead=t>m,q=cl((t-m)*2);c.fillStyle=G('#0c2430','#061018');c.fillRect(0,0,W,H);R(90,380,900,370,'#04100c',K,12,24);R(108,398,864,334,'#062018',null,0,16);
 S(()=>{c.beginPath();c.rect(108,398,864,334);c.clip()},()=>{c.strokeStyle=dead?'#ff2038':'#2bd67b';c.lineWidth=9;c.shadowColor=c.strokeStyle;c.shadowBlur=24;c.beginPath();for(let x=108;x<972;x+=4){const tt=t-(972-x)/420;let p=((tt*1.05)%1+1)%1,y=0;if(tt<m)y=p<.05?-40*p/.05:p<.1?lp(-40,130,(p-.05)/.05)*-1:p<.16?lp(-130,60,(p-.1)/.06):p<.2?lp(60,0,(p-.16)/.04):0;x==108?c.moveTo(x,585+y):c.lineTo(x,585+y)}c.stroke()});
 X(dead?'0':String(58+Math.floor(rn(Math.floor(T))*8)),900,470,84,dead?'#ff2038':'#2bd67b');
 R(40,1190,1000,60,'#9fb4c0',K,8,20);R(80,1250,26,150,'#6a7f8c',K,6);R(974,1250,26,150,'#6a7f8c',K,6);R(70,1090,260,110,'#f3f7fa',K,8,40);at(280,1085,1.15,()=>head({...PAC,mood:'dead'}),-1.35);P('M360,1200 Q380,1060 560,1050 Q820,1030 1010,1110 L1020,1200Z','#cfe3ee');P('M360,1190 Q400,1090 560,1080',null,'#8fb0c0',7);
 at(940,820,1,()=>{R(-5,0,10,380,'#8fa3ae');R(-46,0,92,130,'#d8f0ff',K,6,16);R(-46,60,92,70,'#7ad0ff',K,5,16)});
 const dn=Math.min(6,1+Math.floor(cl(t/w('hospital'))*6));for(let i=0;i<6;i++)at(210+i*132,850,i<dn?bk((t-i*w('hospital')/6)*5):1,()=>{R(-54,-54,108,108,i<dn?'#ffd23f':'#1b3540',K,7,12);X(i+8,0,4,64,i<dn?K:'#456')});
 if(dead){c.fillStyle=`rgba(4,0,6,${q*.72})`;c.fillRect(0,0,W,H);X('TUPAC SHAKUR',540,900,150,'#fff',{max:900});X('1971 – 1996',540,1050,110,'#ffd23f')}tag('PASSO 9',dead?'13 DE SETEMBRO DE 1996':'6 DIAS NO HOSPITAL',t)},
cadillac(t,d,w){c.fillStyle='#7a5230';c.fillRect(0,0,W,H);for(let i=0;i<400;i++)C(rn(i)*W,rn(i+500)*H,3+rn(i+9)*4,'rgba(40,20,5,.22)');
 X('QUEM TAVA NO',540,400,100,'#fff',{st:K,lw:20});X('CADILLAC?',540,520,130,'#ffd23f',{st:K,lw:24});
 const A=[['KEFFE D','Banco da frente',KEF,'Kifi'],['ORLANDO ANDERSON','Sobrinho dele',ORL,'Orlando'],['TERRENCE BROWN','Ao volante',{skin:'#7a4a30',hair:'#15101a',shirt:'#54705a',beard:1},'Terrence'],['DEANDRE SMITH','Banco de trás',{skin:'#8a5534',cap:'#2a2a33',shirt:'#8a6a3a',goat:1},'Deandre']],pos=[[285,790],[795,790],[285,1180],[795,1180]];
 A.forEach((a,i)=>{at(pos[i][0],pos[i][1],1,()=>{R(-190,-175,380,355,'#5d3d22',K,8);X('?',0,0,210,'#8a6238')},(i%2?1:-1)*.03);const u=t-w(a[3]);if(u>0){at(pos[i][0],pos[i][1],bk(u*3.5),()=>{R(-190,-175,380,355,'#f3ead6',K,8);R(-165,-152,330,240,'#6d7f94');S(()=>{c.beginPath();c.rect(-165,-152,330,240);c.clip()},()=>man(0,45,.95,{...a[2],legs:0,mood:'mad'}));X(a[0],0,122,46,K,{max:340});X(a[1],0,161,28,'#7a2030',{max:340});C(0,-176,16,'#d3122a',K,5)},(i%2?1:-1)*.03)}});
 for(const [a,b] of[[0,1],[2,3]])if(t>w(A[b][3])+.2)P(`M${pos[a][0]},${pos[a][1]-176} L${pos[b][0]},${pos[b][1]-176}`,null,'#d3122a',6);tag('','QUEM MATOU?',t)},
orlando(t,d,w){rays(540,860,'#16305f','#1d3d78');dots('#000',.4);man(540,840,1.6,{...ORL,legs:0,mood:'mad',mouth:vs(.3)});c.fillStyle=G('rgba(0,0,0,0)','#0a1226',1050,1330);c.fillRect(0,1050,W,H);
 X('PRINCIPAL SUSPEITO',540,430,104,'#ffd23f',{st:K,lw:22,max:900});pill('NEGOU O CRIME',280,1010,t-w('negou'),'#fff',K,56);pill('NUNCA FOI ACUSADO',740,1130,t-w('nunca'),'#fff',K,56);const u=t-w('morreu');if(u>0)at(540,1270,bk(u*4),()=>{R(-300,-65,600,130,'#d3122a',K,9);X('MORTO EM 1998',0,4,86,'#fff')},-.05);tag('','ORLANDO ANDERSON',t)},
livro(t,d,w){const p=w('preso');c.fillStyle=G('#1a1030','#4a2030');c.fillRect(0,0,W,H);glowAt(540,700,700,'#ffb02e',.35);
 man(400,860,1.35,{...KEF,look:.5,mouth:t<p?vs(1,12):0,mood:t>p?'mad':0,L:[[-170,120],[-100,190]],Rr:[[180,110],[150,60+Math.sin(T*5)*20]]});
 at(690,840,1,()=>{P('M0,0 L40,-60',null,K,30);P('M0,0 L70,120',null,K,18);at(46,-68,1,()=>C(0,0,32,'#9aa0b0',K,7))});
 if(t<p){pill('ADMITIU: TAVA NO CARRO',560,440,t-w('estava'),'#fff',K,66);const b=t-w('livro');if(b>0)at(860,1090,bk(b*3),()=>{R(-120,-165,240,330,'#8a1420',K,9,8);R(-120,-165,30,330,'#5a0a14',K,6);X('LIVRO',16,-70,64,'#ffd23f');X('DO KEFFE D',16,0,38,'#fff');X('2019',16,90,44,'#fff')},.08);
  const g=t-w('arma');if(g>0){const u=ea(g*.7);at(540,1180,1,()=>{c.globalAlpha=cl(g*4);R(-440,-140,880,250,'rgba(10,6,18,.93)','#ffd23f',7,20);X('BANCO DA FRENTE',240,-95,36,'#fff');X('BANCO DE TRÁS',-240,-95,36,'#fff');at(lp(240,-240,u),10,1.5,()=>{P('M-70,-34 H60 V-4 H10 L24,50 H-8 L-22,0 H-70Z','#8f96a8',K,7)});P('M90,75 H-90 M-90,75 l30,-20 M-90,75 l30,20',null,'#ffd23f',9)})}}
 else{for(let i=0;i<9;i++)R(i*130-lp(1200,0,ea((t-p)*3)),0,30,H,'#3a3f4d',K,7);R(-20,700-lp(0,0,1),1120,36,'#3a3f4d',K,7);at(540,1010,bk((t-p)*4),()=>{R(-390,-90,780,180,'#d3122a','#fff',10);X('PRESO EM 2023',0,5,112,'#fff')},-.06)}
 tag('','KEFFE D FALOU DEMAIS',t)},
juri(t,d,w){const g=w('culpado'),u=t-g;c.fillStyle=G('#3a2014','#1a0c08');c.fillRect(0,0,W,H);for(let i=0;i<7;i++)R(i*160+12,330,136,800,'#5a3420',K,6,8);R(300,560,480,440,'#6d4128',K,8);man(540,720,1.05,{skin:'#c98f6a',hair:'#4a3020',shirt:'#15131c',legs:0,mood:'mad',mouth:vs(.5),Rr:[[180,60],u<0?[170,-60]:[lp(170,150,ea(u*8)),lp(-60,190,ea(u*8))]]});
 R(120,960,840,440,'#7d4c2e',K,10);R(160,1010,760,340,'#6a3d24',K,6);
 const a=u<0?-1.0:lp(-1.0,0,Math.pow(cl(u*9),2));at(890,940,1,()=>{P('M0,0 L-190,0',null,K,34);P('M0,0 L-190,0',null,'#a8703c',22);R(-250,-66,84,132,'#a8703c',K,8,12)},-a);
 if(u<0)man(250,1050,1.05,{...KEF,cap:0,hair:'#2a2228',shirt:'#e07a28',slv:'#e07a28',legs:0,look:.7});
 if(u>.05){const e=t-w('pena');if(e<0)at(540,1130,bk(u*4)*1.0+Math.max(0,.4-u),()=>{X('CULPADO!',0,0,250,'#ff2038',{st:'#fff',lw:40,max:940})},-.08);else{at(540,1110,bk(e*3),()=>{R(-420,-150,840,300,'#120c14','#ffd23f',10,20);X('40 ANOS A PERPÉTUA',0,-50,104,'#ffd23f',{max:780});if(t>w('recorrer')-.6)X('DEFESA VAI RECORRER',0,75,62,'#fff',{max:780})})}
  if(e<0){pill('PLANEJOU O ATAQUE',330,870,t-w('planejou'),'#fff',K,50);pill('ARRANJOU A ARMA',750,960,t-w('arranjou'),'#fff',K,50)}}
 tag('','AGOSTO DE 2026',t)},
final(t,d,w,k){if(k===0){c.fillStyle=G('#05030a','#2a0a18');c.fillRect(0,0,W,H);glowAt(540,800,650,'#ff2038',.4);S(()=>c.filter='brightness(0)',()=>man(540,820,1.6,{...ORL,hair:'#000',legs:0}));at(540,650,1+Math.sin(T*4)*.05,()=>X('?',0,0,300,'#ffd23f',{st:K,lw:36}));tag('','QUEM APERTOU O GATILHO?',t);return}
 rays(540,800,'#a30d20','#c8172b');dots('#000',.4);glowAt(540,700,700,'#ff9a2e',.5);man(540,900,1.7,{...PAC,legs:0,tilt:Math.sin(T*2)*.04,L:[[-190,90],[-110,120]],Rr:[[190,60],[175,-60]]});c.fillStyle=G('rgba(0,0,0,0)','#14040a',1050,1400);c.fillRect(0,1050,W,H);
 X('JUSTIÇA FEITA?',540,400,150,'#fff',{st:K,lw:30,max:940});const u=t-w('Comenta');if(u>0){pill('SIM',300,1210,u,'#2bd67b',K,100);pill('NÃO',780,1210,u-.2,'#fff',K,100)}pill('COMENTA E SEGUE',540,560,u,'#ffd23f',K,66)}
};
const nz=s=>s.normalize('NFD').replace(/[^\w]/g,'').toLowerCase();
function draw(T0){T=T0;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;let L=TL.filter(l=>l.s<=T).pop()||TL[0];const t=T-L.s,d=L.e-L.s;
 const w=(q,n=0)=>{const m=L.sp.filter(x=>nz(x[0]).startsWith(nz(q)));if(!m.length)throw Error(L.scene+': '+q);return m[Math.min(n,m.length-1)][1]-L.s};
 const push=(L.scene==='hook')?1:1+.035*t/d;S(null,()=>{c.translate(540,820);c.scale(push,push);c.translate(-540,-820);SC[L.scene](t,d,w,L.k)});
 if(L.scene!=='hook')vig(.5);
 if(L.i>0&&L.k===0||L.i==1){const u=t/.22;if(u<1){c.fillStyle='#ffd23f';for(let i=0;i<6;i++){const x=lp(-200,1500,cl(u*1.3-i*.05));R(x,i*320,1300*(1-u),321,i%2?'#d3122a':'#ffd23f')}}}
 // legenda
 if(!(L.i===0&&t<1.6)){const g=L.cap.filter(g=>g[0][1]<=T+.05).pop();if(g&&T<g[g.length-1][2]+.5){let z=92;c.font=z+'px Anton';let ws=g.map(x=>c.measureText(x[0]).width),sp=26,tot=ws.reduce((a,b)=>a+b,0)+sp*(g.length-1);if(tot>960){const k=960/tot;z*=k;ws=ws.map(x=>x*k);sp*=k;tot=960}
  const y=L.scene==='hook'&&L.k===0?1640:1500;let x=540-tot/2;at(540,y,.9+.1*bk((T-g[0][1])*8),()=>{g.forEach((q,i)=>{const on=T>=q[1]&&(i===g.length-1||T<g[i+1][1]);X(q[0],x-540+ws[i]/2,0,z*(on?1.08:1),on?'#ffd23f':'#fff',{st:K,lw:26});x+=ws[i]+sp})})}}
 R(0,0,W*T/DUR,12,'#ffd23f');
}

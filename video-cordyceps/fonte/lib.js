const W=1080,H=1920,TAU=Math.PI*2;const cv=document.getElementById('c');cv.width=W;cv.height=H;const g=cv.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>clamp((t-a)/(b-a)),ease=t=>t*t*(3-2*t),out=t=>1-Math.pow(1-t,3),back=t=>{const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
const pop=(t,a,d=.35)=>t<a?0:back(seg(t,a,a+d));
const rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const wob=(t,s)=>Math.sin(t*1.7+s*5.1)*.5+Math.sin(t*2.9+s*9.7)*.3+Math.sin(t*5.3+s*3.3)*.2;
const C={bg:'#0b1513',ink:'#07100f',or:'#ff8b2e',or2:'#ffc061',ord:'#b4481a',bone:'#f4e8cf',red:'#e5352b',teal:'#2fb39a',yel:'#ffd93b',ant:'#7a2d1a',ant2:'#a94425',antd:'#4a170d',skin:'#d9a07a',skind:'#b87b58',sick:'#9aa583',sickd:'#74805f'};
const mix=(a,b,t)=>{const p=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));const A=p(a),B=p(b);return '#'+A.map((v,i)=>Math.round(lerp(v,B[i],clamp(t))).toString(16).padStart(2,'0')).join('')};
function at(x,y,s,r,f,sx){g.save();g.translate(x,y);if(r)g.rotate(r);g.scale(s*(sx||1),s);f();g.restore()}
function el(x,y,a,b,c,r=0){g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,0,TAU);if(c){g.fillStyle=c;g.fill()}}
function rr(x,y,w,h,r,c){g.beginPath();g.roundRect(x,y,w,h,r);if(c){g.fillStyle=c;g.fill()}}
function ln(pts,w,c,cap='round'){g.beginPath();g.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=2)g.lineTo(pts[i],pts[i+1]);g.lineWidth=w;g.strokeStyle=c;g.lineCap=cap;g.lineJoin='round';g.stroke()}
function poly(pts,c){g.beginPath();g.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=2)g.lineTo(pts[i],pts[i+1]);g.closePath();g.fillStyle=c;g.fill()}
function glow(x,y,r,c,a=1){const k=g.createRadialGradient(x,y,0,x,y,r);k.addColorStop(0,c);k.addColorStop(.35,c+'66');k.addColorStop(1,c+'00');g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';g.fillStyle=k;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function grad(a,b,c){const k=g.createLinearGradient(0,0,0,H);k.addColorStop(0,a);if(c){k.addColorStop(.55,b);k.addColorStop(1,c)}else k.addColorStop(1,b);g.fillStyle=k;g.fillRect(-300,-300,W+600,H+600)}
function txt(s,x,y,z,c,o={}){g.save();g.translate(x,y);if(o.r)g.rotate(o.r);if(o.s!=null)g.scale(o.s,o.s);g.font=`${o.w||400} ${z}px ${o.f||'Anton'}`;g.textAlign=o.al||'center';g.textBaseline='middle';if(o.st){g.lineWidth=o.st;g.strokeStyle=o.sc||'#000';g.lineJoin='round';g.strokeText(s,0,0)}g.fillStyle=c;g.fillText(s,0,0);g.restore()}
// esporos flutuando
function spores(t,n,o={}){for(let i=0;i<n;i++){const z=.4+rnd(i+(o.s||0))*1.1,vx=(rnd(i+50)-.5)*50+(o.vx||0)*z,vy=(o.vy??-45)*z;let x=((rnd(i+9)*W+vx*t+wob(t,i)*30)%W+W)%W,y=((rnd(i+77)*H+vy*t)%H+H)%H;const r=5*z,a=(.35+.5*rnd(i+3))*(o.a??1);g.globalAlpha=a*.5;el(x,y,r*2.6,r*2.6,(o.c||C.or)+'55');g.globalAlpha=a;el(x,y,r,r,o.c||C.or2)}g.globalAlpha=1}
// talo do cordyceps
function stalk(x,y,ang,len,gr,w,t,sd=1){if(gr<=0)return;const N=16,L=len*gr;let px=x,py=y,a=ang;const P=[[x,y]];for(let i=0;i<N;i++){a+=(Math.sin(i*.55+sd*2)*.09)+wob(t*.6,sd+i*.1)*.02;px+=Math.cos(a)*L/N;py+=Math.sin(a)*L/N;P.push([px,py])}
 for(const[c,k]of[[C.ord,1],[C.or,.62]])for(let i=0;i<N;i++){ln([P[i][0],P[i][1],P[i+1][0],P[i+1][1]],w*k*(1-.5*i/N),c)}
 for(let i=5;i<N;i+=2){const s=i%4<2?1:-1,b=w*.34*gr;el(P[i][0]+s*w*.4,P[i][1],b,b,C.or2)}
 const e=P[N],bw=w*.72*seg(gr,.35,1);el(e[0],e[1],bw*1.05,bw*1.55,C.ord,a+Math.PI/2);el(e[0]-bw*.1,e[1],bw*.8,bw*1.25,C.or,a+Math.PI/2);for(let i=0;i<7;i++){const q=i*2.4;el(e[0]+Math.cos(q)*bw*.5,e[1]+Math.sin(q)*bw*.75,bw*.16,bw*.16,C.or2)}return e}
// micélio ramificado
const MY={};function myc(sd,n=7,dep=5){const k=sd+'_'+n+'_'+dep;if(MY[k])return MY[k];const S=[];let q=sd*100;const rec=(x,y,a,l,d,t0)=>{if(d<=0)return;const m=4;for(let i=0;i<m;i++){a+=(rnd(q++)-.5)*.9;const X=x+Math.cos(a)*l/m,Y=y+Math.sin(a)*l/m;S.push([x,y,X,Y,d,t0+i/m*.9]);x=X;y=Y}rec(x,y,a-.35-rnd(q++)*.5,l*.78,d-1,t0+1);rec(x,y,a+.35+rnd(q++)*.5,l*.78,d-1,t0+1)};for(let i=0;i<n;i++)rec(0,0,i/n*TAU+rnd(q++)*.6,1,dep,0);for(const s of S)s[5]/=dep;return MY[k]=S}
function mycel(x,y,r,gr,c,w,sd=1,n=7,dep=5){if(gr<=0)return;const s=r/3.2;for(const m of myc(sd,n,dep)){const k=seg(gr*1.12,m[5],m[5]+.9/4/dep);if(k<=0)continue;ln([x+m[0]*s,y+m[1]*s,x+lerp(m[0],m[2],k)*s,y+lerp(m[1],m[3],k)*s],w*(.35+m[4]*.16),c)}}
// ---------- FORMIGA (perfil, virada p/ direita)
function ant(x,y,s,t,o={}){const inf=o.inf||0,c=mix(C.ant,'#6b5a44',inf*.6),c2=mix(C.ant2,'#8f7a58',inf*.6),cd=C.antd;at(x,y,s,o.r||0,()=>{
 const wk=o.walk??1,jit=o.jit||0;const J=i=>jit*wob(t*5,i)*14;
 const leg=(bx,by,dir,ph,back)=>{const sw=Math.sin(t*11+ph)*wk,li=Math.max(0,Math.cos(t*11+ph))*wk;const fx=bx+dir*150+sw*42+J(ph),fy=150-li*32,kx=bx+dir*82+sw*20+J(ph+1),ky=-62-li*20;ln([bx,by,kx,ky,fx,fy,fx+20,fy+4],back?13:17,back?cd:c);if(!back)el(kx,ky,11,11,c2);if(o.str){ln([kx,ky,kx+wob(t,ph)*8,-900],3,C.or2+'cc')}};
 leg(-30,20,-1,1,1);leg(20,20,.15,3.2,1);leg(65,15,1,5,1);
 // corpo
 el(-190,-5,140,92,cd,-.12);el(-190,-14,132,82,c,-.12);el(-215,-42,80,30,c2,-.2);for(const k of[-250,-195,-140]){g.beginPath();g.ellipse(k,-10,16,76,-.1,-1.4,1.4);g.lineWidth=5;g.strokeStyle=cd;g.stroke()}
 el(-55,8,24,30,cd);el(20,0,88,56,cd);el(20,-7,82,49,c);el(5,-28,44,15,c2);el(108,-12,26,24,cd);
 if(o.my){g.save();g.beginPath();g.ellipse(-190,-10,130,84,-.12,0,TAU);g.ellipse(20,-4,82,50,0,0,TAU);g.ellipse(180,-30,80,66,.1,0,TAU);g.clip();mycel(20,-5,270,o.my,C.or2,5,3,8,5);mycel(-190,-10,150,o.my*1.3-.3,C.or,5,4);g.restore()}
 leg(-30,25,-1,4.1,0);leg(20,25,.15,.2,0);leg(65,20,1,2.1,0);
 // cabeça
 at(180,-32,1,(o.head||0)+.1,()=>{const b=o.bite??(.5+.5*Math.sin(t*6));for(const d of[-1,1]){at(66,28,1,d*(.1+.34*b)+.35,()=>{g.beginPath();g.moveTo(0,-13);g.quadraticCurveTo(66,-26*d-4,82,18*-d);g.quadraticCurveTo(46,8,0,15);g.closePath();g.fillStyle=d<0?cd:c2;g.fill()})}
  el(0,0,86,70,cd);el(-3,-6,80,63,c);el(-15,-32,40,15,c2);if(o.my)g.save(),el(0,0,78,60),g.clip(),mycel(-30,0,120,o.my*1.4-.4,C.or2,4,7),g.restore();
  const eg=o.dead||0;el(26,-14,22,25,'#0c0403');el(26,-14,18,21,mix('#1b0a06','#cfc7ae',eg));if(!eg)el(32,-22,7,7,'#fff');if(inf>.4&&!eg)glow(26,-14,60,C.or,.9);
  const w1=wob(t*1.5,2)*18*(eg?0:1);for(const d of[0,1])ln([32,-58,78+d*24,-132+w1,150+d*26,-112+w1*1.6+d*22],8,d?c2:cd);
  if(o.st)for(const[k,a,l]of[[-20,-1.75,1],[10,-1.3,.7],[-45,-2.15,.6]])stalk(k,-50,a,300*l,o.st,34*(.6+l*.4),t,l*3)});
 })}
// ---------- ROSTO DA FORMIGA (close)
function antFace(x,y,s,t,o={}){at(x,y,s,o.r||0,()=>{const b=.5+.5*Math.sin(t*7);
 for(const d of[-1,1]){ln([d*90,-190,d*230,-400+wob(t,d)*30,d*400,-330+wob(t*1.4,d+1)*50],30,C.antd);ln([d*90,-190,d*230,-400+wob(t,d)*30,d*400,-330+wob(t*1.4,d+1)*50],17,C.ant2)}
 for(const d of[-1,1])at(d*120,215,1,d*(.1-b*.28),()=>{g.beginPath();g.moveTo(d*70,-60);g.quadraticCurveTo(d*150,120,d*-85,205);g.lineTo(d*-55,150);g.lineTo(d*-88,128);g.lineTo(d*-38,96);g.lineTo(d*-62,62);g.quadraticCurveTo(d*10,40,d*-50,-40);g.closePath();g.fillStyle=C.antd;g.fill();g.lineWidth=10;g.strokeStyle=C.ant2;g.stroke()});
 g.beginPath();g.moveTo(0,-275);g.bezierCurveTo(190,-300,330,-130,270,70);g.bezierCurveTo(230,230,120,265,0,265);g.bezierCurveTo(-120,265,-230,230,-270,70);g.bezierCurveTo(-330,-130,-190,-300,0,-275);g.fillStyle=C.antd;g.fill();g.save();g.clip();
 at(0,-14,.95,0,()=>{g.beginPath();g.moveTo(0,-275);g.bezierCurveTo(190,-300,330,-130,270,70);g.bezierCurveTo(230,230,120,265,0,265);g.bezierCurveTo(-120,265,-230,230,-270,70);g.bezierCurveTo(-330,-130,-190,-300,0,-275);g.fillStyle=C.ant;g.fill()});el(0,-190,150,48,C.ant2);poly([-60,110,60,110,95,240,-95,240],C.antd);mycel(0,-210,400,o.my||0,C.or,7,11,8,5);g.restore();
 for(const d of[-1,1]){const tw=wob(t*6,d)*6;el(d*190,-25,74,98,'#0c0403',d*.2);el(d*190,-25,64,88,mix('#260c06','#ff7a1f',o.eye||0),d*.2);for(let i=0;i<14;i++)el(d*190+(i%4-1.5)*26,-85+Math.floor(i/4)*36,8,8,'#00000033');el(d*190-20+tw,-62,17,21,'#ffffffcc');if(o.eye)glow(d*190,-25,190,C.or,o.eye)}
 if(o.st){poly([-90,-250,-46,-285,-20,-262,14,-292,50,-262,92,-250,30,-215,-40,-212],'#1c0704');stalk(0,-240,-1.6,560,o.st,86,t,1);stalk(-50,-245,-2.1,380,o.st*1.1-.1,54,t,2);stalk(52,-245,-1.05,400,o.st*1.1-.1,56,t,4);stalk(-20,-250,-1.85,300,o.st*1.2-.2,38,t,6)}
 })}
// ---------- HUMANO (perfil 3/4, origem no quadril)
function man(x,y,s,t,o={}){const inf=o.inf||0,sk=o.sil||mix(C.skin,C.sick,inf),skd=o.sil||mix(C.skind,C.sickd,inf),sh=o.sil||o.shirt||'#e0a526',shd=o.sil||mix(o.shirt||'#e0a526','#000000',.28),pt=o.sil||o.pants||'#2f4250',ptd=o.sil||mix(o.pants||'#2f4250','#000000',.3),hr=o.sil||o.hair||'#2b1a14';
 const A=Object.assign({ll:.1,lk:.05,rl:-.1,rk:.05,la:.15,le:.2,ra:-.15,re:.2,b:0,h:0},o.pose);const j=o.jit||0;for(const k in A)A[k]+=j*wob(t*4,k.charCodeAt(0)+k.length*7)*.22;
 at(x,y,s,0,()=>{const leg=(a,k,c,sc)=>{const kx=Math.sin(a)*150,ky=Math.cos(a)*150,fx=kx+Math.sin(a-k)*155,fy=ky+Math.cos(a-k)*155;ln([0,0,kx,ky,fx,fy],58,c);at(fx,fy,1,-(a-k)*.6,()=>{rr(-28,0,88,38,16,sc)});return[kx,ky]};
 const K1=leg(A.ll,A.lk,ptd,o.sil||'#1a1210');const K2=leg(A.rl,A.rk,pt,o.sil||'#2a1c18');
 g.save();g.rotate(A.b);const arm=(a,e,c,cs)=>{const ex=Math.sin(a)*118,ey=-235+Math.cos(a)*118,hx=ex+Math.sin(a+e)*108,hy=ey+Math.cos(a+e)*108;ln([0,-235,ex,ey,lerp(ex,hx,.35),lerp(ey,hy,.35)],46,c);ln([lerp(ex,hx,.45),lerp(ey,hy,.45),hx,hy],32,cs);el(hx,hy,22,22,cs);return[ex,ey,hx,hy]};
 const L=arm(A.la,A.le,shd,skd);rr(-68,-282,136,300,48,sh);if(!o.sil){rr(-68,-282,42,300,30,shd);ln([14,-270,18,8],5,shd)}
 if(o.my){g.save();rr(-68,-282,136,300,48);g.clip();mycel(0,-150,230,o.my,C.or,6,21,8,5);g.restore()}
 ln([0,-275,4,-320],46,skd);at(6,-318,1,A.h,()=>{ // cabeça
  rr(-62,-150,130,160,58,sk);if(!o.sil){el(-42,-58,17,24,skd);
   if(!o.mask){el(66,-58,16,13,sk);const m=o.mouth||0;el(38,-22,17,4+m*17,'#4b1a18')}
   el(22,-74,15,17,'#fff');el(49,-74,12,16,'#fff');const pc=inf>.5?'#ff7a1f':'#1c1210';el(27+(o.lx||0),-73,6.5,8,pc);el(52+(o.lx||0),-73,5.5,8,pc);ln([8,-101+(o.brow||0),35,-97],8,hr);ln([44,-97,62,-102+(o.brow||0)],8,hr);if(inf>.5)glow(38,-74,70,C.or,.9)}
  g.beginPath();g.moveTo(-70,-60);g.bezierCurveTo(-90,-190,60,-205,72,-112);g.bezierCurveTo(30,-135,-15,-125,-28,-85);g.lineTo(-44,-84);g.lineTo(-48,-40);g.closePath();g.fillStyle=hr;g.fill();
  if(o.mask){rr(2,-54,76,56,22,o.sil||'#30383a');el(66,-20,24,24,o.sil||'#59666a');el(66,-20,13,13,o.sil||'#1b2224');ln([4,-40,-60,-62],9,o.sil||'#30383a')}
  if(o.my>.5){g.save();rr(-62,-150,130,160,58);g.clip();mycel(-10,0,190,(o.my-.5)*2,C.ord,5,23);g.restore()}
  if(o.st)for(const[k,yy,a,l]of[[-10,-150,-1.65,1],[28,-140,-1.1,.7],[-46,-128,-2.2,.75],[8,-150,-1.35,.55]])stalk(k,yy,a,190*l,o.st,32*(.55+l*.45),t,l*4)});
 const R=arm(A.ra,A.re,sh,sk);g.restore();
 if(o.str){const c=Math.cos(A.b),s1=Math.sin(A.b),T=(X,Y)=>[X*c-Y*s1,X*s1+Y*c];for(const[X,Y]of[T(L[2],L[3]),T(R[2],R[3]),T(R[0],R[1]),K1,K2,T(6,-470)])ln([X,Y,X*.55+wob(t,X)*6,-1500],4,C.or2+'cc')}
 if(o.extra)o.extra(A)})}
const walk=(t,sp=7,a=.5)=>({ll:Math.sin(t*sp)*a,lk:Math.max(0,Math.cos(t*sp))*a*1.5,rl:-Math.sin(t*sp)*a,rk:Math.max(0,-Math.cos(t*sp))*a*1.5,la:-Math.sin(t*sp)*a*.9,le:.35,ra:Math.sin(t*sp)*a*.9,re:.35});
// ---------- ROSTO HUMANO (frente, close)
function face(x,y,s,t,o={}){const inf=o.inf||0,sk=mix(C.skin,C.sick,inf),skd=mix(C.skind,C.sickd,inf),hr='#2b1a14';at(x,y,s,o.r||0,()=>{
 rr(-330,330,660,700,190,o.shirt||'#e0a526');rr(-105,190,210,230,80,skd);g.beginPath();g.moveTo(-150,335);g.lineTo(0,470);g.lineTo(150,335);g.lineWidth=46;g.lineJoin='round';g.strokeStyle=mix(o.shirt||'#e0a526','#000000',.3);g.stroke();
 el(-236,20,44,66,skd);el(236,20,44,66,skd);rr(-230,-260,460,560,205,sk);
 g.save();rr(-230,-260,460,560,205);g.clip();g.fillStyle=skd;g.globalAlpha=.45;g.fillRect(-240,-300,95,700);g.globalAlpha=1;mycel(-190,-160,560,o.my||0,C.ord,9,31,9,5);mycel(210,230,380,(o.my||0)*1.2-.2,C.ord,8,33);g.restore();
 const bl=o.blink??((t%2.9)<.12?1:0),op=(o.open??1)*(1-bl);for(const d of[-1,1]){el(d*98,-10,64,Math.max(4,46*op),'#fff');if(op>.2){g.save();el(d*98,-10,64,46*op);g.clip();const px=d*98+(o.lx||0)*22,py=-10+(o.ly||0)*16;el(px,py,30,30,inf>.5?'#ff7a1f':'#6b3d1f');el(px,py,15*(o.pup||1),15*(o.pup||1),'#0a0504');el(px+10,py-11,8,8,'#fff');g.restore()}if(inf>.5)glow(d*98,-10,150,C.or,.8);
  ln([d*150,-88+(o.brow||0)*18,d*48,-88-(o.brow||0)*20],24,hr)}
 if(!o.mask){ln([0,10,-20,88,14,94],11,skd);const m=o.mouth||0;el(0,172,62-m*8,7+m*48,'#4b1a18');if(m>.4)rr(-36,172-m*44,72,16,6,'#fff')}
 g.beginPath();g.moveTo(-248,10);g.bezierCurveTo(-300,-330,-120,-390,30,-370);g.bezierCurveTo(260,-370,280,-160,248,10);g.bezierCurveTo(232,-80,215,-150,150,-185);g.bezierCurveTo(60,-150,-80,-150,-150,-200);g.bezierCurveTo(-215,-140,-232,-80,-248,10);g.fillStyle=hr;g.fill();
 if(o.mask){ln([-235,60,-120,130],26,'#262e30');ln([235,60,120,130],26,'#262e30');g.beginPath();g.moveTo(0,28);g.bezierCurveTo(90,40,165,110,160,220);g.bezierCurveTo(130,320,-130,320,-160,220);g.bezierCurveTo(-165,110,-90,40,0,28);g.fillStyle='#39454a';g.fill();for(const d of[-1,1]){el(d*128,215,74,74,'#222a2d');el(d*128,215,56,56,'#5e6d72');for(let i=-2;i<3;i++)ln([d*128-30,215+i*18,d*128+30,215+i*18],6,'#2b3437')}el(0,170,34,34,'#222a2d')}
 if(o.st)for(const[k,yy,a,l]of[[-20,-350,-1.65,1],[90,-340,-1.2,.75],[-130,-310,-2.1,.8],[170,-290,-.8,.55]])stalk(k,yy,a,330*l,o.st,62*(.5+l*.5),t,l*4)})}
// ---------- FUNGO (vilão) e GLÓBULO BRANCO
function fungo(x,y,s,t,o={}){at(x,y,s,(o.r||0)+wob(t,x*.01)*.06,()=>{const c=o.c||C.or,d=mix(c,'#000000',.35);for(let i=0;i<11;i++){const a=i/11*TAU+t*.25,l=132+wob(t*2,i)*16;ln([Math.cos(a)*70,Math.sin(a)*70,Math.cos(a+.12)*l,Math.sin(a+.12)*l],20,d);el(Math.cos(a+.12)*l,Math.sin(a+.12)*l,17,17,mix(c,'#ffffff',.35))}
 el(0,0,102,98,d);el(-4,-6,94,89,c);el(-32,-42,30,18,mix(c,'#ffffff',.4),-.5);
 const sad=o.sad||0;for(const k of[-1,1]){el(k*36,-8,24,27,'#fff');el(k*36+(o.lx||0)*9,-4,11,13,'#1a0805');ln([k*64,lerp(-46,-28,sad),k*14,lerp(-26,-48,sad)],13,'#3a1206')}
 g.beginPath();if(sad)g.arc(0,62,24,Math.PI*1.15,Math.PI*1.85);else g.arc(0,26,32,.15*Math.PI,.85*Math.PI);g.lineWidth=11;g.strokeStyle='#3a1206';g.stroke();if(!sad)for(const k of[-1,1])poly([k*22-7,46,k*22+7,46,k*20,64],'#fff')})}
function globulo(x,y,s,t,o={}){at(x,y,s,0,()=>{for(const[k,c]of[[1.07,'#8fb7c9'],[1,'#e9f5f8']]){g.beginPath();for(let i=0;i<=60;i++){const a=i/60*TAU,r=(150+Math.sin(a*5+t*3)*9+Math.sin(a*3-t*2)*12)*k;g[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}g.fillStyle=c;g.fill()}el(-50,60,42,32,'#b9a7d8');el(18,82,40,30,'#b9a7d8');el(66,48,30,28,'#b9a7d8');const lx=(o.lx||0)*12;for(const k of[-1,1]){el(k*46,-38,28,31,'#fff');g.lineWidth=5;g.strokeStyle='#33505e';g.stroke();el(k*46+lx,-34,13,15,'#14252d');ln([k*80,-90,k*18,-68],14,'#33505e')}const m=o.m||0;el(0,16,30,6+m*30,'#33505e')})}
// ---------- cenários
function forest(t,o={}){grad(o.a||'#16352c',o.b||'#0d211c',o.c||'#060f0d');glow(o.lx||760,330,700,o.l||'#7fd6a0',.32);for(let L=0;L<3;L++){const c=['#123028','#0c221d','#071512'][L],v=[12,26,50][L]*(o.v??1);for(let i=0;i<8;i++){const x=((i*230+rnd(i+L*20)*120-t*v)%1840+1840)%1840-380,w=30+L*26+rnd(i*3+L)*22;poly([x,-200,x+w,-200,x+w*1.35,2100,x-w*.35,2100],c);if(L<2)for(let k=0;k<3;k++)el(x+w/2+(rnd(i+k*7)-.5)*330,-40+k*90+L*30,210,120,c)}}}
function leaf(x,y,l,w,a,c,c2){at(x,y,1,a,()=>{g.beginPath();g.moveTo(0,0);g.bezierCurveTo(l*.25,-w,l*.75,-w*.8,l,0);g.bezierCurveTo(l*.75,w*.8,l*.25,w,0,0);g.fillStyle=c;g.fill();ln([0,0,l*.95,0],7,c2);for(let i=1;i<6;i++)for(const d of[-1,1])ln([l*i/6.5,0,l*i/6.5+l*.09,d*w*.5],4,c2)})}
function city(t,o={}){const ru=o.ruin||0;for(let L=0;L<3;L++){const c=(o.c||['#33505a','#243b44','#172a31'])[L];for(let i=0;i<9;i++){const w=150+rnd(i+L*11)*90,h=(780-L*170)*(.55+.6*rnd(i*3+L*5)),x=((i*205+L*70-t*(o.v||0)*(L+1)*.4)%1845+1845)%1845-380,y=(o.y||1250)-h;if(ru){const k=rnd(i+L*4);poly([x,y+90*k,x+w*.3,y,x+w*.45,y+70,x+w*.7,y+20+60*k,x+w,y+130*(1-k),x+w,2000,x,2000],c)}else{g.fillStyle=c;g.fillRect(x,y,w,2000)}
  for(let r=0;r<h/62-1;r++)for(let k=0;k<Math.floor(w/44);k++){const q=rnd(i*31+r*7+k*3+L*99);if(q>(ru?.55:.35)){g.fillStyle=ru?'#00000055':(q>.62?'#ffd98a':'#0000003a');g.globalAlpha=ru?1:.75-.15*L;g.fillRect(x+14+k*44,y+(ru?140:30)+r*62,24,34)}}g.globalAlpha=1;
  if(ru){for(let k=0;k<4;k++){const vx=x+w*(k+.5)/4,vl=(120+rnd(i*5+k+L)*330)*(o.gv??1);ln([vx,y+80,vx+wob(t*.5,k+i)*10,y+80+vl*.5,vx-8,y+80+vl],10,'#3f7a3c');for(let z=0;z<vl/36;z++)el(vx+(z%2?16:-16),y+90+z*36,17,11,z%3?'#4f9447':'#3a6e37',z%2?.5:-.5)}}}}}
function tag(s,t,a,c=C.red){const k=pop(t,a);if(!k)return;g.save();g.translate(W/2,280);g.rotate(-.025);g.font='400 118px Anton';const w=g.measureText(s).width+90,f=Math.min(1,880/w);g.scale(k*f,k*f);rr(-w/2+9,-82+11,w,170,18,'#00000088');rr(-w/2,-82,w,170,18,c);txt(s,0,6,118,'#fff');g.restore()}

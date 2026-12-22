const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
GlobalFonts.registerFromPath(__dirname+'/../dl/fonts/Lilita.ttf','Lilita');
const W=1080,H=1920,G=1230,PI=Math.PI,TAU=PI*2;
const cv=createCanvas(W,H),c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t;
const pr=(t,a,d)=>cl((t-a)/d), ease=x=>x*x*(3-2*x), out=x=>1-Math.pow(1-x,3);
const back=x=>x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,t)=>{a=hex(a);b=hex(b);return '#'+a.map((v,i)=>Math.round(lerp(v,b[i],t)).toString(16).padStart(2,'0')).join('')};
const LINE='#2b1b2e';
function at(x,y,s,f,r=0){c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else c.scale(s,s);f();c.restore()}
function al(a,f){if(a<=0)return;c.save();c.globalAlpha*=cl(a);f();c.restore()}
function cap(x1,y1,r1,x2,y2,r2){const a=Math.atan2(y2-y1,x2-x1),d=Math.hypot(x2-x1,y2-y1)||.01,k=Math.acos(cl((r1-r2)/d,-1,1));
 c.moveTo(x1+r1*Math.cos(a+k),y1+r1*Math.sin(a+k));c.arc(x1,y1,r1,a+k,a-k+TAU);c.arc(x2,y2,r2,a-k,a+k);c.closePath()}
function circ(x,y,r,f){c.beginPath();c.arc(x,y,Math.max(0,r),0,TAU);c.fillStyle=f;c.fill()}
function ell(x,y,a,b,f,r=0){c.beginPath();c.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,0,TAU);c.fillStyle=f;c.fill()}
function poly(p,f,st,lw){c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();if(f){c.fillStyle=f;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=lw;c.lineJoin='round';c.stroke()}}
function ln(p,st,lw){c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.strokeStyle=st;c.lineWidth=lw;c.lineCap=c.lineJoin='round';c.stroke()}
function rr(x,y,w,h,r,f,st,lw){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}}
function grad(a,b,y0=0,y1=H,m){const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);if(m)g.addColorStop(.5,m);g.addColorStop(1,b);return g}
function bg(a,b,y0=0,y1=G,m){c.fillStyle=grad(a,b,y0,y1,m);c.fillRect(-200,-200,W+400,H+400)}
function glow(x,y,r,col,a=1){const g=c.createRadialGradient(x,y,0,x,y,r);const h=hex(col).join(',');g.addColorStop(0,`rgba(${h},${a})`);g.addColorStop(1,`rgba(${h},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
function txt(s,x,y,sz,f,o={}){c.font=`${sz}px Lilita`;c.textAlign=o.a||'center';c.textBaseline='middle';if(o.st!==null){c.lineJoin='round';c.strokeStyle=o.st||LINE;c.lineWidth=o.lw||sz*.2;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
// two-pass outlined group
function parts(P,lw=9){c.lineJoin='round';c.lineCap='round';for(const p of P)if(!p.n){c.beginPath();p.p();c.strokeStyle=p.l||LINE;c.lineWidth=lw*2;c.stroke()}
 for(const p of P){c.beginPath();p.p();c.fillStyle=p.f;c.fill()}}
function hills(y,amp,f,off,seed,fr=.004){c.beginPath();c.moveTo(-200,H+200);for(let x=-200;x<=W+200;x+=20){const u=x+off;c.lineTo(x,y-amp*(.5*Math.sin(u*fr+seed)+.3*Math.sin(u*fr*2.3+seed*2)+.2*Math.sin(u*fr*5+seed)))}c.lineTo(W+200,H+200);c.closePath();c.fillStyle=f;c.fill()}
function peaks(y,h,f,snow,off,seed,w=330){for(let i=-1;i<6;i++){const x=i*w*.75-((off)%(w*.75)),hh=h*(.6+.5*rnd(seed+i));poly([[x-w*.7,y+10],[x,y-hh],[x+w*.7,y+10]],f);if(snow)poly([[x,y-hh],[x-w*.2,y-hh*.715],[x-w*.08,y-hh*.75],[x+w*.02,y-hh*.66],[x+w*.1,y-hh*.76],[x+w*.2,y-hh*.715]],snow)}}
function stars(t,n=70,maxy=900){for(let i=0;i<n;i++)al(.4+.6*Math.abs(Math.sin(t*1.5+i)),()=>circ(rnd(i)*W,rnd(i+99)*maxy,1.5+rnd(i+7)*3,'#fff'))}
function snow(t,n=90){for(let i=0;i<n;i++){const v=120+rnd(i)*200;al(.75,()=>circ((rnd(i+50)*1300+Math.sin(t+i)*50-t*70+5000)%1200-60,(rnd(i+9)*H+t*v)%H,3+rnd(i+3)*6,'#fff'))}}
function heart(x,y,s,f='#ff4d6d'){at(x,y,s,()=>{c.beginPath();c.moveTo(0,30);c.bezierCurveTo(-50,-5,-28,-42,0,-16);c.bezierCurveTo(28,-42,50,-5,0,30);c.closePath();c.strokeStyle=LINE;c.lineWidth=9;c.lineJoin='round';c.stroke();c.fillStyle=f;c.fill()})}
function hearts(x,y,t,n=5){for(let i=0;i<n;i++){const k=((t*.6+i/n)%1);al(1-k,()=>heart(x+Math.sin(k*6+i*2)*45+(i-n/2)*22,y-k*230,.5+.6*Math.sin(k*PI)))}}
function meat(x,y,s,r=0){at(x,y,s,()=>{parts([{p:()=>cap(20,0,9,95,0,9),f:'#fff3dc'},{p:()=>{c.moveTo(118,-12);c.arc(102,-12,15,0,TAU)},f:'#fff3dc'},{p:()=>{c.moveTo(118,12);c.arc(102,12,15,0,TAU)},f:'#fff3dc'},{p:()=>c.ellipse(-15,0,62,46,0,0,TAU),f:'#c4472f'}],7);ell(-28,-14,24,11,'#e77a5c',-.4)},r)}
function bone(x,y,s,r=0,f='#fff3dc'){at(x,y,s,()=>parts([{p:()=>cap(-45,0,10,45,0,10),f},...[[-52,-11],[-52,11],[52,-11],[52,11]].map(([a,b])=>({p:()=>{c.moveTo(a+15,b);c.arc(a,b,15,0,TAU)},f}))],6),r)}
function fire(x,y,s,t){glow(x,y-60*s,520*s,'#ff9a2e',.38+.05*Math.sin(t*13));at(x,y,s,()=>{ln([[-75,0],[70,-28]],LINE,42);ln([[-70,-28],[75,0]],LINE,42);ln([[-75,0],[70,-28]],'#7a4a2b',26);ln([[-70,-28],[75,0]],'#935a34',26);
 [['#ff5a1f',1],['#ffa51f',.7],['#ffe45c',.4]].forEach(([f,k],j)=>{const h=215*k*(1+.12*Math.sin(t*11+j)),w=72*k,q=Math.sin(t*9+j*2)*16;c.beginPath();c.moveTo(-w,-30);c.bezierCurveTo(-w*1.4,-h*.5,-w*.2+q,-h*.55,q,-h);c.bezierCurveTo(w*.3+q,-h*.6,w*1.4,-h*.5,w,-30);c.quadraticCurveTo(0,0,-w,-30);c.fillStyle=f;c.fill()});
 for(let i=0;i<8;i++){const k=(t*.7+rnd(i))%1;al(1-k,()=>circ((rnd(i+4)-.5)*130+Math.sin(t*3+i)*20,-80-k*330,5,'#ffd25c'))}})}
function rays(x,y,col,t,n=14){c.save();c.translate(x,y);c.rotate(t*.15);for(let i=0;i<n;i++){c.rotate(TAU/n);poly([[0,0],[-150,-1900],[150,-1900]],col)}c.restore()}
function tag(s,x,y,t,t0,o={}){const k=back(pr(t,t0,.35));if(k<=0)return;const sz=o.sz||78;at(x,y,k,()=>{c.font=`${sz}px Lilita`;const w=c.measureText(s).width+sz*.9;rr(-w/2,-sz*.72+9,w,sz*1.44,sz*.4,LINE);rr(-w/2,-sz*.72,w,sz*1.44,sz*.4,o.bg||'#ffd23f',LINE,8);txt(s,0,3,sz,o.f||LINE,{st:null})},o.r||0)}
function cross(x,y,s,k){if(k>0)at(x,y,s*back(k),()=>{for(const [w,f] of [[50,LINE],[30,'#ff3b3b']]){ln([[-60,-60],[60,60]],f,w);ln([[60,-60],[-60,60]],f,w)}})}
function check(x,y,s,k){if(k>0)at(x,y,s*back(k),()=>{for(const [w,f] of [[50,LINE],[30,'#3ddc6b']])ln([[-60,0],[-15,50],[70,-60]],f,w)})}
function arrow(x1,y1,x2,y2,k,f='#ffd23f'){if(k<=0)return;const a=Math.atan2(y2-y1,x2-x1),x=lerp(x1,x2,k),y=lerp(y1,y2,k);for(const [w,g] of [[32,LINE],[15,f]]){ln([[x1,y1],[x,y]],g,w);ln([[x-42*Math.cos(a-.6),y-42*Math.sin(a-.6)],[x,y],[x-42*Math.cos(a+.6),y-42*Math.sin(a+.6)]],g,w)}}
function helix(x,y,h,w,t,o={}){const n=o.n||16;c.save();c.translate(x,y);if(o.r)c.rotate(o.r);const cols=['#ff5d73','#ffd23f','#3ddc97','#4db8ff'];
 const pt=(i,p)=>[Math.sin(i/n*TAU*1.4+t*2+p)*w,(i/n-.5)*h];
 for(let i=0;i<=n;i++){const a=pt(i,0),b=pt(i,PI),hot=o.hot!==undefined&&Math.abs(i-o.hot)<1;const m=[(a[0]+b[0])/2,a[1]];ln([a,b],LINE,20);ln([a,m],hot?'#fff':cols[i%4],11);ln([m,b],hot?'#ff2e2e':cols[(i+2)%4],11)}
 for(const p of [0,PI])for(const [lw,f] of [[30,LINE],[17,p?'#7b6cff':'#4ad6ff']])ln([...Array(n*3+1)].map((_,i)=>pt(i/3,p)),f,lw);c.restore()}
// ---------- canino paramétrico (virado p/ direita)
const BR={
 wolf:{main:'#7d8799',belly:'#e4e7ee',back:'#4c5568',L:135,B:270,H:125,hd:64,sn:62,sh:46,ear:0,earS:62,tail:.12,bushy:1,nk:58},
 fox:{main:'#5d6780',belly:'#cfd6e4',back:'#3a4257',L:100,B:225,H:95,hd:54,sn:52,sh:32,ear:0,earS:78,tail:.25,bushy:1.5,nk:46,tip:'#ffffff'},
 cara:{main:'#d9964a',belly:'#f6dcae',back:'#c07d35',L:120,B:235,H:110,hd:62,sn:46,sh:42,ear:.75,earS:62,tail:.9,bushy:.35,nk:55},
 pug:{main:'#e8c690',belly:'#f3dcb3',back:'#d9b277',L:62,B:185,H:125,hd:72,sn:-16,sh:52,ear:.8,earS:42,tail:1.35,bushy:.3,nk:46,mask:'#3b2f33',tl:.6},
 dachs:{main:'#a4532a',belly:'#d98a4e',back:'#7f3d1d',L:40,B:370,H:98,hd:56,sn:64,sh:36,ear:1,earS:84,tail:.5,bushy:.15,nk:56},
 chi:{main:'#eabf83',belly:'#fff0d6',back:'#d6a463',L:78,B:140,H:74,hd:58,sn:20,sh:28,ear:.08,earS:82,tail:.95,bushy:.1,nk:46,tl:.65},
 dane:{main:'#5b6b86',belly:'#7f8fa9',back:'#44526b',L:225,B:330,H:145,hd:70,sn:72,sh:58,ear:.8,earS:66,tail:.3,bushy:.1,nk:112},
 dal:{main:'#f7f5f0',belly:'#ffffff',back:'#e8e4da',L:140,B:250,H:110,hd:60,sn:52,sh:42,ear:.95,earS:66,tail:.6,bushy:.1,nk:66,spots:'#2d2630'},
 husky:{main:'#4a5266',belly:'#ffffff',back:'#343b4d',L:115,B:235,H:120,hd:64,sn:44,sh:42,ear:0,earS:58,tail:1.1,bushy:1.1,nk:55,eyeC:'#59c8ff'},
 shep:{main:'#c98a45',belly:'#e8bd7f',back:'#2f2728',L:125,B:270,H:120,hd:62,sn:62,sh:42,ear:0,earS:72,tail:.1,bushy:.9,nk:62,saddle:1},
 corgi:{main:'#e79a43',belly:'#ffffff',back:'#cf7f2b',L:48,B:260,H:112,hd:62,sn:42,sh:36,ear:0,earS:72,tail:.9,bushy:.4,nk:56,tl:.35},
 bull:{main:'#f1e3cf',belly:'#ffffff',back:'#c98f5a',L:60,B:220,H:140,hd:82,sn:-6,sh:66,ear:.65,earS:38,tail:.9,bushy:.1,nk:36,tl:.3,saddle:1},
 poodle:{main:'#f2b8c6',belly:'#fbdde5',back:'#e79db0',L:130,B:200,H:100,hd:58,sn:50,sh:28,ear:1,earS:70,tail:.95,bushy:.1,nk:74,puff:1},
};
function morph(a,b,t){const o={};for(const k of new Set([...Object.keys(a),...Object.keys(b)])){const x=a[k],y=b[k];if(typeof x==='string'&&typeof y==='string')o[k]=mix(x,y,t);else if(typeof x==='number'||typeof y==='number'){const d={tl:1,saddle:0,puff:0}[k]??0;o[k]=lerp(x??d,y??d,t)}else o[k]=t<.5?x:y}return o}
function canine(b,x,y,s,o={}){const q={eye:'n',mouth:0,wag:0,tilt:0,hdn:0,sit:0,...b,...o};
 const {L,B,H:Hh,hd,sn,sh,ear,earS,tail,bushy,nk}=q;const lie=q.lie||0,Lg=L*(1-lie*.85);
 at(x,y,[s*(q.flip?-1:1),s],()=>{
  if(!q.noSh)ell(0,4,B*.68,17,'rgba(20,10,30,.25)');
  const bob=q.walk!==undefined?Math.abs(Math.sin(q.walk))*7:Math.sin((q.br||0)*3)*2.5;
  const by=-(Lg+Hh*.4)-bob,rx=-B/2+Hh*.42,fx=B/2-Hh*.48,ry=by+q.sit*Lg*.62;
  const hx=B/2+hd*.35+q.hdn*45,hy=by-nk-Hh*.25+q.hdn*(nk+Hh*.95+Lg*.35);
  const ca=Math.cos(q.tilt),sa=Math.sin(q.tilt),R=(px,py)=>[hx+px*ca-py*sa,hy+px*sa+py*ca];
  const P=[],add=(p,f,n)=>P.push({p,f,n});
  const leg=(lx,top,ph,f,rear)=>{let sw=0,li=0;if(q.walk!==undefined){sw=Math.sin(q.walk+ph)*Lg*.42;li=Math.max(0,Math.cos(q.walk+ph))*Lg*.24}
   if(rear&&q.sit){sw=q.sit*Hh*.35;}
   const kx=lx+sw*.45+(rear?-1:1)*Lg*.06,ky=lerp(top,0,.52);
   add(()=>cap(lx,top,Hh*(rear?.3:.23),kx,ky-li*.4,Hh*.135),f);add(()=>cap(kx,ky-li*.4,Hh*.135,lx+sw,-Hh*.09-li,Hh*.1),f);add(()=>cap(lx+sw,-Hh*.09-li,Hh*.1,lx+sw+Hh*.14,-Hh*.08-li,Hh*.085),f)};
  leg(rx+18,ry+Hh*.05,PI*.9,q.back,1);leg(fx-8,by+Hh*.1,0,q.back,0);
  // cauda
  {let a=lerp(2.35,4.1,cl(tail)),px=-B/2+8,py=ry-Hh*.18;const n=7,len=(q.tl||1)*(105+Hh*.35)/n,cu=lerp(-.05,.42,cl(tail))*(tail>1?1.45:1);a+=q.wag*.42;
   for(let i=0;i<n;i++){const r0=(8+bushy*20*Math.sin((i+.6)/n*PI)),r1=(7+bushy*20*Math.sin((i+1.6)/(n+1)*PI));const nx=px+Math.cos(a)*len,ny=py+Math.sin(a)*len;const X=[px,py,r0+3,nx,ny,r1+2];add(()=>cap(...X),q.tip&&i>4?q.tip:q.main);px=nx;py=ny;a+=cu*.55+q.wag*.06}
   if(q.puff>.5){const X=[px,py];add(()=>{c.moveTo(X[0]+34,X[1]);c.arc(...X,34,0,TAU)},q.belly)}}
  add(()=>cap(rx,ry,Hh*.42,fx,by,Hh*.5),q.main);
  add(()=>cap(fx+Hh*.05,by-Hh*.08,Hh*.4,hx-hd*.15,hy+hd*.1,hd*.72),q.main);
  const inner=P.length;
  // orelha de trás
  const Ear=(ox,f)=>{const ang=lerp(-1.75,-4.05,ear),bx=-hd*.38+ox,byy=-hd*.62+ear*hd*.1,w=hd*.42,tx=bx+Math.cos(ang)*earS*(1),ty=byy+Math.sin(ang)*earS;const pxn=Math.cos(ang+PI/2)*w,pyn=Math.sin(ang+PI/2)*w,bul=lerp(.5,1.25,ear);
   add(()=>{const a=R(bx+pxn,byy+pyn),b2=R(bx-pxn,byy-pyn),tp=R(tx,ty),c1=R(lerp(bx,tx,.6)+pxn*bul,lerp(byy,ty,.6)+pyn*bul),c2=R(lerp(bx,tx,.6)-pxn*bul,lerp(byy,ty,.6)-pyn*bul);c.moveTo(...a);c.quadraticCurveTo(...c1,...tp);c.quadraticCurveTo(...c2,...b2);c.closePath()},f)};
  Ear(hd*.55,q.mask||q.back);
  const sx=hd*.35,sy=hd*.28,ex=hd*.62+Math.max(sn,-20),ja=q.mouth*.5;
  const jl=ex-sx,J=[sx+Math.cos(ja)*jl*.88,sy+sh*.32+Math.sin(ja)*jl*.88+q.mouth*6];
  if(q.mouth>.05){add(()=>cap(...R(sx,sy+sh*.3),sh*.36,...R(...J),sh*.22),q.belly);}
  add(()=>{c.moveTo(hx+hd,hy);c.arc(hx,hy,hd,0,TAU)},q.main);
  add(()=>cap(...R(sx,sy),sh*.62,...R(ex,sy+hd*.04),sh*.42),q.mask||q.belly);
  leg(rx-6,ry+Hh*.05,0,q.main,1);leg(fx+12,by+Hh*.1,PI*.9,q.main,0);
  parts(P,q.lw||9);
  // detalhes
  c.save();c.beginPath();cap(rx,ry,Hh*.42,fx,by,Hh*.5);c.clip();
  if(q.back&&!q.puff){ell((rx+fx)/2,Math.min(ry,by)-Hh*.42,B*(.42+.1*(q.saddle||0)),Hh*(.28+.3*(q.saddle||0)),q.back)}
  ell(0,by+Hh*.52,B*.42,Hh*.2,q.belly);
  if(q.spots)al(q.spotA??1,()=>{for(let i=0;i<9;i++)ell(lerp(-B*.45,B*.42,rnd(i+2)),by+(rnd(i+31)-.5)*Hh*.8,9+rnd(i)*13,8+rnd(i+5)*10,q.spots,i)});
  c.restore();
  if(!q.mask)ell(fx+Hh*.3,by-Hh*.02,Hh*.2,Hh*.34,q.belly,-.3);
  if(q.puff>.5){for(const [a,b2,r] of [[hx-hd*.3,hy-hd*.9,46],[fx,by-20,64],[rx-6,-20,26],[fx+12,-20,26]]){circ(a,b2,r+7,LINE);circ(a,b2,r,q.belly)}}
  P.length=0;Ear(0,q.earC||mix(q.back,q.main,ear>.5?.15:.5));parts(P,6);
  if(q.mouth>.05){c.beginPath();c.moveTo(...R(sx+sh*.2,sy+sh*.3));c.lineTo(...R(ex-4,sy+sh*.34));c.lineTo(...R(J[0],J[1]-sh*.12));c.closePath();c.fillStyle='#8c1d33';c.fill();
   if(q.eye==='angry'||q.teeth)for(let i=0;i<4;i++){const u=lerp(.45,.92,i/3);poly([R(lerp(sx,ex,u)-7,sy+sh*.3),R(lerp(sx,ex,u)+7,sy+sh*.3),R(lerp(sx,ex,u),sy+sh*.3+17)],'#fff')}
   else ell(...R(lerp(sx,J[0],.7),lerp(sy+sh*.32,J[1],.62)),sh*.34,sh*.15,'#ff7d92',ja)}
  else ln([R(sx+hd*.12,sy+sh*.38),R(lerp(sx,ex,.6),sy+sh*.44),R(ex,sy+sh*.2)],LINE,5);
  ell(...R(ex+sh*.24,sy-sh*.2),sh*.27,sh*.22,'#1d1420',.2);circ(...R(ex+sh*.18,sy-sh*.28),sh*.07,'#fff');
  const E=R(hd*.3,-hd*.18),er=hd*.2;
  if(q.eye==='happy'||q.eye==='closed'){c.beginPath();c.arc(E[0],E[1]+(q.eye==='happy'?6:-6),er,q.eye==='happy'?PI*1.1:.1*PI,q.eye==='happy'?PI*1.9:.9*PI);c.strokeStyle=q.mask?'#fff':LINE;c.lineWidth=7;c.lineCap='round';c.stroke()}
  else{circ(...E,er+4,LINE);circ(...E,er,q.eye==='angry'?'#ffe14d':q.eyeC||'#fff');circ(E[0]+er*.25,E[1],er*.6,'#1a1016');circ(E[0]+er*.4,E[1]-er*.3,er*.22,'#fff');
   if(q.eye==='angry')ln([R(hd*.02,-hd*.52),R(hd*.62,-hd*.24)],LINE,11);else if(q.eye==='sad')ln([R(hd*.02,-hd*.42),R(hd*.5,-hd*.6)],LINE,7)}
  if(q.collar){c.save();c.lineCap='butt';ln([[hx-hd*.95,hy+hd*.62],[hx+hd*.1,hy+hd*1.12]],LINE,30);ln([[hx-hd*.92,hy+hd*.64],[hx+hd*.07,hy+hd*1.1]],q.collar,18);c.restore();circ(hx-hd*.15,hy+hd*1.2,15,LINE);circ(hx-hd*.15,hy+hd*1.2,10,'#ffd23f')}
 })}
function human(x,y,s,o={}){const q={skin:'#c98a5e',hair:'#3a2418',cloth:'#9a6236',pants:null,a1:1.2,a2:.9,b1:1.9,b2:1.6,eye:'n',...o};
 at(x,y,[s*(q.flip?-1:1),s],()=>{ell(0,4,85,15,'rgba(20,10,30,.25)');const P=[],add=(p,f)=>P.push({p,f});const w=q.walk!==undefined?Math.sin(q.walk)*42:0,dy=q.kneel?95:0;
  const sh=[0,-345+dy],arm=(a,b,f,col)=>{const e=[sh[0]+Math.cos(a)*78,sh[1]+15+Math.sin(a)*78],h=[e[0]+Math.cos(b)*76,e[1]+Math.sin(b)*76];add(()=>cap(sh[0],sh[1]+15,24,...e,19),col);add(()=>cap(...e,17,...h,14),f);add(()=>{c.moveTo(h[0]+18,h[1]);c.arc(...h,18,0,TAU)},q.glove||q.skin);return h};
  const pc=q.pants||q.skin,h2=arm(q.b1,q.b2,q.sleeve||mix(q.skin,'#000000',.12),q.cloth);
  if(q.kneel){add(()=>cap(-22,-110,26,55,-75,20),pc);add(()=>cap(55,-75,20,48,-14,16),pc);add(()=>cap(-22,-100,26,-40,-20,20),pc);add(()=>cap(-40,-20,19,-105,-15,15),pc)}
  else{add(()=>cap(-22,-170,26,-22-w,-16,17),pc);add(()=>cap(-22-w,-14,16,2-w,-12,13),q.shoe||pc);add(()=>cap(22,-170,26,22+w,-16,17),pc);add(()=>cap(22+w,-14,16,48+w,-12,13),q.shoe||pc)}
  add(()=>{c.moveTo(-52,-330+dy);c.quadraticCurveTo(0,-385+dy,52,-330+dy);c.lineTo(66,-(q.long?90:145)+dy*(.55));c.lineTo(-66,-(q.long?90:145)+dy*.55);c.closePath()},q.cloth);
  const hy=-435+dy;add(()=>cap(0,-350+dy,20,4,hy,22),q.skin);
  if(!q.bald)add(()=>{c.moveTo(-10+66,hy-12);c.arc(-10,hy-12,q.hairS||66,0,TAU)},q.hair);if(q.female)add(()=>cap(-34,hy,36,-44,hy+92,26),q.hair);
  add(()=>{c.moveTo(66,hy);c.arc(6,hy,58,0,TAU)},q.skin);
  const h1a=[q.a1,q.a2];
  parts(P,8);
  if(!q.coat&&!q.plain)for(let i=0;i<7;i++)ell(-42+i*14,-235+dy*.85+(rnd(i)-.5)*120,8,11,mix(q.cloth,'#000000',.25),i);
  if(q.coat){poly([[-5,-350+dy],[30,-350+dy],[16,-250+dy]],'#fff');poly([[10,-335+dy],[22,-335+dy],[26,-275+dy],[16,-262+dy],[8,-275+dy]],q.tie||'#e0455a');ln([[16,-250+dy],[18,-110]],mix(q.cloth,'#000000',.25),5)}
  c.save();c.beginPath();c.arc(6,hy,58,0,TAU);c.clip();if(!q.bald){c.beginPath();c.ellipse(-12,hy-46,70,34,-.25,0,TAU);c.fillStyle=q.hair;c.fill()}if(q.beard){c.beginPath();c.ellipse(16,hy+46,58,36,0,0,TAU);c.fillStyle=q.beard;c.fill()}c.restore();
  circ(-40,hy+6,13,LINE);circ(-40,hy+6,9,q.skin);
  cap0(34,hy+12,q.skin);
  if(q.eye==='happy')for(const X of [16,46]){c.beginPath();c.arc(X,hy-2,9,PI*1.1,PI*1.9);c.strokeStyle=LINE;c.lineWidth=6;c.stroke()}else for(const X of [16,46]){circ(X,hy-6,9,'#fff');circ(X+2,hy-6,6,LINE)}
  if(q.eye==='angry')ln([[4,hy-28],[28,hy-18],[34,hy-18],[58,hy-28]],LINE,7);
  if(q.glasses)for(const X of [14,50]){c.beginPath();c.arc(X,hy-6,17,0,TAU);c.strokeStyle='#1d1420';c.lineWidth=5;c.stroke()}
  const mo=q.talk?Math.abs(Math.sin(q.talk*14))*11:0;if(mo>2)ell(32,hy+32,13,mo,'#8c1d33');else{c.beginPath();c.arc(32,hy+(q.eye==='angry'?42:24),12,q.eye==='angry'?PI*1.15:.15*PI,q.eye==='angry'?PI*1.85:.85*PI);c.strokeStyle=LINE;c.lineWidth=5;c.stroke()}
  if(q.hat==='top'){rr(-46,hy-150,92,100,8,'#241c2b',LINE,6);rr(-74,hy-62,148,20,10,'#241c2b',LINE,6);c.fillStyle='#c03a4c';c.fillRect(-44,hy-78,88,15)}
  if(q.hat==='ush'){rr(-62,hy-88,136,56,24,'#6b4a35',LINE,7);rr(-66,hy-54,40,78,18,'#7d5840',LINE,6)}
  P.length=0;const h1=arm(h1a[0],h1a[1],q.sleeve||q.skin,q.cloth);const hold=()=>{if(q.hold)at(h1[0],h1[1],1,q.hold)};if(q.holdBack)hold();parts(P,8);if(!q.holdBack)hold();
 })}
function cap0(x,y,f){c.beginPath();c.arc(x+2,y,11,-PI*.6,PI*.5);c.strokeStyle=mix(f,'#000000',.45);c.lineWidth=5;c.lineCap='round';c.stroke()}
const spear=()=>{ln([[-15,150],[10,-210]],LINE,24);ln([[-15,150],[10,-210]],'#8a5a34',11);poly([[-12,-205],[14,-290],[36,-203]],'#b9c2cf',LINE,7)};
function face(x,y,s,o={}){const q={main:'#e8c690',mask:'#3b2f33',flat:1,ear:'#4a3b3f',br:0,eye:1,...o};at(x,y,s,()=>{
  for(const d of [-1,1])at(d*150,-120,[d,1],()=>{poly([[-40,-50],[60,-40],[95,90],[40,110],[-20,40]],q.ear,LINE,16);poly([[-40,-50],[60,-40],[95,90],[40,110],[-20,40]],q.ear)});
  ell(0,0,218,206,LINE);ell(0,0,204,192,q.main);
  if(q.flat)for(const [yy,w] of [[-112,70],[-86,95]]){c.beginPath();c.moveTo(-w,yy+16);c.quadraticCurveTo(0,yy-22,w,yy+16);c.strokeStyle=mix(q.main,'#000000',.3);c.lineWidth=11;c.lineCap='round';c.stroke()}
  ell(0,72,130,q.flat?98:112,q.mask);
  for(const d of [-1,1]){if(q.eye){circ(d*92,-14,50,LINE);circ(d*92,-14,42,q.flat?'#4a2c1b':'#5a351c');circ(d*92,-14,25,'#140c10');circ(d*92+13,-30,13,'#fff');circ(d*92-12,2,6,'#fff')}else{c.beginPath();c.arc(d*92,0,38,PI*1.1,PI*1.9);c.strokeStyle=LINE;c.lineWidth=14;c.lineCap='round';c.stroke()}}
  const ny=q.flat?14:38;ell(0,ny,46,30,'#120b10');for(const d of [-1,1])ell(d*19,ny+4,q.flat?4:10,q.flat?9:11,'#4a3a44',d*.4);
  c.beginPath();c.moveTo(0,ny+30);c.lineTo(0,ny+48);c.moveTo(-70,ny+66);c.quadraticCurveTo(-30,ny+88,0,ny+48);c.quadraticCurveTo(30,ny+88,70,ny+66);c.strokeStyle=q.flat?'#8d7a80':LINE;c.lineWidth=9;c.lineCap='round';c.stroke();
  const o2=q.br;if(o2>.05){ell(0,ny+84,34,8+30*o2,'#8c1d33');ell(0,ny+96+22*o2,27,14+30*o2,'#ff7d92')}})}
module.exports={cv,c,W,H,G,PI,TAU,cl,lerp,pr,ease,out,back,rnd,mix,LINE,at,al,cap,circ,ell,poly,ln,rr,grad,bg,glow,txt,parts,hills,peaks,stars,snow,heart,hearts,meat,bone,fire,rays,tag,cross,check,arrow,helix,BR,morph,canine,human,spear,face};

const W=1080,H=1920,cv=document.getElementById('c'),main=cv.getContext('2d');
let c=main;const layer=document.createElement('canvas');layer.width=W;layer.height=H;const lc=layer.getContext('2d');
const RED='#d23537',DRED='#a81f26',INK='#141114',GR='#d3d1d6',BLUE='#2f3fd0',GOLD='#f0a63a';
const TAU=Math.PI*2,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,u)=>a+(b-a)*u,pr=(t,a,b)=>cl((t-a)/(b-a));
const E={l:u=>u,o:u=>1-(1-u)**3,i:u=>u*u*u,io:u=>u<.5?4*u*u*u:1-(2-2*u)**3/2,b:u=>1+2.7*(u-1)**3+1.7*(u-1)**2};
const rnd=n=>{const s=Math.sin(n*127.1+3.7)*43758.5453;return s-Math.floor(s)};
let EV,IMG;
// ---------- desenho base
function tube(p0,p1,p2,r0,r1,o={}){ // membro mole: curva + círculos
  const n=34,P=[];for(let i=0;i<=n;i++){const u=i/n,v=1-u;P.push([v*v*p0[0]+2*u*v*p1[0]+u*u*p2[0],v*v*p0[1]+2*u*v*p1[1]+u*u*p2[1],lerp(r0,r1,u)])}
  const dot=(a,r,x=0,y=0)=>{c.beginPath();c.arc(a[0]+x,a[1]+y,Math.max(r,0),0,TAU);c.fill()};
  const m=o.to?Math.round(n*o.to):n;
  if(!o.fillOnly){c.fillStyle=INK;for(let i=o.closed?0:Math.min(9,n);i<=m;i++)dot(P[i],P[i][2]+3)}
  if(o.outOnly)return;
  c.fillStyle=o.shade||GR;for(let i=0;i<=m;i++)dot(P[i],P[i][2]);
  c.fillStyle=o.fill||'#fff';for(let i=0;i<=m;i++)dot(P[i],P[i][2]*.86,-P[i][2]*.1,-P[i][2]*.1);
}
function shape(f,fill='#fff',sh=GR,ox=-7,oy=-6,lw=3){const p=new Path2D();f(p);c.save();c.lineWidth=lw*2;c.lineJoin='round';c.strokeStyle=INK;c.stroke(p);c.fillStyle=sh;c.fill(p);c.clip(p);c.translate(ox,oy);c.fillStyle=fill;c.fill(p);c.restore()}
function line(pts,w=3,col=INK){c.beginPath();c.strokeStyle=col;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.moveTo(...pts[0]);if(pts.length==3)c.quadraticCurveTo(...pts[1],...pts[2]);else for(const p of pts.slice(1))c.lineTo(...p);c.stroke()}
function ik(a,b,L,bend){const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,h=Math.sqrt(Math.max(0,L*L/4-d*d/4))*1.45*bend;return[(a[0]+b[0])/2-dy/d*h,(a[1]+b[1])/2+dx/d*h]}
const rot=(x,y,a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)];
function eyeX(x,y,s,col){line([[x-s,y-s],[x+s,y+s]],4,col);line([[x+s,y-s],[x-s,y+s]],4,col)}
// cabeças: coordenadas tiradas do desenho original
function headRabbit(ex){c.save();c.translate(-245,-290);
  shape(p=>{p.moveTo(206,312);p.quadraticCurveTo(198,285,197,240);p.lineTo(184,80);p.bezierCurveTo(182,42,207,40,212,66);p.lineTo(229,138);p.lineTo(257,135);p.lineTo(248,66);p.bezierCurveTo(247,38,272,36,276,62);p.bezierCurveTo(286,110,296,170,297,226);p.bezierCurveTo(298,250,284,262,281,262);p.quadraticCurveTo(280,285,290,312);p.closePath()});
  c.fillStyle='rgba(255,255,255,1)';c.fillRect(212,300,70,20);
  line([[283,261],[262,266],[236,260]],2.5);
  const A=[239,217],B=[286,212],r='#e0141c';
  if(ex=='x'){eyeX(...A,7,r);eyeX(...B,6,r)}
  else for(const[i,q]of[A,B].entries()){c.fillStyle=r;c.beginPath();c.ellipse(q[0],q[1],ex=='o'?6:4.2,ex=='o'?8:5.5,0,0,TAU);c.fill();if(ex=='o'){c.fillStyle='#fff';c.beginPath();c.arc(q[0],q[1],2.4,0,TAU);c.fill()}
    if(ex=='a')i?line([[q[0]-9,q[1]-8],[q[0]+7,q[1]-14]],4.5):line([[q[0]-14,q[1]-17],[q[0]+9,q[1]-8]],4.5)}
  c.restore()}
function headBull(ex){c.save();c.scale(-1,1);c.translate(-452,-245);
  shape(p=>{p.moveTo(400,262);p.lineTo(402,215);p.lineTo(396,181);p.lineTo(388,180);p.lineTo(382,140);p.lineTo(480,118);p.bezierCurveTo(486,170,488,205,525,262);p.closePath()});
  c.fillStyle='#fff';c.fillRect(404,250,106,20);
  shape(p=>{p.moveTo(382,140);p.lineTo(388,180);p.lineTo(396,181);p.lineTo(402,221);p.lineTo(470,212);p.lineTo(467,169);p.lineTo(474,166);p.lineTo(470,118);p.closePath()},'#fff',GR,-4,-6);
  shape(p=>{p.moveTo(308,57);p.lineTo(342,122);p.lineTo(497,84);p.lineTo(521,12);p.lineTo(560,101);p.lineTo(314,157);p.closePath()},'#fff',GR,-3,-5);
  const A=[406,176],B=[453,167];
  if(ex=='x'){eyeX(...A,7,BLUE);eyeX(...B,7,BLUE)}
  else if(ex=='h'){line([[398,178],[405,168],[411,175]],4,BLUE);line([[445,169],[453,159],[460,167]],4,BLUE)}
  else if(ex=='o')for(const q of[A,B]){c.fillStyle='#fff';c.strokeStyle=BLUE;c.lineWidth=3;c.beginPath();c.arc(...q,7,0,TAU);c.fill();c.stroke();c.fillStyle=BLUE;c.beginPath();c.arc(...q,2.5,0,TAU);c.fill()}
  else{for(const q of[A,B]){c.fillStyle=BLUE;c.beginPath();c.ellipse(q[0],q[1]+3,6,4.5,0,0,TAU);c.fill()}line([[395,167],[413,175]],5);line([[443,170],[463,155]],5)}
  c.restore()}
const RIG={
 r:{L:175,T:170,sN:[-50,0],sF:[48,4],aL:185,aR:[21,19],lR:[27,19],hip:19,short:'#2a2529',shS:'#171417',head:headRabbit},
 b:{L:160,T:200,sN:[-98,14],sF:[92,18],aL:205,aR:[42,31],lR:[42,28],hip:36,short:'#2b368f',shS:'#1c2466',head:headBull}};
function fighter(k,p){const R=RIG[k],h=R.L-p.cr;c.save();c.translate(p.x,-(p.alt+h));
  c.rotate(p.rot);c.scale(p.f*(1+p.sq*.5),1-p.sq*.5);
  const ln=p.lean,S=v=>rot(v[0],v[1]-R.T,ln),sN=S(R.sN),sF=S(R.sF),hN=[sN[0]+p.nx,sN[1]+p.ny],hF=[sF[0]+p.fx,sF[1]+p.fy];
  const leg=(hx,fx,up)=>{const a=[hx,0],b=[fx,h-up-R.lR[1]*.7],e=ik(a,b,R.L*1.02,-1);
    tube([b[0]-3,b[1]],[b[0]+14,b[1]+3],[b[0]+R.lR[1]*1.7,b[1]+R.lR[1]*.12],R.lR[1]*.8,R.lR[1]*.6,{closed:1});
    tube(a,e,b,...R.lR,{closed:1});tube(a,e,b,R.lR[0]+4,R.lR[1]+9,{closed:1,to:.45,fill:R.short,shade:R.shS})};
  const arm=(s,hd,far)=>{const e=ik(s,hd,R.aL,far?1:1),o={closed:far};tube(s,e,hd,...R.aR,o);
    const a=Math.atan2(hd[1]-e[1],hd[0]-e[0]);c.save();c.translate(...hd);c.rotate(a);
    if(k=='r'){shape(q=>q.ellipse(6,0,17,25,0,0,TAU));c.beginPath();c.ellipse(14,0,9,20,0,0,TAU);c.fillStyle='#eceaee';c.fill();c.strokeStyle=INK;c.lineWidth=2.5;c.stroke()}
    else{shape(q=>q.roundRect(-20,-34,62,66,22));for(const y of[-15,0,15])line([[26,y],[40,y]],2.5);shape(q=>q.ellipse(8,-24,22,11,.25,0,TAU))}
    c.restore()};
  leg(R.hip,p.ffx,p.ffy);arm(sF,hF,true);
  // contorno do ombro perto
  tube(sN,ik(sN,hN,R.aL,1),hN,...R.aR,{closed:1,outOnly:1});
  leg(-R.hip,p.nfx,p.nfy);
  c.save();c.rotate(ln*.5);const t=R.T;
  const a=rot(0,0,ln*.5);
  shape(q=>{if(k=='r'){q.moveTo(-42,14);q.bezierCurveTo(-46,-60,-70,-90,-66,-t+8);q.quadraticCurveTo(-60,-t-16,-24,-t-16);q.lineTo(34,-t-16);q.quadraticCurveTo(66,-t-12,64,-t+14);q.bezierCurveTo(64,-90,44,-60,44,14);}
    else{q.moveTo(-72,16);q.bezierCurveTo(-74,-50,-142,-100,-134,-t+16);q.quadraticCurveTo(-120,-t-24,-50,-t-28);q.lineTo(50,-t-28);q.quadraticCurveTo(116,-t-22,126,-t+20);q.bezierCurveTo(134,-100,78,-50,74,16)}q.closePath()});
  const w=k=='r'?46:78;shape(q=>{q.moveTo(-w,-20);q.quadraticCurveTo(0,-10,w,-20);q.lineTo(w+2,22);q.quadraticCurveTo(0,40,-w-2,22);q.closePath()},R.short,R.shS);
  c.fillStyle=k=='r'?RED:'#fff';c.fillRect(-w,-17,w*2,7);
  if(k=='r'){line([[-26,-t+14],[-8,-t+20],[4,-t+17]],2.5);line([[46,-t+12],[30,-t+20],[18,-t+18]],2.5)}
  else{line([[-80,-t+52],[-30,-t+74],[4,-t+56]],2.5);line([[4,-t+56],[44,-t+74],[84,-t+50]],2.5);line([[4,-t+62],[4,-60]],2)}
  c.restore();
  const n=rot(0,-R.T-(k=='r'?8:14),ln*.62);c.save();c.translate(...n);c.rotate(p.hd+ln*.5);R.head(p.e);c.restore();
  arm(sN,hN,false);c.restore()}
// ---------- gordinho e coxinha
function coxinha(x,y,s,bite=0){c.save();c.translate(x,y);c.scale(s,s);
  if(bite<.98){c.save();c.beginPath();c.rect(-60,-90+bite*95,120,140);c.clip();
  shape(p=>{p.moveTo(0,-62);p.bezierCurveTo(10,-44,36,-30,36,-4);p.bezierCurveTo(36,24,-36,24,-36,-4);p.bezierCurveTo(-36,-30,-10,-44,0,-62)},GOLD,'#c9742a',-5,-4);
  c.fillStyle='#c9742a';for(let i=0;i<13;i++){c.beginPath();c.arc(-26+rnd(i)*50,-26+rnd(i+40)*36,1.8,0,TAU);c.fill()}
  line([[-18,-8],[-14,-26],[-6,-36]],4,'#ffdc8c');c.restore()}c.restore()}
function kid(o){const{x=0,y=0,s=1,look=0,chew=0,hand=null,thumb=null,bite=0,cox=0,mouth='s',wob=0}=o;c.save();c.translate(x,y);c.scale(s,s);
  for(const d of[-1,1])tube([d*24,-50],[d*28,-25],[d*30,-11],20,14,{closed:1}),tube([d*28,-9],[d*34,-8],[d*46,-7],11,9,{closed:1});
  for(const d of[-1,1])if(!(d<0?hand:thumb))tube([d*52,-128],[d*84,-105],[d*70,-72],17,13,{closed:1});
  shape(p=>{p.moveTo(-40,-146);p.bezierCurveTo(-92,-130,-82,-30,-40,-28);p.lineTo(40,-28);p.bezierCurveTo(82,-30,92,-130,40,-146);p.closePath()});
  shape(p=>{p.moveTo(-66,-62);p.quadraticCurveTo(0,-44,66,-62);p.quadraticCurveTo(66,-26,42,-22);p.lineTo(4,-20);p.lineTo(0,-30);p.lineTo(-4,-20);p.lineTo(-42,-22);p.quadraticCurveTo(-66,-26,-66,-62)},'#e8b53a','#c08a20');
  c.save();c.translate(0,-140+wob);c.rotate(look*.05);c.translate(-395,-385);
  shape(p=>p.ellipse(329,347,8,11,0,0,TAU));
  const j=chew*5;shape(p=>{p.moveTo(322,326);p.bezierCurveTo(318,232,452,232,458,300);p.bezierCurveTo(462,320,466,332,462,350);p.bezierCurveTo(458,392+j,345,396+j,336,362);p.quadraticCurveTo(334,340,322,326)});
  line([[338,344],[322,268],[392,258]],2.5);line([[392,258],[438,254],[456,298]],2.5);
  for(const[gx,gr]of[[382,25],[438,21]]){c.beginPath();c.ellipse(gx,313,gr,gr*.92,0,0,TAU);c.fillStyle='#f4f4f8';c.fill();c.strokeStyle=INK;c.lineWidth=3.5;c.stroke();if(look!==null){c.fillStyle=INK;c.beginPath();c.arc(gx+look*10,315+(o.ly||0)*8,4,0,TAU);c.fill()}line([[gx-gr*.55,304],[gx-gr*.3,299]],3,'#aaa')}
  line([[404,314],[416,314]],3);line([[405,333],[411,340],[418,333]],2.5);
  if(mouth=='o'){c.fillStyle='#5a1218';c.beginPath();c.ellipse(411,355,15,13,0,0,TAU);c.fill();c.strokeStyle=INK;c.lineWidth=2.5;c.stroke()}
  else if(mouth=='m')line([[398,354+j],[404,350-j],[411,355+j],[418,350-j],[425,354+j]],3);
  else line([[396,349],[410,361],[428,347]],3);
  c.restore();
  if(cox&&hand)coxinha(hand[0]+4,hand[1]-14,.95,bite);
  if(hand){tube([-52,-126],[-96,-86],hand,17,12,{closed:1});shape(p=>p.ellipse(hand[0],hand[1],15,13,0,0,TAU))}
  if(thumb){tube([52,-126],[100,-80],thumb,17,12,{closed:1});shape(p=>p.roundRect(thumb[0]-7,thumb[1]-42,14,34,7));shape(p=>p.roundRect(thumb[0]-17,thumb[1]-18,34,30,11));for(const i of[-9,0])line([[thumb[0]+3,thumb[1]+i],[thumb[0]+15,thumb[1]+i]],2.5)}
  c.restore()}
function table(){shape(p=>{p.moveTo(-11,-90);p.lineTo(11,-90);p.lineTo(15,-8);p.lineTo(40,4);p.lineTo(-40,4);p.lineTo(-15,-8);p.closePath()},'#fff',GR,-5,0);shape(p=>p.ellipse(0,-94,66,15,0,0,TAU));shape(p=>p.ellipse(0,-100,42,8,0,0,TAU),'#fff','#fff')}
// ---------- poses e coreografia
const Z={cr:0,lean:0,hd:0,rot:0,sq:0};
const PO={
 stand:{...Z,nx:-20,ny:150,fx:18,fy:150,nfx:-34,nfy:0,ffx:30,ffy:0},
 guard:{...Z,cr:22,lean:.12,nx:92,ny:-14,fx:62,fy:-6,nfx:-62,nfy:0,ffx:48,ffy:0},
 wind:{...Z,cr:34,lean:-.25,hd:.1,nx:-70,ny:30,fx:60,fy:0,nfx:-70,nfy:0,ffx:40,ffy:0},
 punch:{...Z,cr:30,lean:.38,hd:-.15,nx:205,ny:-6,fx:-20,fy:60,nfx:-110,nfy:0,ffx:72,ffy:0},
 punch2:{...Z,cr:30,lean:.3,hd:-.1,nx:20,ny:40,fx:170,fy:0,nfx:-100,nfy:0,ffx:72,ffy:0},
 charge:{...Z,cr:46,lean:.85,hd:-.1,nx:-70,ny:70,fx:-60,fy:60,nfx:-130,nfy:25,ffx:80,ffy:0},
 hurt:{...Z,cr:18,lean:-.5,hd:-.4,nx:60,ny:60,fx:110,fy:10,nfx:-50,nfy:0,ffx:60,ffy:24},
 tuck:{...Z,cr:40,lean:.6,hd:.2,nx:70,ny:90,fx:60,fy:80,nfx:10,nfy:70,ffx:50,ffy:80},
 fly:{...Z,lean:-.3,hd:-.35,nx:70,ny:-90,fx:90,fy:-70,nfx:20,nfy:30,ffx:70,ffy:50},
 upper:{...Z,cr:-14,lean:-.1,hd:-.2,nx:70,ny:-190,fx:-10,fy:90,nfx:-60,nfy:0,ffx:60,ffy:0},
 kick:{...Z,lean:-.5,hd:.2,nx:-80,ny:40,fx:50,fy:-40,nfx:20,nfy:110,ffx:170,ffy:85},
 down:{...Z,cr:120,lean:-1.35,hd:-.2,nx:-70,ny:40,fx:-20,fy:50,nfx:110,nfy:0,ffx:150,ffy:0},
 power:{...Z,cr:40,lean:.05,hd:-.12,nx:-75,ny:70,fx:78,fy:66,nfx:-85,nfy:0,ffx:85,ffy:0}};
const k=(t,p,o={},e='io')=>({t,e,p,o});
const KR=[k(0,'stand',{x:-250,alt:0,f:1,e:'n'}),k(.8,'stand',{lean:-.08}),k(1.15,'stand',{lean:.3,nx:215,ny:62,cr:14,e:'a'},'i'),k(1.7,'stand',{lean:.3,hd:-.15,nx:215,ny:62,cr:14}),
 k(3.3,'guard',{x:-250,e:'a'}),k(3.8,'guard',{cr:60}),k(4.05,'tuck',{x:-120,alt:330,rot:2.6},'o'),k(4.3,'tuck',{x:130,alt:330,rot:4.8},'l'),k(4.5,'guard',{x:240,alt:0,cr:70,rot:TAU},'i'),k(4.51,'guard',{cr:70,f:-1}),
 k(4.8,'wind',{}),k(5,'punch',{nx:330,ny:-20},'i'),k(5.2,'punch',{nx:330,ny:-20}),k(5.35,'guard',{}),k(5.5,'punch',{x:0},'i'),k(6.5,'punch',{x:-30}),k(6.65,'punch',{nx:150,ny:20},'i'),k(6.95,'punch',{nx:150,ny:20,e:'o',lean:.1}),
 k(7.2,'fly',{e:'o'}),k(8.5,'fly',{e:'x'}),k(8.51,'down',{e:'x',x:290,alt:0,f:1}),k(8.78,'down',{e:'x',x:290}),k(8.79,'hurt',{e:'x',x:230,cr:60,f:-1}),k(9.05,'hurt',{e:'x',x:40,cr:0}),k(9.2,'hurt',{x:45,alt:10,e:'x'}),
 k(9.6,'fly',{x:90,alt:1000,rot:.5,e:'x'},'o'),k(9.75,'guard',{x:100,alt:1050,rot:0,e:'a'}),k(9.9,'punch',{x:145,alt:1100,nx:240},'i'),k(10.05,'wind',{x:150,alt:1130}),k(10.06,'wind',{x:-150,alt:1130,f:1}),k(10.2,'punch',{x:-145,alt:1160,nx:240},'i'),k(10.35,'wind',{x:-160,alt:1180}),k(10.36,'wind',{x:150,alt:1200,f:-1}),k(10.5,'punch',{x:145,alt:1210,nx:240},'i'),
 k(10.75,'tuck',{x:80,alt:1430,rot:-3.5},'o'),k(10.95,'kick',{x:80,alt:1330,rot:-TAU},'i'),k(11.15,'kick',{x:80,alt:1330,rot:-TAU}),k(11.75,'tuck',{x:200,alt:700,rot:-TAU},'i'),k(11.95,'guard',{x:230,alt:0,cr:85,rot:-TAU},'l'),k(12.3,'guard',{x:230,rot:-TAU}),
 k(12.55,'power',{x:230,rot:-TAU}),k(13.55,'power',{cr:52,rot:-TAU}),k(13.75,'wind',{x:250,rot:-TAU}),k(14.05,'punch',{x:170,nx:248,ny:-78,rot:-TAU},'i'),k(16.3,'punch',{x:170,nx:248,ny:-78,rot:-TAU,e:'o'}),k(18.9,'punch',{x:170,nx:248,ny:-78,rot:-TAU,hd:-.3,e:'o'})];
const KB=[k(0,'stand',{x:270,alt:0,f:-1,e:'h'}),k(.8,'stand',{lean:-.08}),k(1.15,'stand',{lean:.25,nx:205,ny:72,cr:10,e:'a'},'i'),k(1.7,'stand',{lean:.25,hd:-.1,nx:205,ny:72,cr:10}),
 k(3.3,'guard',{x:250,e:'a'}),k(3.8,'charge',{x:300,cr:60}),k(4.25,'charge',{x:-250},'i'),k(4.5,'guard',{x:-260,cr:40}),k(4.51,'guard',{f:1,cr:40}),k(4.85,'guard',{}),k(4.99,'guard',{}),k(5.08,'hurt',{x:-280,e:'x'},'o'),k(5.3,'hurt',{x:-270,e:'x'}),k(5.5,'guard',{x:-215,e:'o'}),k(6.5,'hurt',{x:-245,lean:-.3,e:'x'}),
 k(6.65,'guard',{x:-240,nx:165,ny:-20,e:'a'},'i'),k(7,'guard',{x:-240,nx:165,ny:-20}),k(7.25,'guard',{x:-60}),k(8.55,'guard',{x:-60,cr:50}),k(8.85,'guard',{x:-110}),k(9.05,'wind',{x:-90,cr:75,nx:-40,ny:110}),k(9.2,'upper',{x:-85},'i'),k(9.4,'upper',{x:-85}),
 k(9.5,'guard',{cr:90}),k(9.75,'guard',{x:-130,alt:1050},'o'),k(9.9,'punch',{x:-165,alt:1100},'i'),k(10.05,'wind',{x:-190,alt:1130}),k(10.06,'wind',{x:180,alt:1130,f:-1}),k(10.2,'punch',{x:165,alt:1160},'i'),k(10.35,'wind',{x:190,alt:1180}),k(10.36,'wind',{x:-190,alt:1200,f:1}),k(10.5,'punch',{x:-165,alt:1210},'i'),
 k(10.75,'guard',{x:-90,alt:1190,hd:-.4,e:'o'}),k(10.95,'guard',{x:-90,alt:1180,hd:-.5,e:'o'}),k(11.05,'hurt',{x:-95,alt:1150,rot:-.6,e:'x'}),k(11.35,'fly',{x:-170,alt:10,rot:-1.3,e:'x'},'i'),k(11.36,'down',{x:-150,alt:0,rot:0,e:'x'}),k(11.95,'down',{x:-150,e:'x'}),k(12.3,'guard',{x:-230,cr:40}),
 k(12.55,'power',{x:-230}),k(13.55,'power',{cr:52}),k(13.75,'wind',{x:-260}),k(14.05,'punch',{x:-205,nx:262,ny:-62},'i'),k(16.3,'punch',{x:-205,nx:262,ny:-62,e:'o'}),k(18.9,'punch',{x:-205,nx:262,ny:-62,hd:-.3,e:'o'})];
for(const T of[KR,KB]){let q={};for(const a of T){const n={...PO[a.p],x:q.x,alt:q.alt,f:q.f,e:q.e=='x'||q.e=='o'?'a':q.e,...a.o};a.v=n;q=n}}
function at(T,t){let i=0;while(i<T.length-1&&T[i+1].t<=t)i++;const a=T[i],b=T[i+1];if(!b)return{...a.v};const u=E[b.e]((t-a.t)/(b.t-a.t)),o={...a.v};for(const n in o)if(typeof o[n]=='number'&&n!='f')o[n]=lerp(a.v[n],b.v[n],u);return o}
const SL=.64; // ângulo final da pancada no chão
function theta(t){const A=-SL+Math.PI*0;const R=SL,L=Math.PI-SL; // chão direita / esquerda (y p/ baixo)
  const K=[[7.2,.1,'l'],[7.36,-2.2,'o'],[7.6,SL,'i'],[7.72,SL,'l'],[8.05,-Math.PI-SL,'i'],[8.17,-Math.PI-SL,'l'],[8.5,SL,'i'],[8.51,SL,'l']];
  for(let i=0;i<K.length-1;i++)if(t<K[i+1][0])return lerp(K[i][1],K[i+1][1],E[K[i+1][2]](pr(t,K[i][0],K[i+1][0])));return K.at(-1)[1]}
function state(t){const r=at(KR,t),b=at(KB,t);
  if(t>0&&t<14.05){const br=Math.sin(t*9)*3;if(r.alt<1)r.cr+=br;if(b.alt<1)b.cr-=br}
  if(t>5.5&&t<6.5){const n=Math.floor((t-5.5)/.06);const q=n%2;r.nx=q?215:40;r.fx=q?40:190;r.ny=-30+rnd(n)*70;r.fy=-20+rnd(n+9)*60;b.x+=(rnd(n+3)-.5)*18;b.hd=(rnd(n)-.5)*.6}
  if(t>=7.2&&t<8.51){const a=theta(t),d=[Math.cos(a),Math.sin(a)];b.lean=d[0]*.22;b.cr=cl(d[1])*70;
    const R=RIG.b,s=rot(R.sN[0],R.sN[1]-R.T,b.lean),S=[b.x+s[0],-(R.L-b.cr)+s[1]];b.f=1;b.nx=d[0]*135;b.ny=d[1]*135;b.fx=d[0]*120-60;b.fy=d[1]*120;
    const g=[S[0]+d[0]*135,S[1]+d[1]*135],m=E.o(pr(t,7.2,7.35));r.f=-1;r.rot=Math.atan2(d[1],d[0])-Math.PI/2+0;
    const hx=g[0]+d[0]*375,hy=Math.min(g[1]+d[1]*375,-24);r.lean=0;r.hd=0;r.nx=-30;r.ny=-90;r.fx=60;r.fy=-80;r.nfx=-30;r.ffx=34;r.nfy=r.ffy=10;r.cr=0;
    const st=at(KR,7.2);r.x=lerp(st.x,hx,m);r.alt=lerp(st.alt,-hy-RIG.r.L,m);r.e=t>7.6?'x':'o'}
  return{r,b}}
// ---------- câmera [t,cx,cy,zoom]
const CAM=[[0,0,-330,1.18],[.8,0,-330,1.22],[1.15,0,-310,1.32,'i'],[1.7,0,-310,1.42],[3.3,0,-330,1.25],[4.25,0,-360,1.2],[4.85,0,-300,1.25],[5,0,-300,1.32,'i'],[5.5,-110,-320,1.75],[6.5,-130,-320,1.95],[6.65,-150,-340,2.25,'i'],[6.95,-160,-350,2.4],[7.25,-60,-420,.88,'o'],[8.55,-60,-420,.88],[8.9,0,-280,1.4],[9.2,0,-330,1.55,'i'],[9.55,0,-1150,1.35],[9.9,0,-1380,1.25],[10.5,0,-1490,1.25],[10.75,0,-1530,1.2],[10.95,0,-1500,1.6,'i'],[11.1,-40,-1400,1.5],[11.35,-60,-260,1.25,'i'],[11.8,0,-330,1.2],[12.5,0,-300,1.25],[13.6,0,-300,1.5,'l'],[13.75,0,-300,1.2],[14.05,0,-330,1.55,'i'],[14.1,0,-330,1.55]];
function cam(t){let i=0;while(i<CAM.length-1&&CAM[i+1][0]<=t)i++;const a=CAM[i],b=CAM[i+1]||a,u=b==a?0:E[b[4]||'io']((t-a[0])/(b[0]-a[0]));let s=0;for(const[h,p]of EV.hits)if(t>=h&&t<h+.5)s+=p*24*Math.exp(-(t-h)*9);if(t>12.5&&t<13.7)s+=4+8*pr(t,12.5,13.7);
  const f=Math.floor(t*30);return{x:lerp(a[1],b[1],u),y:lerp(a[2],b[2],u),z:lerp(a[3],b[3],u),sx:(rnd(f)-.5)*2*s,sy:(rnd(f+500)-.5)*2*s}}
const apply=(q)=>{c.translate(W/2+q.sx,H*.5+q.sy);c.scale(q.z,q.z);c.translate(-q.x,-q.y)};
// ---------- cenário e efeitos
function bg(col=RED,l=.13){c.fillStyle=col;c.fillRect(0,0,W,H);const g=c.createRadialGradient(W/2,H*.45,200,W/2,H*.5,1200);g.addColorStop(0,`rgba(255,120,100,${l})`);g.addColorStop(1,'rgba(60,0,10,.5)');c.fillStyle=g;c.fillRect(0,0,W,H)}
function rays(x,y,col,n,seed,r0=430,al=1){c.save();c.globalAlpha=al;c.fillStyle=col;for(let i=0;i<n;i++){const a=(i+rnd(i+seed))/n*TAU,w=.006+rnd(i*3+seed)*.022,r=r0*(1+rnd(i*7+seed)*.6);c.beginPath();c.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r);c.lineTo(x+Math.cos(a-w)*1700,y+Math.sin(a-w)*1700);c.lineTo(x+Math.cos(a+w)*1700,y+Math.sin(a+w)*1700);c.fill()}c.restore()}
function vlines(t,dir,al){c.save();c.globalAlpha=al;c.fillStyle='#fff';for(let i=0;i<34;i++){const L=200+rnd(i)*500,y=((rnd(i+50)*2800+dir*t*(3500+rnd(i+9)*2500))%2800+2800)%2800-600;c.fillRect(rnd(i+20)*W,y,3+rnd(i+70)*7,L)}c.restore()}
function burst(x,y,r,seed,col='#fff',c2=GOLD){const st=(R,f)=>{c.beginPath();for(let i=0;i<22;i++){const a=i/22*TAU+seed,q=i%2?R*.52:R*(.8+rnd(i+seed*10)*.45);c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}c.closePath();c.fillStyle=f;c.fill()};c.lineJoin='round';st(r*1.09,INK);st(r,c2);st(r*.66,col)}
function word(s,x,y,size,a,col='#fff',u=1,al=1){c.save();c.globalAlpha=al;c.translate(x,y);c.rotate(a);c.scale(u,u);c.font=size+'px B';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=size*.2;c.strokeText(s,0,size*.05);c.fillStyle=col;c.fillText(s,0,0);c.restore()}
function ring(x,y,u,R,w=22){if(u<=0||u>=1)return;c.beginPath();c.ellipse(x,y,R*E.o(u),R*E.o(u)*.95,0,0,TAU);c.strokeStyle=`rgba(255,255,255,${1-u})`;c.lineWidth=w*(1-u)+1;c.stroke()}
function dust(x,t0,t,pw=1){const u=(t-t0-.07)/.75;if(u<0||u>=1)return;for(let i=0;i<14;i++){const d=i%2?1:-1,v=.4+rnd(i+t0*9);const X=x+d*v*230*pw*E.o(u),Y=-18-rnd(i+4)*90*pw*E.o(u),r=(14+rnd(i+8)*30)*pw*(1-u*u);c.beginPath();c.arc(X,Y,r+3,0,TAU);c.fillStyle=INK;c.fill();c.beginPath();c.arc(X,Y,r,0,TAU);c.fillStyle=i%3?'#fff':'#eadada';c.fill()}
  for(let i=0;i<10;i++){const d=rnd(i+t0)-.5,X=x+d*700*u*pw,Y=-(rnd(i+3)*900*u-950*u*u)*pw;if(Y<0){c.save();c.translate(X,Y);c.rotate(u*9*d);c.fillStyle=INK;c.fillRect(-9,-9,18*pw,15*pw);c.restore()}}}
function crack(x,t0,t,s=1){if(t<t0||t>14.1)return;c.save();c.translate(x,6);c.scale(s,s*.32);c.strokeStyle=INK;c.lineWidth=7;c.fillStyle='#7d141b';c.beginPath();for(let i=0;i<16;i++){const a=i/16*TAU,r=i%2?70:125+rnd(i+t0)*70;c.lineTo(Math.cos(a)*r,Math.sin(a)*r)}c.closePath();c.fill();c.stroke();c.restore()}
function aura(x,col,t,a){for(let j=0;j<3;j++){c.globalAlpha=a*[.35,.5,.8][j];c.fillStyle=[col,col,'#fff'][j];const s=[1.25,1.05,.82][j];c.beginPath();for(let i=0;i<=26;i++){const u=i/26,A=Math.PI*(1+u),q=i%2?1:1.16+.25*rnd(i+Math.floor(t*15)*31+j);c.lineTo(x+Math.cos(A)*200*s*(i%2?1:1.05),20+Math.sin(A)*560*s*q)}c.ellipse(x,20,200*s,34*s,0,0,Math.PI);c.closePath();c.fill()}c.globalAlpha=1}
function ground(){c.fillStyle=DRED;c.fillRect(-3000,-34,6000,3000);c.fillStyle='rgba(20,17,20,.9)';c.fillRect(-3000,-36,6000,4);c.fillStyle='rgba(0,0,0,.1)';for(let i=0;i<40;i++)c.fillRect(-900+rnd(i)*1800,20+rnd(i+9)*500,60+rnd(i+4)*200,5)}
const shadow=(x,a,w)=>{const s=cl(1-a/900,.25);c.fillStyle='rgba(50,0,8,.4)';c.beginPath();c.ellipse(x,4,w*s,17*s,0,0,TAU);c.fill()};
const GH=[[3.85,4.45],[5.4,5.55],[7.3,8.5],[9.2,10.95],[11.05,11.35],[13.8,14.05]];
function scene(t){const q=cam(t),st=state(t),aur=pr(t,12.4,12.7)*(1-pr(t,14.02,14.08));
  bg();if(aur>0){c.globalAlpha=aur;bg('#26101a',.2);c.globalAlpha=1}
  const inAir=t>9.3&&t<11.33;if(inAir)vlines(t,t<11.05?(t>9.75?.25:1):-1.4,t>9.75&&t<10.95?.18:.5);
  c.save();apply(q);ground();
  for(const[x,h,s]of[[377,7.6,.7],[-497,8.05,.7],[377,8.5,.8],[-150,11.35,1.5]])crack(x,h,t,s);
  // gordinho assiste ao fundo e a coxinha pula nas pancadas
  let hop=0;for(const[h,p,n]of EV.hits)if(n=='boom'&&h>3&&t>h&&t<h+.4)hop=Math.sin((t-h)/.4*Math.PI)*28*p;
  const near=pr(t,12.6,13.6);shadow(0,0,80);
  kid({x:0,y:-30-hop*.5,s:1.12,look:t<1.1?0:t>3.4&&t<12.5?cl(((st.r.x+st.b.x)/2)/90,-1,1):Math.sin(t*3)*.3,ly:t>9.3&&t<11.3?-1:near>.2?1:0,mouth:t>4&&near<.2?(hop>2||inAir?'o':'s'):'s',wob:Math.sin(t*4)*1.5});
  c.save();c.translate(0,18);table();c.restore();coxinha(0,-98-hop*1.5,1+(t<1.1?.06*Math.sin(t*12):0));
  if(t<1.3){c.save();c.globalAlpha=.9;for(let i=0;i<6;i++){const a=t*1.2+i*TAU/6;line([[Math.cos(a)*56,-122+Math.sin(a)*56],[Math.cos(a)*76,-122+Math.sin(a)*76]],5,'#ffe07a')}c.restore()}
  shadow(st.r.x,st.r.alt,95);shadow(st.b.x,st.b.alt,130);
  if(aur>0){aura(st.r.x,'#ff2430',t,aur);aura(st.b.x,'#3f66ff',t+5,aur)}
  if(GH.some(g=>t>g[0]&&t<g[1]))for(const d of[.075,.04]){const g=state(t-d);if(g.r.f!=st.r.f||g.b.f!=st.b.f)continue;lc.setTransform(1,0,0,1,0,0);lc.clearRect(0,0,W,H);c=lc;c.save();apply(q);fighter('b',g.b);fighter('r',g.r);c.restore();c=main;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=d>.05?.2:.36;c.drawImage(layer,0,0);c.restore()}
  if(t>=7&&t<8.52){fighter('r',st.r);fighter('b',st.b)}else{fighter('b',st.b);fighter('r',st.r)}
  if(t>5.5&&t<6.5)for(let i=0;i<5;i++){const n=Math.floor(t*30)*5+i,X=-150+rnd(n)*90,Y=-400+rnd(n+77)*190;c.globalAlpha=.75;tube([-20,-330],[-70,(Y-330)/2],[X,Y],17,20,{closed:1});c.globalAlpha=1}
  const HX=[[1.15,0,-265,70],[5,-190,-385,150],...[5.55,5.67,5.79,5.91,6.03,6.15,6.27,6.39].map((h,i)=>[h,-190+rnd(i)*90,-420+rnd(i+5)*190,85]),[6.65,-120,-330,100],[7.6,350,-20,150],[8.05,-470,-20,150],[8.5,350,-20,180],[9.2,10,-430,190],[9.9,-20,-1420,130],[10.2,15,-1480,130],[10.5,-15,-1530,130],[10.95,-85,-1480,200],[11.35,-150,-20,260]];
  for(const[h,x,y,r]of HX){const u=(t-h)/.17;if(u>=0&&u<1)burst(x,y,r*(.7+.5*E.o(u)),h,'#fff',h>12?GOLD:(rnd(h)>.5?GOLD:'#ffd9d0'));if(r>=130)ring(x,y,(t-h)/.4,r*3)}
  dust(350,7.6,t);dust(-470,8.05,t);dust(350,8.5,t,1.15);dust(-85,9.45,t,.8);dust(-150,11.35,t,1.7);dust(230,11.95,t,.7);dust(240,4.5,t,.5);dust(290,3.85,t,.6);
  c.restore();
  if(t>3.9&&t<4.25||t>13.8&&t<14.05)rays(W/2,H/2,'#fff',46,Math.floor(t*15),420,.7);
  if(t>5.5&&t<6.5||t>6.65&&t<7)rays(W/2,H*.5,t>6.6?INK:'#fff',50,Math.floor(t*15),520,.75);
  const wd=(s,a,b,x,y,sz,r,col)=>{if(t>=a&&t<b)word(s,x+(rnd(Math.floor(t*30))-.5)*8,y,sz,r,col,E.b(pr(t,a,a+.14)),1-pr(t,b-.1,b))};
  wd('A ÚLTIMA COXINHA',0.02,1.7,W/2,400,136,-.04,'#ffd35a');
  wd('POW!',5,5.4,390,560,230,-.15,'#ffd35a');wd('TATATATATA!',5.55,6.5,W/2,470,190,-.08,'#fff');wd('PEGUEI.',6.7,7.1,560,430,190,.05,'#8fa2ff');
  wd('PÁ!',7.6,7.95,790,560,250,.15,'#fff');wd('PÁ!!',8.05,8.4,290,560,280,-.2,'#fff');wd('PÁÁÁ!!!',8.5,9,W/2,480,330,-.06,'#ffd35a');
  wd('SHORYU-CHIFRE!',9.2,9.7,W/2,440,150,-.05,'#8fa2ff');wd('COELHADA!',10.95,11.33,W/2,430,220,.06,'#ff6b6b');wd('BUUUM!',11.38,12,W/2,440,300,-.05,'#ffd35a');
  wd('GOLPE FINAL',12.6,13.7,W/2,400,190,0,'#fff');
  for(const[h,p]of EV.hits)if(p>=1.6&&h>3&&t>=h&&t<h+.045){c.fillStyle='rgba(255,255,255,.3)';c.fillRect(0,0,W,H)}}
function versus(t){const u=E.o(pr(t,1.7,1.95)),out=E.i(pr(t,3.1,3.3)),z=1+(t-1.7)*.07;
  const pan=(top,col,fn)=>{c.save();c.translate((top?-1:1)*(1-u)*W+(top?-1:1)*out*W*1.2,0);c.beginPath();if(top){c.moveTo(0,0);c.lineTo(W,0);c.lineTo(W,840);c.lineTo(0,1080)}else{c.moveTo(0,1080);c.lineTo(W,840);c.lineTo(W,H);c.lineTo(0,H)}c.closePath();c.save();c.clip();c.fillStyle=col;c.fillRect(-9,-9,W+20,H+20);c.save();c.globalAlpha=.16;c.fillStyle='#fff';for(let i=0;i<26;i++){const y=rnd(i+top*40)*H;c.fillRect(((rnd(i+5)*2000+(top?1:-1)*t*2600)%2400+2400)%2400-900,y,500+rnd(i)*400,4+rnd(i+3)*9)}c.restore();fn();c.restore();c.strokeStyle='#fff';c.lineWidth=16;c.beginPath();c.moveTo(-20,1084);c.lineTo(W+20,836);c.stroke();c.restore()};
  pan(true,RED,()=>{c.save();c.translate(330+(t-1.7)*28,1000);c.scale(3.3*z,3.3*z);headRabbit('a');c.restore();word('COELHO',765,480,170,-.12,'#fff')});
  pan(false,'#1d2566',()=>{c.save();c.translate(690-(t-1.7)*28,1850);c.scale(-3.3*z,3.3*z);headBull('a');c.restore();word('TOURO',225,1770,150,-.12,'#fff')});
  if(t>2.35&&t<3.15){const v=pr(t,2.35,2.5);word('VS',W/2+(rnd(Math.floor(t*30))-.5)*10,960,330,-.1,'#ffd35a',lerp(3,1,E.o(v)),v)}
  if(t>2.35&&t<2.4){c.fillStyle='rgba(255,255,255,.8)';c.fillRect(0,0,W,H)}}
function munch(t){bg('#d23537',.25);const n=EV.croc.filter(x=>x<=t).length,ch=Math.sin((t-14.2)*22)*(t>14.4?1:0),z=lerp(3.3,3.7,pr(t,14.1,16.1));c.save();c.translate(W/2,1690);c.scale(z,z);
  kid({x:0,y:0,look:0,ly:t<14.45?1:0,chew:ch,mouth:n%1||t<14.35?'o':'m',hand:[lerp(-18,-62,E.io(pr(t,14.4,14.65))),lerp(-150,-108,E.io(pr(t,14.4,14.65)))],cox:1,bite:cl(.22+n*.1,0,.75)});
  for(const h of EV.croc)for(let i=0;i<9;i++){const u=(t-h)/.55;if(u<0||u>1)continue;c.fillStyle=i%2?GOLD:'#c9742a';c.beginPath();c.arc(16+(rnd(i+h)-.5)*170*u,-172-rnd(i+2)*70*u+190*u*u,3.4*(1-u*.5),0,TAU);c.fill()}
  c.restore();const h=[...EV.croc].reverse().find(x=>x<=t);if(h&&t<16.05)word(h==14.15?'CROC!':'nhac',h==14.15?W/2:(n%2?290:800),h==14.15?430:560,h==14.15?300:170,n%2?-.12:.12,'#ffd35a',E.b(pr(t,h,h+.12)),1-pr(t,h+.4,h+.55))}
function stare(t){bg();const st=state(t);c.save();apply({x:0,y:-320,z:1.42+pr(t,16.1,17.6)*.1,sx:0,sy:0});ground();shadow(st.r.x,0,95);shadow(st.b.x,0,130);
  fighter('b',st.b);fighter('r',st.r);
  const w=t>17.6?1:0,up=E.b(pr(t,17.65,17.85));shadow(0,0,80);c.save();c.translate(0,55);
  kid({x:0,y:0,s:1.12,look:t<16.7?0:t<17.1?-1:t<17.5?1:0,mouth:w?'s':'m',chew:w?0:Math.sin(t*18)*.7,thumb:w?[92,lerp(-80,-128,up)]:null});c.restore();c.restore();
  if(!w&&t>16.3){word('. . .',W/2,470,220,0,'#fff')}
  if(t>17.7)word('TAVA BOA!',W/2,430,230,-.05,'#ffd35a',E.b(pr(t,17.7,17.85)))}
function final(t){bg();rays(W/2,860,'rgba(255,255,255,.13)',18,2,0);const u=E.b(pr(t,18.95,19.3));c.save();c.translate(W/2,870);c.rotate(lerp(.25,-.035,u)+Math.sin(t*1.5)*.006);const s=lerp(1.5,1,u)+(t-19)*.008;c.scale(s,s);
  c.fillStyle='rgba(40,0,8,.45)';c.fillRect(-466,-330,960,740);c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.rect(-480,-350,960,730);c.fill();c.stroke();c.imageSmoothingQuality='high';c.drawImage(IMG,-442,-312,884,520);c.strokeRect(-442,-312,884,520);
  c.fillStyle=INK;c.font='84px B';c.textAlign='center';c.textBaseline='middle';c.fillText('MELHORES AMIGOS',0,298);c.restore();
  if(t>19.7)word('…ATÉ A PRÓXIMA COXINHA',W/2,1390,96,-.03,'#ffd35a',E.b(pr(t,19.7,19.9)));
  const f=1-pr(t,18.9,19.25);if(f>0){c.fillStyle=`rgba(255,255,255,${f})`;c.fillRect(0,0,W,H)}}
function draw(t){c=main;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
  if(t<1.7)scene(t);else if(t<3.3){if(t<1.95)scene(1.69);else if(t>3.1)scene(t);versus(t)}else if(t<14.1)scene(t);else if(t<16.1)munch(t);else if(t<18.9)stare(t);else final(t)}
window.ready=(async()=>{EV=window.EVENTS||await(await fetch('events.json')).json();IMG=new Image;IMG.src='original.jpg';await IMG.decode();await document.fonts.load('80px B');draw(0);return true})();
window.shot=t=>{draw(t);return cv.toDataURL('image/jpeg',.95).split(',')[1]};

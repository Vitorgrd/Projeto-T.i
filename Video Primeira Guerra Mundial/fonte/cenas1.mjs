import * as X from './lib.mjs';import fs from 'fs';
const {K,E,pr,pop,at,text,big,drop,tag,act,cam,shake,rays,rect,ol,sol,ell,rr,poly,line,alpha,boom,puff,spark,flag,waveFlag,map,barrel,crown,bomb,ship,sea,cannon,speech,hill,cloud,grad,rad,star,arrow,vig,dummy,lerp,cl,rnd,sin,cos,abs,min,max,PI,TAU,INK,CREAM,RED,YEL,TEAL,BLUE,NAVY,ORG,GRN,MAP,COL,NEU,POSE,NOME,sv,P,shade,rifle}=X;
export const TL=JSON.parse(fs.readFileSync('tl.json'));X.ENV.f=TL.env;
export const L=TL.lines,DUR=TL.dur;
export const s=id=>L[id].s,e=id=>L[id].e;
export const W=(id,w,n=0)=>{const m=L[id].w.filter(q=>q[0].toLowerCase().startsWith(w.toLowerCase()));if(!m[n])throw Error(id+' '+w);return m[n][1]};
export const FX=[];export const fx=(n,t,v=1)=>FX.push([n,+t.toFixed(3),v]);
export const SC=[];export const scene=(id,f,o={})=>SC.push({t:o.t??s(id)-.25,f,c:o.c||RED,cut:o.cut,id});
export const chip=(n,s1,t,t0,c)=>{const k=pr(t,t0,.6,E.back);at(-700+k*760,88,1,0,()=>{X.g.font='56px Lilita';const w=X.g.measureText(s1).width+190;ol(rr(0,-48+10,w,96,26),'rgba(20,8,45,.45)',0);ol(rr(0,-48,w,96,26),c,8);ol(ell(62,0,56),YEL,8);text(n,62,4,74,INK,{lw:0,sh:0});text(s1,140,4,56,'#fff',{a:'left',lw:0,sh:0})})};
export const card=(a,b,x,y,t,t0,o={})=>{const k=pop(t,t0,.7);if(!k||t<t0)return;const u=o.out?1-pr(t,o.out,.25,E.in):1;at(x,y,k*u*(o.s||1),(o.r??-.06)+sin(t*2)*.01,()=>{ol(rr(-120+8,-130+12,240,260,22),'rgba(20,8,45,.4)',0);ol(rr(-120,-130,240,260,22),CREAM,9);X.g.save();X.g.clip(rr(-120,-130,240,260,22));rect(RED,-120,-130,240,82);X.g.restore();ol(rr(-120,-130,240,260,22),null,9);for(const q of[-60,60])line([[q,-146],[q,-112]],INK,16);text(b,0,-84,54,'#fff',{lw:0,sh:0});text(a,0,46,138,INK,{lw:0,sh:0})})};
export const skyline=(y,c,o=0)=>{X.g.fillStyle=c;const g=X.g;for(let i=0;i<16;i++){const w=130+rnd(i+o)*70,h=130+rnd(i*3+o)*190,x=i*150-180;g.fillRect(x,y-h,w,h+600);g.beginPath();g.moveTo(x-14,y-h);g.lineTo(x+w/2,y-h-60-rnd(i)*30);g.lineTo(x+w+14,y-h);g.fill()}for(const x of[420,1480]){g.fillRect(x-22,y-520,44,700);g.fillRect(x-34,y-420,68,16);g.beginPath();g.moveTo(x-28,y-520);g.lineTo(x,y-640);g.lineTo(x+28,y-520);g.fill()}for(const x of[560,1330]){g.beginPath();g.arc(x,y-290,95,PI,0);g.fill();g.fillRect(x-95,y-290,190,500)}};
export const flame=(x,y,sz,t,sd=0)=>at(x,y,sz,sin(t*7+sd)*.08,()=>{for(const[c,k]of[[RED,1],[ORG,.72],[YEL,.42]]){const h=(110+18*sin(t*13+sd+k*4))*k,w=46*k;ol(P(p=>{p.moveTo(0,-h);p.bezierCurveTo(w*.5,-h*.6,w*1.3,-h*.4,w,0);p.quadraticCurveTo(0,w*.8,-w,0);p.bezierCurveTo(-w*1.3,-h*.4,-w*.2,-h*.5,0,-h)}),c,k==1?7:0)}});
export const ground=(y,c,c2)=>{rect(c,-200,y,2320,900);X.g.fillStyle=c2;X.g.fillRect(-200,y,2320,14)};
const g0=()=>X.g;
// ================= h1
{const a=s('h1'),gat=W('h1','gatilho');fx('hit',a+.05);fx('shot',gat+.3);fx('riser',gat-1.2,.6);
scene('h1',t=>{cam(960+K(t,[[0,-30],[7,30]]),540,K(t,[[0,1.02],[gat,1.14],[gat+.3,1.14],[gat+.42,1.3,E.out]]),0,()=>{const[a1,b1]=shake(t,gat+.3,.6,40);g0().translate(a1,b1);
 rect(grad(0,1080,'#7a1236','#e63946','#ff9a4a'));at(960,560,1,0,()=>{rays(0,0,'rgba(255,220,130,.13)',14,t);ol(ell(0,0,330),'#ffd27a',0)});
 skyline(840,'#5b1238',3);skyline(980,'#3a0d2e',9);rect('#22082a',-200,960);
 const k=pr(t,W('h1','jovem')-.4,.8,E.back);
 act('PRIN',t,u=>({x:760,y:1120+(1-pr(u,W('h1','jovem')-.4,.8,E.back))*760,s:1.55,armL:[-66,-120],armR:lerp([90,-120],[190,-232],pr(u,W('h1','aperta')-.15,.4,E.back)),brow:.9,look:[1,0],mouth:'flat',lean:-(u>gat+.3?.12*(1-pr(u,gat+.3,.4)):0),propR:()=>{ol('M-14 -26L62 -26L62 -4L12 -4L4 32L-20 28Z','#3b3f58',7)}}));
 if(t>gat+.3)boom(1240,740,t,gat+.3,1.4,1.1)});
 vig(.55);const o={out:W('h1','jovem')-.5};big('28 DE JUNHO',960,400,190,t,a+.1,CREAM,o);big('1914',960,610,250,t,W('h1','1914')-.1,YEL,o);
 if(t>W('h1','dezenove')-.1)big('19 ANOS',1420,300,130,t,W('h1','dezenove')-.1,YEL,{r:.06,out:gat+.2});
 if(t>gat+.3){alpha(1-pr(t,gat+.3,.35),()=>rect('#fff'));big('BANG!',1290,420,270,t,gat+.36,YEL,{f:'Bangers',r:-.1})}},{t:0})}
// ================= h2 mapa pegando fogo
{const a=s('h2'),seq=['SRB','AUH','RUS','DEU','FRA','BEL','GBR'],T0=k=>a+.5+seq.indexOf(k)*.52;seq.forEach((k,i)=>fx('boom',T0(k),.28+.05*i));fx('tickroll',a+.2,.6);
const c={SRB:[1125,775],AUH:[1040,665],RUS:[1420,420],DEU:[925,510],FRA:[690,640],BEL:[752,535],GBR:[640,455]};
scene('h2',t=>{const[x,y]=shake(t,T0('GBR'),.5,14);cam(K(t,[[a,1010],[a+4.5,960]])+x,K(t,[[a,640],[a+4.5,560]])+y,K(t,[[a-.2,1.75],[a+4.6,1.18]]),0,()=>{map('a',q=>{const i=seq.indexOf(q);if(i<0)return NEU;const k=pr(t,T0(q),.35);const mix=(u,v)=>'#'+[1,3,5].map(z=>Math.round(lerp(parseInt(u.substr(z,2),16),parseInt(v.substr(z,2),16),k)).toString(16).padStart(2,'0')).join('');return mix(NEU,'#e8432f')},1.4,{sea:'#2f7fb8'});
 for(const q of seq)if(t>T0(q))flame(...c[q],pop(t,T0(q))*(q=='BEL'?.5:q=='RUS'?1.5:.95),t,q.charCodeAt(0));if(t<a+1.2)spark(1067,780,t,.7)});vig(.5);
 const d=Math.round(K(t,[[a+.1,1],[W('h2','depois')+.9,37,E.lin]]));at(330,250,pop(t,a)*(1+.06*max(0,sin(t*24))*(d<37)),-.06,()=>{ol(rr(-210,-130,420,270,36),CREAM,11);text('DIA',0,-78,72,RED,{lw:0,sh:0});text(d,0,42,190,INK,{lw:0,sh:0})})})}
// ================= h3 apontando
export const pointing=(t,a,o={})=>{const ks=['FRA','RUS','GBR','DEU','AUH','SRB'];rect(grad(0,1080,o.c1||'#3a2a9a',o.c2||'#7b3fd0'));rays(960,700,'rgba(255,255,255,.07)',16,t);rect('#2a1b6b',-200,900);ol(ell(960,905,1100,60),'#4a2fa8',0);
 ks.forEach((k,i)=>{const x=215+i*298,t0=a+i*.07;act(k,t,u=>{const ph=Math.floor((u*1.5+i*.37)),dir=rnd(ph*3+i)>(i==0?1:i==5?-1:.5)?-1:1,pv=rnd((ph-1)*3+i)>(i==0?1:i==5?-1:.5)?-1:1,m=E.back(cl(((u*1.5+i*.37)%1)*3.2)),D=lerp(pv,dir,m);
  return{x:x+D*9,y:1010+(1-pr(u,t0,.6,E.back))*700-abs(sin(u*9+i))*10,s:1.08,armR:[lerp(66,190,cl(D)),lerp(-118,-228,cl(D))],armL:[-lerp(66,190,cl(-D)),lerp(-118,-228,cl(-D))],look:[D,0],brow:1,mouth:'shout',lean:D*.07,steam:i==3}})})};
{const a=s('h3');fx('crowd',a,.7);fx('hit',W('h3','quem'));scene('h3',t=>{cam(960,540,K(t,[[a,1.0],[a+3.5,1.07]]),0,()=>pointing(t,a-.1));vig(.35);drop('QUEM COMEÇOU?!',960,240,210,t,W('h3','quem')-.05,YEL)},{c:YEL})}
// ================= h4 Cabo Pombo
export const sky=(t,c1='#48b9f0',c2='#bdeaff')=>{rect(grad(0,1080,c1,c2));rays(960,1200,'rgba(255,255,255,.12)',14,t);for(let i=0;i<7;i++)cloud(((rnd(i)*2400+t*(26+i*9))%2500)-250,110+rnd(i*5)*430,.7+rnd(i*2),'#fff',.85)};
{const a=s('h4'),b=W('h4','bora');fx('whoosh',a-.3);fx('hit',a+.55,.6);fx('ding',W('h4','primeira'));fx('whoosh',b+.45);
scene('h4',t=>{sky(t);hill(900,'#6fcf6a',30,.004,1);hill(980,'#4fb458',24,.005,3);
 const P4=u=>{const f=u<a+.6?1:u>b+.4?1:0;return{x:K(u,[[a-.4,-250],[a+.6,520,E.out],[b+.4,520],[b+1.5,1500,E.in]]),y:K(u,[[a-.4,150],[a+.05,420],[a+.6,985,E.in],[b+.4,985],[b+1.5,-450,E.in]]),s:1.75,fly:f,sq:u>a+.6?.22*Math.exp(-(u-a-.6)*7)*cos((u-a-.6)*22):0,wR:u<b?K(u,[[a+.7,0],[a+1,1.35,E.back],[W('h4','cinco')-.3,1.35],[W('h4','cinco'),.1],[W('h4','cinco')+.3,.9,E.back]]):.6,wL:.12+.1*sin(u*5),look:[.35,0],rot:f?-.12:0,browUp:.6}};
 if(t>a+.55)puff(520,985,t,a+.58,1.7,'#eaf7e0');act('POMBO',t,P4);
 tag('CABO POMBO',540,1030,t,W('h4','cabo')-.1,'#8a5cc9',58,{out:b+.3});
 const q={out:b+.7};const w=W('h4','primeira')-.15;big('A PRIMEIRA',1340,250,150,t,w,CREAM,q);big('GUERRA',1340,420,215,t,w+.22,YEL,q);big('MUNDIAL',1340,610,215,t,w+.44,YEL,q);tag('EM 5 MINUTOS!',1340,775,t,W('h4','cinco')-.1,RED,72,q)},{c:'#48b9f0'})}
// ================= b1/b2 barril MAIN
const MW=[['M','ILITARISMO',RED,'militarismo'],['A','LIANÇAS',BLUE,'alianças'],['I','MPERIALISMO',ORG,'imperialismo'],['N','ACIONALISMO',GRN,'nacionalismo']];
{const a=s('b1'),b=s('b2'),q=W('b1','quatro'),land=W('b1','barril');fx('boom',land+.35,.6);[0,1,2,3].forEach(i=>fx('pop',q+i*.17));fx('hit',W('b2','main')-.1);MW.forEach(m=>fx('ding',W('b2',m[3])-.05,.6));
scene('b1',t=>{const z=K(t,[[a-.3,1.9],[a+1.2,1.15]]);const[x,y]=shake(t,land+.35,.6,30);cam(960+x,560+y,z,0,()=>map('a',k=>COL[k]||NEU,z));rect(`rgba(25,12,60,${.62*pr(t,land-.3,.7)})`);
 big('EUROPA, 1914',960,140,130,t,a+.15,CREAM,{out:b-.4});
 const mv=pr(t,b-.4,.7),fall=pr(t,land-.25,.6,E.bo);const bx=lerp(960,1450,mv),by=lerp(700,640,mv);if(t>land+.2)puff(bx,by+260,t,land+.35,2.2,'#d9c9f2',1);
 if(t>land-.3)barrel(bx,lerp(-500,by,fall),1.55,t,{r:sin(t*31)*.012*(1+pr(t,a+4,2)*1.2),sz:50});
 MW.forEach((m,i)=>{const t0=q+i*.17;if(t<t0||t>b)return;const k=pr(t,t0,.7,E.back),an=-PI+(i+.5)*PI/4*1.0+.0,X0=[430,640,1280,1490][i],Y0=[620,360,360,620][i];at(lerp(960,X0,k),lerp(560,Y0,k)+sin(t*4+i)*12,k*(1-pr(t,b-.4,.3)),sin(t*3+i)*.08,()=>{sol('M-62 -30C-100 40 -90 90 0 92S100 40 62 -30Q0 -14 -62 -30Z',m[2],9);ol('M-62 -30Q-80 -70 -50 -76Q0 -56 50 -76Q80 -70 62 -30Q0 -14 -62 -30Z',m[2],9);text('?',0,34,90)})});
 MW.forEach((m,i)=>{const t0=W('b2','main')-.1+i*.13,t1=W('b2',m[3])-.08;const k=pr(t,t0,.5,E.back);if(t<t0)return;const y0=265+i*185;at(210,lerp(-200,y0,k),1+.18*Math.sin(cl((t-t1)*3)*PI),0,()=>{ol(rr(-78,-72,156,156,28),'rgba(20,8,45,.5)',0);ol(rr(-78,-82,156,156,28),m[2],9);text(m[0],0,2,140)});if(t>t1)drop(m[1],310+[0,0,0,0][i]+(()=>{g0().font='118px Lilita';return g0().measureText(m[1]).width/2})(),y0,118,t,t1,CREAM,{st:.02})});vig(.3)},{c:'#8a5cc9'})}
// ================= m1 militarismo
{const a=s('m1'),z=W('m1','armando');fx('march',a+.2,.8);fx('hit',z,.6);
scene('m1',t=>{rect(grad(0,1080,'#ff8a5c','#ffd98a'));rays(960,900,'rgba(255,255,255,.14)',14,t);hill(760,'#d9694f',40,.004,t*.05);rect('#8f3b4a',-200,850);
 for(let i=0;i<10;i++){const x=((i*260-t*330)%2600+2600)%2600-300;rect('#a34a55',x,930,120,16)}
 [['AUH',240],['DEU',600],['RUS',960],['FRA',1320],['GBR',1680]].forEach(([k,x],i)=>{act(k,t,u=>({x,y:1000+(1-pr(u,a-.2+i*.06,.5,E.back))*500,s:1.12,walk:u*8.2,wa:1,armR:[70,-190+sin(u*16.4)*6],armL:[-40,-128+sin(u*16.4)*8],mouth:i%2?'grr':'flat',brow:.8,look:[.5,0],propR:()=>at(-10,20,1,-1.25,rifle())}))});
 for(let i=0;i<14;i++){const t0=z-.1+i*.09,x=120+((i*733)%1700),k=(t-t0)/.9;if(k<0||k>1.3)continue;const y=lerp(-120,1200,k*k);[()=>bomb(x,y,.9,k*5,t),()=>cannon(x,y,.7,i%2),()=>at(x,y,.9,k*7,rifle())][i%3]()}
 chip('M','MILITARISMO',t,a+.1,RED);vig(.25)},{c:RED})}
{const a=s('m2'),n=W('m2','navios'),r=W('m2','reino'),m=W('m2','construindo'),mm=W('m2','ainda');fx('horn',n,.6);fx('horn',m,.8);fx('splash',a);fx('horn',mm,.9);
scene('m2',t=>{rect(grad(0,1080,'#ff9e7a','#ffe1a6'));ol(ell(960,560,190),'#fff2c4',0);rays(960,560,'rgba(255,255,255,.12)',14,t);for(let i=0;i<4;i++)cloud(((i*620+t*30)%2500)-250,190+i%2*110,1.1,'#fff',.8);
 const g1=K(t,[[a,.7],[n,.7],[n+.5,1.15,E.back],[mm,1.15],[mm+.4,1.32,E.back]]),g2=K(t,[[a,.7],[m,.7],[m+.45,1.25,E.back],[mm+.1,1.25],[mm+.55,1.45,E.back]]);
 const y=740;sea(t,y-10,'#4aa3dc','#3a8fcb','#2f7ab5');
 const bob=x=>sin(t*1.8+x)*10;ship(440,y+bob(0),g1,'#5a6684','DEU',t);ship(1410,y+bob(2),g2,'#b23a4c','GBR',t);act('DEU',t,u=>({x:360,y:y-112*K(u,[[n,.7],[n+.5,1.15,E.back],[mm,1.15],[mm+.4,1.32,E.back]])+sin(u*1.8+440)*10,s:.8,armR:[150,-290],armL:POSE.hips[0],mouth:u<r?'grin':'o',brow:u<r?.5:-.6,look:[1,0],nosh:1}));
 at(1920,0,[-1,1],0,()=>0);act('GBR',t,u=>({x:1300,y:y-112*K(u,[[m,.7],[m+.45,1.25,E.back],[mm+.1,1.25],[mm+.55,1.45,E.back]])+sin(u*1.8+2)*10,s:.85,armL:u>r?[-160,-280]:POSE.hips[0],armR:POSE.hips[1],mouth:u>r?'grin':'flat',brow:.4,look:[-1,0],nosh:1}));
 sea(t+3,y+70);chip('M','MILITARISMO',t,0,RED);
 tag(NOME.DEU,440,1000,t,a+.3,'#56617a',56);tag(NOME.GBR,1410,1000,t,r,'#d5394b',56);vig(.25)},{cut:1})}
// ================= alianças
{const a=s('a1'),b=s('a2'),c=s('a3'),A=[['DEU',W('a1','alemanha')],['AUH',W('a1','áustria')],['ITA',W('a1','itália')]],B=[['FRA',W('a2','frança')],['RUS',W('a2','rússia')],['GBR',W('a2','reino')]];[...A,...B].forEach(q=>fx('pop',q[1]-.1));const m1=W('a3','mexeu'),m2=W('a3','mexeu',1);fx('hit',m1);fx('fight',m2,.9);
scene('a1',t=>{const sp=pr(t,a,.7);rect('#e76f51');X.g.save();X.g.beginPath();X.g.moveTo(960+90,-200);X.g.lineTo(2400,-200);X.g.lineTo(2400,1300);X.g.lineTo(960-90,1300);X.g.fillStyle='#2f6fd8';X.g.fill();X.g.restore();rays(960,560,'rgba(255,255,255,.07)',18,t);rect('rgba(25,10,60,.28)',-200,880);line([[1038,-60],[882,1140]],INK,18);line([[1038,-60],[882,1140]],CREAM,8);
 const fgt=t>m2;
 const row=(R,x0,d)=>R.forEach(([k,t0],i)=>{const dir=d;act(k,t,u=>{const push=k=='FRA'?pr(u,m1,.18,E.out)*(1-pr(u,m1+.25,.5)):0,sh=k=='ITA'?pr(u,m1-.2,.2,E.out)*(1-pr(u,m1+.15,.5)):0;const ch=pr(u,m2-.05,.45,E.in);const X0=x0+i*270;return{x:lerp(X0,960+(X0-960)*.42,ch)+sh*70*0+push*60,y:990+(1-pr(u,(dir>0?W('a1','um')-.5:W('a2','outro')-.6)+i*.12,.55,E.back))*640-(u>c?abs(sin(u*10+i))*14:0)-(u>t0-.1&&u<t0+.45?sin((u-t0+.1)/.55*PI)*70:0),s:1.1,lean:push*.3-(u>m1+.2&&u<m2?dir*-.05:0),pose:u>m1+.3?(dir>0?[[-70,-240],[170,-250]]:[[-170,-250],[70,-240]]):[[-134,-150],[134,-150]],look:[u>c?dir:sin(u*2+i)*.5,0],mouth:u>m1+.3?'shout':'smile',brow:u>c?1:0,steam:u>m1+.3&&i==1}})});
 row(A,190,1);row(B,1190,-1);
 if(t>m1-.15&&t<m1+.6){boom(980,700,t,m1,.6,.5)}
 if(fgt){const k=pr(t,m2+.15,.4,E.back);at(960,720,k,0,()=>{for(let i=0;i<16;i++){const q=i/16*TAU+t*1.5,r=250+30*sin(t*11+i*2);ol(ell(cos(q)*r*1.25,sin(q)*r*.75,105),'#fff',10)}g0().fillStyle='#fff';g0().beginPath();g0().ellipse(0,0,330,215,0,0,TAU);g0().fill();for(let i=0;i<6;i++){const q=t*3.3+i*1.05,r=240+50*sin(t*9+i);const xx=cos(q)*r*1.2,yy=sin(q)*r*.7;[()=>ol(star(xx,yy,5,46,20,t*4),YEL,7),()=>ol(ell(xx,yy,36),'#ffcfae',8),()=>at(xx,yy,1,t*5,()=>ol(rr(-52,-20,104,40,16),'#2a2036',7))][i%3]()}big('POW!',0,10,170,t,m2+.45,RED,{f:'Bangers',r:-.08})})}
 if(t<m1){big('TRÍPLICE ALIANÇA',480,300,98,t,W('a1','tríplice'),CREAM);big('TRÍPLICE ENTENTE',1440,300,98,t,W('a2','tríplice'),CREAM);A.forEach(([k,t0],i)=>tag(NOME[k],190+i*270,[1032,1032,1032][i],t,t0,INK,k=='AUH'?30:38,{r:0}));B.forEach(([k,t0],i)=>tag(NOME[k],1190+i*270,1032,t,t0,INK,38,{r:0}))}
 else{drop('MEXEU COM UM...',960,210,110,t,m1,CREAM);if(t>m2)drop('MEXEU COM TODOS!',960,340,140,t,m2+.1,YEL)}
 chip('A','ALIANÇAS',t,a+.1,BLUE);vig(.25)},{c:BLUE})}
// ================= imperialismo – bolo-mundo
const wedge=(x,y,r,a0,a1,c,h)=>{const p=(q,yy=0)=>[x+cos(q)*r,y+sin(q)*r*.42+yy];const pts=[];for(let i=0;i<=14;i++)pts.push(a0+(a1-a0)*i/14);const side=P(z=>{z.moveTo(x,y);z.lineTo(...p(a0));pts.forEach(q=>z.lineTo(...p(q)));z.lineTo(x,y);z.lineTo(x,y+h);pts.slice().reverse().forEach(q=>z.lineTo(...p(q,h)));z.lineTo(x,y+h);z.closePath()});
 const body=P(z=>{z.moveTo(...p(a0));pts.forEach(q=>z.lineTo(...p(q)));pts.slice().reverse().forEach(q=>z.lineTo(...p(q,h)));z.closePath()});const f1=poly([[x,y],p(a0),p(a0,h),[x,y+h]]),f2=poly([[x,y],p(a1),p(a1,h),[x,y+h]]);ol(f1,'#e8b36a',8);ol(f2,'#d99a50',8);ol(body,'#f2c27c',8);const band=pts.map(q=>p(q,h*.5));line(band,'#ff8fa8',12);const top=P(z=>{z.moveTo(x,y);pts.forEach(q=>z.lineTo(...p(q)));z.closePath()});ol(top,c,8);const m=(a0+a1)/2;ol(ell(x+cos(m)*r*.62,y+sin(m)*r*.26-14,17),RED,6)};
{const a=s('i1'),b=s('i2'),bo=W('i1','bolo'),g1=W('i2','reino'),g2=W('i2','frança'),d=W('i2','alemanha'),q=W('i2','queria');fx('ding',bo);fx('slice',g1+.1);fx('slice',g2+.1);fx('run',d,.7);fx('sad',W('i2','tarde')+.5,.8);fx('hit',q);
const SL=[[-.2,1.15,'#e35765','GBR'],[1.15,2.35,'#4d74e0','FRA'],[2.35,2.95,'#ffd23c','x'],[2.95,3.5,'#8cc06a','x'],[3.5,4.3,'#2fae9f','x'],[4.3,5.1,'#c98bff','x'],[5.1,6.083,'#ff9f5a','x']];
scene('i1',t=>{rect(grad(0,1080,'#ff9f43','#ffd9a0'));rays(960,640,'rgba(255,255,255,.13)',18,t);
 for(let i=0;i<13;i++){const x=i*170-40;ol(poly([[x,-20],[x+130,-20],[x+65,95+sin(t*3+i)*6]]),[RED,YEL,TEAL,BLUE][i%4],7)}
 const z=1;const arr=t>b-.2;
 // convidados
 act('GBR',t,u=>({x:400,y:1010+(1-pr(u,a+.1,.6,E.back))*600,s:1.25,armR:u>g1?[118,-215]:[120,-170],armL:POSE.hips[0],look:[1,.3],mouth:u>g1+.6?'grin':'smile',brow:-.3,browUp:.5,blush:u>g1}));
 act('FRA',t,u=>({x:1400,y:1010+(1-pr(u,a+.25,.6,E.back))*600,s:1.25,armL:u>g2?[-118,-215]:[-120,-170],armR:POSE.hips[1],look:[-1,.3],mouth:u>g2+.6?'grin':'smile',browUp:.5,blush:u>g2}));
 // mesa
 const dk=pr(t,a-.1,.6,E.back);at(0,(1-dk)*700,1,0,()=>{ol(ell(960,850,470,92),'#fff',10);ol(P(p=>{p.moveTo(490,850);p.quadraticCurveTo(500,1100,470,1200);p.lineTo(1450,1200);p.quadraticCurveTo(1420,1100,1430,850);p.ellipse(960,850,470,92,0,0,PI);p.closePath()}),'#fff3f3',10);for(let i=0;i<7;i++)ol(ell(560+i*133,952+sin(i/6*PI)*22,20),RED,0)},0);
 // o globo vira bolo
 const mo=pr(t,bo-.5,.6,E.back);
 const cake=()=>{ol(ell(960,840,330,62),'#c9d3ea',9);const ord=[...SL].sort((u,v)=>sin((u[0]+u[1])/2)-sin((v[0]+v[1])/2));const tk={GBR:pr(t,g1+.1,.7),FRA:pr(t,g2+.1,.7)};for(const w of ord){const k=tk[w[3]]||0;if(k>0)continue;wedge(960,690,280,w[0],w[1],w[2],120)}for(const w of SL){const k=tk[w[3]];if(!k)continue;const to=w[3]=='GBR'?[455,655]:[1395,655];at(lerp(960,to[0],k),lerp(690,to[1],k)-sin(k*PI)*230,lerp(1,.68,k),0,()=>wedge(0,0,280,w[0],w[1],w[2],120))}};
 if(mo<1&&t<bo+.2)at(960,610+sin(t*2)*10,(1-cl(mo))*dk,0,()=>{globe(0,0,250,t*50)});if(mo>0)at(960,840,mo,0,()=>{g0().translate(-960,-840);cake()});
 // Alemanha chega atrasada
 act('DEU',t,u=>{const x=K(u,[[d-.1,2200],[d+1.0,1715,E.out]]);const ru=1-pr(u,d+.7,.4),an=u>q-.1;return{x:u<d-.1?2400:x,y:1075-(an?abs(sin(u*14))*22:0),s:1.32,flip:0,walk:u*22,wa:ru,pose:an?POSE.fist:u>d+1?[[-105,-190],[95,-190]]:[[-120,-200],[100,-150]],look:[-.8,an?0:.4],brow:an?1:-1,mouth:an?'shout':u>d+1?'sad':'o',steam:an,sweat:ru>.3,propL:an?null:()=>{ol(ell(0,-20,58,16),'#fff',7);if(u>d+.9)ol(ell(4,-28,10,7),'#f2c27c',4)}}});
 chip('I','IMPERIALISMO',t,a+.1,ORG);if(!arr){tag('ÁFRICA',600,360,t,W('i1','áfrica')-.1,'#b5522e',66);tag('ÁSIA',1320,360,t,W('i1','ásia')-.1,'#b5522e',66)}else{if(t>q)drop('EU QUERO MAIS!',960,300,150,t,q,YEL)}vig(.2)},{c:ORG})}
// globo
import * as d3 from 'd3-geo';import * as tc from 'topojson-client';
const land=tc.feature(...(()=>{const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json'));return[w,w.objects.land]})());
export const globe=(x,y,r,rot,tilt=-12,pts)=>{const p=d3.geoOrthographic().rotate([-rot,tilt]).translate([x,y]).scale(r).precision(.8);const b=ell(x,y,r);ol(b,'#4fb3e8',0);const path=new X.Path2D(d3.geoPath(p).digits(1)(land)||'M0 0');X.g.save();X.g.clip(b);ol(path,'#7ccf6b',4);X.g.restore();shade(b,r*.22,r*.1,.2);ol(b,null,10);if(pts)for(const[lon,la,f]of pts){const v=d3.geoDistance([lon,la],[rot,-tilt]);if(v<1.45)f(...p([lon,la]))}};
// ================= nacionalismo
{const a=s('n1'),so=W('n1','sonhavam'),li=W('n1','independência');fx('crack',li);fx('cheer',li+.15,.8);
scene('n1',t=>{const L0=pr(t,li,.4);rect(grad(0,1080,'#2d7d4f','#9be07a'));rays(960,900,`rgba(255,255,255,${.06+.14*L0})`,16,t);hill(820,'#3f9a55',30);rect('#2b6b45',-200,900);
 act('AUH',t,u=>({x:960,y:860+K(u,[[li+.1,0],[li+.6,230,E.back]]),s:1.4,armL:[-110,-262],armR:[110,-262],brow:u>li?-1:.8,mouth:u>li?'o':'grr',look:[sin(u*2)*.8,.8],sweat:u>li,nosh:1}));ground(840,'#2b6b45','#3f9a55');
 const ps=[['POV',330],['MUL',660],['POV2',1260],['SRB',1590]];
 ps.forEach(([k,x],i)=>act(k,t,u=>{const f=pr(u,li,.35,E.back);return{x,y:1010-f*0-(u>li?abs(sin((u-li)*7+i))*70:0),s:1.12,armL:lerp([-104,-200],[-112,-318],f),armR:lerp([104,-200],[112,-318],f),look:[0,u>so&&u<li?-1:0],mouth:u>li?'grin':u>so?'smile':'sad',brow:u>li?0:-.8,propR:u>li?()=>{waveFlag2([RED,BLUE,ORG,YEL][i],0,-110,95,u+i)}:null}}));
 for(let j=0;j<2;j++){const x0=j?1260:330,x1=j?1590:660;const n=9;for(let i=0;i<n;i++){const u=(i+.5)/n,br=L0*(t-li)*900,x=lerp(x0+110,x1-110,u),y=790+sin(u*PI)*60;const dy=t>li?(t-li)*(t-li)*1500-(t-li)*(500+300*rnd(i)):0,dx=t>li?(u-.5)*(t-li)*700:0;at(x+dx,y+dy,1,(i%2?.4:0)+(t>li?(t-li)*8*(rnd(i)-.5):0),()=>{line([[-14,0],[14,0]],INK,i%2?20:34);line([[-14,0],[14,0]],'#aab2cc',i%2?9:20)})}if(t<li+.4)boom((x0+x1)/2,830,t,li,.6,.6)}
 chip('N','NACIONALISMO',t,a+.1,GRN);if(t>li)drop('LIBERDADE!',1090,215,170,t,li+.1,YEL);vig(.25)},{c:GRN})}
export const waveFlag2=(c,x,y,w,t)=>{line([[x,y],[x,y+w*1.4]],INK,14);line([[x,y],[x,y+w*1.4]],'#a8683a',6);const p=P(q=>{q.moveTo(x,y);for(let i=0;i<=8;i++)q.lineTo(x+w*i/8,y+sin(t*7-i*.7)*6*i/8);for(let i=8;i>=0;i--)q.lineTo(x+w*i/8,y+w*.6+sin(t*7-i*.7)*6*i/8);q.closePath()});ol(p,c,7)};
{const a=s('n2'),sv1=W('n2','sérvia'),un=W('n2','unir'),d=W('n2','dentro');fx('whoosh',a);fx('pop',sv1);fx('swell',un,.5);fx('hit',d);
scene('n2',t=>{const z=K(t,[[a-.2,1.2],[a+1.1,3.0]]);const T=[1120,745];const cx=K(t,[[a-.2,960],[a+1.1,1085]]),cy=K(t,[[a-.2,560],[a+1.1,735]]);cam(cx,cy,z,0,()=>{map('a',k=>k=='AUH'?'#f0a63c':k=='SRB'?'#ff5a3c':k=='MNE'?'#d9a07a':NEU,z,{sea:'#58b7e6'});
  const k=pr(t,un,.8);for(const[x,y]of[[1035,762],[985,728],[1075,712]])arrow([[1115,770],[lerp(1115,x,.5),770-46],[x,y]],k,'#ff5a3c',9);if(t>d)for(const[x,y]of[[1042,765],[990,728],[1062,720],[1020,745]])at(x,y,pop(t,d-.1+rnd(x)*.3)*.33,0,()=>{ol(ell(0,0,40,36),'#ffcfae',9);ol(ell(-13,-4,6),INK,0);ol(ell(13,-4,6),INK,0);ol('M-14 16Q0 6 14 16',null,6)})});
 act('SRB',t,u=>({x:1330+0*u,y:1010+(1-pr(u,sv1-.15,.6,E.back))*600,s:1.02,armL:u>un?[-170,-262]:POSE.hips[0],armR:u>un?[150,-262]:POSE.hips[1],look:[-1,-.3],mouth:u<d?'grin':'grr',brow:u<d?.2:1}));
 act('AUH',t,u=>({x:420,y:1060+(1-pr(u,W('n2','muitos')-.2,.6,E.back))*700,s:1.5,armR:[160,-120],armL:[-150,-160],look:[1,.2],mouth:'grr',brow:1,steam:u>d}));
 tag('BÁLCÃS',1500,250,t,W('n2','bálcãs')-.1,GRN,90);tag('SÉRVIA',1330,1040,t,sv1,'#c9443f',54);tag('ÁUSTRIA-HUNGRIA',960,215,t,W('n2','áustria')-.1,'#c97a12',62);
 chip('N','NACIONALISMO',t,0,GRN);vig(.35)},{cut:1})}
{const a=s('n3'),f=W('n3','faísca');fx('creak',a,.7);fx('fuse',f-.3,.8);
scene('n3',t=>{rect('#1a1038');at(960,560,1,0,()=>{g0().fillStyle=rad(0,60,900,'#6a3fb0','#3a2278','#1a1038');g0().fillRect(-1300,-900,2600,1900)});ol(ell(960,960,620,80),'#4a2f8c',0);const z=K(t,[[a-.2,1],[f+1.4,1.16]]);cam(960,600,z,0,()=>{const j=.5+pr(t,a,2.5)*1.6;
 MW.forEach((m,i)=>{const k=pr(t,a-.2+i*.13,.6,E.in);if(k<1)at(lerp([300,700,1220,1620][i],960,k),lerp(-100,470,k),1-.4*k,k*3,()=>{ol(rr(-78,-82,156,156,28),m[2],9);text(m[0],0,2,140)})});
 barrel(960+sin(t*47)*3*j,690,1.45+sin(t*9)*.012*j,t,{r:sin(t*37)*.012*j,fuse:1});
 act('POMBO',t,u=>({x:360,y:1000,s:1.15,look:[K(u,[[a+1.6,.9],[a+1.9,1]]),K(u,[[a+1.2,-.2],[f,-.9]])],brow:-1,browUp:.6,wL:.5+.1*sin(u*20),wR:.7+.1*sin(u*21)}));
 const k=pr(t,f-.35,1.9,E.sine);if(t>f-.35){spark(lerp(1950,1132,k),lerp(120,470,k)+sin(k*9)*50*(1-k),t,1.1)}});vig(.6);if(t>f-.1)big('FALTAVA A FAÍSCA...',960,150,120,t,f-.1,YEL)},{c:'#1a1038'})}

const W=1080,H=1920,TAU=Math.PI*2,INK='#1a1138';
const cv=document.getElementById('c'),g=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k;
const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const el=x=>x<=0?0:x>=1?1:1+Math.pow(2,-9*x)*Math.sin((x*9-.75)*TAU/3)*-1*-1*(x<1?1:0);
const pop=(t,t0,d=.55)=>{const x=(t-t0)/d;return x<=0?0:x>=1?1:1-Math.pow(2,-9*x)*Math.cos(x*9*TAU/3.2)};
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
function fs(fill,lw=8,st=INK){if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.lineJoin='round';g.lineCap='round';g.stroke()}}
function ell(x,y,a,b,r=0){g.beginPath();g.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,TAU)}
function circ(x,y,r){ell(x,y,r,r)}
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function line(...p){g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1])}
function at(x,y,s,r,f){g.save();g.translate(x,y);g.rotate(r||0);if(Array.isArray(s))g.scale(...s);else g.scale(s,s);f();g.restore()}
function limb(x1,y1,x2,y2,w,c){line(x1,y1,x2,y2);g.lineCap='round';g.lineWidth=w+14;g.strokeStyle=INK;g.stroke();g.lineWidth=w;g.strokeStyle=c;g.stroke()}
function txt(s,x,y,sz,c='#fff',o={}){g.font=`${sz}px ${o.font||'Lilita'}`;g.textAlign=o.al||'center';g.textBaseline='middle';g.lineJoin='round';
  if(o.max){const w=g.measureText(s).width;if(w>o.max)g.font=`${sz*o.max/w}px ${o.font||'Lilita'}`}
  if(o.st!==0){g.lineWidth=o.st||sz*.2;g.strokeStyle=o.sc||INK;g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)}
function star(x,y,r1,r2,n,rot,c,lw=10){g.beginPath();for(let i=0;i<n*2;i++){const r=i%2?r2:r1*(1+.18*(rnd(i)-.5)),a=rot+i*Math.PI/n;g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}g.closePath();fs(c,lw)}
function eye(x,y,r,lx,ly,bl){ // olho pedunculado com faixa central
  circ(x,y,r);const q=g.createRadialGradient(x-r*.3,y-r*.4,r*.1,x,y,r);q.addColorStop(0,'#fff4ff');q.addColorStop(1,'#cfa8e6');fs(q,8);
  g.save();circ(x,y,r-4);g.clip();g.fillStyle='#a573cf';g.globalAlpha=.55;g.save();g.translate(x,y);g.rotate(-.25);g.fillRect(-r,-r*.13,r*2,r*.26);g.restore();g.globalAlpha=1;
  circ(x+lx*r*.4,y+ly*r*.4,r*.42);g.fillStyle=INK;g.fill();circ(x+lx*r*.4-r*.13,y+ly*r*.4-r*.15,r*.15);g.fillStyle='#fff';g.fill();
  if(bl>0){g.fillStyle='#3f8fd6';g.fillRect(x-r,y-r,r*2,r*2*bl)}g.restore();
  if(bl>0){circ(x,y,r);fs(null,8)}}
function blotch(x1,y1,x2,y2,w,n,sd){for(let i=0;i<n;i++){const k=(i+.5)/n;ell(mix(x1,x2,k)+(rnd(sd+i)-.5)*w*.3,mix(y1,y2,k)+(rnd(sd+i+9)-.5)*w*.5,w*.17,w*.12,rnd(sd+i)*3);g.fillStyle='#fff3dc';g.fill()}}
function club(x,y,a,s,glove){at(x,y,s,a,()=>{
  if(glove){g.beginPath();g.moveTo(-50,-38);g.lineTo(-10,-44);g.bezierCurveTo(20,-95,125,-80,122,0);g.bezierCurveTo(122,75,20,85,-8,44);g.lineTo(-50,38);g.closePath();fs('#e8232f',9);
    ell(28,-34,36,22,-.3);fs('#ff4b50',7);rr(-62,-44,34,88,10);fs('#fff',8);ell(75,-38,18,9,.5);g.fillStyle='#ffb0ac';g.fill()}
  else{g.beginPath();g.moveTo(-45,-24);g.bezierCurveTo(0,-75,95,-70,98,0);g.bezierCurveTo(98,70,0,78,-45,24);g.closePath();const q=g.createLinearGradient(0,-60,0,60);q.addColorStop(0,'#ff8b45');q.addColorStop(1,'#d3282f');fs(q,9);
    ell(42,-32,26,10,.15);g.fillStyle='#ffd2a0';g.fill();g.beginPath();g.moveTo(20,58);g.quadraticCurveTo(70,95,118,62);fs(null,16);g.lineWidth=7;g.strokeStyle='#ff8b45';g.stroke()}})}
function arm(p,far,glove,t){const sx=far?285:235,sy=far?15:45,b=Math.sin(t*3+(far?1:0))*.05;
  const a1=mix(-.75,-.1,p)+b,a2=mix(1.45,-.04,p)+b,l1=150,l2=mix(125,190,p);
  const ex=sx+Math.cos(a1)*l1,ey=sy+Math.sin(a1)*l1,cx=ex+Math.cos(a2)*l2,cy=ey+Math.sin(a2)*l2;
  if(far)g.filter='brightness(.72)';
  limb(ex,ey,cx,cy,48,'#e4572e');blotch(ex,ey,cx,cy,48,3,40);
  limb(sx,sy,ex,ey,72,'#b8322f');blotch(sx,sy,ex,ey,72,5,3);circ(ex,ey,30);fs('#ff8b45',8);
  club(cx,cy,a2,far?.95:1.1,glove);g.filter='none';return[cx,cy]}
// personagem de perfil, olhando para a direita
function mantis(o){const t=o.t,p=o.punch||0,p2=o.punch2||0,lx=o.lx??.6,ly=o.ly??0;
 const bl=o.blink??((t%3.3)<.13?1:0);
 at(o.x,o.y+Math.sin(t*2.2)*8*o.s,o.flip?[-o.s,o.s]:o.s,(o.rot||0)-p*.03,()=>{g.translate(p*30,0);
  // cauda
  for(const[a,c]of[[2.5,'#d92f45'],[2.85,'#2f66d8'],[3.2,'#14916f'],[3.55,'#d92f45']])at(-400,70,1,a+Math.sin(t*2)*.06,()=>{ell(95,0,95,38);fs(c,8);ell(125,0,40,17);g.fillStyle='#fff';g.globalAlpha=.75;g.fill();g.globalAlpha=1});
  // pleópodes e pernas
  for(let i=0;i<6;i++)at(-330+i*62,130-Math.sin(i/6*3)*25,1,Math.sin(t*7+i*.8)*.35+.15,()=>{ell(0,42,20,50);fs(i%2?'#c62f55':'#2b56d0',7);ell(0,60,8,18);g.fillStyle='#7fe1ff';g.fill()});
  for(let i=0;i<3;i++){const k=Math.sin(t*6+i*2)*16;line(60+i*48,95,90+i*52+k,165,70+i*56+k*1.5,235);g.lineWidth=24;g.strokeStyle=INK;g.stroke();g.lineWidth=11;g.strokeStyle='#ff9d3b';g.stroke()}
  arm(p2,true,o.gloves,t);
  // abdômen
  for(let i=0;i<8;i++){const x=-385+i*60,y=62-Math.sin(i/8*Math.PI)*42+Math.sin(t*2.2-i*.5)*5,h=78+i*7;
   ell(x,y,58,h,-.12);const q=g.createLinearGradient(0,y-h,0,y+h);q.addColorStop(0,'#35d39a');q.addColorStop(.6,'#12936f');q.addColorStop(1,'#0c5f63');fs(q,8);
   g.beginPath();g.ellipse(x+4,y,40,h-14,-.12,-1.2,1.0);g.lineWidth=8;g.strokeStyle='#b5f27a';g.globalAlpha=.75;g.stroke();g.globalAlpha=1}
  // carapaça
  g.save();g.translate(155,-15);g.rotate(-.55);ell(0,0,195,132);const q=g.createLinearGradient(0,-130,0,130);q.addColorStop(0,'#7fd957');q.addColorStop(.55,'#2f9e57');q.addColorStop(1,'#126a58');fs(q,9);
  ell(0,0,190,127);g.clip();for(const[x,y,a,b]of[[95,-60,30,22],[145,-15,26,32],[90,5,32,24],[55,-70,20,15],[120,45,30,20],[50,45,22,17],[165,30,16,20]]){ell(x,y,a,b,.4);g.fillStyle='#7a3d1f';g.fill();g.lineWidth=9;g.strokeStyle='#fff3dc';g.stroke()}
  ell(-60,-85,90,18,-.12);g.fillStyle='#fff';g.globalAlpha=.3;g.fill();g.restore();
  if(o.inner)o.inner();
  // escama antenal
  at(330,-65,1,.95+Math.sin(t*2.5)*.08,()=>{ell(45,0,85,46);fs('#e53a35',8);ell(42,-3,63,29);fs('#2f8f3c',0);ell(48,-4,38,15);g.fillStyle='#143a1d';g.fill()});
  // antenas
  for(let i=0;i<3;i++){const w=Math.sin(t*2.6+i)*28;g.beginPath();g.moveTo(330,-165);g.bezierCurveTo(430,-190-i*30,500,-230-i*45+w,590-i*30,-215-i*75+w*1.6);g.lineWidth=20;g.strokeStyle=INK;g.stroke();g.lineWidth=9;g.strokeStyle=i%2?'#ff5a3c':'#ffc93c';g.stroke()}
  // cabeça
  limb(278,-190,240,-275,30,'#2f7fd0');limb(312,-190,345,-280,30,'#2f7fd0');
  ell(295,-155,88,68,.1);const h=g.createLinearGradient(0,-220,0,-90);h.addColorStop(0,'#58c4f5');h.addColorStop(1,'#2466c4');fs(h,9);
  if(o.mouth==='o'){ell(325,-128,15,20);fs('#7d1230',7)}else{g.beginPath();g.moveTo(285,-142);g.quadraticCurveTo(325,-92,362,-148);g.closePath();fs('#7d1230',7)}
  ell(262,-140,16,9);g.fillStyle='#ff8fae';g.globalAlpha=.8;g.fill();g.globalAlpha=1;
  eye(230,-305,56,lx,ly,bl);eye(355,-308,56,o.lx2??lx,o.ly2??ly,bl);
  if(o.angry){line(180,-385,280,-350);fs(null,15);line(405,-388,312,-350);fs(null,15)}
  if(o.belt){at(20,75,1,-.1,()=>{rr(-85,-42,170,84,20);fs('#ffd23f',9);circ(0,0,30);fs('#fff2b0',6);star(0,0,22,10,5,-1.57,'#e8232f',0)})}
  arm(p,false,o.gloves,t);
 })}

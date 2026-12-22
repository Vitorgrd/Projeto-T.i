// uso: node render.js saida.mp4            (vídeo mudo; 'seg 0 4' = parte 1 de 4)  |  node render.js folha.png 1.2 5 7.6 ...  (quadros de teste)
const{chromium}=require('playwright'),{spawn}=require('child_process'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const srv=http.createServer((q,r)=>fs.readFile(path.join(__dirname,path.basename(q.url.split('?')[0])),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.setHeader('content-type',q.url.endsWith('html')?'text/html':q.url.endsWith('js')?'text/javascript':'application/octet-stream');r.end(d)})).listen(0,'127.0.0.1');
await new Promise(r=>srv.on('listening',r));const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto(`http://127.0.0.1:${srv.address().port}/anim.html`);await p.evaluate(()=>window.ready);
const[out,...av]=process.argv.slice(2),fps=30,seg=av[0]=='seg'?av.slice(1).map(Number):[0,1],ts=av[0]=='seg'?[]:av,dur=JSON.parse(fs.readFileSync(__dirname+'/events.json')).dur;
const T=ts.length?ts.map(Number):Array.from({length:Math.round(dur*fps)},(_,i)=>i/fps).filter((_,i,A)=>Math.floor(i*seg[1]/A.length)==seg[0]);
const a=ts.length?['-vf',`scale=360:-1,tile=6x${Math.ceil(T.length/6)}`,'-frames:v','1']:['-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv'];
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',''+fps,'-i','-',...a,out],{stdio:['pipe','inherit','inherit']});
for(const t of T){const d=Buffer.from(await p.evaluate(t=>window.shot(t),t),'base64');if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));await b.close();srv.close()})();

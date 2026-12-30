const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const D=__dirname,b64=f=>fs.readFileSync(D+'/'+f).toString('base64');
(async()=>{const mode=process.argv[2],J=JSON.parse(fs.readFileSync(D+'/timeline.json'));const br=await chromium.launch();
const open=async()=>{const p=await br.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent(`<style>@font-face{font-family:Anton;src:url(data:font/ttf;base64,${b64('Anton.ttf')})}</style><canvas id=c width=1080 height=1920></canvas><span style="font-family:Anton">a</span>`);
await p.addScriptTag({content:fs.readFileSync(D+'/scene.js','utf8')+`;const TL=${JSON.stringify(J.tl)},DUR=${J.dur};c=document.getElementById('c').getContext('2d',{willReadFrequently:true});window.F=(t,q)=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',q).slice(23)}`});await p.evaluate(()=>document.fonts.load('40px Anton'));return p};
if(mode==='still'){const p=await open();for(const t of process.argv.slice(3))fs.writeFileSync(`${D}/st/${(+t).toFixed(2).padStart(6,'0')}.jpg`,Buffer.from(await p.evaluate(t=>F(t,.85),+t),'base64'))}
else{const FPS=30,N=Math.floor(J.dur*FPS),K=4;await Promise.all([...Array(K).keys()].map(async k=>{const p=await open(),a=Math.floor(N*k/K),b=Math.floor(N*(k+1)/K);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',`${D}/part${k}.mp4`],{stdio:['pipe',2,2]});
for(let i=a;i<b;i++){const d=Buffer.from(await p.evaluate(t=>F(t,.93),i/FPS),'base64');if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r));if((i-a)%300===0)console.log(k,i-a,b-a)}
ff.stdin.end();await new Promise(r=>ff.on('close',r))}))}
await br.close()})();

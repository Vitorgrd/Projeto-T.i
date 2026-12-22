// node render.js outdir k n [step] | list=f1,f2
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,dir,k,n,list]=process.argv;fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>window.ready);
const N=await p.evaluate(()=>Math.round(TL.dur*30));let F=list?list.split(',').map(Number):[...Array(N).keys()];F=F.filter((_,i)=>i%n==k);const t0=Date.now();
for(let i=0;i<F.length;i+=4){const c=F.slice(i,i+4);const r=await p.evaluate(c=>c.map(f=>{try{return frame(f).toDataURL('image/jpeg',.94)}catch(e){return 'ERR '+f+' '+e.message}}),c);r.forEach((d,j)=>d.startsWith('ERR')?console.log(d):fs.writeFileSync(`${dir}/${String(c[j]).padStart(5,'0')}.jpg`,Buffer.from(d.slice(23),'base64')))}
console.log(k,F.length,'frames',(Date.now()-t0)/F.length,'ms/f');await b.close()})()

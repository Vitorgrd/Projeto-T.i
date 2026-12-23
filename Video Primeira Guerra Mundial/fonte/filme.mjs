import * as X from './lib.mjs';import {SC,DUR,FX,fx} from './cenas1.mjs';
const c2=await import('./cenas2.mjs').catch(e=>{if(process.env.P)return;throw e});
SC.sort((a,b)=>a.t-b.t);export const ready=1;export {DUR,FX,SC};
SC.slice(1).forEach(s=>{if(!s.cut)fx('whoosh',s.t-.3,.45)});
const D=.36;
const wipe=(t,T,c)=>{const g=X.g,k=(t-T)/D;if(k<-1||k>1)return;const cs=[X.INK,c,X.CREAM,c];g.save();for(let i=0;i<4;i++){const d=i*.13;const f=X.E.io(X.cl((k+1-d)/(1-.39)))*2700-400,b=X.E.io(X.cl((k-d*.0-.0-(.39-d)*1)/(1-.39)))*2700-400;if(f<=b)continue;g.fillStyle=cs[i];g.beginPath();g.moveTo(b+200,-10);g.lineTo(f+200,-10);g.lineTo(f-200,1090);g.lineTo(b-200,1090);g.fill()}g.restore()};
export const frame=(g,t)=>{X.setG(g);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.setLineDash([]);let i=0;while(i<SC.length-1&&SC[i+1].t<=t)i++;g.save();SC[i].f(t);g.restore();for(const s of SC.slice(1))if(!s.cut&&Math.abs(t-s.t)<=D)wipe(t,s.t,s.c);if(t<.25)X.alpha(1-t/.25,()=>X.rect('#000'));if(t>DUR-.6)X.alpha(X.cl((t-DUR+.6)/.55),()=>X.rect('#000'))};

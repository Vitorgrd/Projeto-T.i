import json,re,numpy as np,soundfile as sf
R=json.load(open('roteiro.json'));t=0.5;out={};SR=48000;aud=[]
wt=lambda s:sum(5.5 if c.isdigit() else 1 for c in s)
for id,tx,gap in R:
    a,sr=sf.read(f'tts/n_{id}.wav');d=len(a)/sr
    n=int(.02*sr);e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)]);q=e<.012
    sil=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)>=5 and i>3 and j<len(q)-3:sil.append((i*.02,j*.02))
            i=j
        else:i+=1
    W=tx.split();pos=[];c=0;tot=sum(wt(w)+1+(3 if w[-1] in ',.:!?' else 0) for w in W)
    for w in W:pos.append(c/tot*d);c+=wt(w)+1+(3 if w[-1] in ',.:!?' else 0)
    an=[(0,.03)];k=0
    for i in range(1,len(W)):
        if W[i-1][-1] in ',.:!?':
            p=np.interp(pos[i],[x[0] for x in an]+[d],[x[1] for x in an]+[d])
            cs=[s for s in sil if s[1]>an[-1][1]+.15 and abs(s[1]-p)<.8]
            if cs:an.append((pos[i],min(cs,key=lambda s:abs(s[1]-p))[1]))
    an.append((d,d));tt=np.interp(pos,[x[0] for x in an],[x[1] for x in an])
    out[id]=dict(s=round(t,3),e=round(t+d,3),tx=tx,w=[[w,round(t+float(x),3)] for w,x in zip(W,tt)])
    aud.append((t,a,sr));t+=d+gap+.12
T=t;N=np.zeros(int((T+.5)*SR))
from scipy.signal import resample_poly
for s,a,sr in aud:
    x=resample_poly(a,2,1);i=int(s*SR);N[i:i+len(x)]+=x
sf.write('voz.wav',N,SR)
n=SR//60;env=[float(np.sqrt((N[i:i+n]**2).mean())) for i in range(0,len(N)-n,n)]
env=np.convolve(env,[.25,.5,.25],'same');env=np.clip(env/np.percentile(env[env>.01],88),0,1)
json.dump(dict(dur=T,lines=out,env=[round(float(x),2) for x in env]),open('app/tl.json','w'),ensure_ascii=False)
ts=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x//60%60,x%60,x*1000%1000)
S=[];
for id,l in out.items():
    ch=[];cur=[]
    for w in l['w']:
        cur.append(w)
        L=sum(len(x[0])+1 for x in cur)
        if L>62 or (L>30 and w[0][-1] in ',.:!?'):ch.append(cur);cur=[]
    if cur:
        if ch and sum(len(x[0])+1 for x in cur)<16:ch[-1]+=cur
        else:ch.append(cur)
    for i,c in enumerate(ch):S.append((c[0][1],ch[i+1][0][1]-.02 if i+1<len(ch) else l['e'],' '.join(x[0] for x in c)))
open('legendas.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n' for i,(a,b,x) in enumerate(S)))
print(T,{k:v['s'] for k,v in out.items()})

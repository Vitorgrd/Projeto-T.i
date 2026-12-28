import re,json,subprocess,numpy as np,soundfile as sf
src=open(__file__.replace('falas.py','cortes.txt')).read();ns={};exec(src,ns);sr=24000;h=int(.01*sr)
for tab,f in((ns['C'],'elvis'),(ns['O'],'orrun')):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'el/{f}.mp3','-ac','1','-ar',str(sr),f'el/{f}.wav'],check=True)
    x,_=sf.read(f'el/{f}.wav');e=np.array([20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-6) for i in range(0,len(x)-h,h)]);ks=list(tab);
    e=np.convolve(e,np.ones(3)/3,'same')
    for i,k in enumerate(ks):
        a,b=tab[k];n=b-a;lim=0 if i==0 else tab[ks[i-1]][0]+.5
        j=int(a*100)
        while j>lim*100 and j>int(a*100)-90 and e[min(j,len(e)-1)]>-50:j-=1
        a2=max(0,j/100-.03) if j<int(a*100) else a;b2=min(b,len(x)/sr);n=b2-a2
        fim=e[int(b2*100)-3:int(b2*100)].max();y=x[int(a2*sr):int(a2*sr)+int(n*sr)].copy();y=np.pad(y,(0,int(n*sr)-len(y)))
        m=int(.012*sr);y[:m]*=np.linspace(0,1,m);y[-m:]*=np.linspace(1,0,m);sf.write(f'fala2/{k}.wav',y,sr)
        print(k,'inicio %.2f->%.2f'%(a,a2),'nivel ini %.0f fim %.0f'%(e[int(a2*100)],fim))

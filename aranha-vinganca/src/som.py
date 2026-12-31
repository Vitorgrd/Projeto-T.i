# Monta dublagem + efeitos + trilha (tudo sintetizado) e o json de tempos
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample
from pathlib import Path
from roteiro import EP
SR=44100; FPS=30; A=Path('../audio'); rng=np.random.default_rng(5)
def bp(x,lo,hi,o=2):
    k='bandpass' if lo and hi else('low' if hi else 'high'); return sosfilt(butter(o,[lo,hi] if lo and hi else(hi or lo),k,fs=SR,output='sos'),x)
def n(d): return int(d*SR)
def tt(d): return np.arange(n(d))/SR
def rev(x,d=.8,w=.25):
    ir=rng.standard_normal(n(d))*np.exp(-tt(d)*6/d); ir=bp(ir,200,5000); ir/=np.sqrt((ir**2).sum()); y=fftconvolve(x,ir)[:len(x)]; return x+w*y
def load(k,c):
    x,s=sf.read(A/'falas'/f'{k}.wav'); x=resample(x,int(len(x)*SR/s))
    e=np.sqrt(np.convolve(x*x,np.ones(882)/882,'same')); on=np.where(e>.02*max(1e-6,e.max())+.004)[0]; x=x[max(0,on[0]-900):on[-1]+2500]
    f={'C':1.10,'T':.84,'F':.93}[c]; x=resample(x,int(len(x)/f))   # timbre dos personagens
    if c=='T':
        t=np.arange(len(x))/SR; x=.55*x+.6*x*np.sign(np.sin(2*np.pi*55*t))*.8; d=n(.011); y=x.copy(); y[d:]+=.6*x[:-d]; x=np.tanh(2.2*bp(y,110,5200)/np.abs(y).max())
    x=bp(x,75,None); r=np.sqrt((x**2).mean()); x=np.tanh(x*(.15/r)*1.0)*.95
    f_=np.linspace(0,1,400); x[:400]*=f_; x[-400:]*=f_[::-1]; return x
# --- efeitos ---
def motor(d,p0=1,p1=1):
    t=tt(d); p=np.linspace(p0,p1,len(t)); ph=2*np.pi*np.cumsum(118*p)/SR
    x=sum(np.sin(ph*k+k)*a for k,a in((1,.5),(2,.35),(3,.22),(5,.12),(8,.08))); return .5*x*(1+.12*np.sin(ph/9))+.55*bp(rng.standard_normal(len(t)),300,4500)
def whoosh(d,up=True):
    t=tt(d); z=rng.standard_normal(len(t)); u=t/d; e=np.sin(np.pi*np.clip(u,0,1)**(1.8 if up else .6))**2; a=bp(z,200,900); b=bp(z,1200,6000); m=u if up else 1-u; return e*(a*(1-m)+b*m)*1.2
def boom(d=1.3): t=tt(d); return np.sin(2*np.pi*(38*t+30*(1-np.exp(-t*14))/14*3))*np.exp(-t*3.6)+.5*bp(rng.standard_normal(len(t)),60,1200)*np.exp(-t*7)
def thud(): t=tt(.35); return np.sin(2*np.pi*(65*t+4*(1-np.exp(-t*40))))*np.exp(-t*14)+.2*rng.standard_normal(len(t))*np.exp(-t*60)
def pop(f=500): t=tt(.12); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*30)
def beep(f,d=.12): t=tt(d); return .5*np.sign(np.sin(2*np.pi*f*t))*np.minimum(1,(d-t)*60)*.5+.3*np.sin(2*np.pi*f*t)
def sting(): # metal grave
    t=tt(2.0); return sum(np.tanh(2*np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*5*t)))*.22 for f in(55,58.3,82.4,110.5))*np.exp(-t*1.5)*np.minimum(1,t*60)
def ding(): t=tt(1.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((1318,4),(1976,5),(2637,7)))*.3
def step(): t=tt(.05); return bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)
# --- trilha: pizzicato, baixo e percussao ---
def pluck(f,d=.45,br=.5):
    N=int(SR/f); b=rng.uniform(-1,1,N); b=np.convolve(b,np.ones(3)/3,'same') if br<.7 else b; L=n(d); y=np.empty(L); y[:min(N,L)]=b[:min(N,L)]
    for i in range(N,L,N):
        s=y[i-N:i]; q=.497*(s+np.roll(s,1)); m=min(N,L-i); y[i:i+m]=q[:m]
    return y*np.exp(-tt(d)*3)
hz=lambda m:440*2**((m-69)/12); cache={}
def pz(m,d=.45):
    if(m,d) not in cache: cache[(m,d)]=pluck(hz(m),d)
    return cache[(m,d)]
MOOD={'fofo':(112,[60,64,67,64,69,67,64,62],[36,43,41,43],.5),'tenso':(132,[57,60,57,63,57,60,64,63],[33,33,36,32],.9),'esguio':(104,[57,None,60,59,None,57,64,None],[33,40,32,40],.6),'duelo':(92,[57,None,64,None,62,60,57,None],[33,33,41,40],.8),'triste':(72,[60,None,63,None,67,None,63,None],[36,None,44,None],.2),'silencio':(60,[None],[None],0)}
def music(mood,d):
    bpm,mel,bas,dr=MOOD[mood]; o=np.zeros(n(d)+SR); s=30/bpm; i=0
    def add(x,t,g):
        a=n(t); m=min(len(x),len(o)-a)
        if m>0:o[a:a+m]+=x[:m]*g
    while i*s<d:
        t=i*s; m=mel[i%len(mel)]; b=bas[(i//4)%len(bas)]
        if m is not None: add(pz(m+(12 if (i//16)%2 else 0),.4),t,.34)
        if b is not None and i%2==0: add(pz(b+12,.6),t,.55)
        if dr and i%4==0: add(thud(),t,.4*dr)
        if dr>.7 and i%4==2: add(step(),t,.5)
        if dr and i%2: add(step(),t,.12*dr)
        i+=1
    return o[:n(d)]
MM={1:dict(thumb='tenso',teia='fofo',auge='fofo',barulho='silencio',turbo='tenso',sujeira='tenso',succao='tenso',sugada='tenso',tubo='tenso',dentro='esguio',felpudo='esguio',hoje='silencio',sobe='duelo',noite='esguio',olhos='silencio',fim='fofo'),
2:dict(thumb='tenso',qg='esguio',bola='fofo',isca='fofo',plano1='esguio',comeu='tenso',plano2='esguio',moderno='silencio',plano3='duelo',entope='fofo',atras='silencio',corre='tenso',levado='tenso',raiva='triste',fim='duelo'),
3:dict(thumb='tenso',duelo='duelo',persist='duelo',nome='silencio',potencia='tenso',puxa='tenso',come='tenso',erro='tenso',bum='silencio',voltei='fofo',vitoria='duelo',ajudar='triste',pena='triste',paz='fofo',sombra='silencio',fim='fofo')}
VAC={(1,'thumb'):.12,(1,'turbo'):.5,(1,'sujeira'):.16,(1,'succao'):.5,(1,'sugada'):.65,(1,'tubo'):.55,(2,'comeu'):.4,(2,'atras'):.2,(2,'corre'):.5,(2,'levado'):.6,(3,'thumb'):.12,(3,'potencia'):.55,(3,'puxa'):.55,(3,'come'):.5,(3,'erro'):.5}
FX={(1,'thumb'):[(0,boom,.6)],(1,'teia'):[(.1,pop,.3)],(1,'barulho'):[(-.95,sting,.7)],(1,'turbo'):[(0,boom,.6),(1.4,sting,.5)],(1,'sugada'):[(.5,lambda:whoosh(1.5),.8),(-.45,lambda:pop(180),.9)],(1,'tubo'):[(0,lambda:whoosh(1.5,False),.6),(1.2,lambda:whoosh(1.2),.5)],
(1,'dentro'):[(.5,thud,1.)],(1,'felpudo'):[(.1,pop,.6)],(1,'hoje'):[(-1.1,boom,.7)],(1,'olhos'):[(.55,sting,.8),(.55,lambda:beep(660),.3)],(1,'fim'):[(0,ding,.4)],
(2,'thumb'):[(0,boom,.6)],(2,'isca'):[(-1.0,lambda:pop(700),.5)],(2,'plano1'):[(.1,lambda:whoosh(.9),.4),(1.,ding,.35)],(2,'comeu'):[(.5,lambda:whoosh(.8),.8),(1.2,lambda:pop(180),.8)],(2,'plano3'):[(-1.,ding,.5),(-1.05,thud,.7)],(2,'atras'):[(0,sting,.8)],(2,'levado'):[(.3,lambda:whoosh(1.3),.8),(-.45,lambda:pop(180),.9)],(2,'raiva'):[(-.9,boom,.8)],(2,'fim'):[(0,boom,.5)],
(3,'thumb'):[(0,boom,.6)],(3,'duelo'):[(0,lambda:whoosh(1.6,False),.4),(1.2,ding,.2)],(3,'nome'):[(-.5,boom,.7)],(3,'potencia'):[(.9,sting,.7)],(3,'come'):[(-1.35,lambda:whoosh(.8),.8),(-.6,lambda:pop(150),1.)],(3,'erro'):[(x*.28,lambda:beep(880 if x%2 else 620),.22) for x in range(1,10)],
(3,'bum'):[(0,lambda:whoosh(1.05),.8),(1.05,boom,1.5),(1.05,lambda:whoosh(1.5,False),.9),(2.5,thud,.7)],(3,'voltei'):[(.02,pop,.6),(.5,pop,.5)],(3,'vitoria'):[(0,ding,.6)],(3,'paz'):[(0,ding,.4)],(3,'sombra'):[(.2,sting,.6),(-.6,lambda:whoosh(.5),.9),(-.12,boom,1.4)],(3,'fim'):[(0,ding,.4)]}
for ep in(map(int,sys.argv[1:]) if sys.argv[1:] else EP):
    shots=[];t=0;vo={'C':[], 'T':[], 'F':[]}
    for sid,ls,a,b in EP[ep]:
        s=dict(id=sid,f0=round(t*FPS),lines=[]); u=t+a
        for i,(c,tx) in enumerate(ls):
            x=load(f'{ep}_{sid}_{i}_{c}',c); 
            if i: u+=.3
            vo[c].append((u,x)); s['lines'].append(dict(c=c,t0=u,t1=u+len(x)/SR,text=tx)); u+=len(x)/SR
        t=np.ceil((u+b)*FPS)/FPS; s['f1']=round(t*FPS); shots.append(s)
    L=n(t); V={c:np.zeros(L+SR) for c in vo}
    for c in vo:
        for u,x in vo[c]: V[c][n(u):n(u)+len(x)]+=x[:len(V[c])-n(u)]
    env={}
    for c in V:
        e=np.array([np.sqrt((V[c][int(f*SR/FPS):int((f+1)*SR/FPS)]**2).mean()) for f in range(shots[-1]['f1'])]); e=np.convolve(np.pad(e,2,'edge'),[.08,.24,.36,.24,.08],'valid'); env[c]=[round(float(min(1,max(0,v/.25-.12))),3) for v in e]
        if c=='C':
            w=[]
            for f in range(len(e)):
                g=V[c][int(f*SR/FPS):int(f*SR/FPS)+2048]; q=np.abs(np.fft.rfft(g*np.hanning(len(g)))) if len(g)>99 else np.zeros(9); fr=np.fft.rfftfreq(len(g),1/SR) if len(g)>99 else np.zeros(9); k=(fr>300)&(fr<4000); w.append(float((q[k]*fr[k]).sum()/(q[k].sum()+1e-6)) if q.sum()>.5 else 1100.)
            w=np.convolve(np.pad(w,3,'edge'),np.ones(7)/7,'valid'); env['Cw']=[round(float(np.clip((v-700)/1100,0,1)),3) for v in w]
    vm=sum(V.values())[:L]; mus=np.zeros(L+SR); fx=np.zeros(L+3*SR); vac=np.zeros(L+SR); i=0
    while i<len(shots):
        j=i; md=MM[ep][shots[i]['id']]
        while j+1<len(shots) and MM[ep][shots[j+1]['id']]==md: j+=1
        a,b=shots[i]['f0']/FPS,shots[j]['f1']/FPS; m=music(md,b-a); f=min(len(m)//3,2500); m[:f]*=np.linspace(0,1,f); m[-f:]*=np.linspace(1,0,f); mus[n(a):n(a)+len(m)]+=m; i=j+1
    for s in shots:
        a,b=s['f0']/FPS,s['f1']/FPS; k=(ep,s['id'])
        if k in VAC:
            q=(.3,1) if k==(1,'turbo') else(1,1.7) if k in((3,'potencia'),(3,'erro')) else(1,1); m=motor(b-a,*q)
            if k==(1,'turbo'): m*=np.linspace(.15,1,len(m))
            f=1500; m[:f]*=np.linspace(0,1,f); m[-f:]*=np.linspace(1,0,f); vac[n(a):n(a)+len(m)]+=m*VAC[k]
        if k==(1,'barulho'): m=motor(b-a,.5,.9)*np.linspace(0,1,n(b-a))**2; vac[n(a):n(a)+len(m)]+=bp(m,None,700)*.6
        for u,fn,g in FX.get(k,[]):
            x=fn(); p=n(a+u if u>=0 else b+u); fx[p:p+len(x)]+=x[:len(fx)-p]*g*.5
    duck=np.convolve(np.abs(vm),np.ones(6000)/6000,'same'); duck=1-.62*np.clip(duck/.07,0,1)
    mix=vm*1.0+rev(mus[:L]*.30,.6,.2)*duck+rev(fx[:L],1.,.25)*.75+vac[:L]*.17*(1-.45*(1-duck)/.62)
    mix=np.tanh(mix*1.15)*.93; mix[-n(.4):]*=np.linspace(1,0,n(.4))
    sf.write(A/f'ep{ep}.wav',np.stack([mix,mix],1),SR); json.dump(dict(frames=shots[-1]['f1'],shots=shots,env=env),open(A/f'ep{ep}.json','w'),ensure_ascii=False,indent=0); print('ep',ep,'dur',round(t,1),[(s['id'],s['f1']-s['f0']) for s in shots])

"""Episódio 3. Mixagem: narração + Lia + trilha sintetizada + efeitos, sincronizados à linha do tempo."""
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
from edicao3 import EDL,FONTE
A=sys.argv[1]; B=A+'/../'; SR=48000; DUR=74.6; N=int(SR*DUR); R=np.random.default_rng(5); t=np.arange(N)/SR
def rd(n): x=wavfile.read(f'{B}{n}.wav')[1].astype(float)/32768; return x if x.ndim==1 else x.mean(1)
def f(x,k,fc,o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
def env(ks): return np.interp(t,[k[0] for k in ks],[k[1] for k in ks])
def put(b,x,at,g=1):
    i=int(at*SR); n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
def ir(sec,lp): n=int(sec*SR); y=f(R.normal(size=n),'low',lp)*np.exp(-np.arange(n)/SR*6/sec); return y/np.sqrt((y**2).sum())
def norm(x,p=1): return x/np.abs(x).max()*p
nar=np.zeros(N); lia=np.zeros(N); FN={k:rd(v[0][:-4]) for k,v in FONTE.items()}
for k,p,q,at in EDL:   # mesmo volume de voz em trechos de gravações diferentes, com bordas suaves
    x=FN[k][int(p*SR):int(q*SR)].copy(); e=np.abs(x); x*=.13/np.sqrt((x[e>.02]**2).mean()); m=int(.012*SR); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m); put(lia if k=='L' else nar,x,at)
pk=max(np.abs(nar).max(),.01); print('pico narr',round(pk,2)); nar=np.tanh(nar*1.1)*.95
nar=f(nar,'high',75); nar=nar+.06*fftconvolve(nar,ir(1.2,3500))[:N]; lia=f(lia,'high',160); lia=.8*lia+.45*fftconvolve(lia,ir(2.4,3000))[:N]
mus=np.zeros(N)
def tone(fr,ph=0,det=.0): return np.sin(2*np.pi*fr*t+ph+det*np.sin(2*np.pi*.13*t))
mus+=.18*(tone(36.7)+.6*tone(73.4,1,2)+.25*tone(110,2,2))*env([(0,.9),(12,.8),(21,.6),(26,1),(32,1.1),(36,.7),(44,.5),(47,.2),(65,.2),(66.5,1),(74,.6),(74.6,0)])
pad=sum(a*(tone(fr,p,3)+.4*tone(2*fr,p,3)+.2*tone(3*fr*1.002,p,2)) for fr,a,p in((146.8,.05,0),(174.6,.045,1),(220,.04,2),(233.1,.035,3)))
mus+=f(pad,'low',900)*env([(0,.7),(11.8,1),(12.2,.3),(21,.4),(28,1.2),(32.3,1.5),(36,.9),(43,1),(46,.6),(47.8,0),(64.5,0),(66,1.2),(69.5,1.3),(74,.4),(74.6,0)])
maj=sum(a*(tone(fr,p,2)+.35*tone(2*fr,p,2)) for fr,a,p in((174.6,.05,0),(220,.045,1),(261.6,.045,2),(349.2,.03,3)))
mus+=f(maj,'low',1400)*env([(46.5,0),(48.2,1),(53,1.1),(64,1.1),(65.6,0)])
for a,b,g in((18.4,19.9,1),(28.8,32.4,1.2),(66.0,67.6,1)):
    m=(t>a)&(t<b); k=(t[m]-a)/(b-a)
    for d in(1,1.06,1.5): ph=2*np.pi*np.cumsum((330+260*k**2)*d)/SR; mus[m]+=.022*g*k**1.5*(np.sin(ph)+.5*np.sin(2*ph))*(1+.3*np.sin(2*np.pi*7*t[m]))
def beat(at,g=1):
    n=int(.35*SR); x=np.arange(n)/SR; put(mus,np.sin(2*np.pi*(46*x+18*(1-np.exp(-x*30))/30*2))*np.exp(-x*11)*.5*g,at)
for a,b,p in((0,3.1,.46),(3.3,11.9,.8),(26.7,32.2,.55),(36.2,43,.75),(66,69.3,.6)):
    q=a
    while q<b: beat(q,.8); beat(q+p*.32,.45); q+=p
fx=np.zeros(N)
def boom(at,g=1):
    n=int(2.2*SR); x=np.arange(n)/SR; y=np.sin(2*np.pi*(34*x+40*(1-np.exp(-x*9))/9))*np.exp(-x*2.4)+.25*f(R.normal(size=n),'low',400)*np.exp(-x*9); put(fx,y,at,.75*g)
def whoosh(at,d=.5,g=1): n=int(d*SR); x=np.linspace(0,1,n); put(fx,f(R.normal(size=n),'band',[300,2600])*np.sin(np.pi*x**1.6)**2,at-d*.6,.16*g)
for a,g in((.1,.7),(6.6,1),(19.25,.8),(30.6,.9),(33.7,1.2),(40.0,.8),(44.2,.9),(67.05,1),(69.6,1)): boom(a,g*.6)
for a in(3.2,7.8,9.8,12,12.9,13.8,14.7,15.6,18,21.1,23.45,26.7,28.6,34.35,36.1,39.1,40.3,43.1,45.1,47.9,51,53.5,55.2,59.1,62.7,64.4): whoosh(a)
st=norm(rd('audio3/steps'),1); 
def steps(a,b,g,off=0): x=st[int(off*SR):int((off+b-a)*SR)].copy(); n=len(x); k=int(.12*SR); x[-k:]*=np.linspace(1,0,k); x[:k//4]*=np.linspace(0,1,k//4); put(fx,x,a,g)
def plim(a,g):
    n=int(.7*SR); x=np.arange(n)/SR; put(fx,sum(np.sin(2*np.pi*fr*x)*np.exp(-x*k) for fr,k in((3150,9),(5230,12),(7710,18)))*.13,a,g)
steps(53.5,55.2,.25,2)
r=norm(rd('audio3/riser'),1); h=int(3.4*SR); rev=f(r[:h],'low',5000)[::-1]*np.linspace(.2,1,h)
for a,g in((33.7,.55),(67.05,.45),(69.6,.55)): put(fx,rev,a-2.45,.5*g); put(fx,r,a-.95,g*.7)
def knock(at,g=1): n=int(.25*SR); x=np.arange(n)/SR; put(fx,(np.sin(2*np.pi*150*x)+.5*np.sin(2*np.pi*310*x))*np.exp(-x*32)+.5*f(R.normal(size=n),'low',1500)*np.exp(-x*60),at,.75*g)
piz=np.zeros(N); BT=60/116/2
def nota(at,m,g=.3,dec=9):
    n=int(.45*SR); x=np.arange(n)/SR; fr=440*2**((m-69)/12); put(piz,sum(np.sin(2*np.pi*fr*h*x)*np.exp(-x*(dec+4*h))/h for h in(1,2,3,4))*np.minimum(1,x/.003),at,g)
LIN=[38,None,45,None,41,None,45,44,43,None,46,None,45,None,41,40]; MEL=[None,62,None,65,None,69,68,None,None,67,None,70,None,69,65,64]
for a,b,g,q0,mj in((0,3.1,1,.8,0),(12.0,21.2,1,1,0),(21.3,26.4,.9,.9,0),(53.5,64.4,1.1,.85,1),(70.2,73.6,.8,1,0)):
    k=0; q=a
    while q<b:
        x,y=LIN[k%16],MEL[k%16]
        if mj: x=[41,None,48,None,45,None,48,50][k%8]; y=[65,69,None,72,None,69,77,None][k%8]
        if x: nota(q,x,.42*g,6)
        if y: nota(q,y,.16*g)
        k+=1; q+=BT*q0
for i,m in enumerate((65,69,72,77,76,72,69,72,74,70,65,70)): nota(48.0+i*.44,m,.3,4)   # tema da despedida
def boing(at,g=1,f0=170): n=int(.55*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*np.cumsum(f0*(1+x*1.6)*(1+.28*np.sin(2*np.pi*13*x)*np.exp(-x*3)))/SR)*np.exp(-x*5.5),at,.3*g)
def pop(at,g=1): n=int(.09*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(380*x+4200*x*x))*np.exp(-x*36),at,.42*g)
def slide(at,a,b,d,g=1): n=int(d*SR); x=np.linspace(0,1,n); put(fx,np.sin(2*np.pi*np.cumsum((a+(b-a)*x)*(1+.012*np.sin(38*x*d)))/SR)*np.sin(np.pi*x)**.5,at,.15*g)
def bonk(at): n=int(.5*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*620*x)*np.exp(-x*11)+.6*np.sin(2*np.pi*1660*x)*np.exp(-x*15)+f(R.normal(size=n),'low',900)*np.exp(-x*40),at,.5)
def tec(at): n=int(.03*SR); put(fx,f(R.normal(size=n),'high',1800)*np.exp(-np.arange(n)/SR*160),at,.22)
pop(.55); pop(.7); boing(1.35,.8); [knock(5.5+i*.3) for i in range(3)]; pop(7.1,.6)
for i in range(4): pop(12.02+i*.9); boing(12.05+i*.9,.45,150+30*i)
pop(15.7); pop(16.6,.6); boing(19.25,1,220); plim(22.4,.8); pop(22.35); slide(23.5,500,1300,.7); slide(24.5,900,1000,.9,.4)
[plim(25.6+a,g) for a,g in((0,1),(.35,.6),(.6,.4),(.78,.25))]; slide(27.75,700,300,.35); pop(28.05); plim(28.1,.4); bonk(30.65); pop(30.55); slide(31.1,400,900,.5)
slide(33.3,900,140,.9,1.1); boing(34.9,.8,130); pop(36.3); pop(40.35); slide(39.3,800,200,.6); pop(39.2); slide(43.6,250,900,.5); pop(44.15); boing(44.2,.7)
slide(45.4,520,380,.6,.6); slide(46.2,480,340,.7,.6); pop(45.9); pop(48.75); plim(48.9,.6); slide(51.8,800,130,1.4,.9); pop(52.3); pop(53.4); pop(54.0)
boing(57.2,.8,200); [pop(57.4+i*.25,.4) for i in range(4)]; [pop(59.6+i*.12,.45) for i in range(9)]; pop(62.85); pop(63.35); pop(67.05); slide(67.45,220,520,.4,.8); plim(67.95,.6); pop(68.5); pop(69.8); pop(70.25); pop(70.75); pop(71.45); plim(72.05,.6)
mus=mus*.62+piz*.95
wind=f(R.normal(size=N),'band',[120,700])*.02*env([(0,.4),(6.5,.8),(12,.2),(26,.6),(33,.8),(47,.1),(65,.1),(67,1),(74.6,0)])
# abaixa a trilha sob a voz
v=np.sqrt(f((nar+lia)**2,'low',4).clip(0)); duck=1/(1+4.5*v)
mu=(mus+.5*fftconvolve(mus,ir(2.0,2500))[:N])*.62*duck+wind*duck; e=(fx+.35*fftconvolve(fx,ir(1.8,3000))[:N])*(.4+.6*duck)*.8
def pan(x,ms): d=int(ms*SR/1000); return np.stack([x,np.concatenate([np.zeros(d),x[:-d]])],1)
o=np.stack([nar+lia]*2,1)*1.15+.9*pan(mu,11)+.85*pan(e,7); hole=env([(0,1),(97,1)]); o*=hole[:,None]
o=np.tanh(o*1.1)*.92; o[-SR:]*=np.linspace(1,0,SR)[:,None]
wavfile.write(f'{A}/mix.wav',SR,(o*32000).astype('int16'))

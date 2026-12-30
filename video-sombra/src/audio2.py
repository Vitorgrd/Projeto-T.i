"""Episódio 2. Mixagem: narração + Lia + trilha sintetizada + efeitos, sincronizados à linha do tempo."""
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
A=sys.argv[1]; SR=48000; DUR=97.2; N=int(SR*DUR); R=np.random.default_rng(5); t=np.arange(N)/SR
def rd(n): x=wavfile.read(f'{A}/{n}.wav')[1].astype(float)/32768; return x if x.ndim==1 else x.mean(1)
def f(x,k,fc,o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
def env(ks): return np.interp(t,[k[0] for k in ks],[k[1] for k in ks])
def put(b,x,at,g=1):
    i=int(at*SR); n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
def ir(sec,lp): n=int(sec*SR); y=f(R.normal(size=n),'low',lp)*np.exp(-np.arange(n)/SR*6/sec); return y/np.sqrt((y**2).sum())
def norm(x,p=1): return x/np.abs(x).max()*p
n=norm(rd('narr'),.9); nar=np.zeros(N); c1,c2=int(23.5*SR),int(53.7*SR); put(nar,n[:c1],0); put(nar,n[c1:c2],23.5+8.6); put(nar,n[c2:],53.7+10.4)
nar=f(nar,'high',75); nar=nar+.06*fftconvolve(nar,ir(1.2,3500))[:N]
lia=np.zeros(N); put(lia,norm(rd('lia'),.8),23.35); put(lia,norm(rd('lia2'),.85),86.2); lia=f(lia,'high',160); lia=.75*lia+.5*fftconvolve(lia,ir(2.4,3000))[:N]
mus=np.zeros(N)
def tone(fr,ph=0,det=.0): return np.sin(2*np.pi*fr*t+ph+det*np.sin(2*np.pi*.13*t))
mus+=.18*(tone(36.7)+.6*tone(73.4,1,2)+.25*tone(110,2,2))*env([(0,.9),(17,.8),(20,.4),(33,.4),(46,.8),(61,1),(63.5,.2),(70,.1),(73,1),(86,1.1),(92,1),(97,0)])
pad=sum(a*(tone(fr,p,3)+.4*tone(2*fr,p,3)+.2*tone(3*fr*1.002,p,2)) for fr,a,p in((146.8,.05,0),(174.6,.045,1),(220,.04,2),(233.1,.035,3)))
mus+=f(pad,'low',900)*env([(0,.7),(20,.3),(32,.3),(42,.9),(52,.4),(61.5,1.3),(63,0),(71.5,0),(73.5,1.1),(80,1.3),(86,.7),(92,1.4),(94,.6),(97,0)])
maj=sum(a*(tone(fr,p,2)+.35*tone(2*fr,p,2)) for fr,a,p in((174.6,.05,0),(220,.045,1),(261.6,.045,2),(349.2,.03,3)))   # fá maior: a parte bonita
mus+=f(maj,'low',1400)*env([(26.5,0),(28,.7),(37.5,.9),(39,0),(62.6,0),(63.2,1),(70.5,1.1),(72.2,0)])
for a,b,g in((44.0,46.2,1),(58,61.7,1.2),(78,81.3,.8),(89.6,92.2,1.3)):
    m=(t>a)&(t<b); k=(t[m]-a)/(b-a)
    for d in(1,1.06,1.5): ph=2*np.pi*np.cumsum((330+260*k**2)*d)/SR; mus[m]+=.022*g*k**1.5*(np.sin(ph)+.5*np.sin(2*ph))*(1+.3*np.sin(2*np.pi*7*t[m]))
def beat(at,g=1):
    n=int(.35*SR); x=np.arange(n)/SR; put(mus,np.sin(2*np.pi*(46*x+18*(1-np.exp(-x*30))/30*2))*np.exp(-x*11)*.5*g,at)
for a,b,p in((0,5.1,.42),(11.9,17.4,.38),(21.6,24,.9),(55,61.5,.62),(73,81,.86),(84.6,92,.6)):
    q=a
    while q<b: beat(q,.8); beat(q+p*.32,.45); q+=p
fx=np.zeros(N)
def boom(at,g=1):
    n=int(2.2*SR); x=np.arange(n)/SR; y=np.sin(2*np.pi*(34*x+40*(1-np.exp(-x*9))/9))*np.exp(-x*2.4)+.25*f(R.normal(size=n),'low',400)*np.exp(-x*9); put(fx,y,at,.75*g)
def whoosh(at,d=.5,g=1): n=int(d*SR); x=np.linspace(0,1,n); put(fx,f(R.normal(size=n),'band',[300,2600])*np.sin(np.pi*x**1.6)**2,at-d*.6,.16*g)
for a,g in((8.15,.8),(24.0,0),(44.28,.8),(50.9,.8),(61.7,1),(72.45,.9),(80.3,.9),(84.6,1.2),(91.6,1.1),(92.3,1.2)):
    if g: boom(a,g*.6)
for a in(3,5.2,9.22,11.95,12.66,13.54,14.78,17.6,27,32.65,35.5,36.45,37.4,38.35,40.75,43.02,46.1,49.5,51.8,55,57.35,64.25,67.1,70.5,75.9,78.9,86.1): whoosh(a)
st=norm(rd('steps'),1); 
def steps(a,b,g,off=0): x=st[int(off*SR):int((off+b-a)*SR)].copy(); n=len(x); k=int(.12*SR); x[-k:]*=np.linspace(1,0,k); x[:k//4]*=np.linspace(0,1,k//4); put(fx,x,a,g)
steps(0,3,.5,1.15); steps(9.3,11.9,.2,2); steps(34.6,38.3,.25,2); steps(55,56.3,.6,4); steps(78.9,80.2,.7,4)
def plim(a,g):
    n=int(.7*SR); x=np.arange(n)/SR; put(fx,sum(np.sin(2*np.pi*fr*x)*np.exp(-x*k) for fr,k in((3150,9),(5230,12),(7710,18)))*.13,a,g)
r=norm(rd('riser'),1); h=int(3.4*SR); rev=f(r[:h],'low',5000)[::-1]*np.linspace(.2,1,h)
for a,g in((61.7,.55),(84.6,.5),(92.3,.65)): put(fx,rev,a-2.45,.5*g); put(fx,r,a-.95,g*.7)
def knock(at,g=1): n=int(.25*SR); x=np.arange(n)/SR; put(fx,(np.sin(2*np.pi*150*x)+.5*np.sin(2*np.pi*310*x))*np.exp(-x*32)+.5*f(R.normal(size=n),'low',1500)*np.exp(-x*60),at,.75*g)
piz=np.zeros(N); BT=60/116/2
def nota(at,m,g=.3,dec=9):
    n=int(.45*SR); x=np.arange(n)/SR; fr=440*2**((m-69)/12); put(piz,sum(np.sin(2*np.pi*fr*h*x)*np.exp(-x*(dec+4*h))/h for h in(1,2,3,4))*np.minimum(1,x/.003),at,g)
LIN=[38,None,45,None,41,None,45,44,43,None,46,None,45,None,41,40]; MEL=[None,62,None,65,None,69,68,None,None,67,None,70,None,69,65,64]
for a,b,g,q0 in((0.0,17.3,1,.72),(34.6,43,.9,1),(46.1,55,.9,1),(64.3,70.4,1.2,.8),(92.9,96.2,.9,1)):
    k=0; q=a; mj=64<a<70   # fuga e festa: mais rápido
    while q<b:
        x,y=LIN[k%16],MEL[k%16]
        if mj: x=[41,None,48,None,45,None,48,50][k%8]; y=[65,69,None,72,None,69,77,None][k%8]
        if x: nota(q,x,.42*g,6)
        if y and ((k//16)%2==1 or a>34): nota(q,y,.16*g)
        k+=1; q+=BT*q0
def boing(at,g=1,f0=170): n=int(.55*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*np.cumsum(f0*(1+x*1.6)*(1+.28*np.sin(2*np.pi*13*x)*np.exp(-x*3)))/SR)*np.exp(-x*5.5),at,.3*g)
def pop(at,g=1): n=int(.09*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(380*x+4200*x*x))*np.exp(-x*36),at,.42*g)
def slide(at,a,b,d,g=1): n=int(d*SR); x=np.linspace(0,1,n); put(fx,np.sin(2*np.pi*np.cumsum((a+(b-a)*x)*(1+.012*np.sin(38*x*d)))/SR)*np.sin(np.pi*x)**.5,at,.15*g)
def bonk(at): n=int(.5*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*620*x)*np.exp(-x*11)+.6*np.sin(2*np.pi*1660*x)*np.exp(-x*15)+f(R.normal(size=n),'low',900)*np.exp(-x*40),at,.5)
def tec(at): n=int(.03*SR); put(fx,f(R.normal(size=n),'high',1800)*np.exp(-np.arange(n)/SR*160),at,.22)
boing(1.2,.6); [pop(3+i*.35) for i in range(3)]; pop(6.2,.7); slide(7.6,300,900,.65,1); boing(8.2); pop(10.3); pop(10.8,.7)
slide(12.0,400,900,.6,.8); slide(12.7,300,1100,.45); slide(13.15,1100,400,.35); bonk(13.62); boing(13.75,.7,140); pop(14.05); pop(15.05); pop(15.35); bonk(15.85); boing(16.3,.8)
tec(18.6); tec(18.63); knock(18.6,.4); pop(22.4); pop(27.05); slide(28.1,500,900,.4,.7); pop(33.45); [pop(34.6+i*.95,.8) for i in range(4)]; plim(39.9,.5); pop(39.85); pop(40.8); pop(41.7,.6)
boing(44.3,1,220); [knock(46.3+i*.35,.3) for i in range(9)]; slide(50.6,900,300,.6); boing(51.25,1,240); plim(53.9,.8); pop(53.85); slide(56.3,300,520,.8,.7); slide(57.35,500,1300,.7)
slide(58.2,900,1000,.9,.4); [plim(59.28+a,g) for a,g in((0,1),(.35,.6),(.6,.4),(.78,.25))]; pop(59.3); slide(60.0,500,760,1.4,.35); pop(61.7); slide(62.6,250,1000,.75,1.2); plim(63.4,.8); boing(63.5,.7)
for i in range(9): pop(64.4+i*.29,.5)
plim(65.9,.8); boing(69.15,.8,200); [pop(69.3+i*.25,.4) for i in range(4)]; slide(71.3,800,380,.5,.8); slide(72.5,600,180,.7); pop(74.6); pop(76.4); pop(77.45); pop(80.25); slide(80.3,200,140,.8,.7)
[knock(83.6+i*.3) for i in range(3)]; pop(85.15,.6); slide(91.3,220,520,.7,.7); pop(92.55); pop(93.05); pop(93.45); pop(94.05)
def corda(a): n=int(1.4*SR); put(fx,f(R.normal(size=n),'low',220)*np.exp(-np.arange(n)/SR*2.6),a,1.6)   # trovão
corda(84.65)
mus=mus*.62+piz*.95
wind=f(R.normal(size=N),'band',[120,700])*.02*env([(0,1),(17,.4),(23,.2),(33,.3),(60,1),(64,0),(72,.2),(79,1),(92,1),(97,0)])
# abaixa a trilha sob a voz
v=np.sqrt(f((nar+lia)**2,'low',4).clip(0)); duck=1/(1+4.5*v)
mu=(mus+.5*fftconvolve(mus,ir(2.0,2500))[:N])*.62*duck+wind*duck; e=(fx+.35*fftconvolve(fx,ir(1.8,3000))[:N])*(.4+.6*duck)*.8
def pan(x,ms): d=int(ms*SR/1000); return np.stack([x,np.concatenate([np.zeros(d),x[:-d]])],1)
o=np.stack([nar+lia]*2,1)*1.15+.9*pan(mu,11)+.85*pan(e,7); hole=env([(0,1),(97,1)]); o*=hole[:,None]
o=np.tanh(o*1.1)*.92; o[-SR:]*=np.linspace(1,0,SR)[:,None]
wavfile.write(f'{A}/mix.wav',SR,(o*32000).astype('int16'))

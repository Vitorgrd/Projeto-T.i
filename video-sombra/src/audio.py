"""Mixagem: narração + Lia + trilha sintetizada + efeitos, sincronizados à linha do tempo."""
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
A=sys.argv[1]; SR=48000; DUR=88.0; N=int(SR*DUR); R=np.random.default_rng(5); t=np.arange(N)/SR
def rd(n): x=wavfile.read(f'{A}/{n}.wav')[1].astype(float)/32768; return x if x.ndim==1 else x.mean(1)
def f(x,k,fc,o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
def env(ks): return np.interp(t,[k[0] for k in ks],[k[1] for k in ks])
def put(b,x,at,g=1):
    i=int(at*SR); n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
def ir(sec,lp): n=int(sec*SR); y=f(R.normal(size=n),'low',lp)*np.exp(-np.arange(n)/SR*6/sec); return y/np.sqrt((y**2).sum())
def norm(x,p=1): return x/np.abs(x).max()*p
SH=6.3; CUT=57.0
n=norm(rd('narr'),.9); nar=np.zeros(N); c=int(CUT*SR); put(nar,n[:c],0); put(nar,n[c:],CUT+SH)
nar=f(nar,'high',75); nar=nar+.06*fftconvolve(nar,ir(1.2,3500))[:N]
lia=np.zeros(N); L=norm(rd('lia'),.8); put(lia,L,57.15); L2=norm(rd('corre'),.95); put(lia,L2,81.2); lia=f(lia,'high',160); lia=.75*lia+.55*fftconvolve(lia,ir(2.8,3000))[:N]
# trilha: drone em ré menor, pulso, tensão
mus=np.zeros(N)
def tone(fr,ph=0,det=.0): return np.sin(2*np.pi*fr*t+ph+det*np.sin(2*np.pi*.13*t))
swell=.6+.4*np.sin(2*np.pi*t/9.7)
mus+=.20*(tone(36.7)+.6*tone(73.4,1,2)+.25*tone(110,2,2))*env([(0,.9),(35,.7),(48,.9),(66,1),(78,1.1),(83,1),(88,0)])
pad=sum(a*np.sign(tone(fr,p,3))*0+a*(tone(fr,p,3)+.4*tone(2*fr,p,3)+.2*tone(3*fr*1.002,p,2)) for fr,a,p in((146.8,.05,0),(174.6,.045,1),(220,.04,2),(233.1,.035,3)))
mus+=f(pad,'low',900)*swell*env([(0,.7),(14,.9),(24,1.2),(34,.7),(42,.9),(48,.5),(57,.3),(66,1),(78,1.5),(83,.6),(88,0)])
hi=f(R.normal(size=N),'band',[2200,3000])*.012*env([(0,.2),(17,.3),(20,1),(24,1.3),(25,.1),(46,.8),(48,.1),(53,.6),(66,1.4),(67.6,.2),(72,1),(73.5,2),(80,.6),(83,.1),(88,0)]); mus+=hi
for a,b,g in((17.6,19.5,1),(44.8,48.2,.7),(63.4,67.6,1),(76,81.3,.9)):   # glissando de cordas
    m=(t>a)&(t<b); k=(t[m]-a)/(b-a); 
    for d in(1,1.06,1.5): ph=2*np.pi*np.cumsum((330+260*k**2)*d)/SR; mus[m]+=.022*g*k**1.5*(np.sin(ph)+.5*np.sin(2*ph))*(1+.3*np.sin(2*np.pi*7*t[m]))
def beat(at,g=1):
    n=int(.35*SR); x=np.arange(n)/SR; put(mus,np.sin(2*np.pi*(46*x+18*(1-np.exp(-x*30))/30*2))*np.exp(-x*11)*.5*g,at)
for a,b,p in((48.5,52,1.0),(54,63,.86),(63.3,67.4,.66),(70,73.5,.6),(76.8,82.6,.5)):
    q=a
    while q<b: beat(q,.8); beat(q+.2,.5); q+=p
fx=np.zeros(N)
def boom(at,g=1):
    n=int(2.2*SR); x=np.arange(n)/SR; y=np.sin(2*np.pi*(34*x+40*(1-np.exp(-x*9))/9))*np.exp(-x*2.4)+.25*f(R.normal(size=n),'low',400)*np.exp(-x*9); put(fx,y,at,.75*g)
def whoosh(at,d=.5,g=1): n=int(d*SR); x=np.linspace(0,1,n); put(fx,f(R.normal(size=n),'band',[300,2600])*np.sin(np.pi*x**1.6)**2,at-d*.6,.16*g)
for a,g in((.95,.7),(19.62,.9),(24.7,.6),(33.0,.6),(41.75,.7),(67.55,1),(73.6,1.15),(78.85,.9),(83.35,1.3)): boom(a,g*.6)
for a in(3.66,4.74,6.0,7.22,10.66,14.75,20.87,24.75,28.9,34.95,42.28,48.25): whoosh(a)
st=norm(rd('steps'),1); 
def steps(a,b,g,off=0): x=st[int(off*SR):int((off+b-a)*SR)].copy(); n=len(x); k=int(.12*SR); x[-k:]*=np.linspace(1,0,k); x[:k//4]*=np.linspace(0,1,k//4); put(fx,x,a,g)
steps(0,3.6,.6,1.15); steps(7.3,14.6,.22,2); steps(42.3,45,.3); steps(48.3,51.8,.6); steps(52.3,54.6,.75,4)
put(fx,f(R.normal(size=int(.01*SR)),'high',2000),0,0)
for a,g in((39.18,.5),(39.44,.3),(39.6,.18),(39.75,.1)):   # moeda
    n=int(.7*SR); x=np.arange(n)/SR; put(fx,sum(np.sin(2*np.pi*fr*x)*np.exp(-x*k) for fr,k in((3150,9),(5230,12),(7710,18)))*.13,a,g)
r=norm(rd('riser'),1); h=int(1.0*SR); rev=f(r[:int(3.4*SR)],'low',5000)[::-1]*np.linspace(.2,1,int(3.4*SR))   # impacto invertido = subida
for a,g in((19.6,.35),(73.6,.6),(83.35,.6)): put(fx,rev,a-2.45,.5*g); put(fx,r,a-1.0+.05,g*.7)
# ---- desenho animado: pizzicato na ponta dos pés + efeitos bobos
piz=np.zeros(N); BT=60/116/2
def nota(at,m,g=.3,dec=9):
    n=int(.45*SR); x=np.arange(n)/SR; fr=440*2**((m-69)/12); put(piz,sum(np.sin(2*np.pi*fr*h*x)*np.exp(-x*(dec+4*h))/h for h in(1,2,3,4))*np.minimum(1,x/.003),at,g)
LIN=[38,None,45,None,41,None,45,44,43,None,46,None,45,None,41,40]; MEL=[None,62,None,65,None,69,68,None,None,67,None,70,None,69,65,64]
for a,b,g in((0,17.6,1),(24.8,44.6,1),(48.4,51.6,.6),(83.9,87,.9)):
    k=0; q=a
    while q<b:
        x,y=LIN[k%16],MEL[k%16]
        if x: nota(q,x,.42*g,6)
        if y and (k//16)%2==1 or (y and a in(24.8,83.9)): nota(q,y,.16*g)
        k+=1; q+=BT
def boing(at,g=1,f0=170): n=int(.55*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*np.cumsum(f0*(1+x*1.6)*(1+.28*np.sin(2*np.pi*13*x)*np.exp(-x*3)))/SR)*np.exp(-x*5.5),at,.3*g)
def pop(at,g=1): n=int(.09*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(380*x+4200*x*x))*np.exp(-x*36),at,.42*g)
def slide(at,a,b,d,g=1): n=int(d*SR); x=np.linspace(0,1,n); put(fx,np.sin(2*np.pi*np.cumsum((a+(b-a)*x)*(1+.012*np.sin(38*x*d)))/SR)*np.sin(np.pi*x)**.5,at,.15*g)
def bonk(at): n=int(.5*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*620*x)*np.exp(-x*11)+.6*np.sin(2*np.pi*1660*x)*np.exp(-x*15)+f(R.normal(size=n),'low',900)*np.exp(-x*40),at,.5)
def tec(at): n=int(.03*SR); put(fx,f(R.normal(size=n),'high',1800)*np.exp(-np.arange(n)/SR*160),at,.22)
boing(1.0); pop(1.52); pop(1.72,.8); slide(4.1,900,260,.45); pop(4.74); pop(4.95,.7); bonk(6.62); boing(7.4,.6,120); pop(12.08); boing(12.93,1,220); slide(18.0,700,240,1.1); pop(19.7); pop(20.03); slide(21.8,300,900,1.1,.9); slide(22.6,800,150,1.6,.9); pop(23.92)
for i in range(16): tec(24.8+i*.066)
pop(25.9); [tec(28.95+i*.075) for i in range(10)]; pop(29.72); boing(30.5,.6,240); pop(33.05); pop(35.2); pop(36.15,.7); pop(37.65); boing(41.45,1,150); slide(44.0,260,420,.5,.8); pop(46.4); pop(48.6); boing(52.0,.7,110)
for i in range(4): pop(52.55+i*.36,.5)
pop(57.1); slide(60.65,700,420,.5,.6); slide(61.3,700,420,.5,.6); slide(62.0,700,420,.5,.6); pop(64.0); slide(66.55,800,200,.6); pop(67.8); [pop(68.69+i*.33) for i in range(3)]; slide(70.3,250,900,.8); pop(71.35); slide(73.7,260,700,.35); [pop(77.55+i*.22,.8) for i in range(3)]; pop(83.65); pop(84.2); boing(84.6,.7); pop(85.2)
mus=mus*.62+piz*.95
wind=f(R.normal(size=N),'band',[120,700])*.02*(.6+.4*np.sin(2*np.pi*t/6.3))*env([(0,1),(83,1),(87,.4),(88,0)])
# abaixa a trilha sob a voz
v=np.sqrt(f((nar+lia)**2,'low',4).clip(0)); duck=1/(1+4.5*v)
mu=(mus+.5*fftconvolve(mus,ir(2.0,2500))[:N])*.62*duck+wind*duck; e=(fx+.35*fftconvolve(fx,ir(1.8,3000))[:N])*(.4+.6*duck)*.8
def pan(x,ms): d=int(ms*SR/1000); return np.stack([x,np.concatenate([np.zeros(d),x[:-d]])],1)
o=np.stack([nar+lia]*2,1)*1.15+.9*pan(mu,11)+.85*pan(e,7); hole=env([(0,1),(83.0,1),(88,1)]); o*=hole[:,None]
o=np.tanh(o*1.1)*.92; o[-SR:]*=np.linspace(1,0,SR)[:,None]
wavfile.write(f'{A}/mix.wav',SR,(o*32000).astype('int16'))

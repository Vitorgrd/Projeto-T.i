"""Trilha e efeitos 100% sintetizados (sem direitos autorais). uso: python3 audio.py saida.wav"""
import numpy as np, json, sys, wave, os
E=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'events.json')))
SR=44100; N=int(E['dur']*SR); mus=np.zeros(N); fx=np.zeros(N); R=np.random.default_rng(7)
def T(d): return np.arange(int(d*SR))/SR
def add(b,t,x,g=1.):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def band(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F*=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**4)); return np.fft.irfft(F,len(x))
def noise(d,lo,hi): x=band(R.standard_normal(int(d*SR)),lo,hi); return x/abs(x).max()
def sweep(a,b,d,k=6): t=T(d); f=b+(a-b)*np.exp(-t*k); return np.sin(2*np.pi*np.cumsum(f)/SR)
def tone(f,d,dec=5,h=(1,.4,.2)): t=T(d); return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/.004)
kick=lambda: sweep(170,45,.28,28)*np.exp(-T(.28)*13)
snare=lambda: noise(.2,900,9000)*np.exp(-T(.2)*22)*.8+tone(190,.2,25)*.4
hat=lambda: noise(.06,6000,16000)*np.exp(-T(.06)*70)
def gtr(f,d):
    t=T(d); x=sum(np.sign(np.sin(2*np.pi*f*m*(1+e)*t)) for m in(1,1.5,2) for e in(-.003,.003)); return band(np.tanh(x*1.2),60,3200)*np.minimum(1,(d-t)/.02)*np.exp(-t*1.5)
S=.2; e1=82.41
riff=[0,0,12,0,0,10,0,8, 0,0,7,0,6,5,3,1]
end=E['stop']; t0=1.7; i=0
while t0+i*S<end-.05:   # luta: 150 bpm
    t=t0+i*S; s=i%16
    if t<3.3:
        if i%2==0: add(mus,t,kick(),.8)
        if t>2.5: add(mus,t,snare(),.15+.35*(t-2.5))
    else:
        if s%4==0 or s in(3,10): add(mus,t,kick(),.9)
        if s%8==4: add(mus,t,snare(),.7)
        add(mus,t,hat(),.25 if s%2 else .4)
        if not 12.4<t<13.7: add(mus,t,gtr(e1*2**(riff[s]/12),S*.95),.3)
    i+=1
for q in range(8): add(mus,q*.2,tone(329.6*2**([0,3,7,3][q%4]/12),.25,14),.16)    # suspense
add(mus,2.35,gtr(e1,.9),.5)
# final alegre
for n,(t,s) in enumerate([(0,0),(.2,4),(.4,7),(.6,12),(1.0,9),(1.2,12),(1.6,16),(2.0,12)]): add(mus,19.1+t,tone(523.25*2**(s/12),.5,6),.3)
for t,s in((0,0),(.4,7),(.8,5),(1.2,7),(1.6,0),(2.0,0)): add(mus,19.1+t,tone(130.8*2**(s/12),.45,5),.4); add(mus,19.1+t,kick(),.5); add(mus,19.3+t,hat(),.4)
for t,p,k in E['hits']:
    if k=='boom':
        d=1.1; add(fx,t,sweep(150,32,d,9)*np.exp(-T(d)*4)*1.1+noise(d,40,1500)*np.exp(-T(d)*7)*.9,.55*p)
    elif k=='punch': add(fx,t,sweep(260,55,.3,30)*np.exp(-T(.3)*12)+noise(.3,300,6500)*np.exp(-T(.3)*30),.5+.45*p)
    else: add(fx,t,noise(.18,900,9000)*np.exp(-T(.18)*32),.9)
for t in E['whoosh']: d=.3; add(fx,t,noise(d,500,3800)*np.sin(np.pi*T(d)/d)**2,.5)
a,b=E['charge']; d=b-a; t=T(d); add(fx,a,(np.sin(2*np.pi*np.cumsum(90+700*(t/d)**2)/SR)*.4+noise(d,100,2500)*.5)*(t/d)**1.3,.8)
for n,t in enumerate(E['croc']):
    for j in range(7): add(fx,t+j*.018+R.random()*.01,noise(.035,1500,9000)*np.exp(-T(.035)*90),1.1 if n==0 else .6)
a,b=E['cricket']; t=a
while t<b:
    for j in range(3): add(fx,t+j*.055,np.sin(2*np.pi*4300*T(.035))*np.sin(np.pi*T(.035)/.035),.16)
    t+=.5
for s in(0,7,12): add(fx,E['ding']+s*.006,tone(880*2**(s/12),.9,5),.3)
add(fx,E['flash'],noise(.05,2000,12000)*np.exp(-T(.05)*60),1); add(fx,E['flash']+.09,noise(.07,1200,9000)*np.exp(-T(.07)*45),.8)
z=slice(int(end*SR),int(18.9*SR)); mus[z]*=np.linspace(1,0,z.stop-z.start)**60
env=np.convolve(abs(fx),np.ones(1500)/1500,'same')            # abaixa a música nas pancadas
x=np.tanh((mus*.55/(1+3*env)+fx*.75)*1.15); x[-4000:]*=np.linspace(1,0,4000); x*=.89/abs(x).max()
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())

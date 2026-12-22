import json,re,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,lfilter
SR=48000;N=90*SR;rng=np.random.default_rng(3);TL=json.load(open('timeline.json'))
nz=lambda s:re.sub(r"[^\w%]","",s.lower())
def T(sc,w,n=0):
    for l in TL:
        if l['scene']==sc:
            for x in l['words']:
                if nz(x['w'])==w:
                    if n==0:return x['t']
                    n-=1
    raise KeyError((sc,w))
mus=np.zeros(N);fx=np.zeros(N)
def add(b,t,w,g=1):
    i=int(t*SR)
    if i<0 or i>=N:return
    w=w[:N-i];b[i:i+len(w)]+=w*g
tt=lambda d:np.arange(int(d*SR))/SR
f0=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5):x=tt(d);f=f0(m);return (np.sin(TAU*f*x)+.4*np.sin(2*TAU*f*x)*np.exp(-x*9)+.15*np.sin(4*TAU*f*x)*np.exp(-x*20))*np.exp(-x*7)*np.minimum(1,x*400)
TAU=2*np.pi
def filt(x,lo=None,hi=None):
    if lo:x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def kick():x=tt(.35);return np.sin(TAU*(48*x+ 9*(1-np.exp(-x*28))))*np.exp(-x*11)
def snap():x=tt(.16);return filt(rng.normal(size=len(x)),1200,6000)*np.exp(-x*32)*.5
def hat():x=tt(.05);return filt(rng.normal(size=len(x)),7000)*np.exp(-x*90)*.3
def bass(m,d):x=tt(d);f=f0(m);return np.tanh(1.6*np.sin(TAU*f*x))*np.minimum(1,x*200)*np.minimum(1,(d-x)*30)*np.exp(-x*1.5)
def pad(ms,d):
    x=tt(d);w=sum(np.sin(TAU*f0(m)*x+p)+np.sin(TAU*f0(m)*1.004*x) for p,m in enumerate(ms));return w/len(ms)*np.minimum(1,x*3)*np.minimum(1,(d-x)*3)
bt=60/112;bar=4*bt
minor=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
major=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
grave=(T('grave','na'),T('starch','e')-.1);price=(T('price','mas'),T('end','de')-.1);hook2=T('ice','era')
for b in range(int(90/bar)+1):
    t=b*bar;calm=grave[0]-.5<t<grave[1]-.8 or price[0]-.5<t<price[1]-.5;happy=t>=price[1]-.5 or 57<t<62
    r,ch=(major if happy else minor)[b%4]
    add(mus,t,pad([m for m in ch],bar+.3),.16 if calm else .08)
    arp=[0,1,2,1,0,2,1,2]
    for i in range(8):
        if calm and i%2:continue
        add(mus,t+i*bt/2,pluck(ch[arp[i]]+12),.16 if i%4==0 else .11)
    if not calm:
        for i in range(4):
            add(mus,t+i*bt,kick(),.5 if i%2==0 else .0)
            if i%2:add(mus,t+i*bt,snap(),.38)
            for h in (0,.5):add(mus,t+(i+h)*bt,hat(),.35)
        for i,d in ((0,1.4),(1.5,.9),(2.5,1.3)):add(mus,t+i*bt,bass(r-12+12*(r<43),d*bt),.2)
    else:add(mus,t,bass(r,bar),.13)
x=np.arange(N)/SR;mus*=np.minimum(1,x*4)*np.minimum(1,(90-x)/.8)
def whoosh(d=.45):
    n=rng.normal(size=int(d*SR));x=np.linspace(0,1,len(n));lo=filt(n,300,1500);hi=filt(n,1500,6000);return (lo*(1-x)+hi*x)*np.sin(np.pi*x)**2*.9
def pop(f=520):x=tt(.09);return np.sin(TAU*(f*x+f*5*x*x))*np.exp(-x*38)
def boom():x=tt(1.3);return np.tanh(2*np.sin(TAU*(38*x+7*(1-np.exp(-x*14)))))*np.exp(-x*3.6)+filt(rng.normal(size=len(x)),None,300)*np.exp(-x*7)*.8
def ding(m=84):x=tt(.8);return sum(np.sin(TAU*f0(m+k)*x)*np.exp(-x*(5+k*.3))/(1+k*.15) for k in (0,12,19))*.35
def buzz():x=tt(.35);return np.sign(np.sin(TAU*110*x))*np.exp(-x*5)*.35
def bark(f=330):x=tt(.17);e=np.sin(np.pi*np.minimum(1,x/.17))**.6;ph=TAU*np.cumsum(f*(1+.7*np.sin(np.pi*x/.17)))/SR;w=sum(np.sin(k*ph)/k**.7 for k in range(1,9));return filt(np.tanh(w+.5*rng.normal(size=len(x)))*e,250,3200)*.8
def growl(d=.8):x=tt(d);w=((x*62)%1-.5)*(1+.6*np.sin(TAU*24*x));return filt(w+.25*rng.normal(size=len(x)),120,1100)*np.sin(np.pi*x/d)*1.1
def howl():x=tt(1.4);f=330+190*np.minimum(1,x/.35)-90*np.maximum(0,x-.9);ph=TAU*np.cumsum(f+5*np.sin(TAU*5*x))/SR;return (np.sin(ph)+.3*np.sin(2*ph)+.1*np.sin(3*ph))*np.sin(np.pi*x/1.4)**.7*.5
def riser(d=.8):x=tt(d);return np.sin(TAU*(300*x+500*x*x/d))*x/d*.25
def crunch():
    o=np.zeros(int(.45*SR))
    for k in range(4):
        x=tt(.07);add2=filt(rng.normal(size=len(x)),900,6000)*np.exp(-x*50);i=int(k*.11*SR);o[i:i+len(add2)]+=add2
    return o
seen=None
for l in TL:
    if l['scene']!=seen and seen:add(fx,l['t0']-.2,whoosh(),.55)
    seen=l['scene']
for q in [('hook','99%'),('hook','dna'),('hook2','isso'),('ice','gelo'),('ice','linhagem'),('camp','principal'),('camp','menos'),('camp2','agressivos'),('camp2','mansos'),('grave','alemanha'),('grave','14'),('starch','corpo'),('fox','sibéria'),('fox','regra'),('fox2','em'),('fox2','orelhas'),('fox2','manchas'),('mut','mutação'),('mut2','gene'),('vic','século'),('vic','raças'),('price','preço'),('price','achatados'),('end','predador'),('end','nós'),('end','ele'),('cta','comenta'),('cta','raça')]:add(fx,T(*q)-.04,pop(),.5)
L=T('hook','lobo');add(fx,L-.3,boom(),.75);add(fx,L-.15,howl(),.3);add(fx,.15,bark(),.45);add(fx,.4,bark(360),.4)
add(fx,T('hook2','isso',1)-.15,boom(),.4);add(fx,T('hook2','isso',1)+.45,bark(520),.4)
add(fx,T('ice','extinta'),boom(),.5);add(fx,T('ice','disputava'),growl(1.2),.4)
add(fx,T('camp2','os')-.05,growl(),.55);add(fx,T('camp2','expulsos'),buzz(),.4);add(fx,T('camp2','expulsos')+.05,whoosh(.4),.5)
add(fx,T('camp2','sobreviviam'),ding(),.4)
for i in range(4):add(fx,T('camp2','filhotes')-.2+i*.09,pop(600+i*120),.4)
add(fx,T('bond','parceria'),ding(88),.35)
b=T('bond','alarme')
for d in (-.62,-.12):add(fx,b+d,bark(260),.45)
add(fx,T('grave','família')-.1,ding(76),.5);add(fx,T('grave','família')+.1,ding(83),.4)
for i in range(8):add(fx,T('starch','cópias')+i/7,pop(480+i*70),.4)
add(fx,T('starch','pão')-.02,crunch(),.6)
add(fx,T('fox','1959'),riser(1),.5);add(fx,T('fox','mansas'),ding(),.4)
add(fx,T('fox2','rabo'),ding(86),.4)
add(fx,T('mut','encurtou'),riser(.7)[::-1],.6);add(fx,T('mut','salsicha')+.45,bark(400),.35)
add(fx,T('mut2','criar'),riser(1)[::-1]*1,.5);add(fx,T('mut2','minúsculos')+.55,bark(720),.3)
add(fx,T('vic','concursos'),ding(91),.45);add(fx,T('vic','cruzamento'),boom(),.35);add(fx,T('vic','parentes'),buzz(),.35)
for i in range(12):add(fx,76+i*.1,pop(440+i*45),.3)
add(fx,T('price','mas'),boom(),.55);add(fx,T('price','conseguem'),boom(),.45)
add(fx,T('end','amigo')-.4,ding(84),.45);add(fx,T('end','gente'),ding(88),.35);add(fx,89.45,bark(),.4)
sr,v=wavfile.read('voz.wav');v=v.astype(float)/32768;v=v.mean(1) if v.ndim>1 else v;v=np.pad(v,(0,max(0,N-len(v))))[:N]
env=lfilter([.0002],[1,-.9998],np.abs(v));duck=1-.55*np.clip(env/.04,0,1)
m=mus/np.abs(mus).max()*.38*duck;f=np.tanh(fx*.9)*.42*(1-.25*np.clip(env/.04,0,1))
d=int(.011*SR);mr=np.concatenate([np.zeros(d),m[:-d]])
mix=np.stack([v+m+f,v+.6*m+.4*mr+f],1)
rms=lambda a:20*np.log10(np.sqrt((a**2).mean()));sp=env>.02
print('voz x fundo (dB) durante a fala:',round(rms(v[sp])-rms((m+f)[sp]),1))
wavfile.write('mix.wav',SR,(np.clip(mix/np.abs(mix).max()*.95,-1,1)*32767).astype(np.int16))

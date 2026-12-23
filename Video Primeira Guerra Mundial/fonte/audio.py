import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('app/tl.json'));DUR=TL['dur'];L=TL['lines'];N=int((DUR+.5)*SR);rng=np.random.default_rng(7)
def w(id,k,n=0):return [x[1] for x in L[id]['w'] if x[0].lower().startswith(k)][n]
s=lambda i:L[i]['s'];e=lambda i:L[i]['e']
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    if lo and hi:q=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo:q=butter(o,lo,'high',fs=SR,output='sos')
    else:q=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(q,x)
noise=lambda d:rng.normal(0,.4,int(d*SR))
sn=lambda f,t:np.sin(2*np.pi*f*t)
def sweep(f0,f1,d):t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)
# ---- efeitos
def fade(x,a=.005,r=.03):
    n=int(a*SR);m=int(r*SR);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def boom():t=T(1.6);return sweep(120,32,1.6)*np.exp(-t*3.2)*.9+bp(noise(1.6),0,900)*np.exp(-t*4)*1.1
def shot():t=T(.7);return bp(noise(.7),300,7000)*np.exp(-t*16)*1.3+sweep(200,45,.7)*np.exp(-t*12)*.8
def whoosh():t=T(.6);x=noise(.6);return fade(bp(x,400,1800)*np.sin(np.pi*t/.6)**2*1.1+bp(x,1800,6000)*np.sin(np.pi*t/.6)**4*.7)
def pop():t=T(.14);return sweep(320,900,.14)*np.exp(-t*24)*.8
def ding(f=1318):t=T(1.1);return sum(sn(f*k,t)*np.exp(-t*(4+k*2))*a for k,a in((1,.5),(2.76,.2),(5.4,.08)))
def hit():t=T(.6);return sweep(180,55,.6)*np.exp(-t*9)*.9+bp(noise(.6),100,2500)*np.exp(-t*22)*.8
def tock():t=T(.2);return (sn(620,t)*.5+sn(1470,t)*.3)*np.exp(-t*38)+bp(noise(.2),1500,5000)*np.exp(-t*70)*.6
def seq(xs,d):
    y=np.zeros(int(d*SR))
    for t0,x,v in xs:
        i=int(t0*SR);x=x[:max(0,len(y)-i)];y[i:i+len(x)]+=x*v
    return y
def horn():t=T(1.3);return fade(sum(sn(f*k,t)*a for f in(110,138.6)for k,a in((1,.3),(2,.2),(3,.12),(4,.06)))*np.minimum(1,t*12)*np.exp(-t*1.2),.02,.2)
def crowd(d=2.4):
    t=T(d);y=np.zeros(len(t))
    for i in range(14):
        f=rng.uniform(140,330);v=f*(1+.08*np.sin(2*np.pi*rng.uniform(1.5,4)*t+i));ph=2*np.pi*np.cumsum(v)/SR
        y+=(np.sin(ph)+.6*np.sin(2*ph)+.5*np.sin(3*ph)+.3*np.sin(5*ph))*(.5+.5*np.sin(2*np.pi*rng.uniform(3,6)*t+i*2))
    return fade(bp(y,300,2600)*.05,.15,.6)
def cheer():t=T(2);return fade(crowd(2)*1.3+bp(noise(2),900,4500)*np.sin(np.pi*t/2)*.35,.1,.7)
def crack():return seq([(0,shot()[:int(.25*SR)],.5),(.05,tock(),.9),(.12,tock(),.7)],.5)+seq([(0,ding(2200),.3)],.5)
def fight():return seq([(i*.15,hit()if i%2 else tock(),rng.uniform(.5,1))for i in range(11)],2.2)
def march():return seq([(i*.383,bp(noise(.12),0,600)*np.exp(-T(.12)*30)*1.4,1)for i in range(12)],5)
def slice_():return fade(bp(noise(.22),2500,9000)*np.sin(np.pi*T(.22)/.22)*.7)
def run():return seq([(i*.11,tock()*.4+np.pad(pop(),(0,len(tock())-len(pop())))*.3,1)for i in range(9)],1.3)
def sad():
    return seq([(i*.28,fade(sum(sn(f*k,T(.27 if i<3 else .8))*a for k,a in((1,.3),(2,.2),(3,.15),(4,.08))),.02,.08),1)for i,f in enumerate((233,220,207.6,196))],2)
def swell():t=T(1.2);return fade(sum(sn(f,t)for f in(196,246.9,293.7))*.14*(t/1.2)**2,.1,.2)
def riser():t=T(1.5);return fade((sweep(120,700,1.5)*.2+bp(noise(1.5),800,5000)*.25)*(t/1.5)**2,.05,.03)
def tick(d):return seq([(i*.09,tock(),.45)for i in range(int(d/.09))],d+.2)
def creak():t=T(.9);f=90+30*np.sin(2*np.pi*2.2*t);return fade(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),400,1800)*.22*np.abs(np.sin(2*np.pi*1.6*t)),.05,.1)
def fuse(d=1.8):return fade(bp(noise(d),3500,11000)*(.35+.25*(rng.random(int(d*SR))>.995)),.05,.2)
def car():t=T(4);f=48+4*np.sin(2*np.pi*.6*t);return fade(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),40,420)*.22*(.7+.3*np.sin(2*np.pi*11*t)),.4,.9)
def boing():t=T(.5);return np.sin(2*np.pi*np.cumsum(260+170*np.sin(2*np.pi*9*t)*np.exp(-t*4))/SR)*np.exp(-t*6)*.6
def brake():t=T(.7);return fade((sn(1850,t)+sn(2430,t)*.6+sn(1210,t)*.4)*.13*(1-t/.7)+bp(noise(.7),1500,5000)*.2*(1-t/.7))
def lowhit():t=T(3);return (sn(41,t)*.8+sn(61.7,t)*.4+sn(82,t)*.25)*np.exp(-t*1.4)
def drum():return seq([(i*.06,bp(noise(.09),500,6000)*np.exp(-T(.09)*40),.3+.06*i)for i in range(11)]+[(.7,hit(),1)],1.3)
def stamp():return seq([(0,hit(),1),(0,shot()[:int(.1*SR)],.4)],.6)
def splash():t=T(1);return bp(noise(1),500,5000)*np.exp(-t*5)*np.minimum(1,t*30)*.7
def whistle():t=T(1.1);f=1200+300*np.sin(2*np.pi*1.8*t);return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*.2*(np.sin(2*np.pi*3.4*t)>-.4),.04,.1)
def jingle():return seq([(i*.13,bp(noise(.1),6000,12000)*np.exp(-T(.1)*40)+0*T(.1),.8)for i in range(10)]+[(i*.26,ding(2093),.35)for i in range(5)],2)
def dig():return seq([(0,bp(noise(.3),600,4000)*np.exp(-T(.3)*12),.8),(.0,tock(),.6)],.4)
def rain(d=5):return fade(bp(noise(d),1200,8000)*.22,.5,1)
def squeak():return fade(sweep(2600,3900,.12)*.25)
def mg():return seq([(i*.085,shot()[:int(.16*SR)],.6)for i in range(9)],1)
def gas():return fade(bp(noise(1.1),3000,9000)*.4,.1,.5)
def sonar():t=T(1.6);return sn(1060,t)*np.exp(-t*3)*.4+np.roll(sn(1060,t)*np.exp(-t*3)*.13,int(.35*SR))*(t>.35)
def plane():t=T(1.6);f=105*np.linspace(1.15,.85,len(t));return fade(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),90,1400)*.24*np.sin(np.pi*t/1.6),.1,.3)
def tank():t=T(1.5);return fade(bp(np.sign(np.sin(2*np.pi*38*t)),40,600)*.28*(.6+.4*np.sign(np.sin(2*np.pi*12*t)))+bp(noise(1.5),200,1500)*.12,.1,.4)
def factory():return seq([(i*.58,seq([(0,ding(740),.5),(0,hit(),.5)],.6),.8)for i in range(9)]+[(i*.29,gas()[:int(.1*SR)],.5)for i in range(18)],5.6)
def wind():t=T(6);return fade(bp(noise(6),200,900)*(.5+.4*np.sin(2*np.pi*.22*t))*.35,1,1.5)
def kick():t=T(.2);return sweep(300,80,.2)*np.exp(-t*22)+bp(noise(.2),500,3000)*np.exp(-t*50)*.5
def stomp():return hit()*1.1
def samba():
    q=.125;return seq([(i*q,bp(noise(.06),4000,11000)*np.exp(-T(.06)*50),.7 if i%4 in(0,3)else .35)for i in range(24)]+[(i*q*4+q*2,hit(),.6)for i in range(6)]+[(q*k,seq([(0,sn(840 if m else 610,T(.1))*np.exp(-T(.1)*30)*.5,1)],.1),1)for k,m in((0,1),(2,1),(3,0),(5,0),(6,1),(8,1),(10,0),(11,0),(13,1),(14,0),(16,1),(18,1),(19,0),(21,0),(22,1))],3.4)
def fall():return seq([(0,hit(),1),(.12,hit(),.8),(.24,hit(),.7),(0,sweep(700,200,.4)*.2,1)],1)
def clock():
    d=max(.5,w('f2','calaram')-s('f2')-.4);return seq([(i*.5,tock(),1 if i%2 else .7)for i in range(int(d/.5)+1)],d+.4)
def bell():
    f=262;b=lambda:sum(sn(f*k,T(3.5))*np.exp(-T(3.5)*(1+k*.5))*a for k,a in((.5,.3),(1,.4),(1.19,.22),(1.5,.14),(2,.2),(2.74,.1),(4.07,.05)));return seq([(0,b(),1),(1.4,b(),.8)],5)
def birds():return seq([(rng.uniform(0,2.6),fade(sweep(rng.uniform(2500,3400),rng.uniform(3500,4800),.09)*.14),1)for i in range(22)],3)
def paper():return fade(bp(noise(.5),1500,9000)*np.abs(np.sin(2*np.pi*7*T(.5)))*.4)
def thunder():t=T(2.6);return bp(noise(2.6),30,350)*np.exp(-t*1.6)*2.2*(.7+.3*np.sin(2*np.pi*5*t))
def click():return tock()
def carol():return np.zeros(10)
F={k.rstrip('_'):v for k,v in list(globals().items()) if callable(v)}
F['tickroll']=lambda:tick(1.5)
B=np.zeros(N);miss=set()
for n,t,v in json.load(open('app/fx.json')):
    if n not in F:miss.add(n);continue
    x=F[n]();p=np.abs(x).max()
    if p>1:x=x/p
    i=max(0,int(t*SR));x=x[:N-i];B[i:i+len(x)]+=x*v
print('faltando',miss)
# ---- musica
M=np.zeros((N,2));m2f=lambda m:440*2**((m-69)/12)
def put(t,x,v,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];M[i:i+len(x),0]+=x*v*(1-max(0,pan));M[i:i+len(x),1]+=x*v*(1+min(0,pan))
C={}
def ins(k,m,d):
    q=(k,m,round(d,3))
    if q in C:return C[q]
    f=m2f(m);t=T(d+.35);rel=np.where(t<d,1,np.exp(-(t-d)*14))
    if k=='pizz':t=T(.6);x=sum(sn(f*h,t)*np.exp(-t*(6+h*3.5))/h**1.3 for h in range(1,7))
    elif k=='box':t=T(2.2);x=(sn(f,t)+.35*sn(f*4,t)*np.exp(-t*6)+.2*sn(f*2,t))*np.exp(-t*2.4)
    elif k=='tuba':x=sum(sn(f*h,t)/h**1.5 for h in range(1,7))*np.minimum(1,t*40)*np.exp(-t*3)*rel
    elif k=='brass':vb=1+.004*np.sin(2*np.pi*5.5*t);ph=2*np.pi*np.cumsum(f*vb)/SR;x=sum(np.sin(h*ph)/h*np.exp(-h*.16*(1+2*np.exp(-t*9)))for h in range(1,11))*np.minimum(1,t*28)*rel
    elif k=='clar':x=sum(sn(f*h,t)/h**1.4 for h in(1,3,5,7))*np.minimum(1,t*35)*rel
    elif k=='pad':
        t=T(d+1.2);x=sum(sn(f*de*h,t)/h**2 for de in(.997,1,1.004)for h in(1,2,3))*np.minimum(1,t/.7)*np.where(t<d,1,np.maximum(0,1-(t-d)/1.2))/3
    elif k=='piano':t=T(2.6);x=sum(sn(f*h*(1+.0004*h*h),t)*np.exp(-t*(1.6+h*.9))/h**1.2 for h in range(1,8))
    C[q]=x;return x
kick_=sweep(130,45,.25)*np.exp(-T(.25)*14);snr=bp(noise(.16),900,8000)*np.exp(-T(.16)*26);hat=bp(noise(.05),7000,14000)*np.exp(-T(.05)*70)
ch={'Am':(45,57,60,64),'Dm':(50,57,62,65),'E':(40,56,59,64),'F':(41,57,60,65),'G':(43,55,59,62),'C':(48,55,60,64),'Em':(40,55,59,64),'Bb':(46,58,62,65),'Gm':(43,58,62,67),'A':(45,57,61,64)}
def theme(a,b,bpm,prog,mel,lead='clar',drums=1,v=1,stab='pizz'):
    q=60/bpm;t=a;i=0
    while t<b-.05:
        c=ch[prog[(i//4)%len(prog)]];g=min(1,(t-a)/.5+.35)*min(1,(b-t)/.8)*v
        put(t,ins('tuba',c[0]+(7 if i%2 else 0)-(12 if i%2 and c[0]>47 else 0),q*.6),.30*g)
        for n in c[1:]:put(t+q/2,ins(stab,n+12,q*.3),.10*g,.25)
        if drums:
            put(t,kick_,.32*g if i%2==0 else .12*g);
            if i%2:put(t,snr,.20*g*drums)
            put(t+q/2,hat,.14*g,-.3)
            if i%8==7:[put(t+q*k/4,snr,.10*g*drums)for k in(1,2,3)]
        bar=mel[(i//4)%len(mel)]
        if i%4==0:
            p=0
            for n,d in bar:
                if n and t+p*q<b-.2:put(t+p*q,ins(lead,n,d*q*.8),.13*g,-.2)
                p+=d
        t+=q;i+=1
def pads(a,b,prog,bar,v=1,pulse=0,box=0):
    t=a;i=0
    while t<b-.1:
        c=ch[prog[i%len(prog)]];d=min(bar,b-t);g=v
        for n in(c[0]-0,)+c[1:]:put(t,ins('pad',n,d),.085*g)
        if pulse:
            k=0
            while k*pulse<d:put(t+k*pulse,ins('pizz',c[0]-0,.2),(.26 if k%4==0 else .15)*g);put(t+k*pulse,kick_,.16*g*(k%2==0));k+=1
        if box:
            for k,n in enumerate((c[1],c[2],c[3],c[2])):put(t+k*d/4,ins('piano',n+(0 if box<2 else 12),.5),.15*g,.2)
        t+=bar;i+=1
A=[[(69,1),(72,.5),(71,.5),(69,1),(64,1)],[(65,1),(69,.5),(67,.5),(65,1),(62,1)],[(64,.5),(68,.5),(71,.5),(74,.5),(72,1),(71,1)],[(69,1.5),(64,.5),(69,2)]]
H=[[(72,1),(76,.5),(74,.5),(72,1),(67,1)],[(69,.5),(72,.5),(77,1),(76,.5),(74,.5),(72,1)],[(71,.5),(74,.5),(79,1),(77,.5),(74,.5),(71,1)],[(72,1),(67,.5),(67,.5),(72,2)]]
D=[[(69,.5),(69,.5),(76,1),(74,.5),(72,.5),(71,1)],[(72,.5),(72,.5),(77,1),(76,.5),(74,.5),(72,1)],[(71,.5),(74,.5),(76,1),(74,.5),(71,.5),(68,1)],[(69,1),(76,1),(69,2)]]
pads(.1,s('h2')-.4,['Am','F'],2.4,1.2,.3);pads(s('h2')-.3,s('h3')-.3,['Dm','E'],2.2,1.3,.22)
theme(s('h3')-.2,s('h4')-.4,120,['E'],[[(76,.5),(77,.5),(76,.5),(75,.5),(76,2)]],'brass')
theme(s('h4')-.2,s('b1')-.3,126,['C','F','G','C'],H,'brass')
theme(s('b1')-.1,s('m1')-.3,104,['Am','Dm','E','Am'],A,'clar',.5)
theme(s('m1')-.2,s('a1')-.3,157/1.0,['Am','Dm','E','Am'],D,'brass',1.1)
theme(s('a1')-.2,s('i1')-.3,112,['Am','F','E','Am'],A,'clar')
theme(s('i1')-.2,s('n1')-.3,120,['C','F','G','C'],H,'pizz')
theme(s('n1')-.2,s('n3')-.4,108,['Dm','Gm','A','Dm'],[[(n+5 if n else 0,d)for n,d in b]for b in A],'clar',.7)
pads(s('n3')-.2,s('s1')-.4,['E'],2,1.2,.25)
theme(s('s1')-.2,w('s2','erraram')-.15,124,['C','G','F','C'],H,'clar',.5)
pads(w('s2','erraram')+.3,s('s4')-.1,['Am','E'],2.2,1.1,.28);pads(w('s4','francisco')-.3,s('d1')-.5,['Am'],4,1.2,0,1)
theme(s('d1')-.2,s('w1')-.3,132,['Am','Dm','E','Am'],D,'brass',1.2)
theme(s('w1')-.2,s('t1')-.3,132,['Am','F','G','E'],D,'brass',1)
theme(s('t1')-.2,w('t1','erraram')-.1,112,['C','F'],H,'clar',.5);pads(s('t2')-.2,s('t4')-.3,['Dm','Bb','Gm','A'],3,1.2,.5)
pads(s('t4')-.2,s('t5')-.3,['Am','F','E'],2.2,1.3,.2);pads(s('t5')-.1,s('t6')-.4,['Am','F'],3.4,1.3,0,1)
theme(s('t6')-.2,s('x1')-.4,118,['C','F','G','C'],H,'pizz',1)
sil=[(67,1.5),(69,.5),(67,1),(64,3),(67,1.5),(69,.5),(67,1),(64,3),(74,2),(74,1),(71,3),(72,2),(72,1),(67,3),(69,2),(69,1),(72,1.5),(71,.5),(69,1),(67,1.5),(69,.5),(67,1),(64,3),(69,2),(69,1),(72,1.5),(71,.5),(69,1),(67,1.5),(69,.5),(67,1),(64,3)]
hs=['C']*4+['G','G','C','C','F','F','C','C','F','F','C','C'];t0=s('x1')-.1;q=.40;t=t0;end=w('x2','logo')
for n,d in sil:
    if t>end-.3:break
    put(t,ins('box',n+12,1),.26);t+=d*q
i=0
while t0+i*3*q<end-.4:
    c=ch[hs[i%16]]
    for k,n in enumerate(c[1:]):put(t0+(i*3+k)*q,ins('box',n,1),.09,.3)
    put(t0+i*3*q,ins('pad',c[0],3*q),.10);i+=1
pads(end,s('v1')-.4,['Am'],3,1.2)
theme(s('v1')-.2,s('v3')-.3,126,['Am','Dm','E','Am'],D,'brass',1.1)
theme(s('v3')+2.6,s('f1')-.3,132,['C','F','G','C'],H,'brass',1.1);theme(s('f1')-.2,s('f2')-.4,140,['C','F','G','C'],H,'brass',1.2)
pads(w('f2','calaram')+.6,s('c1')-.2,['C'],4,1.1);pads(s('c1')-.1,s('c2')-.3,['Am','F','C','G'],2,1.3,0,1)
theme(s('c2')-.2,s('c3')-.3,100,['Dm','Gm','A','Dm'],[[(n+5 if n else 0,d)for n,d in b]for b in A],'clar',.6);theme(s('c3')-.2,s('c4')-.4,96,['Am','Dm','E','Am'],A,'clar',.4)
pads(s('c4')-.2,w('c4','vinte')-.2,['Am','F','E'],2.4,1.4);pads(w('c4','vinte')-.1,s('r1')-.4,['Dm','E'],2.4,1.5,.2)
theme(s('r1')-.2,s('r2')-.3,120,['Am','Dm','E','Am'],A,'clar');theme(s('r2')-.2,e('r2')-.15,132,['Am','Dm','E','Am'],D,'brass')
theme(s('r3')-.2,DUR-.3,126,['C','F','G','C'],H,'brass')
# ---- mix
V,_=sf.read('voz.wav');V=np.pad(V,(0,max(0,N-len(V))))[:N]
V=bp(V,75,0);p=np.percentile(np.abs(V[np.abs(V)>.01]),95);V=V/p*.42;V=np.tanh(V*1.25)/1.1
n=480;en=np.sqrt(np.convolve(V**2,np.ones(n*8)/(n*8),'same'));g=np.clip(en/.09,0,1);k=int(.12*SR);g=np.convolve(g,np.ones(k)/k,'same');duck=1-.62*g
ir=rng.normal(0,1,int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*6);ir/=np.sqrt((ir**2).sum())
R=fftconvolve(M.mean(1),ir)[:N];Mx=M*.9+R[:,None]*.22
Bx=B*(1-.35*g)
print('rms voz/mus/fx',[round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)for x in(V[g>.8],(Mx*duck[:,None])[g>.8].mean(1),Bx[g>.8])])
out=V[:,None]+Mx*duck[:,None]*.62+Bx[:,None]*.5
out[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]
sf.write('mix.wav',out/np.abs(out).max()*.95,SR,subtype='FLOAT')

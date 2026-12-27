import sys,json,re,difflib,unicodedata,numpy as np,librosa,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
sys.path.insert(0,'../tts')
from lines import L
from mktl import build
SR=48000
nz=lambda s:re.sub(r'[^\w]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
NUM={'18':'dezoito','80':'oitenta','1500':'milequinhentos','150':'centoecinquenta','12':'doze','3':'tres','kmh':'quilometrosporhora','km':'quilometros','h':'hora'}
P=json.load(open('../tts/pick.json'));ch=json.load(open('choice.json'))
def align(i,ws):
    cs='';tm=[]
    for w,a,b in ws:
        k=nz(w);k=NUM.get(k,k)
        for j,c in enumerate(k):cs+=c;tm.append((a+(b-a)*j/len(k),a+(b-a)*(j+1)/len(k)))
    words=L[i][0].split();ref='';own=[]
    for q,w in enumerate(words):
        for c in nz(w):ref+=c;own.append(q)
    mp=[None]*len(ref)
    for a,b,n in difflib.SequenceMatcher(None,ref,cs,autojunk=False).get_matching_blocks():
        for k in range(n):mp[a+k]=tm[b+k]
    xs=[k for k in range(len(ref)) if mp[k]]
    st=np.interp(range(len(ref)),xs,[mp[k][0] for k in xs]);en=np.interp(range(len(ref)),xs,[mp[k][1] for k in xs])
    r=[]
    for q,w in enumerate(words):
        ks=[k for k in range(len(ref)) if own[k]==q];r.append([w,float(st[ks[0]]),float(en[ks[-1]])])
    for q in range(1,len(r)):r[q][1]=max(r[q][1],r[q-1][1]+.06)
    return r
T=.0;sc=[];clips=[]
for i in range(len(L)):
    f=ch[i];a,_=librosa.load('../tts/'+f,sr=SR);_,(x,y)=librosa.effects.trim(a,top_db=38);x=max(0,x-1200);y=min(len(a),y+4000);a=a[x:y].copy()
    n=600;a[:n]*=np.linspace(0,1,n);a[-n*3:]*=np.linspace(1,0,n*3);a*=.1/np.sqrt(np.mean(a[np.abs(a)>.01]**2))
    pre=.2;w=[dict(t=t,s=round(T+pre+s-x/SR,3),e=round(T+pre+e-x/SR,3)) for t,s,e in align(i,P[f]['w'])]
    clips.append((T+pre,a));e=T+pre+len(a)/SR+(.12 if i<len(L)-1 else 1.6);sc.append(dict(s=round(T,3),e=round(e,3),w=w));T=e
dur=round(T,3);cp=build(sc,dur);N=int(dur*SR);voz=np.zeros(N)
for t,a in clips:k=int(t*SR);a=a[:N-k];voz[k:k+len(a)]+=a
voz=sosfiltfilt(butter(2,70,'hp',fs=SR,output='sos'),voz)
# --- efeitos
rg=np.random.default_rng(3);fx=np.zeros(N)
def put(b,t,s,g):
    k=int(t*SR)
    if 0<=k<N:s=s[:N-k];b[k:k+len(s)]+=s*g
tt=lambda d:np.arange(int(d*SR))/SR
def punch():x=tt(.45);n=sosfilt(butter(2,[300,3500],'bp',fs=SR,output='sos'),rg.normal(size=len(x)));return np.sin(2*np.pi*(55*x+9*(1-np.exp(-x*28))))*np.exp(-x*11)+n*np.exp(-x*45)*1.1
def whoosh(d=.3):x=tt(d);n=sosfilt(butter(2,[500,2600],'bp',fs=SR,output='sos'),rg.normal(size=len(x)));return n*np.sin(np.pi*x/d)**2
def popf(f=500):x=tt(.09);return np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-x*38)*(1-np.exp(-x*900))
def bub():
    o=np.zeros(int(.9*SR))
    for _ in range(12):put(o,rg.uniform(0,.7),popf(rg.uniform(350,1100)),.45)
    return o
def ding():x=tt(1.1);return sum(np.sin(2*np.pi*f*x)*np.exp(-x*d)*a for f,d,a in((880,4,.6),(2217,6,.35),(3520,9,.2)))*(1-np.exp(-x*900))
def boing():x=tt(.5);return np.sin(2*np.pi*(180*x+6*np.sin(2*np.pi*9*x)))*np.exp(-x*6)
key=lambda s:re.sub(r"[^\w'-]",'',s.lower())
def C(i,w):return next(q['s'] for q in sc[i]['w'] if key(q['t'])==key(w))
for i in range(1,len(sc)):put(fx,sc[i]['s']-.02,whoosh(.32),.16)
s0=C(0,'socos')
for t in(s0,s0+.8,s0+1.6,C(0,'rápido')+.1):put(fx,t,punch(),.2)
put(fx,C(0,'vapor')+.12,punch(),.5);put(fx,C(0,'vapor')+.2,bub(),.35)
put(fx,C(1,'tamarutaca'),punch(),.18)
for i,w in((1,'lagosta-boxeadora'),(1,'grupo'),(2,'dezoito'),(2,'tocas'),(2,'Índico'),(2,'Pacífico'),(3,'marretas'),(3,'arco'),(3,'músculo'),(3,'trava'),(3,'guarda'),(5,'mil'),(8,'dentro'),(8,'espiral'),(10,'comenta'),(10,'segue')):put(fx,C(i,w)-.05,popf(520),.3)
for w in('é','camarão'):pass
put(fx,C(3,'guarda')+.1,boing(),.16)
put(fx,C(4,'pá')-.28,whoosh(.3),.35);put(fx,C(4,'pá'),punch(),.95);put(fx,C(4,'pá')+.1,bub(),.35)
put(fx,C(4,'piscar')+.18,punch(),.22)
put(fx,C(5,'força'),punch(),.2);put(fx,C(5,'pancada')+.15,punch(),.7)
put(fx,C(6,'soco'),punch(),.4);put(fx,C(6,'soco')+.2,bub(),.35);put(fx,C(6,'estouram'),punch(),.6);put(fx,C(6,'estouram')+.1,bub(),.4);put(fx,C(6,'duas'),punch(),.3)
put(fx,C(7,'quebra')+.1,punch(),.45);put(fx,C(7,'caranguejos'),punch(),.25)
for k in range(12):put(fx,C(9,'doze')+k*.09,popf(400+k*55),.2)
for k in range(3):put(fx,C(9,'gente')-.05+k*.13,popf(450+k*90),.25)
for k in range(2):put(fx,sc[10]['s']+.05+k*.22,ding(),.16)
for w in('campeão','encarava'):put(fx,C(10,w),punch(),.2)
# --- trilha original
mu=np.zeros(N);bt=60/112
def pluck(f,d=.5):x=tt(d);return(np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*4*x)*np.exp(-x*25))*np.exp(-x*8)*(1-np.exp(-x*700))
def bass(f,d=.38):x=tt(d);return(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x))*np.exp(-x*5)*(1-np.exp(-x*400))
def kick():x=tt(.2);return np.sin(2*np.pi*(48*x+4*(1-np.exp(-x*40))))*np.exp(-x*17)
hatb=butter(2,7000,'hp',fs=SR,output='sos')
def hat():x=tt(.05);return sosfilt(hatb,rg.normal(size=len(x)))*np.exp(-x*90)
def clap():x=tt(.16);return sosfilt(butter(2,[900,4000],'bp',fs=SR,output='sos'),rg.normal(size=len(x)))*np.exp(-x*32)
mf=lambda n:440*2**((n-69)/12);ch4=[(57,[69,72,76]),(53,[69,72,77]),(48,[67,72,76]),(55,[67,71,74])];pat=[0,None,1,2,None,1,2,None]
for b in range(int(dur/bt)):
    t=b*bt;r,c=ch4[(b//4)%4];put(mu,t,kick(),.5 if b%2==0 else .0)
    if b%2:put(mu,t,clap(),.22)
    for h in(0,.5):
        put(mu,t+h*bt,hat(),.07);p=pat[int((b%4)*2+h*2)]
        if p is not None:put(mu,t+h*bt,pluck(mf(c[p]+(12 if (b//16)%2 else 0))),.2)
    put(mu,t+(.0 if b%2==0 else .5)*bt,bass(mf(r-12)),.34)
env=np.sqrt(sosfiltfilt(butter(1,3,'lp',fs=SR,output='sos'),voz**2).clip(0));duck=1-.55*np.clip(env/.06,0,1)
fade=np.ones(N);n=int(1.2*SR);fade[-n:]=np.linspace(1,0,n)
m=voz*1.0+fx*.42+mu*.17*duck*fade;m=np.tanh(m*1.6)/1.6
st=np.stack([m,m],1);d=int(.011*SR);st[d:,1]+=.03*mu[:-d]*duck[:-d];sf.write('mix.wav',st,SR);sf.write('voz.wav',voz,SR)
fm=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,int(t)%60,round((t%1)*1000)%1000)
open('leg.srt','w').write('\n'.join(f"{n+1}\n{fm(max(0,c['s']))} --> {fm(c['e'])}\n{' '.join(w['t'] for w in c['w'])}\n" for n,c in enumerate(cp)))
print('dur',dur)

import json,glob,re,difflib,unicodedata,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
SR=48000; P=.945  # pitch down
A={}
for i in range(3): A.update(json.load(open(f'asr_43_{i}.json')))
S=json.load(open('script.json'))
gap=dict(hook1=.2,hook2=.45,ant3=.45,cond0=.3,cond3=.35,imag=.75,day1=.35,week1=.35,month1=.35,year1=.8,calm=.3,auris=.35,end1=.35,end2=.5)
norm=lambda w:re.sub(r'\W','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
MERGE=[("trinta e sete graus.","37 °C."),("dois mil e nove,","2009,"),("Cândida áuris:","Candida auris:"),("Número um:","Nº 1:"),("Número dois:","Nº 2:"),("Número três:","Nº 3:")]
t=.12; T=[]; voice=[]
for k,s in S:
  a,sr=sf.read(f'v_43/{k}.wav'); idx=np.where(abs(a)>.012)[0]; i0=max(0,idx[0]-int(.02*sr)); i1=min(len(a),idx[-1]+int(.12*sr))
  # asr words
  W=[];ts=A[k]['ts']
  for tok,x in zip(A[k]['tok'],ts):
    if tok[:1] in ' ▁' or not W: W.append([tok.strip(' ▁'),x])
    else: W[-1][0]+=tok
  ws=s.split(); D=(i1-i0)/sr
  est=[None]*len(ws); sm=difflib.SequenceMatcher(None,[norm(w) for w in ws],[norm(w[0]) for w in W],autojunk=False)
  for b in sm.get_matching_blocks():
    for j in range(b.size): est[b.a+j]=max(0,W[b.b+j][1]-i0/sr-.04)
  if est[0] is None or est[0]>.4: est[0]=0
  est.append(D); 
  L=[len(norm(w))+1.5+(3 if w[-1] in '.,:?' else 0) for w in ws]; j=0
  while j<len(ws):
    if est[j] is None:
      e=j
      while est[e] is None:e+=1
      tot=sum(L[j-1:e]);b=est[j-1];c=0
      for q in range(j,e): c+=L[q-1]; est[q]=b+(est[e]-b)*c/tot
    j+=1
  words=[[w,t+est[i]/P,t+est[i+1]/P] for i,w in enumerate(ws)]
  for src,dst in MERGE:
    n=src.split()
    for i in range(len(words)-len(n)+1):
      if [w[0] for w in words[i:i+len(n)]]==n: words[i:i+len(n)]=[[dst,words[i][1],words[i+len(n)-1][2]]];break
  y=resample_poly(a[i0:i1],SR,round(sr*P)); f=int(.008*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
  voice.append((t,y)); T.append(dict(id=k,t0=t,t1=t+len(y)/SR,words=words)); t=T[-1]['t1']+gap.get(k,.22)
DUR=np.ceil(t*30)/30; N=int(DUR*SR)
T[0]['t0']=0
for i in range(len(T)): T[i]['end']=T[i+1]['t0']-.06 if i+1<len(T) else DUR
for i in range(1,len(T)): T[i]['t0']-=.06
json.dump(dict(dur=DUR,scenes=T),open('timeline.json','w'),ensure_ascii=False,indent=1)
v=np.zeros(N)
for a,y in voice: i=int(a*SR); v[i:i+len(y)]+=y[:N-i]
def bp(x,lo,hi,o=2):
  return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
v=sosfilt(butter(2,70,'high',fs=SR,output='sos'),v); v=v+.35*lp(v,190)+.18*bp(v,3000,7500)
env=np.sqrt(lp(v**2,18).clip(1e-9)); thr=.07; v*=np.where(env>thr,(env/thr)**-.5,1); v/=abs(v).max()
rng=np.random.default_rng(7); n=lambda d:rng.standard_normal(int(d*SR))
ir=n(1.3)*np.exp(-np.arange(int(1.3*SR))/SR*5.5); ir=lp(ir,3500); ir/=np.sqrt((ir**2).sum()); v=v*.92+.07*fftconvolve(v,ir)[:N]
tt=np.arange(N)/SR; at={s['id']:s for s in T}
M=np.zeros((N,2))
def add(t0,x,g=1,pan=0):
  i=int(max(t0,0)*SR);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*(1-max(pan,0));M[i:i+len(x),1]+=x*g*(1+min(pan,0))
# drone (D minor-ish), detuned saws
def pad(freqs,t0,t1,g,cut=420):
  m=int((t1-t0)*SR);q=np.arange(m)/SR
  for c in(0,1):
    x=sum(sum(np.sin(2*np.pi*f*h*(1+d*(1 if c else -1))*q+h+c)/h for h in range(1,7)) for f in freqs for d in(.0015,-.0025))
    x=lp(x,cut)*(1+.25*np.sin(2*np.pi*.13*q+c)); e=np.minimum(1,np.minimum(q/1.2,(t1-t0-q)/1.2)).clip(0)
    i=int(t0*SR);M[i:i+m,c]+=(x*e*g)[:N-i]
im=at['imag']; c0=at['cond0']; cl=at['calm']; en=at['end1']
pad([36.7,73.4,110],0,c0['t0']+1,.03); pad([43.65,87.3,130.8],c0['t0'],im['t1'],.026)
pad([36.7,73.4,77.8,146.8],im['t1'],at['month1']['t0']+1,.03,520); pad([34.65,69.3,103.8,138.6],at['month1']['t0'],cl['t0'],.03,650)
pad([58.27,116.5,146.8,174.6],cl['t0']-.3,at['auris']['t0']+.8,.018,700); pad([36.7,73.4,110,155.6],at['auris']['t0'],DUR-.1,.028,520)
def kick(f=48,d=.35): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*q+5*(1-np.exp(-q*30))/3))*np.exp(-q*11)
def boom(d=2.2): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(34*q+3*(1-np.exp(-q*9))))*np.exp(-q*2.2)+.35*lp(n(d),900)[:len(q)]*np.exp(-q*7)
def riser(d): q=np.arange(int(d*SR))/SR/d; return bp(n(d),500,5000)*q**3+.25*np.sin(2*np.pi*(120*q+260*q**2)*d)*q**2
def whoosh(d=.5): q=np.arange(int(d*SR))/SR/d; return bp(n(d),300,3500)*np.sin(np.pi*q)**2
def tick(): q=np.arange(int(.05*SR))/SR; return np.sin(2*np.pi*2100*q)*np.exp(-q*110)
def squish(d=.5): q=np.arange(int(d*SR))/SR; return bp(n(d),200,1400)*(np.sin(2*np.pi*(17+20*q)*q).clip(0)**2)*np.exp(-q*4)
def heart(t0,t1,p,g):
  while t0<t1: add(t0,kick(),g);add(t0+.2,kick(42),g*.65);t0+=p
heart(.0,c0['t0'],.95,.42); heart(im['t1']+.1,at['week1']['t0'],.9,.42); heart(at['week1']['t0'],at['month1']['t0'],.72,.5); heart(at['end2']['t0'],DUR-.4,.8,.42)
# pulse in conditions / month / auris
for a,b,p,g in[(c0['t0'],im['t0'],.5,.05),(at['month1']['t0'],at['year1']['t0'],.3,.05),(at['auris']['t0'],en['t0'],.4,.05)]:
  x=a
  while x<b: add(x,tick(),g,.4*np.sin(x*3)); add(x,kick(55,.2),g*4.5); x+=p
for k in ['hook1','cond0','day1','year1','auris','end1']: add(at[k]['t0'],boom(),.4)
for s in T[1:]: add(s['t0']-.22,whoosh(),.16)
for k,d in[('hook2',0),('ant3',1.2),('week1',1.5)]: add(at[k]['t0']+d,squish(),.35)
add(0,squish(.9),.4)
add(im['t0'],riser(im['end']-im['t0']),.32); add(im['end'],boom(2.8),.7)
add(cl['t0']-1.1,riser(1.0),.14)
for i in range(3): add(im['t0']+.45+i*.4,tick(),.4);add(im['t0']+.45+i*.4,kick(80,.15),.4)
# hospital beep, wind
x=at['month1']['t0']+.1
while x<at['year1']['t0']-.3:
  q=np.arange(int(.09*SR))/SR; add(x,np.sin(2*np.pi*980*q)*np.sin(np.pi*q/.09),.05,.3); x+=.62
d=cl['t0']-at['year1']['t0'];w=bp(n(d),250,900);q=np.arange(len(w))/SR;add(at['year1']['t0'],w*(.6+.4*np.sin(q*1.1))*np.minimum(1,np.minimum(q,(d-q))).clip(0),.14)
duck=1-.5*np.minimum(1,np.sqrt(lp(v**2,4).clip(0))/.12)
M*=duck[:,None]; out=M*.85+v[:,None]*.8; out=np.tanh(out*1.15)/np.tanh(1.15)
fo=int(.12*SR);out[-fo:]*=np.linspace(1,0,fo)[:,None]
sf.write('mix_raw.wav',out*.9,SR); sf.write('voice.wav',v*.8,SR)
print('dur',DUR,'v rms',20*np.log10(np.sqrt((v[abs(v)>.02]**2).mean())*.8),'m rms',20*np.log10(np.sqrt((M**2).mean())*.85),'peak',abs(out).max())
for s in T: print(f"{s['id']:7}{s['t0']:6.2f}-{s['end']:6.2f}",' '.join(f"{w[0]}@{w[1]:.1f}" for w in s['words']))

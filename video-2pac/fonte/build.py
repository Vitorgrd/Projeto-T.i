# monta narração + legendas sincronizadas + trilha original + efeitos
import json,re,unicodedata,difflib,subprocess,numpy as np,soundfile as sf,librosa,sys
from scipy.signal import butter,sosfilt
SR=48000; L=json.load(open("lines.json")); PICK=json.load(open("pick.json"))
nz=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
DISP=[("Bê Eme Vê","BMW"),("mil novecentos e noventa e seis,","1996,"),("vinte e cinco anos","25 anos"),("seis meia dois.","662."),("Onze e quinze","23h15"),("dia treze","dia 13"),("Kifi Di,","Keffe D,"),("Kifi Di","Keffe D"),("Deandre","DeAndre"),("noventa e oito.","1998."),("dois mil e vinte e três,","2023,"),("dois mil e vinte e seis.","2026."),("quarenta anos","40 anos")]
def capwords(sp):
    # sp: [(palavra,s,e)] -> troca por numerais na tela
    out=[];i=0;keys=[([nz(x) for x in a.split()],b.split()) for a,b in DISP]
    while i<len(sp):
        for a,b in keys:
            if [nz(x[0]) for x in sp[i:i+len(a)]]==a:
                s,e=sp[i][1],sp[i+len(a)-1][2]
                for j,q in enumerate(b): out.append([q,round(s+(e-s)*j/len(b),3),round(s+(e-s)*(j+1)/len(b),3)])
                i+=len(a);break
        else: out.append(list(sp[i]));i+=1
    return out
def align(text,ws):
    toks=text.split(); A="".join(nz(x) for x in toks); B="";ct=[]
    for w,s,e in ws:
        n=nz(w)
        for j in range(len(n)): ct.append((s+(e-s)*j/len(n),s+(e-s)*(j+1)/len(n)))
        B+=n
    xs=[];ys=[]
    for a,b,n in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks():
        for j in range(n): xs.append(a+j);ys.append(ct[b+j][0])
    xs.append(len(A));ys.append(ws[-1][2]); f=lambda p:float(np.interp(p,xs,ys)); r=[];p=0
    for x in toks: n=len(nz(x)); r.append((x,f(p),f(p+n))); p+=n
    return r
RATE=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
sos=lambda b,f,t:butter(b,f,t,fs=SR,output="sos")
t=.15;TLN=[];parts=[];prev=None
for i,(sc,txt) in enumerate(L):
    f=f"seg/{i:02d}_{PICK[i]}"; ws=json.load(open(f+".json")); y,_=librosa.load(f+".wav",sr=SR)
    a=max(0,ws[0][1]-.12); b=min(len(y)/SR,ws[-1][2]+.22)
    yy,_=librosa.load(f+".wav",sr=16000); pp=librosa.yin(yy,fmin=60,fmax=350,sr=16000); rr=librosa.feature.rms(y=yy)[0]; f0=np.median(pp[rr>rr.max()*.25])
    nr=(148/f0)**.75
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",f+".wav","-af",f"rubberband=pitch={nr:.4f}:formant=preserved,rubberband=pitch=0.76:tempo={RATE}:formant=shifted,aresample={SR}","n.wav"],check=True)
    n,_=sf.read("n.wav"); n=n/np.sqrt(np.mean(n**2))*.12; k=min(len(n),900); n[:400]*=np.linspace(0,1,400); n[-k:]*=np.linspace(1,0,k)
    sp=[({"Xugue":"Suge","Naite,":"Knight,"}.get(w,w),t+(s-a)/RATE,t+(e-a)/RATE) for w,s,e in align(txt,ws)]
    cap=[];g=[]
    for w in capwords(sp):
        g.append(w)
        if len(g)>=4 or re.search(r"[.,:?!]$",w[0]) or sum(len(x[0]) for x in g)>=17: cap.append(g);g=[]
    if g: cap.append(g)
    dur=len(n)/SR; gap=.95 if sc in("tiros",) else .32
    k=0 if sc!=prev else TLN[-1]["k"]+1; prev=sc
    TLN.append(dict(i=i,scene=sc,k=k,s=0 if i==0 else round(t-.12,3),sp=[[w,round(s,3),round(e,3)] for w,s,e in sp],cap=cap)); parts.append((t,n)); t+=dur+gap
DUR=t+1.1
for a,b in zip(TLN,TLN[1:]): a["e"]=b["s"]
TLN[-1]["e"]=DUR
json.dump(dict(dur=DUR,tl=TLN),open("timeline.json","w"),ensure_ascii=False)
N=int(DUR*SR);v=np.zeros(N)
for s,n in parts: i=int(s*SR); v[i:i+len(n)]+=n[:N-i]
low=sosfilt(sos(2,130,"low"),v); v=np.tanh((v+.45*low)*1.6)*.62
# trilha original 88 bpm (boom bap + g-funk)
rg=np.random.default_rng(7); bt=60/88; m=np.zeros(N)
def put(x,s,g=1.,buf=None):
    buf=m if buf is None else buf; i=int(s*SR)
    if 0<=i<N: x=x[:N-i]; buf[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
q=tt(.4);kick=np.sin(2*np.pi*(48*q+9*(1-np.exp(-q*28))))*np.exp(-q*9)
q=tt(.25);sn=sosfilt(sos(2,[900,7000],"band"),rg.normal(size=len(q)))*np.exp(-q*20)+.5*np.sin(2*np.pi*190*q)*np.exp(-q*28)
q=tt(.06);hh=sosfilt(sos(2,7500,"high"),rg.normal(size=len(q)))*np.exp(-q*70)
hz=lambda n:440*2**((n-69)/12)
prog=[33,33,29,28]; b=0
while b*bt<DUR-1.2:
    s=b*bt; bar=int(b//4); r=prog[bar%4]; z=b%4
    if z in(0,2.5): put(kick,s,.8)
    if z in(1,3): put(sn,s,.42)
    put(hh,s,.16 if z%1==0 else .1)
    if z in(0,1.5,2.5):
        q=tt(bt*.95); put(np.tanh(2*np.sin(2*np.pi*hz(r+12)*q))*np.exp(-q*2.2)*np.minimum(1,q*200),s,.26)
    if z==0:
        q=tt(bt*3.9);e=np.minimum(1,q*3)*np.minimum(1,(q[-1]-q)*3)
        for k in(24,27 if r in(33,)else 28,31): put(sum(np.sin(2*np.pi*hz(r+k)*d*q) for d in(.997,1.003))*e,s,.035)
    if bar%4>=2 or bar<2:
        mel={0:81,1:84,1.5:83,2:81,3:76}.get(z)
        if mel and bar%2==0:
            q=tt(bt*.9); put(np.sin(2*np.pi*hz(mel)*q+.25*np.sin(2*np.pi*5.5*q))*np.minimum(1,q*25)*np.exp(-q*1.8),s,.05)
    b+=.5
x=np.zeros(N)
def when(sc,word,n=0):
    c=[z for l in TLN if l["scene"]==sc for z in l["sp"] if nz(z[0]).startswith(word)]; return c[min(n,len(c)-1)][1]
S={l["scene"]:l["s"] for l in TLN if l["k"]==0}
q=tt(.45);wh=sosfilt(sos(2,[500,5000],"band"),rg.normal(size=len(q)))*np.sin(np.pi*q/.45)**2
for l in TLN[1:]:
    if l["k"]==0: put(wh,l["s"]-.15,.22,x)
q=tt(1.4);boom=np.sin(2*np.pi*(38*q+8*(1-np.exp(-q*12))))*np.exp(-q*3)
put(boom,.0,.8,x)
q=tt(.55);shot=np.tanh(4*(rg.normal(size=len(q))*np.exp(-q*22)+1.2*np.sin(2*np.pi*70*q)*np.exp(-q*16)))*np.exp(-q*5)
sg=when("tiros","abre")+.15; S["shot"]=sg
for k in range(11): put(shot,sg+k*.145+rg.uniform(0,.03),.16 if k<3 else .42,x)
q=tt(.25);pun=sosfilt(sos(2,900,"low"),rg.normal(size=len(q)))*np.exp(-q*22)+np.sin(2*np.pi*75*q)*np.exp(-q*22)
put(pun,when("luta","tyson",1)+.3,1.1,x)
for k in range(5): put(pun,S["briga"]+.5+k*.7,.6,x)
q=tt(3.2);sir=np.sin(2*np.pi*np.cumsum(850+300*np.sin(2*np.pi*.7*q))/SR)*np.sin(np.pi*q/3.2)
put(sir,S["policia"],.07,x);put(sir,S["feridas"]+.2,.05,x)
bp=lambda d:np.sin(2*np.pi*980*tt(d))*np.minimum(1,tt(d)*200)
mo=when("hospital","morre");k=S["hospital"]+.3
while k<mo-.3: put(bp(.11),k,.1,x);k+=1/1.05
q=bp(1.9);put(q*np.linspace(1,0,len(q)),mo,.08,x)
g=when("juri","culpado")
for d in(0,.35): put(pun,g+d,.55,x)
put(boom,g+.5,.5,x)
# ducking + silêncio dramático no ataque
env=np.convolve(np.abs(v[::480]),np.ones(25)/25,"same");env=np.interp(np.arange(N),np.arange(len(env))*480,env)
d=1/(1+7*env); M=m*d*.42; i0,i1=int((sg-.5)*SR),int((S["feridas"]+.1)*SR); M[i0:i1]*=.06; M[int(mo*SR):int((mo+2)*SR)]*=.25
o=v+M+x*.8; o[-int(1.0*SR):]*=np.linspace(1,0,int(1.0*SR)); o=np.tanh(o*1.1); sf.write("mix.wav",o/np.abs(o).max()*.95,SR); sf.write("voz.wav",v/np.abs(v).max()*.9,SR)
print("DUR",DUR);[print(l["scene"],l["k"],l["s"],l["e"]) for l in TLN]

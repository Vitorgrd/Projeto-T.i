import glob,re,json,difflib,subprocess,sys,numpy as np,sherpa_onnx as so
from concurrent.futures import ThreadPoolExecutor
from script import *
from scipy.io import wavfile
D=sys.argv[1]; d=D+"/kokoro-multi-lang-v1_0/kokoro-multi-lang-v1_0"
def mk(): return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+"/model.onnx",voices=d+"/voices.bin",tokens=d+"/tokens.txt",data_dir=d+"/espeak-ng-data",lang="pt-br"),num_threads=2)))
SR=24000; START=.15; TOTAL=90.0
ts=[mk(),mk()]
def trim(w):
    e=np.convolve(np.abs(w),np.ones(480)/480,"same"); i=np.where(e>.006)[0]
    return w[max(0,i[0]-600):i[-1]+1400]
def gen(sp):
    def job(k): return {i:trim(np.array(ts[k].generate(spoken(L[i][1]),sid=43,speed=sp).samples,dtype=np.float32)) for i in range(k,len(L),2)}
    with ThreadPoolExecutor(2) as ex: r=list(ex.map(job,[0,1]))
    return [{**r[0],**r[1]}[i] for i in range(len(L))]
P=sum(p for *_,p in L)
W=gen(1.0); dur=sum(map(len,W))/SR; sp=dur/(TOTAL-START-P-.5); print("falado",dur,"speed",sp)
W=gen(sp); dur=sum(map(len,W))/SR; k=(TOTAL-START-.4-dur)/P; print("escala pausas",k)
a=glob.glob(D+"/asr/*")[0]
r=so.OfflineRecognizer.from_transducer(encoder=a+"/encoder.int8.onnx",decoder=a+"/decoder.int8.onnx",joiner=a+"/joiner.int8.onnx",tokens=a+"/tokens.txt",model_type="nemo_transducer",num_threads=4)
nm=lambda s:re.sub(r"[^\w]","",s.lower())
t=START; out=[]; buf=np.zeros(int(TOTAL*SR),np.float32)
for (sc,x,p),w in zip(L,W):
    st=r.create_stream(); st.accept_waveform(SR,np.concatenate([w,np.zeros(4800,np.float32)])); r.decode_stream(st)
    hc=[];ht=[]
    for tok,tt in zip(st.result.tokens,st.result.timestamps):
        for c in nm(tok): hc.append(c); ht.append(tt)
    tk=tokens(x); rc="";ws=[]
    for cap,say in tk: ws.append(len(rc)); rc+=nm(say)
    dd=len(w)/SR; px=[0];py=[.02]
    for b in difflib.SequenceMatcher(None,rc,"".join(hc),autojunk=False).get_matching_blocks():
        if b.size>=2:
            for j in range(b.size): px.append(b.a+j);py.append(ht[b.b+j])
    px.append(len(rc));py.append(dd-.05)
    st_=[float(np.interp(q,px,py)) for q in ws]; st_[0]=.02
    ent=[{"w":c[0],"t":round(t+s,3)} for c,s in zip(tk,st_)]
    out.append(dict(scene=sc,t0=round(t,3),t1=round(t+dd,3),words=ent))
    i=int(t*SR); buf[i:i+len(w)]+=w[:len(buf)-i]; t+=dd+p*k
    print(round(out[-1]["t0"],2)," ".join(f'{e["w"]}@{e["t"]-out[-1]["t0"]:.2f}' for e in ent))
wavfile.write("raw.wav",SR,(buf/np.abs(buf).max()*30000).astype(np.int16)); json.dump(out,open("timeline.json","w"),ensure_ascii=False)

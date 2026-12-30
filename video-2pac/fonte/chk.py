import sys,glob,json,librosa,numpy as np,difflib,re,unicodedata
from faster_whisper import WhisperModel
W=WhisperModel("wh",device="cpu",compute_type="int8",cpu_threads=4)
if __name__=="__main__":
 for f in sys.argv[1:]:
    s,_=W.transcribe(f,language="pt",word_timestamps=True,beam_size=3)
    ws=[(w.word.strip(),round(w.start,2),round(w.end,2)) for x in s for w in x.words]
    y,sr=librosa.load(f,sr=16000); p=librosa.yin(y,fmin=50,fmax=350,sr=sr)
    r=librosa.feature.rms(y=y)[0]; n=min(len(p),len(r)); p=p[:n][r[:n]>r.max()*.25]
    json.dump(ws,open(f[:-4]+".json","w"),ensure_ascii=False)
    print(f,round(len(y)/sr,1),"s f0",int(np.median(p)),"|"," ".join(w[0] for w in ws),flush=True)

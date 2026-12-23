import json,re,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
from multiprocessing import Pool
R=json.load(open('roteiro.json'));only=sys.argv[1:]
k=None
def go(r):
    global k
    if k is None:
        import onnxruntime as rt;o=rt.SessionOptions();o.intra_op_num_threads=1
        k=Kokoro.from_session(rt.InferenceSession('dl/kok/k.onnx',o,providers=['CPUExecutionProvider']),'dl/kok/v.bin')
    t=re.sub(r'\bMAIN\b','máin',r[1])
    a,sr=k.create(t,voice='pm_santa',speed=0.99,lang='pt-br')
    i=np.where(np.abs(a)>.01)[0];a=a[max(0,i[0]-600):i[-1]+1800]
    sf.write(f'tts/n_{r[0]}.wav',a,sr);return r[0],len(a)/sr
if __name__=='__main__':
    L=[r for r in R if not only or r[0] in only]
    with Pool(4) as p: d=dict(p.imap_unordered(go,L))
    print(sum(d.values()),d)

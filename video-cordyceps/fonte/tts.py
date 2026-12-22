import sys,json,sherpa_onnx as so,soundfile as sf,os
v=sys.argv[1]; D=os.path.dirname(os.getcwd())
if v=='faber':
  d=D+'/dl2/vits-piper-pt_BR-faber-medium/'
  m=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=d+'pt_BR-faber-medium.onnx',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',length_scale=1.0),num_threads=1); sid=0;sp=1.0
else:
  d=D+'/dl1/kokoro-multi-lang-v1_0/'
  m=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',lexicon='',lang='pt-br'),num_threads=1); sid=int(v);sp=1.12
t=so.OfflineTts(so.OfflineTtsConfig(model=m)); os.makedirs('v_'+v,exist_ok=True); tot=0
import numpy as np
for k,s in json.load(open("script.json"))[int(sys.argv[2])::3]:
  a=t.generate(s,sid=sid,speed=sp); x=np.asarray(a.samples,dtype=np.float32).reshape(-1); sf.write(f"v_{v}/{k}.wav",x,int(a.sample_rate)); tot+=len(a.samples)/a.sample_rate
print(v,round(tot,1),a.sample_rate)

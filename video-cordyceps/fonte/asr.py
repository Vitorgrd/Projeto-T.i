import sys,json,sherpa_onnx as so,soundfile as sf,glob,os
d=glob.glob('../dl4/*/')[0]; v=sys.argv[1]
r=so.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=1)
o={}
for k,_ in json.load(open("script.json"))[int(sys.argv[2])::3]:
  a,sr=sf.read(f'v_{v}/{k}.wav',dtype='float32'); s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s)
  o[k]=dict(text=s.result.text,tok=s.result.tokens,ts=s.result.timestamps,dur=len(a)/sr)
json.dump(o,open(f'asr_{v}_{sys.argv[2]}.json','w'),ensure_ascii=False)
print('##',v,*[f'{k} {x["dur"]:.1f}: {x["text"]}' for k,x in o.items()],sep='\n')

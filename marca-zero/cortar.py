"""python cortar.py CORTES PASTA_VOZ PASTA_FALAS"""
import json,numpy as np,soundfile as sf,sys
ev,sd=sys.argv[2:4]
ns={};exec(open(sys.argv[1]).read(),ns)
for tab,f in((ns['C'],'elvis'),(ns['O'],'orrun')):
    x,sr=sf.read(f'{ev}/{f}.wav')
    for k,(a,b) in tab.items():
        y=x[int(a*sr):int(b*sr)].copy();m=int(.015*sr);y[:m]*=np.linspace(0,1,m);y[-m:]*=np.linspace(1,0,m);sf.write(f'{sd}/{k}.wav',y,sr)
json.dump({k:k+'.wav' for t in(ns['C'],ns['O']) for k in t},open(sd+'/escolha.json','w'))

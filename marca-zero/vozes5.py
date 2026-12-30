"""Falas do episodio 5 com o Chatterbox Multilingual v3 (gratuito, local).
python vozes5.py gerar REF.wav PASTA PARTE/TOTAL | python vozes5.py escolher PASTA PASTA_FALAS (precisa do faster-whisper)"""
import sys,os,time,json,glob,re,unicodedata,numpy as np,soundfile as sf
c,e,g=(.55,.40),(.85,.35),(1.15,.30)   # calmo, emocao, grito: (exaggeration, cfg)
F=dict(z1=("Aquilo não é uma nave. É o dono.",e),n1=("Cem cópias. Um dono. E eu... cego de um olho.",c),
u1=("Ele não quer te matar, Vask. Ele quer se completar.",c),z2=("O anel é cortado... porque falta uma peça.",e),u2=("A peça... é você.",c),
v1=("Isso nunca foi uma marca. É uma chave!",e),z3=("Se o anel fechar, ele acorda milhões de você!",e),v2=("Então eu vou lá em cima.",c),z4=("Vask... você nunca falhou num contrato.",e),v3=("Eu sei. Tá na hora.",c),
z5=("Eu devia ter voltado por você.",e),u3=("Briga comigo depois. Agora... atira!",g),n2=("Cem contratos. Cem capturas. Nenhuma falha.",c),
v4=("Toda coleira... tem duas pontas.",e),v5=("Zero! Agora!",g),k1=("Cadúm!",g),z6=("Te peguei!",g),z7=("Essa aqui... não tem dono.",c),v6=("Contrato... perdido.",c),z8=("O primeiro?",e),v7=("O primeiro.",c),
z9=("E agora, Vask?",e),v8=("Agora... a gente escolhe.",c),n3=("Meu nome é Vask. Foram cem contratos, cem capturas... e uma falha.",c),n4=("A melhor coisa que eu já fiz.",e))
def corta(x,sr):
    h=sr//100;d=np.array([20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-6) for i in range(0,len(x)-h,h)]);on=np.where(d>max(-46,d.max()-38))[0];a,b=max(0,on[0]*h-int(.05*sr)),min(len(x),on[-1]*h+int(.20*sr));y=x[a:b].copy();m=int(.015*sr);y[:m]*=np.linspace(0,1,m);y[-m:]*=np.linspace(1,0,m);return y
def gerar(ref,out,parte):
    import torch;from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
    torch.set_num_threads(2);m=C.from_local(os.environ.get('CB','cb/m'),'cpu');i,n=map(int,parte.split('/'));os.makedirs(out,exist_ok=True);pronto=None
    for k in list(F)[i::n]:
        tx,(ex,cf)=F[k]
        for s in range(3):
            o=f'{out}/{k}_{s}.wav'
            if os.path.exists(o):continue
            torch.manual_seed(100*s+7);t=time.time();w=m.generate(tx,language_id='pt',audio_prompt_path=None if pronto else ref,exaggeration=ex,cfg_weight=cf,temperature=.75+.05*s).squeeze().numpy();pronto=1;sf.write(o,w,m.sr);print('OK',k,s,round(len(w)/m.sr,1),round(time.time()-t),flush=True)
lim=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower())).replace('vasque','vask').replace('sem ','cem ').split()
def escolher(out,dst,parte='0/1'):
    import difflib;from faster_whisper import WhisperModel;from scipy.signal import resample_poly as rp
    m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=1 if parte!='0/1' else 4);a_,n_=map(int,parte.split('/'));os.makedirs(dst,exist_ok=True)
    for k,(tx,_) in list(F.items())[a_::n_]:
        L=[]
        for f in sorted(glob.glob(f'{out}/{k}_*.wav')):
            x,sr=sf.read(f);y=corta(x,sr);s=' '.join(q.text.strip() for q in m.transcribe(rp(y,2,3).astype(np.float32),language='pt')[0]);r=difflib.SequenceMatcher(None,' '.join(lim(tx)),' '.join(lim(s))).ratio();n=int(.05*sr);p=[]
            for i in range(0,len(y)-n,n//2):
                w=y[i:i+n]
                if np.sqrt((w**2).mean())<.03:continue
                a=np.correlate(w,w,'full')[n-1:];lo,hi=sr//330,sr//65;j=lo+a[lo:hi].argmax()
                if a[j]>.5*a[0]:p.append(sr/j)
            v=float(np.std(np.log2(p))*12) if len(p)>3 else 0;ps=len(tx)/(len(y)/sr);L.append((round(r,2)+.02*min(v,5)-.02*max(0,9-ps),f,y,s,round(v,1),round(len(y)/sr,1),round(r,2)))
        L.sort(key=lambda q:-q[0]);b=L[0];sf.write(f'{dst}/{k}.wav',b[2],sr);print(k,os.path.basename(b[1]),'dur',b[5],'var',b[4],'conf',b[6],'|',b[3],'| outras',[q[6] for q in L[1:]],flush=True)
    json.dump({k:k+'.wav' for k in list(F)+['o1','o2']},open(dst+'/escolha.json','w'))
if __name__=='__main__':{'gerar':gerar,'escolher':escolher}[sys.argv[1]](*sys.argv[2:])

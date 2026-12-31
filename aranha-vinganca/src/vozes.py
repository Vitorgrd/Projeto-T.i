# Gera cada fala (Chatterbox Multilingual, MIT; referencias sinteticas do Kokoro, Apache-2.0)
import sys,os,torch,soundfile as sf,librosa
from pathlib import Path
from roteiro import EP
import inspect
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
R='/home/user/tts/'; out=Path('../audio/falas'); out.mkdir(parents=True,exist_ok=True)
CFG={'C':('ref_pf_dora.wav',.8,.4),'T':('ref_pm_alex.wav',.3,.5),'F':('ref_pm_santa.wav',.8,.4)}
only=sys.argv[1:]
torch.set_num_threads(4)
m=M.from_pretrained(device='cpu')
for v,(r,ex,cfg) in CFG.items():
  m.prepare_conditionals(R+r,exaggeration=ex)
  for e,sh in EP.items():
    for sid,ls,_,_ in sh:
      for i,(c,t) in enumerate(ls):
        k=f'{e}_{sid}_{i}_{c}'
        if c!=v or (only and k not in only) or (not only and (out/f'{k}.wav').exists()): continue
        torch.manual_seed(int(os.environ.get('SEED',7)))
        w=m.generate(t,language_id='pt',exaggeration=ex,cfg_weight=cfg,temperature=.7)
        sf.write(out/f'{k}.wav',w.squeeze().numpy(),m.sr); print(k,round(w.shape[-1]/m.sr,2),flush=True)

import sys,json,torch,os,time,soundfile as sf,librosa,numpy as np
import chatterbox.mtl_tts as m
from safetensors.torch import load_file
torch.set_num_threads(int(os.environ.get("TH","4")))
from chatterbox.models.t3 import T3
from chatterbox.models.t3.modules.t3_config import T3Config
def load():
    ve=m.VoiceEncoder(); ve.load_state_dict(torch.load("ck/ve.pt",map_location="cpu",weights_only=True)); ve.eval()
    t3=T3(T3Config.multilingual()); t3.load_state_dict(load_file("ck/t3_pt_br.safetensors")); t3.eval()
    s=m.S3Gen(); print(s.load_state_dict(torch.load("ck/s3gen_v3.pt",map_location="cpu",weights_only=True),strict=False)); s.eval()
    tok=m.MTLTokenizer("ck/grapheme_mtl_merged_expanded_v1.json")
    return m.ChatterboxMultilingualTTS(t3,s,ve,tok,"cpu",conds=m.Conditionals.load("ck/conds.pt"))
if __name__=="__main__":
    M=load(); mode=sys.argv[1]
    if mode=="ref":
        t=time.time(); torch.manual_seed(3)
        w=M.generate("Fala, meu parceiro. Presta atenção, que essa história aqui é pesada, e foi na rua que ela começou.","pt",exaggeration=.6,cfg_weight=.4).squeeze().numpy()
        sf.write("ref0.wav",w,24000)
        sf.write("ref.wav",librosa.effects.pitch_shift(w,sr=24000,n_steps=-3.5),24000)
        print("t",time.time()-t,len(w)/24000)
    else:
        M.prepare_conditionals("ref0.wav",exaggeration=.5); L=json.load(open("lines.json"))
        for i in map(int,sys.argv[2].split(",")):
            for s in map(int,sys.argv[3].split(",")):
                torch.manual_seed(s*100+i)
                w=M.generate(L[i][1],"pt",exaggeration=.5,cfg_weight=.5,temperature=.6).squeeze().numpy()
                sf.write(f"seg/{i:02d}_{s}.wav",w,24000); print(i,s,len(w)/24000,flush=True)

"""render2d.py saida.mp4 inicio fim  |  render2d.py --folha saida.png t1,t2,..."""
import os,sys,subprocess,numpy as np,skia,wave
import toon,planos
from toon import W,H
EP=os.environ.get('EP','1'); AU=os.environ.get('SOMBRA_TRABALHO','.')+('/audio/' if EP=='1' else f'/audio{EP}/')
def env(nome):   # quanto a boca abre em cada quadro
    w=wave.open(AU+nome); x=np.abs(np.frombuffer(w.readframes(w.getnframes()),'int16').astype(float)); n=w.getframerate()//24; e=np.array([x[i:i+n].mean() for i in range(0,len(x),n)]); return list(np.clip(e/np.percentile(e,92),0,1))
if EP=='1': planos.LAB[:]=[0]*4+env('lia.wav')   # fala entra 0,15 s depois do corte
elif EP=='3':
    import planos3; planos=planos3; planos.LAB[:]=[0]*(100*24); AU=AU.replace('audio3','audio2'); e=env('lia2.wav'); k=round((7.9-1.68)*24); planos.LAB[k:k+len(e)]=e; import planos2; planos2.LAB[:]=planos.LAB
else:
    import planos2; planos=planos2; planos.LAB[:]=[0]*(100*24)
    for f,a in(('lia.wav',23.35),('lia2.wav',86.2)): e=env(f); k=round(a*24); planos.LAB[k:k+len(e)]=e
def quadro(T,s=1):
    sf=skia.Surface(int(W*s),int(H*s)); c=sf.getCanvas(); c.scale(s,s); k=max(i for i,q in enumerate(planos.CUTS[:-1]) if T>=q-1e-6); t=T-planos.CUTS[k]; toon.SEED=int(T*8)
    c.save(); planos.PL[k](c,t,planos.CUTS[k+1]-planos.CUTS[k]); c.restoreToCount(1); return sf
if sys.argv[1]=='--folha':
    ts=[float(q) for q in sys.argv[3].split(',')]; n=min(9,len(ts)); r=-(-len(ts)//n); sh=skia.Surface(220*n,391*r); 
    for i,T in enumerate(ts): im=quadro(T,.4).makeImageSnapshot(); sh.getCanvas().drawImageRect(im,skia.Rect.MakeXYWH(i%n*220,i//n*391,217,388),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
    sh.makeImageSnapshot().save(sys.argv[2],skia.kPNG)
else:
    a,b=int(float(sys.argv[2])*24+.5),int(float(sys.argv[3])*24+.5); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv444p',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(quadro(i/24).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait()

"""Monta: planos + legendas palavra a palavra + cartão final + áudio -> 1080x1920."""
import json,subprocess,sys,os,re,glob,numpy as np
from PIL import Image,ImageFilter,ImageDraw
W,FR,OUT=sys.argv[1:4]; FPS=float(sys.argv[4]) if len(sys.argv)>4 else 24; step=round(24/FPS); os.makedirs(f'{W}/seq',exist_ok=True)
CUTS=[0,3.66,4.74,6.0,7.22,10.66,14.75,17.78,19.4,20.87,24.75,28.9,31.38,34.95,37.54,40.1,42.28,45.0,48.25,51.55,54.1,57.0,60.6,63.45,66.4,67.64,70.14,73.59,75.99,76.9,78.83,81.38,83.3]
END=87.4
for f in glob.glob(f'{W}/seq/*'): os.remove(f)
eye=[]
def endcard(t):
    """olhos da sombra abrindo no escuro"""
    im=Image.new('RGB',(540,960)); d=ImageDraw.Draw(im); o=max(0,min(1,(t-.35)/.25)); o*=1-max(0,1-abs(t-1.9)/.09); o*=1-max(0,min(1,(t-3.7)/.3)); h=9*o
    if h>.4:
        for s in(-1,1): d.ellipse((270+s*46-27,330-h,270+s*46+27,330+h),fill=(255,240,215))
    g=im.filter(ImageFilter.GaussianBlur(16)); a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.2))).astype(float)+1.3*np.asarray(g).astype(float); return Image.fromarray(a.clip(0,255).astype('uint8'))
n=0; miss=0
for i in range(int(END*FPS)):
    t=i/FPS; k=max(j for j,c in enumerate(CUTS) if t>=c-1e-6)
    dst=f'{W}/seq/{i:05d}.png'
    if k==32: endcard(t-CUTS[32]).save(dst); continue
    q=int(round((t-CUTS[k])*24))//step*step
    fs=sorted(glob.glob(f'{FR}/s{k+1:02d}/????.png')) if k!=n or i==0 else fs; n=k
    m={int(os.path.basename(f)[:4]) for f in fs}; 
    if q not in m: miss+=1; q=max([x for x in m if x<=q],default=min(m))
    os.symlink(f'{FR}/s{k+1:02d}/{q:04d}.png',dst)
print('quadros',i+1,'faltando',miss)
# legendas
SH=6.3; w=json.load(open(f'{W}/audio/words.json')); w=w.get('words',w) if isinstance(w,dict) else w; L=[]; br=False
for x in w:
    s=x['text'].strip()
    if x.get('type','word')!='word' or not s: continue
    if s.startswith('['): br=True
    if not br: a=x['start']; d=SH if a>57.1 else 0; L.append((a+d,x['end']+d,s,'N'))
    if s.endswith(']'): br=False
for a,b,s in((.16,.9,'Davi...'),(1.6,1.76,'sou'),(1.92,2.5,'eu,'),(2.64,2.72,'a'),(2.8,3.6,'Lia.'),(3.92,4.08,'Eu'),(4.16,4.4,'ainda'),(4.48,4.6,'tô'),(4.64,4.8,'aqui'),(4.88,5.84,'embaixo...')): L.append((a+57.15,b+57.15,s,'L'))
for a,b,s in((.16,1.1,'Davi...'),(1.6,2.45,'CORRE!')): L.append((a+81.2,b+81.2,s,'L'))
L.sort(); G=[]; g=[]
for x in L:
    if g and (x[3]!=g[-1][3] or len(g)>=4 or sum(len(y[2])+1 for y in g)+len(x[2])>17 or re.search(r'[.!?:,]$',g[-1][2]) or x[0]-g[-1][1]>.5): G.append(g); g=[]
    g.append(x)
G.append(g)
T=lambda s:f'{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}'
A=['[Script Info]','PlayResX: 1080','PlayResY: 1920','WrapStyle: 1','[V4+ Styles]','Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
'Style: N,Inter Black,82,&H00FFFFFF,0,&H00101010,&H90000000,0,0,0,0,100,100,-1,0,1,7,3,5,80,80,0,1','Style: L,Inter Black,82,&H00F5E3C0,0,&H00301808,&H90000000,0,1,0,0,100,100,-1,0,1,7,3,5,80,80,0,1',
'Style: E1,Anton,210,&H00FFFFFF,0,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,5,60,60,0,1','Style: E2,Inter Black,62,&H002A2AE0,0,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,60,60,0,1','Style: E3,Inter Black,54,&H00D8D8D8,0,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1',
'[Events]','Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
for i,g in enumerate(G):
    e=min(g[-1][1]+.35,G[i+1][0][0] if i+1<len(G) else 99)
    for j,x in enumerate(g):
        a=x[0] if j else g[0][0]-.03; b=g[j+1][0] if j+1<len(g) else e
        hl=r'{\c&H2BC8FF&}' if x[3]=='N' else r'{\c&H5050FF&}'
        s=' '.join((hl+y[2].upper()+r'{\r}') if y is x else y[2].upper() for y in g)
        pop=r'\fscx112\fscy112\t(0,90,\fscx100\fscy100)' if j==0 else ''
        s=s.replace(r'{\r}',r'{\c&HFFFFFF&}' if x[3]=='N' else r'{\c&HF5E3C0&}')
        Y=330 if a<3.6 else 1010 if (19.3<a<20.8 or 57<=a<60.55 or 67.6<=a<72) else 1330
        A.append(f'Dialogue: 0,{T(max(0,a))},{T(b)},{x[3]},,0,0,0,,{{\\pos(540,{Y}){pop}}}{s}')
A.append(f'Dialogue: 1,{T(84.2)},{T(END)},E1,,0,0,0,,{{\\pos(540,960)\\fad(250,250)}}EPISÓDIO 2'); A.append(f'Dialogue: 1,{T(84.6)},{T(END)},E2,,0,0,0,,{{\\pos(540,1130)\\fad(300,250)}}O ÚLTIMO COM SOMBRA'); A.append(f'Dialogue: 1,{T(85.2)},{T(END)},E3,,0,0,0,,{{\\pos(540,1290)\\fad(300,250)}}Você olharia pra baixo?')
open(f'{W}/leg.ass','w').write('\n'.join(A)); os.makedirs(f'{W}/fonts',exist_ok=True)
vf=f"scale=1080:1920:flags=lanczos,unsharp=5:5:.55:3:3:0,eq=contrast=1.03:saturation=1.05,vignette=PI/7.5,noise=alls=4:allf=t,ass={W}/leg.ass:fontsdir={W}/fonts,format=yuv420p"
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{W}/seq/%05d.png','-i',f'{W}/audio/mix.wav','-vf',vf,'-af','loudnorm=I=-14:TP=-1.2:LRA=11','-r','24','-c:v','libx264','-preset',os.environ.get('PRE','medium'),'-crf','18','-maxrate','7500k','-bufsize','15M','-c:a','aac','-b:a','192k','-ar','48000','-t',str(END),'-movflags','+faststart',OUT],check=True)

"""montar.py <trabalho> <lista.txt> <saida.mp4>: junta os trechos, legenda palavra a palavra e áudio."""
import json,subprocess,sys,os,re
W,FR,OUT=sys.argv[1:4]
END=87.4; CAPA=.5  # legenda só depois da capa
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
    if g and (x[3]!=g[-1][3] or len(g)>=4 or sum(len(y[2])+1 for y in g)+len(x[2])>15 or re.search(r'[.!?:,]$',g[-1][2]) or x[0]-g[-1][1]>.5): G.append(g); g=[]
    g.append(x)
G.append(g)
T=lambda s:f'{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}'
A=['[Script Info]','PlayResX: 1080','PlayResY: 1920','WrapStyle: 1','[V4+ Styles]','Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
'Style: N,Inter Black,98,&H00FFFFFF,0,&H00101010,&H90000000,0,0,0,0,100,100,-1,0,1,7,3,5,80,80,0,1','Style: L,Inter Black,98,&H00F5E3C0,0,&H00301808,&H90000000,0,1,0,0,100,100,-1,0,1,7,3,5,80,80,0,1',
'Style: E1,Anton,210,&H00FFFFFF,0,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,5,60,60,0,1','Style: E2,Inter Black,62,&H002A2AE0,0,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,60,60,0,1','Style: E3,Inter Black,54,&H00D8D8D8,0,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1',
'[Events]','Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
for i,g in enumerate(G):
    e=min(g[-1][1]+.35,G[i+1][0][0]-.03 if i+1<len(G) else 99)
    for j,x in enumerate(g):
        a=x[0] if j else g[0][0]-.03; b=g[j+1][0] if j+1<len(g) else e
        hl=r'{\c&H2BC8FF&}' if x[3]=='N' else r'{\c&H5050FF&}'
        if b<=CAPA: continue
        a=max(a,CAPA)
        s=' '.join((hl+y[2].upper()+r'{\r}') if y is x else y[2].upper() for y in g)
        pop=r'\fscx112\fscy112\t(0,90,\fscx100\fscy100)' if j==0 else ''
        s=s.replace(r'{\r}',r'{\c&HFFFFFF&}' if x[3]=='N' else r'{\c&HF5E3C0&}')
        Y=1400
        A.append(f'Dialogue: 0,{T(max(0,a))},{T(b)},{x[3]},,0,0,0,,{{\\pos(540,{Y}){pop}}}{s}')
open(f'{W}/leg.ass','w').write('\n'.join(A))
vf=f"ass={W}/leg.ass:fontsdir={W}/fonts,format=yuv420p"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',FR,'-i',f'{W}/audio/mix.wav','-map','0:v','-map','1:a','-vf',vf,'-af','loudnorm=I=-14:TP=-1.5:LRA=11','-r','24','-c:v','libx264','-preset','medium','-crf','17','-maxrate','12M','-bufsize','24M','-c:a','aac','-b:a','192k','-ar','48000','-t',str(END),'-movflags','+faststart',OUT],check=True)

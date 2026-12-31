"""montar.py <trabalho> <lista.txt> <saida.mp4>: junta os trechos, legenda palavra a palavra e áudio."""
import json,subprocess,sys,os,re
W,FR,OUT=sys.argv[1:4]
CAPA=.5  # legenda só depois da capa
# legendas
EP=os.environ.get('EP','1'); AU='audio' if EP=='1' else 'audio'+EP
# por episódio: duração, atrasos da narração (a partir de, soma) e falas da Lia (início, palavras)
CFG={'1':(87.4,[(57.1,6.3)],[(57.15,[(.16,.9,'Davi...'),(1.6,1.76,'sou'),(1.92,2.5,'eu,'),(2.64,2.72,'a'),(2.8,3.6,'Lia.'),(3.92,4.08,'Eu'),(4.16,4.4,'ainda'),(4.48,4.6,'tô'),(4.64,4.8,'aqui'),(4.88,5.84,'embaixo...')]),(81.2,[(.16,1.1,'Davi...'),(1.6,2.45,'CORRE!')])]),
'2':(96.6,[(23.5,8.6),(53.7,10.4)],[(23.35,[(.16,.96,'Davi...'),(1.68,1.76,'eu'),(1.84,2.08,'não'),(2.16,2.32,'sou'),(2.36,2.4,'a'),(2.48,2.72,'sua'),(2.76,3.48,'sombra.'),(3.76,3.92,'Sou'),(4.08,4.64,'eu,'),(4.68,4.72,'a'),(4.8,5.68,'Lia.'),(5.81,5.84,'Eu'),(5.92,6.2,'tomei'),(6.24,6.27,'o'),(6.29,6.56,'lugar'),(6.64,6.96,'dela'),(7.04,7.12,'pra'),(7.2,7.44,'ficar'),(7.55,7.76,'perto'),(7.8,7.84,'de'),(7.92,8.72,'você.')]),
 (86.2,[(.08,.84,'Davi...?'),(1.76,1.84,'Se'),(1.92,2.16,'você'),(2.24,2.4,'tá'),(2.45,2.56,'aí'),(2.64,3.36,'fora...'),(3.76,3.92,'quem'),(4,4.08,'é'),(4.2,4.32,'esse'),(4.4,4.48,'aqui'),(4.56,4.64,'do'),(4.68,4.8,'meu'),(4.84,5.52,'lado?')])])}
def ler(p): w=json.load(open(f'{W}/{p}')); return w.get('words',w) if isinstance(w,dict) else w
if EP=='3':   # narração remontada: ver edicao3.py
    from edicao3 import EDL,FONTE,LIA2; END=74.0; L=[]
    for f,a,b,at in EDL:
        ps=LIA2 if f=='L' else [(x['start'],x['end'],x['text'].strip()) for x in ler(FONTE[f][1]) if x['text'].strip() and not re.search(r'[\[\]]',x['text'])]
        L+=[(p+at-a,min(q,b)+at-a,s,'L' if f=='L' else 'N') for p,q,s in ps if p>=a-.01 and p<b-.03]
else:
    END,AT,FALAS=CFG[EP]; w=ler(AU+'/words.json'); L=[]; br=False
    for x in w:
        s=x['text'].strip()
        if x.get('type','word')!='word' or not s: continue
        if s.startswith('['): br=True
        if not br: a=x['start']; d=max([0]+[k for q,k in AT if a>q]); L.append((a+d,x['end']+d,s,'N'))
        if s.endswith(']'): br=False
    for q,ps in FALAS: L+=[(a+q,b+q,s,'L') for a,b,s in ps]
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
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',FR,'-i',f'{W}/{AU}/mix.wav','-map','0:v','-map','1:a','-vf',vf,'-af','loudnorm=I=-14:TP=-1.5:LRA=11','-r','24','-c:v','libx264','-preset','medium','-crf','17','-maxrate','12M','-bufsize','24M','-c:a','aac','-b:a','192k','-ar','48000','-t',str(END),'-movflags','+faststart',OUT],check=True)

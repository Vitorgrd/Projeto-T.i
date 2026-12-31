# Pos-producao: brilho, vinheta, granulado, legendas, titulos e mixagem final (1080x1920, 24 fps)
import sys,json,subprocess,glob,os,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ep=int(sys.argv[1]); src=sys.argv[2]; out=sys.argv[3]; still=sys.argv[4] if len(sys.argv)>4 else None
W,H=1080,1920; FN=subprocess.run(['fc-match','-f','%{file}','Inter:style=Black'],capture_output=True,text=True).stdout
tm=json.load(open(f'../audio/ep{ep}.json')); F=lambda s:ImageFont.truetype(FN,s); COL={'C':(255,255,255),'T':(255,92,72),'F':(170,215,255)}; YE=(255,205,40)
TI={1:('SUGADA!','EPISÓDIO 1'),2:('O PLANO','EPISÓDIO 2'),3:('VINGANÇA','EPISÓDIO 3')}; FI={1:('CONTINUA...','EP. 2: O PLANO'),2:('CONTINUA...','EP. 3: VINGANÇA'),3:('FIM?','COMENTA AÍ!')}
def label(txt,size,col,stroke=12,rot=0,box=None):
    f=F(size); b=f.getbbox(txt,stroke_width=stroke); p=46; im=Image.new('RGBA',(b[2]-b[0]+2*p,b[3]-b[1]+2*p),(0,0,0,0)); d=ImageDraw.Draw(im); 
    if box: d.rounded_rectangle((12,12,im.width-12,im.height-12),24,fill=box); d.text((p-b[0],p-b[1]),txt,font=f,fill=col)
    else:
        d.text((p-b[0],p-b[1]+9),txt,font=f,fill=(0,0,0,170),stroke_width=stroke+4,stroke_fill=(0,0,0,170)); im=im.filter(ImageFilter.GaussianBlur(7)); d=ImageDraw.Draw(im); d.text((p-b[0],p-b[1]),txt,font=f,fill=col,stroke_width=stroke,stroke_fill=(18,8,12))
    return im.rotate(rot,Image.BICUBIC,expand=True) if rot else im
def fit(txt,wd,mx):
    s=mx
    while F(s).getlength(txt)>wd: s-=4
    return s
def card(a,b,tag):
    c=Image.new('RGBA',(W,H),(0,0,0,0)); x=label(tag,46,(255,255,255),box=(196,20,24,255)); c.alpha_composite(x,((W-x.width)//2,150)); y=label(a,fit(a,880,230),YE,16,3); c.alpha_composite(y,((W-y.width)//2,250)); 
    if b: z=label(b,fit(b,800,84),(255,255,255),10); c.alpha_composite(z,((W-z.width)//2,250+y.height-70))
    return c
CT=card(TI[ep][0],TI[ep][1],'A VINGANÇA DA ARANHA'); CF=card(FI[ep][0],FI[ep][1],'A VINGANÇA DA ARANHA')
caps=[]
for s in tm['shots']:
    for l in s['lines']:
        w=l['text'].split(); ch=[]; cur=[]
        for q in w:
            cur.append(q)
            if len(' '.join(cur))>=13 or q[-1] in '.!?,:': ch.append(' '.join(cur)); cur=[]
        if cur: ch.append(' '.join(cur))
        n=sum(len(c)+2 for c in ch); t=l['t0']
        for c in ch:
            d=(l['t1']-l['t0'])*(len(c)+2)/n; caps.append((t,t+d,c.rstrip(',').upper(),COL[l['c']])); t+=d
lab={}
def cap(c):
    if c not in lab: lab[c]=label(c[2],fit(c[2],900,82),c[3],11)
    return lab[c]
yy,xx=np.mgrid[0:H,0:W]; vg=1-.34*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.5)*1.55-.12,0,1)[...,None].astype(np.float32); rng=np.random.default_rng(1); GR=[rng.normal(0,3.0,(H//2,W//2)).astype(np.float32) for _ in range(6)]; GR=[np.asarray(Image.fromarray(g).resize((W,H),Image.BILINEAR))[...,None]*1.3 for g in GR]
cv2.setNumThreads(2); DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); raw={}
def ler(f):
    if f not in raw:
        for k in [k for k in raw if abs(k-f)>2]: del raw[k]
        raw[f]=cv2.imread(f'{src}/{f:05d}.jpg')
    return raw[f]
def borrar(f):  # obturador de 180 graus ao longo do movimento real entre quadros
    a=ler(f); s=next(s for s in tm['shots'] if s['f0']<=f<s['f1']); g=f+1 if f+1<s['f1'] else f-1
    if not os.path.exists(f'{src}/{g:05d}.jpg'): return Image.fromarray(a[...,::-1])
    b=ler(g); h,w=a.shape[:2]; q=lambda i:cv2.cvtColor(cv2.resize(i,(w//2,h//2),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    fl=DIS.calc(q(a),q(b),None); fl=cv2.GaussianBlur(cv2.resize(fl,(w,h))*2,(0,0),4); m=np.hypot(fl[...,0],fl[...,1]); fl*=np.minimum(1,38/np.maximum(m,1e-3))[...,None]
    if np.percentile(m,99)<1.2: return Image.fromarray(a[...,::-1])
    y,x=np.mgrid[0:h,0:w].astype(np.float32); o=sum(cv2.remap(a,x+fl[...,0]*k,y+fl[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32) for k in map(float,np.linspace(-.26,.26,7)))/7
    return Image.fromarray(np.uint8(np.clip(o+.5,0,255))[...,::-1])
def base(f):
    im=borrar(f); sm=np.asarray(im.resize((270,480),Image.BOX)).astype(np.float32); br=np.clip(sm.max(2,keepdims=True)-205,0,50)/50*sm
    g=sum(np.asarray(Image.fromarray(np.uint8(np.clip(br,0,255))).filter(ImageFilter.GaussianBlur(r)).resize((W,H),Image.BICUBIC)).astype(np.float32)*k for r,k in((5,.28),(18,.30)))
    a=np.asarray(im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2))).astype(np.float32); return (255-(255-a)*(1-np.clip(g,0,255)/255))*vg
def frame(f,k):
    global memo
    if memo[0]!=f: memo=(f,base(f))
    t=f/30; a=memo[1]+GR[f%6]; im=Image.fromarray(np.uint8(np.clip(a,0,255))).convert('RGBA'); s=next(s for s in tm['shots'] if s['f0']<=f<s['f1'])
    if s['id']=='thumb': im.alpha_composite(CT)
    if s['id']=='fim':
        u=min(1,(t-s['f0']/30)/.25); z=1.25-.25*u; c=CF if u>=1 else CF.resize((int(W*z),int(H*z))).crop((int(W*(z-1)/2),int(H*(z-1)*.2),int(W*(z-1)/2)+W,int(H*(z-1)*.2)+H)); im.alpha_composite(c)
    for c in caps:
        if c[0]<=t<c[1]:
            l=cap(c); u=min(1,(t-c[0])/.09); 
            if u<1: q=.86+.14*u; l=l.resize((int(l.width*q),int(l.height*q)))
            im.alpha_composite(l,((W-l.width)//2,1500-l.height//2))
    return im.convert('RGB')
memo=(-1,None)
if still: frame(int(still),0).save(out,quality=95); sys.exit()
N=tm['frames']; A,B=map(int,os.environ.get('TRECHO',f'0:{N}').split(':')); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-ss',str(A/30),'-i',f'../audio/ep{ep}.wav','-c:v','libx264','-preset','medium','-crf','23','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for f in range(A,B):
    p.stdin.write(frame(f,0).tobytes())
p.stdin.close(); p.wait(); print(out,(B-A)/30,'s')

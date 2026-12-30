"""Montagem: python montagem.py dur|som|video|tudo PASTA_QUADROS PASTA_FALAS SAIDA"""
import sys,os,json,subprocess,numpy as np,soundfile as sf
FPS=24;SOM='som';TXT=('EPISÓDIO 1  ·  O ALVO','EPISÓDIO 2','“Cento e um”');TIT=lambda TL:(2.9,5.9)
ORDEM=['A1','A2','A3','A4','A5','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6','D1','D2','D3','D4'];FIM=4.6
# plano: (duracao minima, [(fala, atraso, tipo, [partes da legenda], quem)])
R={'A1':(6.0,[('n1',1.0,'narra',['Dizem que, em Ossara...','nem os mortos descansam.'],'')]),
'A2':(8.6,[('n2',.3,'narra',['Meu nome é VASK.','Eu caço gente pra viver.','Já foram CEM contratos...','e CEM capturas.'],'')]),
'A3':(3.4,[('n3',.9,'narra',['Eu nunca falhei.'],'')]),
'A4':(7.0,[('o1',1.2,'alien',['Último contrato, Vask.','Traga o ZERO...','e devolvo a sua memória.'],'ORRUN')]),
'A5':(6.2,[('v1',.09,'fora',['Dez anos... apagados','da minha cabeça.','Por esse preço?','Eu trago qualquer um.'],'VASK')]),
'B1':(4.6,[('v2',1.7,'fora',['Ah, não... Não, não, não!'],'VASK')]),
'B2':(4.0,[('v3',.5,'fora',['CORRE! CORRE, CORRE!'],'VASK')]),
'B3':(3.9,[]),'B4':(3.2,[]),'B5':(5.0,[('v5',2.6,'fora',['Hã... essa foi por pouco.'],'VASK')]),
'C1':(6.4,[('n4',.8,'narra',['O sinal vinha de uma nave.','Caída ali... há DEZ ANOS.'],'')]),
'C2':(4.8,[('v6',.7,'dentro',['Zero! Acabou.','Sai daí... devagar.'],'VASK')]),
'C3':(4.4,[]),'C4':(4.8,[('v7',2.35,'dentro',['Não... Não pode ser.'],'VASK')]),
'C5':(4.6,[('z1',1.7,'zero',['Você demorou... irmão.'],'ZERO')]),
'C6':(7.4,[('z2',.4,'zero',['Sabe os CEM que você caçou?','Olha pra eles, Vask.','Eram todos... VOCÊ.'],'ZERO')]),
'D1':(5.4,[('o2',.9,'alien',['Contrato cumprido.','Eliminem os dois.'],'ORRUN')]),
'D2':(4.0,[]),'D3':(6.0,[('v8',.35,'dentro',['Me diz que você sabe lutar.'],'VASK'),('z3',.3,'zero',['Eu sei tudo o que VOCÊ sabe.'],'ZERO'),('v9',.35,'dentro',['Então a gente tá ferrado.'],'VASK')]),'D4':(1.75,[])}
def linha(fd):
    esc=json.load(open(f'{fd}/escolha.json'));DU,TL,FA,LG={}, {},[],[];t=0
    for p in ORDEM:
        d,fs=R[p];u=0
        for k,at,tp,ps,q in fs:
            arq=f'{fd}/{esc[k]}';x,sr=sf.read(arq);n=len(x)/sr;t0=u+at;FA.append((arq,t+t0,tp));u=t0+n
            # divide a legenda nas pausas mais proximas da proporcao de letras
            w=int(sr*.03);e=np.array([np.sqrt((x[i:i+w]**2).mean()) for i in range(0,len(x)-w,w)]);e=np.convolve(e,np.ones(5)/5,'same');tot=sum(map(len,ps));c=[0];ac=0
            for s in ps[:-1]:
                ac+=len(s);g=ac/tot*len(e);j=np.arange(len(e));c.append(int(np.argmin(e/e.max()+((j-g)/(len(e)*.13))**2*.5)))
            c.append(len(e)+8)
            for i,s in enumerate(ps):LG.append((t+t0+c[i]*.03,t+t0+c[i+1]*.03,s,q))
        d=round(max(d,u+.35)*FPS)/FPS;DU[p]=d;TL[p]=(t,d);t+=d
    LG=[(a,min(b,LG[i+1][0]) if i+1<len(LG) else b,x,q) for i,(a,b,x,q) in enumerate(LG)]
    return DU,TL,FA,LG,t+FIM
def fonte(sz,p='Inter-ExtraBold'):
    from PIL import ImageFont;return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{p}.otf',sz)
def rotulo(txt,quem):
    from PIL import Image,ImageDraw,ImageFilter
    al=quem in('ORRUN','A MARCA');f=fonte(66 if len(txt)<24 else 58,'Inter-ExtraBoldItalic' if al else 'Inter-ExtraBold');im=Image.new('RGBA',(1080,300));d=ImageDraw.Draw(im);ws=txt.split(' ');sp=d.textlength(' ',font=f);L=[[]]
    for w in ws:
        if L[-1] and sum(d.textlength(q,font=f)+sp for q in L[-1]+[w])>900:L.append([])
        L[-1].append(w)
    y=70
    if quem:
        g=fonte(32,'Inter-Bold');c={'VASK':(110,220,255),'ZERO':(255,170,60),'ORRUN':(110,255,225),'UM':(225,232,255),'A MARCA':(255,120,70),'???':(225,232,255)}[quem];s=quem+(' · traduzido do vesh' if al else '');d.text((540,34),s,font=g,fill=c+(255,),anchor='mm',stroke_width=3,stroke_fill=(0,0,0,220))
    for l in L:
        W=sum(d.textlength(q,font=f) for q in l)+sp*(len(l)-1);x=540-W/2
        for w in l:
            hi=sum(c.isupper() for c in w)>1;d.text((x,y),w,font=f,fill=(255,196,60,255) if hi else ((190,255,240,255) if al else (255,255,255,255)),stroke_width=6,stroke_fill=(0,0,0,255));x+=d.textlength(w,font=f)+sp
        y+=78
    a=np.array(im).astype(np.float32);sh=im.filter(ImageFilter.GaussianBlur(12)).split()[3];s=np.array(sh).astype(np.float32)/255*.55;al_=a[...,3]/255;o=al_+s*(1-al_);return a[...,:3]*al_[...,None],o
def titulo(k,final=False):
    """logo MARCA ZERO: um anel cortado"""
    from PIL import Image,ImageDraw
    im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);la=(240,96,30,255)
    if not final:
        d.text((540,300),'MARCA ZERO',font=fonte(118,'Inter-Black'),fill=(255,244,228,255),anchor='mm',stroke_width=4,stroke_fill=(20,8,4,200));d.text((540,392),TXT[0],font=fonte(42,'Inter-Bold'),fill=(255,196,60,255),anchor='mm',stroke_width=3,stroke_fill=(20,8,4,220))
    else:
        r=150;d.arc((540-r,640-r,540+r,640+r),-50+360*0,-50+300*min(1,k*1.6),fill=la,width=26)
        if k>.45:d.ellipse((522,622,558,658),fill=la)
        if k>.3:d.text((540,900),'MARCA ZERO',font=fonte(128,'Inter-Black'),fill=(255,244,228,255),anchor='mm')
        if k>.55:d.text((540,1010),CONT,font=fonte(56,'Inter-Bold'),fill=(255,196,60,255),anchor='mm')
        if k>.7:d.text((540,1180),TXT[1],font=fonte(46,'Inter-Bold'),fill=(200,200,200,255),anchor='mm');d.text((540,1250),TXT[2],font=fonte(64,'Inter-ExtraBoldItalic'),fill=(255,255,255,255),anchor='mm')
    a=np.array(im).astype(np.float32);k=a[...,3]/255;return a[...,:3]*k[...,None],k
CONT='CONTINUA...'
def efeito(f,p,u,d):
    if p=='C4':f+=np.clip(1-abs(u-1.62)/.12,0,1)*70
    if p=='B4':f+=np.clip(1-abs(u-1.16)/.05,0,1)*40
    if p=='D1':f[...,2]+=np.clip(1-abs(u-3.1)/.12,0,1)*90
    if p=='D4' and u>d-.13:f=f*0+255*(1-(u-d+.13)/.13*.4)
    if p=='C2' and u<.3:f*=u/.3
    return f
def video(qd,fd,saida,wav):
    import cv2;DU,TL,FA,LG,tot=linha(fd);W,H=1080,1920
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','24M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',saida],stdin=subprocess.PIPE)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vin=(1-.34*np.clip(((xx/W-.5)**2*1.6+(yy/H-.5)**2*2.0)*1.55,0,1)**1.2)[...,None];rg=np.random.RandomState(2);gr=[cv2.GaussianBlur(rg.randn(H,W).astype(np.float32),(0,0),.7)[...,None]*3.4 for _ in range(6)];T0=titulo(1);rc={i:rotulo(l[2],l[3]) for i,l in enumerate(LG)};n=0;ta,tb=TIT(TL)
    def cobre(im,rgba,op,y0=0):
        c,a=rgba;h=c.shape[0];a=(a*op)[...,None];z=im[y0:y0+h];z*=1-a;z+=c[...,::-1]*op
    ATE=os.environ.get('ATE');PL=ORDEM[:ORDEM.index(ATE)+1] if ATE else ORDEM
    for p in PL:
        for i in range(round(DU[p]*FPS)):
            t=n/FPS;arq=f'{qd}/{p}_{i:04d}.png';b=cv2.imread(arq)
            if b is None:raise SystemExit('falta '+arq)
            f=cv2.resize(b,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);f+=.55*(f-cv2.GaussianBlur(f,(0,0),1.6))
            q=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);q=np.clip(q-168,0,None)*1.5;g=cv2.GaussianBlur(q,(0,0),5)*.45+cv2.GaussianBlur(q,(0,0),22)*.45;f+=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
            f*=vin;f+=gr[(n*5)%6]*(1 if n%2 else -1);u=t-TL[p][0]
            if t<.35:f*=t/.35
            f=efeito(f,p,u,DU[p])
            if ta<t<tb:cobre(f,T0,np.clip(min((t-ta)/.4,(tb-t)/.4),0,1))
            for j,l in enumerate(LG):
                if l[0]<=t<l[1]:cobre(f,rc[j],np.clip((t-l[0])/.09+.25,0,1),1290)
            ff.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes());n+=1
    for i in range(0 if ATE else round(FIM*FPS)):
        k=i/(FIM*FPS);f=np.zeros((H,W,3),np.float32)
        if i>7:cobre(f,titulo(min(1,(k-.07)*1.5),True),1)
        g=cv2.GaussianBlur(cv2.resize(f,(W//4,H//4)),(0,0),12);f+=cv2.resize(g,(W,H))*.5
        if k>.93:f*=(1-k)/.07
        ff.stdin.write(np.clip(f+gr[i%6]*.5,0,255).astype(np.uint8).tobytes())
    ff.stdin.close();ff.wait()
def principal():
    m,qd,fd,out=sys.argv[1:5];DU,TL,FA,LG,tot=linha(fd)
    if m=='dur':json.dump(DU,open(out,'w'));print(DU,round(tot,2));[print(round(a,2),round(b,2),q,s) for a,b,s,q in LG]
    if m in('som','tudo'):
        import importlib;importlib.import_module(SOM).montar(TL,FA,tot,out.replace('.mp4','.wav'))
    if m in('video','tudo'):video(qd,fd,out,out.replace('.mp4','.wav'))
if __name__=='__main__':principal()

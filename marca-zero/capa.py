"""Texto das capas e capa como primeiro quadro do video.
python capa.py arte CENA.png EP SAIDA.png | python capa.py video CAPA.png EP.mp4 EP.wav SAIDA.mp4"""
import sys,subprocess,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from montagem import fonte
W,H=1080,1920
# (texto pequeno, texto grande, cor de realce, episodio): tudo entre y=250 e y=1670, que e o que aparece na grade 3:4
T={'2':[('QUAL DELES É',96,(255,255,255)),('O REAL?',232,(255,196,60))],'3':[('100',340,(255,196,60)),('CONTRA 1',190,(255,255,255))],
   '4':[('QUANTO VALE A',104,(255,255,255)),('LIBERDADE?',210,(255,196,60))],
   '5':[('O CONTRATO',160,(255,255,255)),('FINAL',290,(255,196,60))]}
BASE={'2':1130,'3':1180,'4':1210,'5':1230}
def arte(cena,ep,saida):
    b=cv2.resize(cv2.imread(cena),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);b+=.5*(b-cv2.GaussianBlur(b,(0,0),1.8))
    q=np.clip(cv2.GaussianBlur(np.clip(b,0,255),(0,0),4)-165,0,None)*1.5;b+=cv2.GaussianBlur(q,(0,0),14)*.6+cv2.GaussianBlur(q,(0,0),50)*.5
    b=np.clip(b,0,255);g=b.mean(2,keepdims=True);b=g+(b-g)*1.18;b=(b-118)*1.08+120
    y=np.arange(H)[:,None,None];b*=1-.72*np.clip((y-1000)/420,0,1)**1.1;b*=1-.45*np.clip((430-y)/430,0,1)
    im=Image.fromarray(np.clip(b,0,255).astype(np.uint8)[...,::-1]).convert('RGBA')
    c=Image.new('RGBA',(W,H));d=ImageDraw.Draw(c);d.text((540,300),'MARCA ZERO',font=fonte(84,'Inter-Black'),fill=(255,244,228,255),anchor='mm')
    f=fonte(50,'Inter-Black');w=d.textlength('EPISÓDIO '+ep,font=f);d.rounded_rectangle((540-w/2-30,362,540+w/2+30,438),16,fill=(240,96,30,255));d.text((540,400),'EPISÓDIO '+ep,font=f,fill=(255,255,255,255),anchor='mm')
    yy=BASE[ep]
    for s,sz,cor in T[ep]:
        while d.textlength(s,font=fonte(sz,'Inter-Black'))>960:sz-=4
        f=fonte(sz,'Inter-Black');x0,y0,x1,y1=d.textbbox((0,0),s,font=f);d.text((540-(x0+x1)/2,yy-y0),s,font=f,fill=cor+(255,),stroke_width=max(5,sz//28),stroke_fill=(14,6,3,255));yy+=y1-y0+44
    print(ep,'texto termina em y =',yy-44)
    a=c.split()[3];sh=Image.merge('RGBA',[Image.new('L',(W,H),0)]*3+[a.filter(ImageFilter.GaussianBlur(20)).point(lambda v:min(255,int(v*1.1)))]);im=Image.alpha_composite(Image.alpha_composite(im,sh),c).convert('RGB');im.save(saida);im.save(saida[:-4]+'.jpg',quality=94,subsampling=0)
def video(capa,ent,wav,saida,n=3):
    """n quadros de capa + o video original sem recodificar a imagem; o audio atrasa junto"""
    t=saida+'.tmp';p=['-bsf:v','h264_mp4toannexb','-f','h264'];x=['-loglevel','error','-y']
    subprocess.run(['ffmpeg',*x,'-loop','1','-framerate','24','-i',capa,'-frames:v',str(n),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-profile:v','high','-level','4.0','-crf','14','-bf','0','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','12288',t+'1.mp4'],check=True)
    subprocess.run(['ffmpeg',*x,'-i',ent,'-an','-c','copy',t+'2.mp4'],check=True)
    open(t+'.txt','w').write(''.join(f"file '{os.path.abspath(t)}{i}.mp4'\n" for i in(1,2)))
    subprocess.run(['ffmpeg',*x,'-f','concat','-safe','0','-i',t+'.txt','-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-af',f'adelay={n*1000/24:.0f}:all=1','-c:a','aac','-b:a','256k','-movflags','+faststart',saida],check=True)
    for e in('1.mp4','2.mp4','.txt'):os.remove(t+e)
if __name__=='__main__':{'arte':arte,'video':video}[sys.argv[1]](*sys.argv[2:])

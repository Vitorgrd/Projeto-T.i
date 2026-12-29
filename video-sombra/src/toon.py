"""Bonecos 2D bobos: contorno que treme, olho esbugalhado, braço de macarrão e sombra com vida própria."""
import skia, math, random, os
W,H=1080,1920
FD=os.environ.get('SOMBRA_TRABALHO','.')+'/fonts/'
ANTON=skia.Typeface.MakeFromFile(FD+'Anton.ttf')
SEED=0; INK=(28,16,40)
C=lambda c,a=255:skia.Color(int(c[0]),int(c[1]),int(c[2]),int(a))
sin,cos,pi=math.sin,math.cos,math.pi
def cl(x,a=0,b=1): return max(a,min(b,x))
def ss(a,b,t): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def back(a,b,t):
    x=cl((t-a)/(b-a)); return 1+2.7*(x-1)**3+1.7*(x-1)**2 if x>0 else 0
def bounce(x):
    x=cl(x)
    for a,b,c in((1/2.75,0,0),(2/2.75,1.5/2.75,.75),(2.5/2.75,2.25/2.75,.9375),(2,2.625/2.75,.984375)):
        if x<a: return 7.5625*(x-b)**2+c
    return 1
def mix(a,b,k): return tuple(p+(q-p)*k for p,q in zip(a,b))
def fx(dev=2.2,seg=26,s=0): return skia.PathEffect.MakeCompose(skia.CornerPathEffect.Make(14),skia.DiscretePathEffect.Make(seg,dev,SEED*31+s+1))
def ink(c,p,fill,w=9,dev=2.2,line=INK,s=0):
    e=fx(dev,s=s)
    if fill is not None: c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(fill,fill[3] if len(fill)>3 else 255),PathEffect=e))
    if w: c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(line),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap,PathEffect=e))
def flat(c,p,col,a=255): c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(col,a)))
def poly(*pts,close=True):
    p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; 
    if close: p.close()
    return p
def shape(w,h,top=1,bot=1,n=2.3,cx=0,cy=0,k=40):
    p=[]
    for i in range(k):
        a=2*pi*i/k; x=abs(cos(a))**(2/n)*(1 if cos(a)>=0 else -1); y=abs(sin(a))**(2/n)*(1 if sin(a)>=0 else -1); f=top+(bot-top)*(y+1)/2; p.append((cx+x*w/2*f,cy+y*h/2))
    return poly(*p)
def oval(x,y,rx,ry=None): p=skia.Path(); ry=rx if ry is None else ry; p.addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)); return p
def curve(*q):
    p=skia.Path(); p.moveTo(*q[0]); 
    if len(q)==3: p.quadTo(*q[1],*q[2])
    elif len(q)==4: p.cubicTo(*q[1],*q[2],*q[3])
    else: p.lineTo(*q[1])
    return p
def tube(c,p,col,w,o=8):
    for ww,cc in((w+2*o,INK),(w,col)): c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(cc),Style=skia.Paint.kStroke_Style,StrokeWidth=ww,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def text(c,s,x,y,size,col=(255,255,255),line=INK,lw=.16,rot=0,sc=1):
    f=skia.Font(ANTON,size); w=f.measureText(s); c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc)
    b=skia.TextBlob.MakeFromString(s,f)
    if lw: c.drawTextBlob(b,-w/2,size*.36,skia.Paint(AntiAlias=True,Color=C(line),Style=skia.Paint.kStroke_Style,StrokeWidth=size*lw,StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(b,-w/2,size*.36,skia.Paint(AntiAlias=True,Color=C(col))); c.restore()
# ------------------------------------------------------------------ elenco
PEL=[(255,206,170),(236,170,125),(170,108,72),(120,74,52),(255,222,196)]
def spec(**k):
    d=dict(skin=PEL[0],shirt=(230,50,50),pants=(50,70,140),shoe=(250,250,250),hw=165,hh=190,top=.9,bot=1.05,n=2.4,tw=130,th=140,ttop=.8,tbot=1.1,leg=105,e1=40,e2=33,sep=38,nose='batata',hair=None,hc=(70,40,30),mw=70,extra=())
    d.update(k); return d
DAVI=spec(hw=140,hh=215,top=.95,bot=.85,nose='longo',hair='baguncado',hc=(90,48,30),tw=105,leg=120,e1=44,e2=34,extra=('sardas',))
LIA=spec(hw=175,hh=175,top=1,bot=.85,nose='botao',hair='longo',hc=(38,28,60),shirt=(255,205,50),pants=(60,150,160),e1=42,e2=42,extra=('laco',))
VELHO=spec(hw=170,hh=220,top=.6,bot=1.35,n=2.6,nose='batatao',hair='tufos',hc=(235,235,240),shirt=(120,85,60),pants=(90,80,75),shoe=(60,40,30),e1=26,e2=34,sep=32,mw=60,extra=('rugas','bigodinho'),leg=70)
MENINO=spec(hw=170,hh=165,top=1.05,bot=.95,nose='botao',hair='tigela',hc=(200,110,40),shirt=(60,170,240),leg=55,th=95,tw=100,e1=40,e2=46,extra=('dente',))
MENINA=spec(skin=PEL[2],hw=160,hh=160,nose='botao',hair='coques',hc=(40,25,30),shirt=(240,90,180),leg=55,th=95,tw=95,e1=46,e2=38)
POLICIA=spec(skin=PEL[1],hw=185,hh=185,top=.8,bot=1.2,n=3.6,nose='batatao',hair='quepe',hc=(30,40,90),shirt=(40,60,130),pants=(30,40,90),shoe=(20,20,30),tw=180,th=165,leg=75,e1=27,e2=27,sep=30,extra=('bigode','distintivo'))
TIO=spec(skin=PEL[4],hw=200,hh=170,top=1.05,bot=1.0,nose='longo',hair='careca',shirt=(80,190,120),pants=(120,70,60),tw=180,th=160,ttop=.7,tbot=1.25,leg=70,e1=44,e2=36,extra=('bigodinho',))
PROF=spec(skin=PEL[1],hw=130,hh=230,top=.8,bot=.9,nose='longo',hair='coque',hc=(130,130,150),shirt=(150,70,170),pants=(60,40,80),e1=38,e2=38,extra=('oculos',),leg=110)
MOCA=spec(skin=PEL[3],hw=185,hh=165,top=1,bot=.9,nose='botao',hair='afro',hc=(50,25,40),shirt=(255,130,60),pants=(100,60,170),e1=40,e2=45)
def gente(i):
    r=random.Random(i*13+5); return spec(skin=r.choice(PEL),hw=r.randint(125,205),hh=r.randint(150,235),top=r.uniform(.65,1.15),bot=r.uniform(.8,1.3),n=r.uniform(2,3.8),tw=r.randint(95,190),th=r.randint(110,165),leg=r.randint(60,125),
      shirt=r.choice([(240,110,60),(90,190,120),(70,130,220),(245,190,50),(180,90,200),(240,110,160),(80,200,200)]),pants=r.choice([(60,60,110),(110,70,50),(70,110,90),(90,60,120)]),shoe=r.choice([(250,250,250),(60,40,40),(220,60,60)]),
      e1=r.randint(28,46),e2=r.randint(28,46),nose=r.choice(['batata','longo','botao','batatao']),hair=r.choice(['baguncado','longo','careca','coque','afro','tigela','espeto','tufos']),hc=r.choice([(70,40,30),(240,190,70),(30,25,40),(200,80,40),(150,150,165)]),extra=r.choice([(),('oculos',),('bigode',),('sardas',),('dente',)]))
# ------------------------------------------------------------------ rosto
def boca(c,m,x,y,w,o=.5,sil=False,skin=None):
    dk=(110,20,50); tg=(255,110,130); wh=(255,255,250)
    lw=8
    def L(p): c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(wh if sil else INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    if m=='reta': L(curve((x-w/2,y),(x,y+5),(x+w/2,y-3)))
    elif m=='triste': L(curve((x-w/2,y+16),(x,y-22),(x+w/2,y+16)))
    elif m=='zig': L(poly(*[(x-w/2+w*i/7,y+(9 if (i+SEED)%2 else -9)) for i in range(8)],close=False))
    elif m=='feliz': L(curve((x-w/2,y-8),(x,y+30),(x+w/2,y-8)))
    elif m in('grito','o','fala'):
        h=w*(1.25 if m=='grito' else 1)*max(.08,o); ww=w*(.9 if m!='fala' else .75+.2*o); p=shape(ww,h,.9,1.1,2.4,x,y); 
        if sil: flat(c,p,wh); return
        ink(c,p,dk,8,1.2); c.save(); c.clipPath(p,True); flat(c,oval(x,y+h*.45,ww*.36,h*.3),tg); 
        if h>40: flat(c,poly((x-ww*.3,y-h*.6),(x+ww*.3,y-h*.6),(x+ww*.3,y-h*.36),(x-ww*.3,y-h*.36)),wh)
        c.restore()
    elif m in('sorrisao','choro'):
        h=w*.55*max(.3,o*1.2); s=1 if m=='sorrisao' else -1; p=skia.Path(); p.moveTo(x-w/2,y-s*h*.3); p.quadTo(x,y+s*h*.05,x+w/2,y-s*h*.3); p.quadTo(x+w*.36,y+s*h*.95,x,y+s*h*.9); p.quadTo(x-w*.36,y+s*h*.95,x-w/2,y-s*h*.3); p.close()
        c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(wh if s>0 else dk))); 
        if s>0:
            c.save(); c.clipPath(p,True); q=skia.Paint(AntiAlias=True,Color=C((60,30,90) if sil else INK),StrokeWidth=5); 
            for i in range(1,8): xx=x-w/2+w*i/8; c.drawLine(xx,y-h,xx+(i%2)*4,y+h,q)
            c.drawLine(x-w/2,y+h*.3,x+w/2,y+h*.3,q); c.restore()
        if not sil: ink(c,p,None,8,1.0)
def rosto(c,S,P,sil=False):
    g=P.get; w,h=S['hw'],S['hh']; tr=g('turn',0); up=g('up',0); ox=tr*w*.24; oy=-up*h*.25; lx,ly=g('look',(0,0)); eo=g('eo',1); es=g('es',1)
    ph=(P.get('T',0)+w*.013)%2.7
    if g('pisca',True) and ph<.13 and P.get('T',0)>.6: eo=min(eo,.08)
    ey=-h*.10+oy
    if not sil and 'rugas' in S['extra']:
        for i in range(3): c.drawPath(curve((ox-w*.22,-h*.36+oy*.6+i*13),(ox,-h*.39+oy*.6+i*13),(ox+w*.22,-h*.36+oy*.6+i*13)),skia.Paint(AntiAlias=True,Color=C(mix(S['skin'],INK,.4)),Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    for i,(sg,r) in enumerate(((-1,S['e1']),(1,S['e2']))):
        r*=es; x=ox+sg*S['sep']*(1+.25*(es-1)); y=ey+(4 if i else -4)
        if eo<.12:
            c.drawPath(curve((x-r*.8,y),(x,y+r*.4),(x+r*.8,y)),skia.Paint(AntiAlias=True,Color=C((255,255,255) if sil else INK),Style=skia.Paint.kStroke_Style,StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap)); continue
        p=oval(x,y,r,r*(.3+.7*eo if sil else 1)); ink(c,p,(255,255,250),0 if sil else 8,1.0,s=i)
        pr=r*g('pup',.36); px=x+lx*(r-pr)*.85; py=y+ly*(r-pr)*.85+(2*sin(g('T',0)*31+i) if g('treme') else 0); c.save(); c.clipPath(p,True); flat(c,oval(px,py,pr),INK); flat(c,oval(px-pr*.3,py-pr*.35,pr*.3),(255,255,255))
        if not sil and eo<1: flat(c,poly((x-r-9,y-r-9),(x+r+9,y-r-9),(x+r+9,y-r+2*r*(1-eo)),(x-r-9,y-r+2*r*(1-eo))),mix(S['skin'],INK,.12))
        c.restore()
        if not sil and eo<1: q=y-r+2*r*(1-eo); hw=math.sqrt(max(0,r*r-(q-y)**2)); c.drawLine(x-hw,q,x+hw,q,skia.Paint(AntiAlias=True,Color=C(INK),StrokeWidth=8))
        if not sil and 'oculos' in S['extra']: ink(c,oval(x,y,r+13),None,9,.8,(200,50,70))
        if g('br') is not None and not sil:
            a,b=g('br'); yy=y-r-16-b*22; c.drawPath(curve((x-r*.8,yy-sg*a*16),(x,yy-8),(x+r*.8,yy+sg*a*16)),skia.Paint(AntiAlias=True,Color=C(mix(S['hc'],INK,.4)),Style=skia.Paint.kStroke_Style,StrokeWidth=14,StrokeCap=skia.Paint.kRound_Cap))
    ny=h*.10+oy*1.1; nx=ox*1.25
    if not sil:
        n=S['nose']; nc=mix(S['skin'],(240,90,80),.35)
        if n=='longo': p=shape(34,64,.7,1.25,2.2,nx,ny)
        elif n=='batatao': p=shape(72,50,.9,1.1,2.1,nx,ny)
        elif n=='batata': p=oval(nx,ny,24,20)
        else: p=oval(nx,ny,13,11)
        ink(c,p,nc,7,1.0)
        if up>.45 and n!='botao':
            for sg in(-1,1): flat(c,oval(nx+sg*10,ny+(18 if n=='longo' else 8),5.5,7),INK)
        if 'sardas' in S['extra']:
            for sg in(-1,1):
                for a,b in((52,2),(62,12),(46,14)): flat(c,oval(ox+sg*a*.85,ny+b,3.5),mix(S['skin'],(160,70,40),.6))
    mx,my=ox*1.1,h*.29+oy*1.15; boca(c,g('m','reta'),mx,my,S['mw']*g('mw',1),g('mo',.5),sil)
    if not sil:
        if 'dente' in S['extra'] and g('m') in('reta','feliz'): ink(c,poly((mx-10,my+3),(mx+10,my+3),(mx+8,my+22),(mx-8,my+22)),(255,255,250),5,.5)
        if 'bigode' in S['extra']: ink(c,poly((nx,my-32),(nx+62,my-14),(nx+48,my+2),(nx,my-13),(nx-48,my+2),(nx-62,my-14)),mix(S['hc'],INK,.3),7,2)
        if 'bigodinho' in S['extra']: ink(c,shape(56,15,1,1,3,nx,my-20),S['hc'],5,1)
        if g('suor'):
            for i in range(3): q=(g('T',0)*1.3+i*.37)%1; x=(-1 if i%2 else 1)*w*(.5+.08*i/3); y=-h*.42+q*h*.75; p=skia.Path(); p.moveTo(x,y-20); p.quadTo(x+16,y+6,x,y+10); p.quadTo(x-16,y+6,x,y-20); ink(c,p,(130,215,255),5,.6)
        if g('lagrima'):
            for sg in(-1,1):
                for i in range(5):
                    q=(g('T',0)*1.9+i*.2+(.1 if sg>0 else 0))%1; x=ox+sg*(S['sep']+18+q*130); y=ey+10-150*q+310*q*q; ink(c,oval(x,y,9+4*sin(i),12),(120,205,255),4,.5)
        if g('bochecha'):
            for sg in(-1,1): flat(c,oval(ox+sg*w*.33,h*.13+oy,20,13),(255,110,110),150)
def cabelo(c,S,P,frente):
    h=S['hair']; w,hh=S['hw'],S['hh']; hc=S['hc']; T=P.get('T',0); sw=6*sin(T*5); up=P.get('up',0)*10
    if h is None or h=='careca':
        if frente and h=='careca': [c.drawPath(curve((x,-hh*.47),(x+sw,-hh*.6),(x+18+sw,-hh*.62)),skia.Paint(AntiAlias=True,Color=C(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=6,StrokeCap=skia.Paint.kRound_Cap)) for x in(-14,0,14)]
        return
    if not frente:
        if h=='longo': ink(c,poly((-w*.56,-hh*.3),(-w*.3,-hh*.62),(w*.3,-hh*.62),(w*.56,-hh*.3),(w*.66+sw,hh*.62),(w*.3+sw,hh*.72),(-w*.3+sw,hh*.72),(-w*.66+sw,hh*.62)),hc,9,3)
        if h=='afro': ink(c,shape(w*1.5,hh*1.45,1,.85,2,0,-hh*.22),hc,9,8)
        if h=='coques': [ink(c,oval(s*w*.42,-hh*.5,36),hc,8,3) for s in(-1,1)]
        if h=='coque': ink(c,oval(0,-hh*.62,34),hc,8,3)
        if h=='tufos': [ink(c,shape(56,64,1,1,2,s*w*.42,-hh*.12),hc,8,6) for s in(-1,1)]
        return
    top=-hh*.5
    if h=='baguncado': ink(c,poly((-w*.5,-hh*.2),(-w*.66,-hh*.42+sw),(-w*.45,-hh*.45),(-w*.5,-hh*.68),(-w*.22,-hh*.56),(-w*.08,-hh*.78+sw),(w*.12,-hh*.56),(w*.38,-hh*.72+sw),(w*.4,-hh*.5),(w*.64,-hh*.45),(w*.48,-hh*.18),(w*.3,-hh*.37),(w*.05,-hh*.31),(-w*.2,-hh*.38)),hc,9,2)
    elif h=='espeto': ink(c,poly((-w*.48,-hh*.25),*[(w*(-.5+i/8),-hh*(.44 if i%2==0 else .72)) for i in range(9)],(w*.48,-hh*.25),(0,-hh*.36)),hc,9,2)
    elif h in('longo','coques','coque','tigela','afro'):
        k={'tigela':-.16,'afro':-.36}.get(h,-.27); ink(c,poly((-w*.53,hh*(.0 if h=='tigela' else -.12)),(-w*.5,-hh*.38),(-w*.25,-hh*.55),(w*.25,-hh*.55),(w*.5,-hh*.38),(w*.53,hh*(.0 if h=='tigela' else -.12)),(w*.4,hh*k-up),(w*.05,hh*(k-.04)-up),(-w*.3,hh*k-up)),hc,9,2)
    elif h=='quepe':
        ink(c,poly((-w*.44,-hh*.33),(-w*.62,-hh*.72),(0,-hh*.86),(w*.62,-hh*.72),(w*.44,-hh*.33)),hc,9,2); ink(c,poly((-w*.5,-hh*.33),(w*.5,-hh*.33),(w*.42,-hh*.2),(-w*.42,-hh*.2)),(20,20,30),8,1); ink(c,oval(0,-hh*.55,20),(255,205,60),6,1)
    if 'laco' in S['extra']: ink(c,poly((w*.3,-hh*.5),(w*.08,-hh*.66),(w*.1,-hh*.36)),(240,60,90),7,1); ink(c,poly((w*.3,-hh*.5),(w*.55,-hh*.62),(w*.52,-hh*.34)),(240,60,90),7,1)
# ------------------------------------------------------------------ corpo
def hy(S,P={}): return -(S['leg']+S['th']*.92+S['hh']*.42)
def corpo(c,S,P,sil=False):
    g=P.get; wk=g('walk'); L=S['leg']; tw,th=S['tw'],S['th']; sd=g('side',0); bob=0
    c.save(); sq=g('sq',0); c.scale(1/(1+sq),1+sq); c.rotate(g('rot',0))
    if wk is not None: bob=-abs(sin(wk*2*pi))*14
    hip=-L+bob
    for i,s in((0,-1),(1,1)):
        fx_,fy=s*tw*.27,0; 
        if wk is not None:
            a=wk*2*pi+i*pi
            if sd: fx_=s*8+sd*cos(a)*62; fy=-max(0,sin(a))*46
            else: fy=-max(0,sin(a))*44
        if g('pernas'): fx_+=g('pernas')*sin(g('T',0)*22+i*pi)*50; fy-=abs(sin(g('T',0)*22+i*pi))*40
        hx=s*tw*.22; tube(c,curve((hx,hip-8),((hx+fx_)/2+(sd or s*.5)*16,(hip+fy)/2),(fx_,fy-14)),S['pants'],24)
        ink(c,shape(62,34,.7,1.1,2.2,fx_+(sd or s*.55)*15,fy-12),S['shoe'],8,1.2)
    def braco(s):
        sx,sy=s*tw*.42*S['ttop'],hip-th*.80; t=g('aL' if s<0 else 'aR')
        if t is None:
            a=(wk or 0)*2*pi+(0 if s<0 else pi); t=(s*46+(sd*cos(a)*-55 if wk is not None and sd else 0),th*.82-(max(0,sin(a))*35 if wk is not None and not sd else 0)+4*sin(g('T',0)*3+s))
        hx,hy_=sx+t[0],sy+t[1]; mxx,myy=(sx+hx)/2,(sy+hy_)/2; n=g('cot',34)*s; tube(c,curve((sx,sy),(mxx+n,myy+abs(n)*.5),(hx,hy_)),S['shirt'] if not g('nu') else S['skin'],24)
        if g('dedo')==s:
            an=math.atan2(t[1],t[0]); tube(c,curve((hx,hy_),(hx+62*cos(an),hy_+62*sin(an))),S['skin'],17,7)
        ink(c,oval(hx,hy_,23),S['skin'],8,1)
        if g('palma')==s or g('palma')==2: [tube(c,curve((hx,hy_),(hx+36*cos(q),hy_+36*sin(q))),S['skin'],11,6) for q in(-2.3,-1.75,-1.2,-.5)]; flat(c,oval(hx,hy_,19),S['skin'])
    fr=g('frente',False)
    if not fr: braco(-1); braco(1)
    ink(c,shape(tw,th,S['ttop'],S['tbot'],3,0,hip-th/2),S['shirt'],9)
    if 'distintivo' in S['extra']: ink(c,oval(tw*.22,hip-th*.62,15),(255,205,60),6,1)
    tilt=g('tilt',0); hyy=hip-th*.92-S['hh']*.42+g('hy',0); hx=g('hx',0)
    tube(c,curve((0,hip-th*.9),(hx*.5,(hip-th*.9+hyy)/2),(hx,hyy)),S['skin'],34)
    c.save(); c.translate(hx,hyy); c.translate(0,S['hh']*.4); c.rotate(tilt); c.translate(0,-S['hh']*.4); c.scale(1/(1+g('hsq',0)),1+g('hsq',0))
    if g('cone'): ink(c,shape(S['hw']*2.05,S['hh']*1.75,1.15,.72,2.2,0,-S['hh']*.05),(225,240,250),9); ink(c,shape(S['hw']*1.8,S['hh']*1.5,1.15,.72,2.2,0,-S['hh']*.05),(190,215,235),0)
    cabelo(c,S,P,False)
    for s in(-1,1): ink(c,oval(s*S['hw']*.5*(S['top']+S['bot'])/2,0,20*g('orelha',1),25*g('orelha',1)),S['skin'],8,1)
    ink(c,shape(S['hw'],S['hh'],S['top'],S['bot'],S['n']),S['skin'],9)
    cabelo(c,S,P,True)
    if not sil: rosto(c,S,P)
    if g('cone'): ink(c,shape(S['hw']*1.25,S['hh']*.34,1.35,.9,2.6,0,S['hh']*.60),(225,240,250),9)
    c.restore(); 
    if fr: braco(-1); braco(1)
    c.restore(); return hx,hyy
def boneco(c,S,P,x,y,s=1,flip=1):
    c.save(); c.translate(x,y); c.scale(s*flip,s); corpo(c,S,P); c.restore()
def estrela(c,x,y,r,rot=0): ink(c,poly(*[(x+(r if i%2==0 else r*.45)*cos(rot+i*pi/5),y+(r if i%2==0 else r*.45)*sin(rot+i*pi/5)) for i in range(10)]),(255,225,60),7,.6)
def busto(c,S,P,x,y,s):
    s*=1.22; boneco(c,S,P,x,y-hy(S)*s,s)
SOMB=(44,18,74)
def silhueta(c,S,P,cor=SOMB,a=255,cara=False):
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(cor),skia.BlendMode.kSrcIn),Alpha=int(a))); hx,hyy=corpo(c,S,P,True); c.restore()
    if cara:
        c.save(); sq=P.get('sq',0); c.scale(1/(1+sq),1+sq); c.rotate(P.get('rot',0)); c.translate(hx,hyy+S['hh']*.4); c.rotate(P.get('tilt',0)); c.translate(0,-S['hh']*.4); rosto(c,S,P,True); c.restore()
def sombra(c,S,P,x,y,s=1,k=.85,skew=.35,flip=1,cor=SOMB,a=235,cara=False):
    """sombra no chão, caindo para a frente"""
    c.save(); c.translate(x,y); c.concat(skia.Matrix().setAll(s*flip,-skew*s,0,0,-k*s,0,0,0,1)); silhueta(c,S,P,cor,a,cara); c.restore()
# ------------------------------------------------------------------ cenários
CACHE={}
def grad(c,cols,y0,y1): c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[C(q) for q in cols])))
def predio(c,x,w,h,b,col,r,noite,lit):
    k=r.uniform(-26,26); p=poly((x,b),(x+w,b),(x+w+k+r.uniform(-12,18),b-h),(x+k-r.uniform(-12,18),b-h+r.uniform(-30,30))); ink(c,p,col,10,3,s=r.randint(0,99))
    t=r.random()
    if t<.4: ink(c,poly((x+k-24,b-h+6),(x+w/2+k,b-h-110),(x+w+k+24,b-h+6)),mix(col,(90,20,70),.45),10,3)
    elif t<.65: ink(c,poly((x+k+w*.2,b-h),(x+k+w*.2,b-h-70),(x+k+w*.42,b-h-70),(x+k+w*.42,b-h)),mix(col,INK,.3),9,2)
    nx=max(1,int(w//95)); ny=max(1,int((h-150)//130))
    for j in range(ny):
        for i in range(nx):
            f=(j+.5)/max(1,ny); cx=x+w*(i+.5)/nx+k*(1-f)*.9; cy=b-h+75+j*130; on=r.random()<(.55 if noite else .3); ink(c,shape(50,68,r.uniform(.85,1.1),r.uniform(.85,1.1),4,cx,cy),lit if on else mix(col,INK,.5),8,1.5)
            if r.random()<.3: flat(c,oval(cx-10,cy,6),INK); flat(c,oval(cx+10,cy,6),INK)   # gente espiando
            else: c.drawLine(cx,cy-30,cx,cy+30,skia.Paint(AntiAlias=True,Color=C(INK),StrokeWidth=5))
    ink(c,shape(58,104,.95,1.05,4,x+w*.5,b-50),mix(col,(80,30,60),.6),8,2)
def rua(seed=1,noite=False,hz=690,poste=True):
    k=(seed,noite,hz,poste,SEED%3)
    if k in CACHE: return CACHE[k]
    s=skia.Surface(1400,2300); c=s.getCanvas(); r=random.Random(seed); c.translate(160,190)
    if noite: grad(c,[(16,12,54),(52,34,120),(120,60,150)],-190,hz)
    else: grad(c,[(88,40,140),(240,90,120),(255,176,90)],-190,hz)
    if noite:
        for i in range(70): flat(c,oval(r.uniform(-160,1240),r.uniform(-180,hz-250),r.uniform(2,5)),(255,250,220),r.randint(120,255))
        ink(c,oval(820,120,92),(255,244,190),0); [flat(c,oval(820+a,120+b,q),(236,220,160)) for a,b,q in((-40,-25,16),(30,40,22),(45,-35,11))]
    else:
        for i,q in enumerate((330,260,195)): flat(c,oval(560,hz-40,q),mix((255,150,90),(255,238,150),i/2),150+45*i)
    far=(70,45,130) if noite else (214,84,120); x=-170
    while x<1240: w=r.uniform(90,170); flat(c,poly((x,hz+10),(x,hz-r.uniform(150,380)),(x+w,hz-r.uniform(150,380)),(x+w,hz+10)),far); x+=w
    pal=[(74,60,150),(56,86,150),(110,60,140),(50,100,140)] if noite else [(236,98,84),(70,160,170),(245,150,70),(190,80,150),(90,120,200)]
    g=(104,96,186) if noite else (255,198,134)
    for side in(0,1):
        x=-165 if side==0 else 740
        for i in range(3): w=r.uniform(150,185); hh=r.uniform(430,760)-(i if side==0 else 2-i)*110; predio(c,x,w,hh,hz+34,r.choice(pal),r,noite,(255,216,100)); x+=w-6
    c.drawRect(skia.Rect.MakeLTRB(-170,hz+30,1250,2200),skia.Paint(Color=C(g))); d=mix(g,(150,60,110) if not noite else (40,24,90),.35)
    ln=skia.Paint(AntiAlias=True,Color=C(d),Style=skia.Paint.kStroke_Style,StrokeWidth=6,PathEffect=fx(2)); 
    for i in range(-9,10): c.drawPath(poly((540+i*70,hz+34),(540+i*330,2200),close=False),ln)
    y=hz+34; q=30
    while y<2200: c.drawPath(poly((-170,y),(1250,y),close=False),ln); y+=q; q*=1.32
    c.drawPath(poly((-170,hz+32),(1250,hz+32),close=False),skia.Paint(AntiAlias=True,Color=C(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=10,PathEffect=fx(2)))
    if poste:
        for x in(90,1000): lampada(c,x,hz+70,noite)
    CACHE[k]=s.makeImageSnapshot(); return CACHE[k]
def lampada(c,x,y,noite,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); tube(c,curve((0,0),(10,-200),(0,-400)),(60,50,80),14); ink(c,shape(70,60,.7,1.2,3,0,-430),(255,232,130) if noite else (255,245,210),8,1.5); ink(c,poly((-46,-458),(0,-500),(46,-458)),(60,50,80),8,1.5)
    if noite: c.drawCircle(0,-430,190,skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(0,-430),190,[C((255,225,120),130),C((255,225,120),0)])))
    c.restore()
def fundo(c,img): c.drawImage(img,-160,-190)
def foco(c,x,y,rx,ry): 
    for i,k in enumerate((1.12,1)): c.drawOval(skia.Rect.MakeLTRB(x-rx*k,y-ry*k,x+rx*k,y+ry*k),skia.Paint(AntiAlias=True,Color=C((255,226,140),90 if i==0 else 215)))
def raios(c,t,a,b,x=540,y=760,n=14,v=14):
    c.drawColor(C(a)); 
    for i in range(n):
        q=math.radians(t*v+i*360/n); w=pi/n; flat(c,poly((x,y),(x+2400*cos(q),y+2400*sin(q)),(x+2400*cos(q+w),y+2400*sin(q+w))),b)
    dt=skia.Paint(AntiAlias=True,Color=C(mix(a,INK,.25),110))
    for i in range(24):
        for j in range(10): c.drawCircle(i*48+(j%2)*24,1920-j*42,15-j*1.4,dt)
class Cam:
    def __init__(s,c,z=1,x=540,y=800,rot=0,dx=0,dy=0): s.c=c; c.save(); c.translate(540+dx,800+dy); c.rotate(rot); c.scale(z,z); c.translate(-x,-y)
    def __enter__(s): return s.c
    def __exit__(s,*a): s.c.restore()
def balao(c,s,x,y,sz=70,col=(255,255,255),tc=INK,sc=1,ponta=(0,90)):
    f=skia.Font(ANTON,sz); w=f.measureText(s)/2+42; c.save(); c.translate(x,y); c.scale(sc,sc); h=sz*.85
    ink(c,poly((-26,h-14),(ponta[0],h+ponta[1]),(30,h-14)),col,9,1.5); ink(c,shape(2*w,2*h,1,1,3.6),col,9,2); flat(c,poly((-24,h-24),(ponta[0]*.8,h+ponta[1]*.55),(24,h-24)),col); text(c,s,0,0,sz,tc,lw=0); c.restore()

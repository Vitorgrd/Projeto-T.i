"""Episódio 2: cada função desenha o instante t (s) de um plano que dura d."""
from toon import *
from planos import P,UP,MEDO,SORR,G,multidao,fila,moeda,porta,buraco,punch
import random
LAB=[]           # envelope das falas da Lia no tempo do vídeo inteiro
def lab(T): i=int(T*24); return LAB[i] if 0<=i<len(LAB) else 0
CORRE=dict(MEDO,pernas=1,m='grito',palma=2)
FELIZ=dict(m='sorrisao',mw=1.25,mo=.55,br=(.2,.7),bochecha=1)
def bracos(t,f=26): return dict(aL=(-85,-110+35*sin(t*f)),aR=(85,-110+35*sin(t*f+2)))
def linhas(c,t,x=540,y=640,cor=(255,255,255),a=150):   # velocidade
    r=random.Random(int(t*12))
    for i in range(26):
        q=r.uniform(0,2*pi); l=r.uniform(520,760); w=r.uniform(.012,.03); flat(c,poly((x+l*cos(q),y+l*1.2*sin(q)),(x+1700*cos(q-w),y+1700*sin(q-w)),(x+1700*cos(q+w),y+1700*sin(q+w))),cor,a)
def poeira(c,t,x,y,n=5):
    for i in range(n): k=(t*2.6+i/n)%1; s=1 if i%2 else -1; ink(c,oval(x+s*(50+150*k),y-50*k,34*(1-k)+4),(255,240,225),6,2)
def coracao(c,x,y,r,col=(255,80,110)):
    p=skia.Path(); p.moveTo(x,y+r); p.cubicTo(x-2*r,y-.3*r,x-r,y-1.5*r,x,y-.5*r); p.cubicTo(x+r,y-1.5*r,x+2*r,y-.3*r,x,y+r); p.close(); ink(c,p,col,7,.8)
def interior(c,cor=(96,66,130),chao=(120,72,90),y=1130):
    c.drawColor(C(cor)); [c.drawPath(poly((x,-50),(x,y),close=False),skia.Paint(AntiAlias=True,Color=C(mix(cor,(255,255,255),.08)),Style=skia.Paint.kStroke_Style,StrokeWidth=30,PathEffect=fx(2))) for x in range(20,1150,105)]
    ink(c,poly((-60,y),(1140,y),(1140,2000),(-60,2000)),chao,10)
def costas(c,S,x,y,s,**k):
    c.save(); c.translate(x,y); c.scale(s,s); q=dict(S,extra=()); hx,hyy=corpo(c,q,P(0,**k),True); ink(c,shape(S['hw']*1.12,S['hh']*.92,1.05,.8,2.2,hx,hyy-14),S['hc'],9,6); c.restore()
def e01(c,t,d):
    with Cam(c,1.12+.05*t,540,820,rot=1.2*sin(t*9),dx=8*sin(t*41),dy=8*sin(t*37)):
        fundo(c,rua(9,True)); linhas(c,t,540,700,a=90)
        r=random.Random(4)
        for j,(y,s,n) in enumerate(((850,.8,7),(960,1.02,6))):
            for i in range(n): S=[POLICIA,LIA,VELHO,TIO,PROF,MOCA][i%6] if j else G[(i*5+2)%40]; h=r.random()*6; boneco(c,S,P(t+h,SORR,pernas=1,aL=(-60,-90+20*sin(t*15+h)),aR=(60,-90+20*sin(t*15+h)),rot=5*sin(t*13+h)),-10+1100*(i+.5)/n,y-18*abs(sin(t*13+h)),s)
        sombra(c,DAVI,P(t,es=1.3,pup=.2,m='grito',mo=.6,pernas=1,pisca=False,**bracos(t)),540,1235,1.5,k=.55,skew=.2,cara=True); poeira(c,t,540,1230)
        boneco(c,DAVI,P(t,CORRE,mo=1,look=(.5*sin(t*6),-.1),rot=4*sin(t*18),**bracos(t)),540,1235-22*abs(sin(t*18)),1.62)
def e02(c,t,d):
    raios(c,t,(70,24,110),(52,16,88),v=40); L=((POLICIA,250,900,1.75),(VELHO,850,900,1.7),(LIA,540,1000,2.15))
    for i,(S,x,y,s) in enumerate(L):
        a=back(i*.35,i*.35+.25,t); 
        if t>=i*.35: busto(c,S,P(t+i,SORR,mw=1.9,mo=.8,es=1.25,pup=.16,rot=4*sin(t*14+i)),x,y+900*(1-a)-16*abs(sin(t*14+i)),s)
def giro(c,t,k,A,B,pa,pb,sa,sb,s=1.17,cy=840):
    """A em cima e B de ponta-cabeça embaixo; k de 0 a 1 gira os dois. sa/sb: desenhar como sombra"""
    c.save(); c.translate(540,cy); c.rotate(180*k)
    for v,S,p,som in((1,A,pa,sa),(-1,B,pb,sb)):
        c.save(); c.scale(s,s*v); c.translate(0,-6)
        if som: silhueta(c,S,p,SOMB,255,True)
        else: corpo(c,S,p)
        c.restore()
    c.restore()
def cena_giro(c,t,k,flash,*a,**kw):
    c.drawColor(C((255,150,110))); flat(c,poly((-10,840),(1090,840),(1090,1930),(-10,1930)),(120,84,190)); ink(c,poly((-40,840),(1120,840),close=False),None,14,3); giro(c,t,k,*a,**kw)
    if flash>0: c.drawColor(C((255,255,255),255*cl(flash)))
def e03(c,t,d):   # olhou 1.2, troca 2.56
    k=ss(2.35,3.0,t); T=t>3.0; o=ss(.9,1.4,t)
    cena_giro(c,t,k,(1-(t-3.0)/.25) if T else 0,TIO,TIO,P(t,m='zig' if o<.9 else 'grito',mo=.7,up=.8-1.5*o,look=(0,-.9+1.8*o),es=1+.4*o,pup=.3-.1*o,pisca=False,palma=2 if k>0 else 0,**(bracos(t) if k>0 else {})),P(t,SORR,es=1.25) if T else P(t,m='sorrisao' if o>.5 else 'reta',mw=1+.8*o,mo=.6,es=max(.05,o)*1.3,pup=.3,look=(0,-.5),pisca=False),False,not T)
    if t>2.45: text(c,'TROCA!',540,165,180,(255,225,60),rot=-5,sc=back(2.45,2.65,t))
def e04(c,t,d):
    with Cam(c,1.0,540,725):
        fundo(c,rua(8,True)); foco(c,540,1020,500,330); sombra(c,DAVI,P(t,es=1.3,pup=.28,look=(sin(t*5),0),m='zig',mo=.4,pisca=t>.5),540,900,1.2,k=.7,skew=.12,cara=True); boneco(c,DAVI,P(t,MEDO,look=(sin(t*5+2),0)),540,900,1.2)
    q=back(1.0,1.3,t)
    if t>1.0: c.save(); c.translate(540,165); c.rotate(-3); c.scale(q,q); ink(c,shape(900,200,1,1,8),(255,225,60),12,2); text(c,'SOMBRAS EM VÉSPER: 1',0,0,100,(220,40,60),lw=0); c.restore()
    if t>1.5: q=18*sin(t*12); ink(c,poly((730+q,1130),(830+q,1060),(830+q,1100),(960+q,1100),(960+q,1160),(830+q,1160),(830+q,1200)),(255,70,70),10,2)
def e05(c,t,d):
    fundo(c,rua(2,True)); linhas(c,t,a=120); x=-120+1150*t/d; poeira(c,t,x-90,1090,6); sombra(c,DAVI,P(t,pernas=1,**bracos(t)),x,1090,1.6,k=.5,skew=.5); boneco(c,DAVI,P(t,CORRE,mo=.8,rot=12,turn=.7,look=(-.8,0),**bracos(t)),x,1090,1.6)
def e06(c,t,d):
    fundo(c,rua(3,True)); k=cl(t/d); x=130+820*k; y=1130-1150*k*(1-k)*2.0
    sombra(c,DAVI,P(t,aL=(-90,-60),aR=(90,-60)),x,1130,1.2,k=.35,skew=.3)
    ink(c,poly((430,1140),(430,620),(660,620),(660,1140)),(196,92,84),12,3)
    for j in range(6):
        for i in range(2): ink(c,shape(96,60,1,1,7,490+i*112-(j%2)*8,670+j*82),(224,120,100),5,2)
    boneco(c,DAVI,P(t,CORRE,mo=.8,rot=-25+60*k,pernas=1,**bracos(t)),x,y,1.25)
    text(c,'UPA!',300,1240,130,(255,225,60),rot=8,sc=back(.15,.32,t))
def lixeira(c,x,y,s,tampa=0,frente=True):
    c.save(); c.translate(x,y); c.scale(s,s)
    if frente:
        ink(c,poly((-120,-230),(120,-230),(98,0),(-98,0)),(110,150,140),10,2); [c.drawLine(q,-205,q*.84,-22,skia.Paint(AntiAlias=True,Color=C((70,100,100)),StrokeWidth=9)) for q in(-70,-24,24,70)]; ink(c,shape(270,40,1,1,4,0,-232),(140,180,168),9,1.5)
    else: c.translate(0,tampa); c.rotate(tampa*.12); ink(c,shape(276,54,1,1,3,0,-262),(140,180,168),9,1.5); ink(c,shape(70,28,1,1,3,0,-298),(110,150,140),8,1)
    c.restore()
def e07(c,t,d):
    with Cam(c,1.15,540,900):
        fundo(c,rua(5,True)); k=ss(0,.3,t); b=8*sin(t*40)*(1-ss(.3,.7,t)); q=back(.5,.8,t)
        if t<.3: boneco(c,DAVI,P(t,CORRE,rot=180),540+b,900+240*k-200,1.1)
        elif t>.5: c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1080,790)); boneco(c,DAVI,P(t,MEDO,look=(sin(t*9),0),m='zig'),540,1120+260*(1-q),1.15); c.restore()
        c.save(); c.translate(b,0); lixeira(c,540,1130,1.5); lixeira(c,540,1130,1.5,-300*q if t>.5 else -10,False); c.restore()
        ink(c,poly((650,770),(700,730),(760,800),(735,850),(705,800),(690,860),(665,800)),(255,225,80),7,1.5)
def e08(c,t,d):   # eles seguiam a sombra 1.1
    with Cam(c,1.0+.03*t,540,860):
        fundo(c,rua(5,True)); foco(c,540,1010,560,330)
        if t>1.0: q=back(1.0,1.35,t); [boneco(c,S,P(t+i,SORR,look=(.5 if x<540 else -.5,.0),tilt=8*sin(i)),x,870+260*(1-q)*0,s*max(.02,q)) for i,(S,x,s) in enumerate(((G[3],110,.95),(POLICIA,300,1.05),(G[14],790,1.0),(LIA,975,1.05)))]
        k=back(.25,.55,t); sombra(c,DAVI,P(t,es=1.3*max(.05,k),pup=.3,m='sorrisao' if t<1.1 else 'o',mw=1.4,mo=.5,pisca=False,aR=(80,-140) if t<1.1 else None,aL=(-60+36*sin(t*16),-150),palma=2,look=(0,0)),540,900,1.3,k=.78,skew=.1,cara=k>.02)
        q=1-ss(1.0,1.15,t) ; c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1080,610)); boneco(c,DAVI,P(t,MEDO,look=(0,1)),540,1010+230*0,1.15); c.restore(); lixeira(c,540,930,1.45)
    if .5<t<1.1: text(c,'OI, GENTE!',540,230,130,(255,225,60),rot=-4,sc=back(.5,.65,t))
    if t>1.5: text(c,'ACHAMOS!',540,230,150,(255,80,80),rot=4,sc=back(1.5,1.65,t))
def e09(c,t,d):   # clique em 1.0
    interior(c); y=1130; p=40*ss(.75,1.0,t); c.drawLine(760,-10,760,330,skia.Paint(AntiAlias=True,Color=C(INK),StrokeWidth=9)); 
    c.drawPath(poly((620,480),(900,480),(1250,1950),(240,1950)),skia.Paint(AntiAlias=True,Color=C((255,230,130),80))); ink(c,poly((690,330),(830,330),(910,480),(610,480)),(240,80,90),11,2); ink(c,oval(760,490,42),(255,245,170),8,1); c.drawLine(860,480,860,640+p,skia.Paint(AntiAlias=True,Color=C(INK),StrokeWidth=7)); ink(c,oval(860,655+p,17),(255,225,60),6,1)
    pp=P(t,MEDO,es=1.15,turn=.4,look=(.7,-.6),aR=((860-540)/1.55-45,-90+p/1.5) if t>.35 else None); sombra(c,DAVI,pp,500,1180,1.55,k=.4,skew=-.3); boneco(c,DAVI,pp,500,1180,1.55)
def escuro(c,t): c.drawColor(C((12,8,24)))
def olhos(c,S,p,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); rosto(c,S,p,True); c.restore()
def e10(c,t,d):
    escuro(c,t); olhos(c,DAVI,P(t,es=1.25,pup=.34,look=(sin(t*3.2),0),m='reta' if t<1.0 else 'feliz',pisca=True),540,720,2.4)
    if t<.75: text(c,'CLIC!',780,330,140,(255,225,60),rot=9,sc=back(0,.15,t))
    if t>1.0: text(c,'ufa...',760,1060,90,(200,190,230),lw=0,sc=back(1.0,1.2,t))
def e11(c,t,d):
    escuro(c,t); a=back(.95,1.2,t); olhos(c,DAVI,P(t,es=1.2+.25*a,pup=.32-.12*a,look=(0 if t<1.2 else .9,.0 if t<1.2 else .6),m='reta' if t<1.2 else 'zig',pisca=False),360,600,1.9)
    if a>0: olhos(c,LIA,P(t,es=1.2*max(.05,a),pup=.38,look=(-.7,-.5),m='reta',mw=.6,pisca=False),730,960,1.7)
def e12(c,t,d):
    escuro(c,t); T=23.3+t; olhos(c,DAVI,P(t,es=1.4,pup=.18,look=(.9,.6),m='zig',treme=1,pisca=False),350,560,1.8+.05*sin(t*30)); olhos(c,LIA,P(t,es=1.2,pup=.4,look=(-.6,-.5),m='fala',mo=.12+.95*lab(T),mw=1.1,tilt=5*sin(t*2)),700,960,2.0+.12*t)
def vela(c,x,y,t): 
    c.drawCircle(x,y-90,520+20*sin(t*17),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x,y-90),540,[C((255,190,90),170),C((255,180,85),55),C((255,170,80),0)]))); ink(c,shape(56,130,1,1,6),(0,0,0),0) if 0 else None; ink(c,poly((x-28,y+80),(x-28,y-30),(x+28,y-30),(x+28,y+80)),(255,250,230),8,1.5); w=8*sin(t*13); p=skia.Path(); p.moveTo(x+w,y-140); p.quadTo(x+44,y-70,x,y-40); p.quadTo(x-44,y-70,x+w,y-140); ink(c,p,(255,170,40),7,1)
def e13(c,t,d):
    interior(c,(58,38,92),(74,44,76)); vela(c,250,1040,t); k=back(0,.35,t); T=27.0+t
    c.save(); c.translate(650,1160); c.scale(2.0,2.0*max(.05,k)); silhueta(c,LIA,P(t,m='fala',mo=.15+.95*lab(T),es=1.2,pup=.4,look=(-.3,-.1),tilt=6*sin(t*3),aL=(-70,-70+20*sin(t*9)) if t>.6 else None,palma=-1),SOMB,255,True); c.restore()
    if t>1.1: text(c,'LIA!',300,300,190,(255,205,50),rot=-7,sc=back(1.1,1.3,t))
def e14(c,t,d):
    T=29.0+t; interior(c,(58,38,92),(74,44,76)); vela(c,110,1060,t); k=ss(1.7,2.5,t)
    boneco(c,DAVI,P(t,m='choro',mo=.7+.2*sin(t*16),mw=1.2,es=1.2,pup=.42,look=(.7,.1),br=(1.2,.8),lagrima=1,aR=(60+40*k,20),tilt=5*k),400+50*k,1170,1.65)
    c.save(); c.translate(840-60*k,1170); c.scale(1.7,1.7); silhueta(c,LIA,P(t,m='fala',mo=.15+.95*lab(T),es=1.15,pup=.42,look=(-.7,-.2),tilt=-8*k,aL=(-60-60*k,10)),SOMB,255,True); c.restore()
    if k>.3: [coracao(c,620+(-1)**i*60*sin(t*3+i),600-((t*.5+i/3)%1)*330,34) for i in range(3)]
def e15(c,t,d):
    raios(c,t,(255,200,90),(255,180,70)); c.save(); c.translate(560,1190); c.scale(1.95,1.95); silhueta(c,LIA,P(t,m='triste' if t<.9 else 'feliz',es=1.2,pup=.36,look=(0,-.2),aL=(-80,-60),aR=(80,-60),palma=2,tilt=9*sin(t*12) if t<.9 else 0),SOMB,255,True); c.restore()
    if t>.75: text(c,'ERA ELA!',540,230,180,(255,255,255),rot=-4,sc=back(.75,.95,t))
def e16(c,t,d):   # anos embaixo dos pés
    im=[rua(1),rua(7),rua(8,True),rua(4)][min(3,int(t/.95))]; k=t%.95; an=min(3,int(t/.95))
    with Cam(c,1.0,540,780):
        fundo(c,im); foco(c,540,1050,470,300) if an==2 else None; x=300+130*t; p=P(t,UP,m='feliz',walk=t*1.9,side=1,turn=.4)
        sombra(c,LIA,P(t,m='feliz',es=1.2,pup=.42,look=(.2,.8),walk=t*1.9,side=1,aR=(60,-120) if an%2 else None,palma=1,tilt=5*sin(t*6)),x,930,1.2,k=.72,skew=.15,cara=True); boneco(c,DAVI,p,x,930,1.2)
        [coracao(c,x+130+30*sin(t*4+i),1200-((t*.6+i/2)%1)*220,24) for i in range(2)]
    q=back(0,.18,k); c.save(); c.translate(540,165); c.rotate(-3); c.scale(q,q); ink(c,shape(430,160,1,1,7),(255,255,255),11,2); text(c,f'ANO {an+1}' if an<3 else 'ANO 4...',0,0,112,(60,40,110),lw=0); c.restore()
def subsolo(c,y=560):
    c.drawColor(C((58,34,110))); r=random.Random(3)
    for i in range(40): flat(c,oval(r.uniform(0,1080),r.uniform(y+50,1920),r.uniform(3,9)),(130,96,200),130)
    flat(c,poly((-10,-10),(1090,-10),(1090,y),(-10,y)),(255,176,110)); ink(c,poly((-40,y),(1120,y),(1120,y+46),(-40,y+46)),(170,220,250,170),11,2)
def e17(c,t,d):
    subsolo(c); [boneco(c,S,P(t+i,SORR,walk=t*1.2+i*.3,side=1),((x+t*110)%1300)-110,560,1.25) for i,(S,x) in enumerate(((G[4],100),(G[9],500),(TIO,900)))]
    boneco(c,LIA,P(t,up=.9 if t<1.5 else .1,look=(sin(t*2),-.9) if t<1.5 else (0,0),m='o' if t<1.5 else 'sorrisao',mo=.35,mw=1.2,es=1.2,pup=.36,br=(.2,.9),aR=(90,-140) if t>1.5 else None,dedo=1 if t>1.5 else 0),540,1310,1.55)
    if t>1.5: q=back(1.5,1.7,t); c.save(); c.translate(860,760); c.scale(q,q); [c.drawLine(75*cos(a),75*sin(a)-10,115*cos(a),115*sin(a)-10,skia.Paint(AntiAlias=True,Color=C((255,225,60)),StrokeWidth=11,StrokeCap=skia.Paint.kRound_Cap)) for a in(-3,-2.4,-1.57,-.75,-.1)]; ink(c,shape(46,44,1,.8,4,0,62),(150,150,170),7,1); ink(c,oval(0,0,56),(255,235,110),9,1); c.restore()
def e18(c,t,d):
    interior(c,(66,52,110),(60,40,70)); q=back(0,.3,t); c.save(); c.translate(560,470); c.scale(q,q); ink(c,shape(900,560,1,1,9),(34,30,52),20,2,(190,110,70)); text(c,'REGRA DOS TROCADOS',0,-180,88,(255,225,60),lw=0); text(c,'NÃO OLHAR',0,-20,130,lw=0); text(c,'PRO CHÃO!',0,130,130,(255,100,100),lw=0); c.restore()
    boneco(c,PROF,P(t,SORR,aR=(140,-110+15*sin(t*9)),dedo=1,look=(0,-.2),es=1.2),210,1290,1.35)
    if t>.9: text(c,'(também!)',800,850,80,(255,255,255),rot=-6,sc=back(.9,1.1,t))
def e19(c,t,d):   # NUNCA em 1.26-1.95
    if t<1.24: raios(c,t,(250,130,80),(235,100,70)); busto(c,POLICIA,P(t,SORR,suor=1,up=.8,look=(.4*sin(t*20),-.9),tilt=5*sin(t*25),es=1.2,mw=1.5),540,740,2.5*punch(t))
    elif t<1.98: k=t-1.24; raios(c,t,(255,60,80),(210,30,70),v=70); busto(c,VELHO,P(t,m='grito',mo=1.1,es=1.6,pup=.13,br=(-1.2,.6),treme=1),540+14*sin(t*80),760,3.1*punch(k))
    else: fundo(c,rua(4)); multidao(c,t,9,17,dict(SORR,up=.9,look=(0,-.9),suor=1),smb=False,s0=.75,s1=1.45,y0=820,y1=1240)
def e20(c,t,d):
    subsolo(c,600); L=((TIO,190),(VELHO,540),(POLICIA,890))
    for i,(S,x) in enumerate(L):
        boneco(c,S,P(t+i,SORR,up=.6,look=(0,-.9)),x,600,1.12)
        b=abs(sin(t*9+i*1.7)); boneco(c,S,P(t+i,m='triste' if i!=1 else 'grito',mo=.5,up=.7,look=(0,-1),es=1.25,pup=.32,br=(1.2,.9),aL=(-62,-190-26*b),aR=(62,-190-26*(1-b)),palma=2),x,1230,1.12)
        if b>.93: text(c,'TOC',x+90,690,50,(255,225,60),rot=10)
def e21(c,t,d):   # destroca 1.3
    k=ss(1.15,1.7,t); T=t>1.7; o=ss(.3,.75,t)
    cena_giro(c,t,k,(1-(t-1.7)/.25) if T else 0,TIO,TIO,P(t,SORR,es=1.3) if T else P(t,m='sorrisao' if o<.9 else 'grito',mw=1.6,mo=.6,up=.8-1.5*o,look=(0,-.9+1.8*o),es=1.25,pup=.24,pisca=False),P(t,FELIZ,es=1.2,look=(0,0),palma=2,**bracos(t,14)),T,False)
    if t>1.3: text(c,'DESTROCA!',540,165,170,(120,255,160),rot=-4,sc=back(1.3,1.5,t))
def e22(c,t,d):   # moeda 2.3
    k=back(2.0,2.35,t); raios(c,t,(70,190,200) if k<=0 else (255,120,70),(56,168,186) if k<=0 else (245,90,60),v=14 if k<=0 else 50)
    busto(c,DAVI,P(t,m='zig' if k<=0 else 'sorrisao',mw=1.3,mo=.5,es=1.1+.15*k,look=(.6*sin(t*4),-.6) if k<=0 else (0,-.9),br=(.7,.4) if k<=0 else (-.6,.5),aR=(-30,-80) if k<=0 else (95,-190),tilt=5*sin(t*4)),540,860,2.05)
    if k>0: moeda(c,540,310,150*k,.35*sin(t*6)); [estrela(c,540+260*cos(t*2+i*1.57),310+170*sin(t*2+i*1.57),32,t*3) for i in range(4)]
def praca(c,t,z=1.0): fundo(c,rua(9,True)); foco(c,540,900,600,130)
def e23(c,t,d):
    with Cam(c,1.3-.25*ss(0,.9,t),540,900): praca(c,t); fila(c,t); costas(c,DAVI,540,1370,1.6,rot=2*sin(t*14),walk=t*2)
def e24(c,t,d): k=ss(.05,.8,t); raios(c,t,(60,50,150),(48,40,128)); busto(c,DAVI,P(t,m='o',mo=.25+.3*k,eo=.06 if t>.12 else 1,pisca=False,br=(.8,.4),bochecha=1,sq=.16*k,hsq=-.12*k,suor=1),540,740,2.35)
def e25(c,t,d):
    k=ss(.0,.22,t); raios(c,t,(255,90,80),(235,60,70),v=80); linhas(c,t,540,600); busto(c,DAVI,P(t,m='grito',mo=.9,es=1.4,pup=.2,br=(-1.2,.2),rot=-14+26*k,aR=(-60+190*k,-170+60*k),aL=(-90,30),palma=1),500,800,2.0); q=ss(.1,.8,t); moeda(c,720-160*q,520+40*q,50+330*q**2,t*20)
def e26(c,t,d):   # quicou 1.18
    if t<1.15: raios(c,t,(40,34,110),(32,26,92),v=8); linhas(c,t,a=60); moeda(c,540,700+30*sin(t*4),240,t*7)
    else:
        k=t-1.15; h=abs(sin(k*9))*math.exp(-k*3); 
        with Cam(c,1.1,540,900,dy=14*sin(k*60)*math.exp(-k*9)): fundo(c,rua(9,True)); foco(c,540,1080,420,150); flat(c,oval(540,1130,95,22),SOMB); moeda(c,540,1020-420*h,105,k*15)
        text(c,'PLIM!',800,520,140,(255,225,60),rot=10,sc=back(0,.15,k))
def e27(c,t,d):
    q=t/d; x=-60+1200*q
    with Cam(c,1.32,540,860): praca(c,t); fila(c,t,sorr=dict(SORR,look=(-.95+1.9*q,.1),suor=1,m='zig',mw=1.2,es=1.25,pup=.24))
    moeda(c,x,1200,78,t*9)
def e28(c,t,d):   # olhou ; destroca
    a=ss(0,.3,t); k=ss(1.05,1.75,t); fim=t>1.4; z=1.25+.2*back(0,.3,t)*(1-ss(.7,1.0,t))
    with Cam(c,z,540,870,dx=9*sin(t*47) if .7<t<1.7 else 0):
        praca(c,t)
        for j,(y,s,n) in enumerate(((810,.72,7),(930,.95,5),(1100,1.22,4))):
            for i in range(n):
                x=-20+1120*(i+.5)/n+(j%2)*30; S=[TIO,LIA,POLICIA,VELHO][i] if j==2 else G[(i*5+j*11)%40]
                if t>.7: q=back(.7,.95,t)*(1-ss(1.9,2.3,t)); flat(c,oval(x,y,100*s*max(0,q),26*s*max(0,q)),SOMB); flat(c,oval(x,y,70*s*max(0,q),17*s*max(0,q)),(130,60,190))
                w=max(.06,abs(cos(pi*k))); p=P(t+i,FELIZ,**bracos(t+i,12)) if fim else P(t+i,SORR,m='sorrisao' if t<.25 else 'grito',mw=1.5,mo=.45,look=(0,a),up=.4-1.1*a,es=1.35,pup=.2,treme=1)
                if fim and k>.9: sombra(c,S,p,x,y,s,k=.45)
                c.save(); c.translate(x,y); c.scale(s,s*w); corpo(c,S,p); c.restore()
    if t<1.0: text(c,'OLHOU!',540,220,210,(255,225,60),rot=-4,sc=back(0,.18,t))
    if 1.3<t<1.6: c.drawColor(C((255,255,255),255*(1-abs(t-1.4)/.2) if abs(t-1.4)<.2 else 0))
def confete(c,t):
    r=random.Random(8)
    for i in range(60): x=r.uniform(0,1080)+30*sin(t*4+i); y=(r.uniform(0,1500)+t*r.uniform(300,600))%1500-60; c.save(); c.translate(x,y); c.rotate(t*300+i*40); c.drawRect(skia.Rect.MakeLTRB(-12,-7,12,7),skia.Paint(AntiAlias=True,Color=C(r.choice([(255,80,100),(255,225,60),(90,220,160),(90,170,255),(255,255,255)])))); c.restore()
def e29(c,t,d):
    fundo(c,rua(3)); r=random.Random(2)
    for i in range(13): q=(i+.5)/13; x=40+1000*((i*.618)%1); y=800+400*q**1.4; s=.55+.75*q; S=[MENINO,MENINA,VELHO,POLICIA,PROF,TIO,MOCA][i%7] if i>5 else G[i*3]; h=abs(sin(t*8+i*1.3)); p=P(t+i,FELIZ,look=(0,.3),palma=2,**bracos(t+i,15)); sombra(c,S,p,x,y,s,k=.5); boneco(c,S,p,x,y-60*h,s)
    confete(c,t); n=int(312*(1-ss(.2,1.6,t))); text(c,f'{n}',540,190,250,(120,255,160) if n==0 else (255,225,60)); text(c,'TROCADOS',540,345,72)
def e30(c,t,d):   # abraçou 2.0
    k=ss(1.75,2.05,t); raios(c,t,(255,150,170),(255,125,152)); s=1.95; h=.09*sin(cl((t-2.05)/.5)*pi*2)*(1-ss(2.05,2.6,t))
    boneco(c,DAVI,P(t,m='choro' if k>.5 else 'sorrisao',mo=.6,mw=1.2,es=1.15,pup=.44,look=(.7,0),lagrima=k>.5,br=(.9,.8),sq=h,rot=5*k,aR=(70+30*k,-10*k)),340+70*k,1230,s); boneco(c,LIA,P(t,FELIZ,es=1.15,pup=.44,look=(-.7,-.1),sq=h,rot=-6*k,aL=(-60-60*k,-20*k),frente=k>.3),800-130*k,1230,s)
    if t<1.6: text(c,'LIA (A DE VERDADE)',540,215,96,(255,225,60),rot=-3,sc=back(.2,.4,t))
    if k>.5: [coracao(c,170+i*185,560-((t*.6+i*.37)%1)*420,40) for i in range(5)]
def e31(c,t,d): k=ss(.85,1.25,t); raios(c,t,(255,150,170),(255,125,152)); busto(c,LIA,P(t,m='feliz',mw=1.2,es=1.15,pup=.4-.08*k,look=(-.6*k,k),up=.1-.6*k,br=(.2,.5),pisca=k<.1),540,740,2.35+.25*k)
def e32(c,t,d): k=back(.05,.3,t); raios(c,t,(60,50,120),(48,38,102)); busto(c,LIA,P(t,m='triste' if t>.1 else 'feliz',es=1.2+.3*k,pup=.32-.15*k,look=(-.6,.9),up=-.5,br=(1,1),treme=1,pisca=False),540,740,2.6+.35*k)
def e33(c,t,d):   # sombra 1.6
    k=ss(.2,1.0,t)
    with Cam(c,1.1+.25*k,520,820+190*k):
        fundo(c,rua(3)); sombra(c,LIA,P(t),760,1010,1.4,k=.6); boneco(c,LIA,P(t,MEDO,look=(-.8,.9),m='o',mo=.3),760,1010,1.4); boneco(c,DAVI,P(t,m='feliz' if t<1.5 else 'zig',look=(.5,0) if t<1.3 else (0,1),es=1.1,pup=.36 if t<1.3 else .18),330,1010,1.4)
        if t>1.0: q=back(1.0,1.25,t); ink(c,oval(400,1130,170*q,62*q),None,11,3,(255,60,60)); text(c,'CADÊ?',400,1130,96*max(.01,q),(255,60,60),line=(255,255,255))
def e34(c,t,d):
    raios(c,t,(80,64,170),(66,52,148))
    boneco(c,DAVI,P(t,m='o',mo=.3,look=(.2,.8),br=(.9,.9)),290,740,1.05); text(c,'+',500,560,150); q=back(.5,.8,t); c.save(); c.translate(790,740); c.scale(1.15*max(.02,q),1.15*max(.02,q)); silhueta(c,LIA,P(t,m='feliz',es=1.15,pup=.4),SOMB,255,True); c.restore()
    if t>1.5: q=back(1.5,1.8,t); text(c,'ENTÃO...',540,840,110,(255,225,60),rot=-3,sc=q); c.save(); c.translate(540,1370); c.scale(.98*q,.98*q); silhueta(c,DAVI,P(t),(28,16,52)); c.restore(); text(c,'?',540,1040,190,(255,80,80),rot=6*sin(t*8),sc=q)
def e35(c,t,d):   # a sombra solta
    with Cam(c,1.0+.09*t,560,690):
        fundo(c,rua(6,True)); foco(c,560,960,420,150); x=250+130*t; v=ss(1.3,1.6,t); c.save(); c.translate(x,970); c.scale(1.65,1.65); silhueta(c,DAVI,P(t,walk=t*1.3 if v<.1 else None,side=1,es=max(.05,v)*1.3,pup=.22,look=(0,.0),m='sorrisao' if v>.5 else 'reta',mw=.6+1.4*v,mo=.7,pisca=False,tilt=10*v),(30,12,56),255,v>.02); c.restore()
def e36(c,t,d):   # bateu 2.35
    interior(c,(52,36,96),(94,56,80),1240); b=6*sin(t*70) if 2.3<t<3.1 and int((t-2.3)*4)%2==0 else 0; ink(c,poly((300+b,1245),(310+b,300),(770+b,290),(780+b,1245)),(150,92,66),14,2); [ink(c,shape(150,330,1,1,8,x+b,y),(130,78,58),8,1.5) for x in(430,650) for y in(520,960)]; ink(c,oval(730+b,790,24),(255,205,60),8,1)
    q=back(.6,.85,t)
    if t>.6: c.save(); c.translate(540,160); c.scale(q,q); ink(c,shape(440,170,1,1,7),(24,20,34),12,1.5,(255,255,255)); text(c,'03:00' if t%.8<.5 else '03 00',0,0,125,(255,60,60),lw=0); c.restore()
    for i in range(3):
        a=2.3+i*.3
        if t>a: text(c,'TOC',(200,890,220)[i],(560,700,930)[i],105+i*15,(255,225,60),rot=(-12,12,-8)[i],sc=back(a,a+.14,t))
def e37(c,t,d):
    with Cam(c,1.05+.12*t,540,700):
        porta(c,t+1.2); boneco(c,DAVI,P(t,SORR,mw=1.5+.6*back(.5,.8,t),es=1.2,look=(0,0),tilt=12*ss(.4,.8,t),aR=(50+30*sin(t*14),-150),palma=1),540,1240,1.62)
def e38(c,t,d): raios(c,t,(50,34,110),(38,24,90)); busto(c,LIA,P(t,MEDO,m='fala',mo=.2+.95*lab(86.2+t),es=1.4,pup=.17,look=(.1,-.1),mw=1.1),540,740,2.6*punch(t))
def e39(c,t,d):
    with Cam(c,1.05+.03*t,540,760): porta(c,t+.2); boneco(c,DAVI,P(t,m='feliz' if t<1 else 'zig',es=1.2,look=(-.5,.2),br=(1,.8),suor=1,aR=(50+30*sin(t*14),-150) if t<1 else None,palma=1 if t<1 else 0),560,1240,1.55); costas(c,LIA,210,1400,1.75,rot=1.5*sin(t*40))
def e40(c,t,d):   # do meu lado 1.0-1.8
    k=ss(1.45,1.95,t); raios(c,t,(60,40,130) if k<.5 else (150,20,50),(46,28,106) if k<.5 else (115,10,40),v=30)
    z=1+.12*k; c.save(); c.translate(540,800); c.scale(z,z); c.translate(-540,-800)
    boneco(c,DAVI,P(t,m='reta' if k<.1 else 'sorrisao',mw=1+1.1*k,mo=.5+.35*k,es=1.1+.25*k,pup=.36-.2*k,look=(-.2-.5*(1-k),0),tilt=-13*k,pisca=False),770,1330,2.0)
    boneco(c,LIA,P(t,MEDO,m='fala',mo=.2+.95*lab(89.9+t),es=1.35,look=(-.1+1.0*ss(.5,.9,t),0),mw=1.1),320,1330,2.0); c.restore()
def final(c,t,d):
    c.drawColor(C((14,8,26))); c.drawRect(skia.Rect.MakeLTRB(540,0,1080,800),skia.Paint(Color=C((40,10,34)))); a=back(.3,.55,t)*(1-ss(4.0,4.2,t))
    if a>.02:
        for x,m,l in((275,'sorrisao',.8),(805,'sorrisao',-.8)): olhos(c,DAVI,P(t,es=max(.05,a)*1.2,pup=.28,look=(l*(1 if t<2 else 0),.3),m=m if t>1.2 else 'reta',mo=.6,mw=1.3,pisca=t>1),x,480,1.55)
        text(c,'1',275,215,130,(255,225,60),sc=a); text(c,'2',805,215,130,(255,225,60),sc=a)
    if t>.8: text(c,'EPISÓDIO 3',540,945,205,(255,225,60),rot=-3,sc=back(.8,1.05,t))
    if t>1.2: text(c,'QUAL É O DAVI DE VERDADE?',540,1120,88,(255,80,80),sc=back(1.2,1.4,t))
    if t>1.8: text(c,'Comenta 1 ou 2',540,1270,84,(255,255,255),sc=back(1.8,2.0,t))
PL=[e01,e02,e03,e04,e05,e06,e07,e08,e09,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,e22,e23,e24,e25,e26,e27,e28,e29,e30,e31,e32,e33,e34,e35,e36,e37,e38,e39,e40,final]
CUTS=[0,3.0,5.2,9.22,11.95,12.66,13.54,14.78,17.6,19.34,21.4,23.3,27.0,29.0,32.65,34.55,38.35,40.75,43.02,46.1,49.5,51.8,55.0,56.25,57.3,58.1,59.97,61.6,64.25,67.1,70.5,72.4,73.55,75.9,78.9,81.3,84.6,86.1,88.0,89.9,92.2,96.6]
assert len(CUTS)==len(PL)+1

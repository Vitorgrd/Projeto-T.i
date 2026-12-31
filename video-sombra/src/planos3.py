"""Episódio 3: cada função desenha o instante t (s) de um plano que dura d."""
from toon import *
from planos import P,UP,MEDO,SORR,G,moeda,porta,punch
from planos2 import bracos,linhas,poeira,coracao,interior,costas,olhos,confete,FELIZ,e18,e36,e37,e39
import random
LAB=[]
def lab(T): i=int(T*24); return LAB[i] if 0<=i<len(LAB) else 0
def placa(c,s,x,y,sz,t,a,cor=(255,225,60),tc=(40,20,60),rot=-3):
    q=back(a,a+.22,t)
    if q>0: w=skia.Font(ANTON,sz).measureText(s); c.save(); c.translate(x,y); c.rotate(rot); c.scale(q,q); ink(c,shape(w+90,sz*1.55,1,1,7),cor,11,2); text(c,s,0,0,sz,tc,lw=0); c.restore()
def som(c,S,p,x,y,s,cor=SOMB,cara=True,fx_=1): c.save(); c.translate(x,y); c.scale(s*fx_,s); silhueta(c,S,p,cor,255,cara); c.restore()
def dividido(c,t):
    raios(c,t,(60,150,220),(46,130,200)); c.save(); c.clipRect(skia.Rect.MakeLTRB(540,-10,1090,1930)); raios(c,-t,(235,80,90),(215,60,75)); c.restore(); c.drawLine(540,-10,540,1930,skia.Paint(AntiAlias=True,Color=C(INK),StrokeWidth=16))
def h01(c,t,d):
    dividido(c,t); b=8*sin(t*30)
    for x,sg in((270,1),(810,-1)): c.save(); c.translate(x,1250); c.scale(1.85*sg,1.85); corpo(c,DAVI,P(t,m='grito',mo=.45+.35*abs(sin(t*11)),es=1.3,pup=.24,look=(.9,0),br=(-1,.2),aR=(72+b,-40),dedo=1,cot=6,rot=3*sin(t*14),suor=1,pisca=False)); c.restore()
    text(c,'1',150,260,190,(255,225,60),sc=back(.5,.7,t)); text(c,'2',930,260,190,(255,225,60),sc=back(.6,.8,t))
    if t>1.3: text(c,'?',540,560,330,(255,255,255),rot=8*sin(t*8),sc=back(1.3,1.55,t))
def trio(c,t,pl,p1,p2):
    boneco(c,DAVI,p1,190,1290,1.6); boneco(c,DAVI,p2,890,1290,1.6); boneco(c,LIA,pl,540,1330,1.85)
def h05(c,t,d):
    raios(c,t,(60,40,130),(46,28,106),v=30); T=9.8+t; l=.95*sin(t*7)
    trio(c,t,P(t,MEDO,m='fala',mo=.2+.95*lab(T),es=1.4,pup=.2,look=(l,0),turn=l*.6,mw=1.1),P(t,m='feliz',look=(.6,0),aR=(40,-140+20*sin(t*14)),palma=1),P(t,m='feliz',look=(-.6,0),aL=(-40,-140+20*sin(t*14)),palma=-1))
def h06(c,t,d):   # espelho: os dois fazem tudo igual
    interior(c,(66,52,120),(94,56,80)); f=min(3,int(t/.9)); k=t%.9; h=sin(cl(k/.3)*pi/2)
    ps=[dict(m='grito',mo=.7,aR=(70,-40),dedo=1,cot=6,br=(-1,.2),look=(.9,0)),dict(m='o',mo=.4,aR=(20,-90),aL=(-20,-90),look=(0,.2),es=1.3,palma=2),dict(m='sorrisao',mw=1.4,mo=.6,rot=12*sin(t*13),aR=(90,-110),aL=(-90,60),look=(.3,-.3)),dict(m='zig',look=(.95,0),es=1.35,pup=.18,br=(.9,.9),suor=1)][f]
    p=P(t,ps,sq=.12*sin(cl(k/.35)*pi*2)*(1-h*.6),pisca=False); boneco(c,DAVI,p,290,1210,1.72); boneco(c,DAVI,p,790,1210,1.72,flip=-1)
    if f==0: balao(c,'É ELE!',280,290,92,sc=back(0,.2,k),ponta=(20,70)); balao(c,'É ELE!',800,290,92,sc=back(0,.2,k),ponta=(-20,70))
    elif f==1: text(c,'HÃ?!',540,280,170,(255,225,60),sc=back(0,.18,k))
    elif f==2: text(c,'PARA DE ME IMITAR!',540,260,112,(255,255,255),rot=-3,sc=back(0,.18,k))
    else: text(c,'...',540,240,190,(255,255,255),sc=back(0,.18,k))
def h08(c,t,d):   # NUNCA 1.22-1.95
    if 1.2<t<1.98: raios(c,t,(255,60,80),(210,30,70),v=70); busto(c,POLICIA,P(t,m='grito',mo=1.0,es=1.6,pup=.13,br=(-1.2,.6),treme=1),540+14*sin(t*80),760,3.0*punch(t-1.2))
    else:
        dividido(c,t); p=P(t,suor=1,m='zig',up=.9,look=(.3*sin(t*9),-.95),es=1.2,br=(.8,.6)) if t<1.2 else P(t,suor=1,m='zig',es=1.4,pup=.18,br=(1,1),look=(.95*sin(t*7),-.2),pisca=False)
        busto(c,DAVI,p,275,740,1.75); busto(c,DAVI,p,805,740,1.75)
def h09(c,t,d):   # moeda 1.3
    k=back(1.05,1.4,t); raios(c,t,(70,190,200) if k<=0 else (255,110,80),(56,168,186) if k<=0 else (240,85,65),v=14 if k<=0 else 50)
    busto(c,LIA,P(t,m='reta' if k<=0 else 'sorrisao',mw=1.4,mo=.5,es=1.1+.15*k,look=(.5*sin(t*6),-.5) if k<=0 else (0,-.8),br=(-.6,.4),aR=(-20,-60) if k<=0 else (95,-190)),540,870,2.05)
    if k>0: moeda(c,540,300,150*k,.35*sin(t*6)); [estrela(c,540+260*cos(t*2+i*1.57),300+165*sin(t*2+i*1.57),32,t*3) for i in range(4)]
def h10(c,t,d):
    k=ss(0,.22,t); raios(c,t,(255,90,80),(235,60,70),v=80); linhas(c,t,540,600); busto(c,LIA,P(t,m='grito',mo=.9,es=1.35,pup=.22,br=(-1.2,.2),rot=-14+26*k,aR=(-60+190*k,-170+60*k),aL=(-90,30),palma=1),500,800,2.0); q=ss(.1,.85,t); moeda(c,720-160*q,520+40*q,50+330*q**2,t*20)
def h11(c,t,d):   # quicou 1.25
    if t<1.2: raios(c,t,(40,34,110),(32,26,92),v=8); linhas(c,t,a=60); moeda(c,540,700+30*sin(t*4),240,t*7)
    else:
        k=t-1.2; h=abs(sin(k*9))*math.exp(-k*3); interior(c,(66,52,120),(94,56,80),760)
        for x in(150,930): 
            for sg in(-1,1): tube(c,curve((x+sg*40,-20),(x+sg*42,350),(x+sg*40,760)),DAVI['pants'],58); ink(c,shape(170,86,.75,1.1,2.2,x+sg*62,790),DAVI['shoe'],10,1.5)
        flat(c,oval(540,1130,95,22),SOMB); moeda(c,540,1020-420*h,105,k*15); text(c,'PLIM!',800,820,140,(255,225,60),rot=10,sc=back(0,.15,k))
def h12(c,t,d):   # olhou 1.2
    k=ss(1.05,1.35,t); z=1.35+.12*k
    with Cam(c,z,540,760): porta(c,t+.3); boneco(c,DAVI,P(t,m='o' if k>.5 else 'zig',mo=.35,es=1.25,pup=.28,up=.5-1.1*k,look=(0,-.6+1.6*k),br=(.8,.8),pisca=False),540,1240,1.75)
    text(c,'1',140,240,190,(255,225,60))
    if t>1.3: text(c,'OLHOU!',640,210,170,(120,255,160),rot=-4,sc=back(1.3,1.5,t))
def h13(c,t,d):   # não 1.8
    if t<2.5:
        k=ss(.3,2.4,t); raios(c,t,(96,50,150) if t<1.8 else (190,30,60),(80,38,130) if t<1.8 else (160,18,48),v=20); busto(c,DAVI,P(t,m='zig',es=1.2+.15*k,pup=.26-.1*k,up=.9,look=(.25*sin(t*16),-.98),br=(1,.8),suor=1,tilt=3*sin(t*30),pisca=False),540,760,2.1+.45*k)
        text(c,'2',140,240,190,(255,225,60))
        if t>1.8: text(c,'NÃO.',660,230,200,(255,255,255),rot=5,sc=back(1.8,1.95,t))
    else: k=t-2.5; raios(c,t,(50,34,110),(38,24,90)); busto(c,LIA,P(t,MEDO,m='grito',mo=.7,es=1.5,pup=.13,look=(.8,0)),540,740,2.7*punch(k))
def h14(c,t,d):   # sombra 1.3
    k=ss(1.1,1.75,t); raios(c,t,(70,40,120),(54,28,98),v=20+60*k); y=1330; s=2.25; p=P(t,m='o',mo=.35,es=1.3+.15*k,pup=.26,look=(0,.2),br=(1,1),pisca=False)
    boneco(c,DAVI,p,540,y,s)
    if k>0: h=1500*k; c.save(); c.clipRect(skia.Rect.MakeLTRB(-10,y+40-h,1090,y+60)); som(c,DAVI,p,540,y,s); c.restore()
    if 0<k<1: [flat(c,oval(540+260*sin(i*2.4+t*9),y+40-1500*k+40*sin(i*7),20+14*sin(i*3)),SOMB) for i in range(12)]
def h15(c,t,d): raios(c,t,(120,90,190),(104,74,172)); som(c,DAVI,P(t,m='o',mo=.45,es=1.45,pup=.22,look=(.8*sin(t*5),.7),aL=(-55,-70+5*sin(t*40)),aR=(55,-70+5*sin(t*40)),palma=2,pisca=False),540,1290,2.05); text(c,'EU?!',800,250,180,(255,225,60),rot=8,sc=back(.5,.7,t)) if t>.5 else None
def memoria(c,t,rot='LEMBRA DO EPISÓDIO 1?'):   # flashback: tom sépia e moldura
    c.drawColor(C((255,214,150),70)); p=skia.Paint(AntiAlias=True,Color=C((255,244,220)),Style=skia.Paint.kStroke_Style,StrokeWidth=44); c.drawRect(skia.Rect.MakeLTRB(0,0,1080,1920),p); placa(c,rot,540,150,74,t,.15,(255,244,220))
def rua1(c,t,pd,ps,z=1.0,zy=790):
    with Cam(c,z,540,zy): fundo(c,rua(8,True)); foco(c,540,1020,500,330); sombra(c,LIA,ps,540,900,1.25,k=.75,skew=.12,cara=True); boneco(c,DAVI,pd,540,900,1.25)
def h16(c,t,d): rua1(c,t,P(t,UP,suor=1,m='zig',treme=1,es=1.15),P(t,m='reta',es=1.2,pup=.4,look=(.2*sin(t*2),-.4))); memoria(c,t)
def h17(c,t,d): k=ss(.15,.7,t); raios(c,t,(255,90,90),(225,60,80),v=40); busto(c,DAVI,P(t,m='zig' if k<.9 else 'grito',mo=.7,up=.9-1.6*k,look=(0,-.95+1.95*k),es=1.2+.35*k,pup=.22-.06*k,br=(1,1),suor=1,pisca=False),540,760,2.3+.5*back(.65,.85,t)); memoria(c,9,'ELE OLHOU...')
def h18(c,t,d):
    rua1(c,t,P(t,MEDO,look=(0,1),up=-.7,m='grito',mo=.5),P(t,es=1.3,pup=.34,m='triste',look=(0,-.4),tilt=11*sin(t*10),pisca=False),1.0+.05*t); memoria(c,9,'...E NADA ACONTECEU!')
def h19(c,t,d):   # era ele 1.1
    k=ss(.55,.95,t); raios(c,t,(255,200,90),(255,180,70),v=30); p=P(t,m='o' if k<.5 else 'triste',mo=.4,es=1.35,pup=.3,look=(0,.1),pisca=False)
    if k<.5: boneco(c,DAVI,p,540,1290,2.0*max(.06,1-2*k)) if 0 else (c.save(),c.translate(540,1290),c.scale(2.0*max(.06,1-2*k),2.0),corpo(c,DAVI,p),c.restore())
    else: c.save(); c.translate(540,1290); c.scale(2.0*max(.06,2*k-1),2.0); silhueta(c,DAVI,p,SOMB,255,True); c.restore()
    if t>.95: text(c,'ERA ELE!',540,240,190,(255,255,255),rot=-4,sc=back(.95,1.15,t))
def h20(c,t,d):   # triste, lembrando do que fez
    interior(c,(58,48,112),(78,50,84)); som(c,DAVI,P(t,m='triste',es=1.25,pup=.44,look=(-.3,.7 if t<1.2 else -.7),tilt=-7,hy=8+3*sin(t*9),aL=(-26,60),aR=(26,60)),330,1290,1.6)
    for i in range(4): q=(t*1.1+i/4)%1; ink(c,oval(265+130*(i%2),800+q*330,11,16),(130,215,255),5,.5)
    q=back(.7,1.0,t)
    if q>0:
        for x,y,r in((520,760,16),(575,690,25)): ink(c,oval(x,y,r*q),(255,255,255),8,1)
        c.save(); c.translate(775,470); c.scale(q,q); ink(c,shape(560,470,1,1,2.6),(255,255,255),11,4); c.save(); c.clipPath(shape(520,430,1,1,2.6),True)
        for i,(S,x) in enumerate(((VELHO,-170),(MENINA,-10),(POLICIA,160))): boneco(c,S,P(t+i,FELIZ,palma=2,**bracos(t+i,14)),x,185-24*abs(sin(t*8+i)),.62)
        text(c,'312 SALVOS',0,-165,78,(60,180,110),lw=0); c.restore(); c.restore()
def h21(c,t,d):   # deu a mão 0-1.9
    k=ss(.3,.9,t); raios(c,t,(255,170,150),(255,148,134)); a=8*sin(t*9)*ss(.9,1.1,t)
    boneco(c,DAVI,P(t,m='feliz' if k>.5 else 'o',mo=.3,es=1.15,pup=.42,look=(-.7,0),br=(.8,.6),aL=(-60-65*k,30-50*k+a)),800,1270,1.75); som(c,DAVI,P(t,m='feliz' if k>.2 else 'triste',es=1.2,pup=.44,look=(.7,0),aR=(60+65*k,30-50*k+a)),280,1270,1.75)
    if k>=.9: [coracao(c,540+(-1)**i*70*sin(t*3+i),760-((t*.5+i/4)%1)*480,38) for i in range(4)]
def h22(c,t,d):   # desceu .05
    with Cam(c,1.0,540,800):
        interior(c,(66,52,120),(94,56,80),1000); k=ss(.75,2.1,t); q=back(.05,.35,t)*(1-ss(2.1,2.4,t)); [flat(c,oval(540,1200,(230-i*24)*max(0,q),(230-i*24)*.3*max(0,q)),mix(SOMB,(130,60,190),i*.16)) for i in range(4)]
        boneco(c,LIA,P(t,m='triste',es=1.2,pup=.44,look=(.6,.2+.5*k),lagrima=1,br=(1,.8)),150,1130,1.3); boneco(c,DAVI,P(t,m='choro',mo=.6,es=1.15,pup=.42,look=(-.6,.2+.5*k),br=(1,.8)),935,1130,1.3)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-10,-10,1090,1215)); som(c,DAVI,P(t,m='sorrisao' if t>.5 else 'feliz',mw=1.2,mo=.5,es=1.2,pup=.42,look=(0,-.1),aR=(70+38*sin(t*15),-150),palma=1),540,1205+800*k,1.6); c.restore()
        if t>1.2: text(c,'TCHAU, IRMÃO!',540,230,120,(255,225,60),rot=-3,sc=back(1.2,1.4,t))
def h23(c,t,d):
    fundo(c,rua(1)); x=430+90*t; sombra(c,DAVI,P(t,FELIZ,es=1.25,pup=.42,look=(0,-.2),walk=t*1.7,side=1,aR=(70+25*sin(t*14),-140),palma=1),x,860,1.25,k=.75,skew=.15,cara=True); boneco(c,DAVI,P(t,FELIZ,walk=t*1.7,side=1,turn=.3,look=(0,.8)),x,860,1.25); [coracao(c,x+150+30*sin(t*4+i),1130-((t*.6+i/2)%1)*230,26) for i in range(2)]
def h24(c,t,d):   # abraçou 2.0
    k=ss(1.75,2.05,t); h=.09*sin(cl((t-2.05)/.5)*pi*2)*(1-ss(2.05,2.6,t))
    fundo(c,rua(3)); D=P(t,FELIZ,es=1.15,pup=.44,look=(.7,0),sq=h,rot=5*k,aR=(70+30*k,-10*k)); L=P(t,FELIZ,es=1.15,pup=.44,look=(-.7,-.1),sq=h,rot=-6*k,aL=(-60-60*k,-20*k),frente=k>.3)
    xd,xl=350+80*k,770-120*k; sombra(c,LIA,L,xl,890,1.35,k=.6,skew=.05); sombra(c,DAVI,D,xd,890,1.35,k=.68,skew=.05,cara=True); boneco(c,DAVI,D,xd,890,1.35); boneco(c,LIA,L,xl,890,1.35)
    if k>.5: [coracao(c,170+i*185,480-((t*.6+i*.37)%1)*380,40) for i in range(5)]
def h25(c,t,d):   # todo mundo olha pra sombra
    with Cam(c,1.12-.1*ss(0,1.5,t),540,780):
        fundo(c,rua(3))
        for i,(S,x,y,s) in enumerate(((G[5],120,740,.62),(PROF,330,730,.6),(G[12],560,735,.62),(MOCA,770,730,.64),(G[20],970,740,.6),(VELHO,170,960,.98),(MENINO,420,980,1.0),(POLICIA,670,960,.98),(MENINA,920,980,1.0))):
            o=1.25*max(.05,back(.5+i*.12,.75+i*.12,t)); sombra(c,S,P(t+i,FELIZ,es=o,pup=.38,look=(0,-.3),aR=(70+30*sin(t*14+i),-140),palma=1),x,y,s,k=.72,skew=.08,cara=True)
            boneco(c,S,P(t+i,m='feliz',up=-.5,look=(0,1),es=1.15,aL=(-70-30*sin(t*14+i),-140),palma=-1),x,y,s)
def h26(c,t,d):
    fundo(c,rua(1)); sombra(c,TIO,P(t,FELIZ,es=1.3,pup=.36,look=(0,-.3),aR=(80+30*sin(t*15),-140),palma=1),470,870,1.4,k=.85,skew=.1,cara=True); boneco(c,TIO,P(t,FELIZ,up=-.4,look=(.1,.9),aR=(80+30*sin(t*15),-140),palma=1),470,870,1.4)
    balao(c,'BOM DIA!',800,290,86,sc=back(.1,.3,t),ponta=(-110,70)); balao(c,'BOM DIA!',850,1010,78,SOMB,(255,255,255),sc=back(.6,.8,t),ponta=(-120,40)) if t>.6 else None
def h27(c,t,d): 
    with Cam(c,1.0+.1*t,540,800): fundo(c,rua(7)); sombra(c,LIA,P(t),540,870,1.4,k=.75,skew=.12); boneco(c,LIA,P(t,FELIZ,look=(0,0),aR=(70+34*sin(t*13),-150),palma=1),540,870,1.4)
def h28(c,t,d):   # a sombra da Lia não imita
    k=ss(0,1.0,t); 
    with Cam(c,1.1+.65*k,540+10*k,800+330*k,dx=5*sin(t*50) if t>1.5 else 0):
        fundo(c,rua(7)); c.drawColor(C((30,10,60),130*k)); a=back(1.0,1.2,t); w=1.95<t<2.35
        sombra(c,LIA,P(t,es=1.4*max(.05,a),pup=.2,look=(0,-.2),m='sorrisao' if t>1.45 else 'reta',mw=1+1.1*back(1.45,1.7,t),mo=.75,eo=.06 if w else 1,pisca=False,tilt=9*ss(1.4,1.8,t),aR=(18,-86) if t>2.5 else None,dedo=1 if t>2.5 else 0),540,870,1.4,k=.95,skew=.12,cara=a>.02,cor=(30,12,56),a=255)
        boneco(c,LIA,P(t,FELIZ,look=(0,0),aR=(70+34*sin(t*13),-150),palma=1),540,870,1.4)
    if t>2.5: text(c,'SHHH...',540,1500,170,(255,255,255),rot=-4,sc=back(2.5,2.7,t))
def final(c,t,d):
    c.drawColor(C((14,8,26))); a=back(.25,.5,t)*(1-ss(3.9,4.1,t)); pis=2.55<t<2.9
    if a>.02: olhos(c,LIA,P(t,es=max(.05,a)*1.25,pup=.28,look=(0,.2),m='sorrisao' if t>1 else 'reta',mo=.6,mw=1.6,eo=.06 if pis else 1,pisca=False),540,450,2.0)
    if t>.7: text(c,'FIM...?',540,940,240,(255,225,60),rot=-3,sc=back(.7,.95,t))
    if t>1.2: text(c,'OLHA PRA SUA SOMBRA AGORA',540,1130,84,(255,80,80),sc=back(1.2,1.4,t))
    if t>1.9: text(c,'Ela piscou? Comenta!',540,1280,84,(255,255,255),sc=back(1.9,2.1,t))
PL=[h01,e36,e37,e39,h05,h06,e18,h08,h09,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19,h20,h21,h22,h23,h24,h25,h26,h27,h28,final]
CUTS=[0,3.2,6.55,7.8,9.8,12.0,15.6,18.0,21.1,23.4,24.35,26.7,28.6,32.2,34.35,36.1,39.1,40.3,43.1,45.1,47.9,51.0,53.5,55.2,59.1,62.7,64.4,66.0,69.5,74.0]
assert len(CUTS)==len(PL)+1

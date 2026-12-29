"""Os 32 planos do episódio. Cada função desenha o instante t (s) de um plano que dura d."""
from toon import *
import json,random
UP=dict(up=1,look=(0,-.9),m='reta',br=(.3,.4))
MEDO=dict(es=1.3,pup=.17,br=(.9,1),m='zig',suor=1,treme=1)
SORR=dict(m='sorrisao',mw=1.75,mo=.62,es=1.12,pup=.24,br=(-.2,.6),pisca=False)
LAB=[]           # envelope da fala da Lia, preenchido pelo render
def lab(t): i=int(t*24); return LAB[i] if 0<=i<len(LAB) else 0
G=[gente(i) for i in range(40)]
def P(t,*ds,**k):
    d={'T':t}; [d.update(x) for x in ds]; d.update(k); return d
def oi(t,s=1): return (s*95,-135+0*t) if 0 else (s*(70+38*sin(t*17)),-150)
def s01(c,t,d):
    with Cam(c,1.04+.03*t,540,860):
        fundo(c,rua(1)); T=1.0; x=250+150*t*1.45; xs=x if t<T else 250+150*T*1.45; y=850
        if t<T: sombra(c,TIO,P(t,UP,walk=t*1.7,side=1),x,y,1.2)
        else:
            q=back(T,T+.3,t); a=back(T+.5,T+.8,t); acena=t>T+.95
            sombra(c,TIO,P(t,sq=.18*sin(cl((t-T)/.35)*pi*2)*(1-ss(T,T+.7,t)),m='sorrisao' if a>0 else 'reta',mw=1.2+.7*a,mo=.7,es=max(.05,a)*1.35,look=(0,.3) if t<T+1.5 else (.9*cos(t*3),.2),pup=.3,pisca=False,aR=oi(t) if acena else None,palma=1 if acena else 0,tilt=10*sin(t*9)*a),xs,y,1.2,cara=a>.02)
        boneco(c,TIO,P(t,UP,walk=t*1.7,side=1,m='feliz',turn=.6),x,y,1.2)
    if T+.5<t<T+1.1: text(c,'EI!',760,1130,150,(255,220,60),rot=12,sc=back(T+.5,T+.68,t))
def punch(t): return 1+.22*(1-back(0,.22,t))
def s02(c,t,d):
    raios(c,t,(255,176,60),(255,140,70)); q=ss(.45,.62,t); 
    busto(c,VELHO,P(t,UP,m='o' if q else 'reta',mo=.6,tilt=-6+3*sin(t*8),hy=-6*sin(t*9)),540,720,2.7*punch(t))
    if q: # dentadura caindo
        k=(t-.5)*1.0; yy=760+900*k*k*1.3-120*k; c.save(); c.translate(540+110*k,yy); c.rotate(200*k); ink(c,shape(150,44,1,1,3,0,-24),(255,130,140),8,1); ink(c,shape(140,46,1,1,3.4,0,14),(255,255,250),8,1); [c.drawLine(i*24,-8,i*24,36,skia.Paint(Color=C(INK),StrokeWidth=5)) for i in(-2,-1,0,1,2)]; c.restore()
def s03(c,t,d):
    raios(c,t,(90,210,220),(60,180,215)); z=punch(t)
    busto(c,MENINA,P(t,UP,cone=1,tilt=5*sin(t*10),m='feliz'),290,800,1.4*z); busto(c,MENINO,P(t,UP,cone=1,tilt=-5*sin(t*10+1),look=(.3+.4*sin(t*6),-.8)),790,740,1.4*z)
def s04(c,t,d):
    T=.62; hit=t>T; k=t-T
    with Cam(c,1.0+(.05 if hit else 0),540,800,dx=18*sin(k*70)*math.exp(-k*7) if hit else 0):
        fundo(c,rua(2,poste=False)); x=250+(520-250)*cl(t/T); x-=45*ss(0,.12,k)
        c.save(); c.rotate(5*sin(k*30)*math.exp(-k*4) if hit else 0,690,1180); lampada(c,690,1180,False,2.0); c.restore()
        if hit: boneco(c,POLICIA,P(t,m='grito',mo=.5,es=1.25,look=(cos(t*20),sin(t*20)),pup=.25,rot=-9*back(0,.2,k),br=(.6,1),hsq=-.16*math.exp(-k*6)),x,1180,1.75); [estrela(c,x+190*cos(t*7+i*1.57),330+45*sin(t*7+i*1.57),38,t*4) for i in range(4)]
        else: boneco(c,POLICIA,P(t,UP,walk=t*2.4,side=1,turn=.5),x,1180,1.75)
    if hit: text(c,'BONK!',760,560,170,(255,70,70),rot=-10,sc=back(0,.16,k))
def multidao(c,t,n,seed,extra,y0=770,y1=1180,smb=True,walk=True,s0=.5,s1=1.15,skew=.3,x0=40,x1=1040,cresce=0):
    r=random.Random(seed); L=[]
    for i in range(n): q=(i+.5)/n; L.append((q,x0+(x1-x0)*((i*.618+r.random()*.08)%1),G[(i*7+seed)%40],r.random()))
    for q,x,S,h in L:
        y=y0+(y1-y0)*q**1.4+cresce*t*q; s=s0+(s1-s0)*q**1.2; p=P(t+h*3,extra,walk=t*1.6+h if walk else None)
        if smb: sombra(c,S,p,x,y,s,skew=skew)
        boneco(c,S,p,x,y,s)
def s05(c,t,d):
    with Cam(c,1.18-.12*ss(0,1.2,t),540,760):
        fundo(c,rua(3)); multidao(c,t,13,3,UP,cresce=38)
    k=back(.15,.5,t); c.save(); c.translate(540,215-420*(1-k)); c.rotate(3*sin(t*5)*math.exp(-t)); [c.drawLine(s*300,-420,s*300,-70,skia.Paint(Color=C(INK),StrokeWidth=12)) for s in(-1,1)]; ink(c,shape(860,250,1,1,6),(40,150,120),12,2.5); text(c,'VÉSPER',0,-42,118); text(c,'PROIBIDO OLHAR PRA BAIXO',0,66,54,(255,225,70)); c.restore()
def s06(c,t,d):
    T1,T2=1.42,2.26   # "nunca..." / "NUNCA..."
    if t<T1:
        with Cam(c,1+.03*t):
            c.drawColor(C((250,214,150))); ink(c,poly((-50,1000),(1130,1000),(1130,2000),(-50,2000)),(190,120,80),10); ink(c,shape(820,520,1,1,9,600,430),(40,110,90),20,2,(150,90,50)); text(c,'REGRA Nº 1',600,260,92,lw=0); ink(c,oval(600,490,135),None,16,2,(255,90,90)); c.save(); c.translate(600,590); c.scale(.42,.42); silhueta(c,TIO,P(t),(235,235,225)); c.restore(); c.drawLine(505,395,695,585,skia.Paint(AntiAlias=True,Color=C((255,90,90)),StrokeWidth=16))
            boneco(c,PROF,P(t,m='fala',mo=.35+.4*abs(sin(t*13)),aR=(150,-120+20*sin(t*8)),dedo=1,turn=.3,look=(.2,-.4),br=(-.4,.3)),250,1240,1.8)
    elif t<T2: raios(c,t,(250,90,90),(225,60,90)); busto(c,PROF,P(t,m='grito',mo=.7,es=1.2,pup=.25,br=(-1,.2)),540,740,2.5*punch(t-T1))
    else:
        k=t-T2
        if t<3.1: raios(c,t,(255,220,60),(255,170,40),v=60); busto(c,PROF,P(t,m='grito',mo=1.15,es=1.55,pup=.14,br=(-1.2,.6),treme=1,hsq=.1),540+12*sin(t*80),760,3.7*punch(k))
        else:
            with Cam(c,1.0,540,800): fundo(c,rua(4)); multidao(c,t,8,11,dict(UP,suor=1,es=1.15),s0=.75,s1=1.5,y0=820,y1=1260)
def s07(c,t,d):
    c.drawColor(C((255,170,110))); ink(c,poly((-50,1060),(1130,1060),(1130,2000),(-50,2000)),(190,90,120),10); 
    for i in range(7):
        for j in range(8): ink(c,shape(150,84,1,1,7,i*180+(j%2)*90-20,60+j*130),(248,150,96),5,2,(214,110,80))
    b=t*2*pi*1.9; p=P(t,m='sorrisao',mo=.5,look=(.3*sin(b),-.8),up=.5,rot=9*sin(b),hx=26*sin(b),tilt=-14*sin(b),sq=.07*sin(2*b),aL=(-90-20*sin(b),-90+110*sin(b)),aR=(90+20*sin(b),-90-110*sin(b)),br=(0,.5),bochecha=1)
    c.save(); c.translate(745,1130); c.scale(1.9,1.9); silhueta(c,MOCA,p,SOMB,235); c.restore(); boneco(c,MOCA,p,370,1230,1.75)
def s08(c,t,d):
    k=ss(.25,1.3,t); raios(c,t,(120,90,200),(100,70,180)); busto(c,TIO,P(t,MEDO,m='zig',up=.8-1.5*k,look=(.15*sin(t*30)*(1-k),-.9+1.8*k),pisca=False,tilt=4*sin(t*20)*(1-k)),540,720,2.6+.35*k)
def s09(c,t,d):
    with Cam(c,1.0+.22*ss(0,1.2,t),540,900):
        g=(255,198,134); c.drawColor(C(g)); ln=skia.Paint(AntiAlias=True,Color=C(mix(g,(150,60,110),.35)),Style=skia.Paint.kStroke_Style,StrokeWidth=7,PathEffect=fx(2.5)); [c.drawPath(poly((540+i*150,-200),(540+i*260,2200),close=False),ln) for i in range(-7,8)]; [c.drawPath(poly((-300,y),(1400,y),close=False),ln) for y in range(-100,2200,230)]
        a=back(.28,.5,t); sombra(c,TIO,P(t,es=max(.05,a)*1.4,pup=.22+.1*sin(t*9),look=(0,-.3),m='sorrisao' if t>.62 else 'reta',mw=1+.9*back(.62,.8,t),mo=.75,pisca=False,tilt=6*sin(t*8)*a),540,-120,2.6,k=1,skew=0,a=255,cara=a>.02)
def buraco(c,x,y,rx,t): [flat(c,oval(x,y,(rx-i*24)*(1+.03*sin(t*9+i)),(rx-i*24)*.3),mix(SOMB,(130,60,190),i*.16)) for i in range(4)]
def s10(c,t,d):
    with Cam(c,1.05,540,820,dx=8*sin(t*47) if t>.9 else 0):
        fundo(c,rua(1)); k=ss(.9,3.4,t); u=back(1.3,2.7,t); buraco(c,300,1130,240,t); buraco(c,770,1150,240,t+1)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-200,-300,1300,1150)); boneco(c,TIO,P(t,MEDO,m='grito',mo=.9,aL=(-85+25*sin(t*25),-140),aR=(85+25*sin(t*25+2),-140),palma=2,look=(0,.9 if t<1.2 else -.8),rot=6*sin(t*16)),300,1130+k*850,1.6,); c.restore()
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-200,-600,1300,1165)); c.translate(770,1150+820*(1-u)); c.scale(1.6,1.6); silhueta(c,TIO,P(t,m='sorrisao',mw=1.8,mo=.7,es=1.3,pup=.28,look=(-.7,.2),pisca=False,sq=.1*sin(t*11)*(1-ss(2.7,3.3,t))),a=255,cara=True); c.restore()
        if t>3.05: text(c,'TCHAU!',310,900,100,(255,90,90),rot=-8,sc=back(3.05,3.25,t))
def s11(c,t,d):
    with Cam(c,1.0+.05*t,540,850): fundo(c,rua(5)); multidao(c,t,9,17,SORR,smb=False,walk=False,s0=.75,s1=1.45,y0=810,y1=1230)
    n=int(312*ss(0,1.1,t)); text(c,f'{n}',540,190,250+20*(1-back(1.05,1.3,t)),(255,225,60)); text(c,'TROCADOS',540,345,72)
def s12(c,t,d):
    if t<.82:   # trabalham
        c.drawColor(C((120,200,190))); busto(c,G[4],P(t,SORR,rot=2*sin(t*30)),540,640,2.0); ink(c,poly((-50,1010),(1130,1010),(1130,2000),(-50,2000)),(180,110,70),10); ink(c,shape(520,320,1,1,8,540,960),(70,70,95),10); ink(c,oval(540,950,36),(200,205,220),7)
        for s in(-1,1): ink(c,oval(540+s*300,1040-abs(sin(t*34+s))*60,46),G[4]['skin'],9)
        text(c,'TEC TEC TEC',540,250,100,(255,255,255),rot=-4)
    elif t<1.6: k=t-.82; raios(c,t,(255,130,170),(240,100,150)); busto(c,G[9],P(t,SORR,mw=2.0+.4*back(0,.5,k),mo=.8,es=1.3),540,740,2.6*punch(k))
    else: k=t-1.6; fundo(c,rua(2)); boneco(c,PROF,P(t,SORR,aR=oi(t),palma=1,tilt=9*sin(t*8)),400,1290,1.95); balao(c,'BOM DIA!',735,330,92,sc=back(0,.2,k),ponta=(-90,80))
def s13(c,t,d):
    k=ss(.35,1.7,t)
    with Cam(c,1.15+.25*k,540,640+330*k):
        fundo(c,rua(6,poste=False)); sombra(c,VELHO,P(t),-900,0); y=1000; c.save(); c.translate(540,y); c.concat(skia.Matrix().setAll(1,-.35,0,0,-.6,0,0,0,1)); c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(SOMB),skia.BlendMode.kSrcIn),Alpha=235)); lampada(c,0,0,False,1); c.restore(); c.restore(); lampada(c,540,y,False,1)
        for S,x in((G[21],280),(LIA if 0 else G[12],800)): boneco(c,S,P(t+x,SORR,look=(0,.2)),x,y+30,1.2)
        if t>1.65:
            for x in(280,800): q=back(1.65,1.9,t); ink(c,oval(x+20,1130,95*q,42*q),None,9,3,(255,60,60)); text(c,'?',x+20,1130,90*max(.01,q),(255,60,60),line=(255,255,255))
def s14(c,t,d):
    raios(c,t,(90,190,230),(70,165,215)); busto(c,DAVI,P(t,m='reta',look=(.6*sin(t*2.2),-.6),up=.35,br=(.7,.5),tilt=5*sin(t*4),bochecha=1),540,690,2.35*punch(t))
    q=back(.25,.5,t); c.save(); c.translate(540,1235); c.rotate(-4); c.scale(max(.01,q),max(.01,q)); ink(c,shape(520,170,1,1,7),(255,225,60),12,2); text(c,'DAVI',0,0,130,(230,50,50)); c.restore()
    if t>1.2: text(c,'(sempre tenso)',540,240,66,rot=-2,sc=back(1.2,1.4,t))
def moeda(c,x,y,r,rot): ink(c,oval(x,y,r*max(.15,abs(cos(rot))),r),(255,205,50),8,1); text(c,'$',x,y,r*1.1,(190,120,20),lw=0) if abs(cos(rot))>.6 else None
def s15(c,t,d):
    T=1.3; k=cl((t-T)/.9)
    with Cam(c,1+.25*ss(T,T+.8,t),540+60*k,800+180*k):
        fundo(c,rua(7)); x=250+150*min(t,T)+40*ss(T,T+.3,t); p=P(t,UP,m='feliz',walk=t*1.8,side=1,turn=.5) if t<T else P(t,m='o',mo=.35,look=(.8,.9),es=1.15,br=(.8,.8)); sombra(c,LIA,p,x,950,1.3); boneco(c,LIA,p,x,950,1.3)
        if t<T: moeda(c,x+75,740,24,t*3)
        else: moeda(c,x+75+260*k,740+330*bounce(k),44,t*16*(1-k)); 
        if k>.35: text(c,'PLIM!',760,820,88,(255,225,60),rot=10,sc=back(T+.32,T+.48,t))
    if t<T and t>.1: text(c,'LIA',x*1.0+10,300,100,(255,205,50),rot=-5,sc=back(.1,.3,t))
def s16(c,t,d):
    k=ss(.1,.8,t); m=t>1.35; raios(c,t,(255,150,110) if not m else (110,40,150),(240,120,100) if not m else (80,20,120))
    S=dict(LIA); z=2.1+.3*k+(.5*back(1.35,1.55,t) if m else 0)
    busto(c,S,P(t,MEDO,m='grito',mo=.75,look=(0,1),up=-.6,pisca=False) if m else P(t,m='feliz',look=(.75*k,.6*k),up=.5-1.0*k,br=(.3,.3),sq=-.12*sin(k*pi)),540,520+230*k,z)
    if not m: moeda(c,880,1130,95,t*2.5)
def porta(c,t):
    c.drawColor(C((52,36,96))); [c.drawPath(poly((x,-50),(x,1250),close=False),skia.Paint(AntiAlias=True,Color=C((68,50,120)),Style=skia.Paint.kStroke_Style,StrokeWidth=26,PathEffect=fx(2))) for x in range(0,1150,90)]
    ink(c,poly((-50,1240),(1130,1240),(1130,2000),(-50,2000)),(94,56,80),10); ink(c,poly((250,1250),(262,190),(818,175),(830,1250)),(130,80,60),14,2); fl=t%1.35<.1; c.save(); c.clipPath(poly((300,1245),(310,240),(770,228),(780,1245))); c.drawColor(C((235,235,255) if fl else (24,20,66)))
    if not fl: r=random.Random(3); [c.drawLine(r.uniform(280,800),(r.uniform(0,1200)+t*1900)%1200+100,0,0,skia.Paint(Color=C((0,0,0),0))) for i in range(0)]; [c.drawLine(x,y,x-10,y+46,skia.Paint(AntiAlias=True,Color=C((130,160,230),170),StrokeWidth=5)) for x,y in ((280+(i*97)%520,(i*211+t*1700)%1150+150) for i in range(26))]
    c.restore()
def s17(c,t,d):
    with Cam(c,1+.12*ss(.6,2.6,t),540,650): porta(c,t); boneco(c,LIA,P(t,SORR,mw=1.4+.7*back(1.7,2.1,t),es=1.05+.3*ss(1.7,2,t),tilt=14*ss(.9,1.3,t),look=(0,0),walk=t*1.5 if t<1.0 else None),540,1240,1.55+.18*ss(0,1.0,t))
def s18(c,t,d):
    k=ss(.7,1.6,t); raios(c,t,(70,50,130),(56,38,112)); busto(c,DAVI,P(t,m='feliz' if t<.55 else 'zig',es=1+.35*k,pup=.36-.2*k,br=(.9*k,.4+.6*k),suor=k>.5,treme=k>.5,look=(-.4,.1),pisca=k<.3),560,720,2.35+.35*k)
    if t>1.4: q=back(1.4,1.65,t); balao(c,'?!',850,270,130,sc=max(.01,q),ponta=(-60,70))
def s19(c,t,d):
    with Cam(c,1.0+.02*t,540,850):
        fundo(c,rua(8,True)); x=300+75*t; foco(c,540,1110,470,190); p=P(t,UP,walk=t*2.0,side=1,suor=1,m='zig',look=(-.5 if t>1.6 else .2,-.7),turn=.3,aL=(-30,60+8*sin(t*25)),aR=(40,60+8*sin(t*25))); sombra(c,DAVI,p,x,1050,1.35,k=.7); boneco(c,DAVI,p,x,1050,1.35)
        if t>1.55: [text(c,'TOC',90+i*95,1090-i*30,50+i*7,(255,255,255),rot=-12,sc=back(1.6+i*.38,1.75+i*.38,t)) for i in range(3) if t>1.6+i*.38]
    q=back(.35,.6,t); c.save(); c.translate(540,215); c.scale(max(.01,q),max(.01,q)); ink(c,shape(480,190,1,1,7),(24,20,34),12,1.5,(255,255,255)); text(c,'03:00' if t%.8<.5 else '03 00',0,0,140,(255,60,60),lw=0); c.restore()
def s20(c,t,d):
    raios(c,t,(46,36,110),(38,28,92)); k=back(.45,.8,t); busto(c,DAVI,P(t,m='reta' if t<.9 else 'zig',orelha=1+1.9*k,look=(-.95 if t>.8 else 0,0),es=1.1,pup=.24,br=(.8,.8),suor=1,pisca=False,tilt=-7*k),540,720,2.35*punch(t))
    for i in range(4):
        a=1.0+i*.36
        if t>a: text(c,'TOC',150 if i%2==0 else 930,330+i*70,70+i*18,(255,225,60),rot=-14 if i%2==0 else 14,sc=back(a,a+.14,t))
def chao(c,t,S,p,davi,z=1.0,zy=950,x=540,cara=True,skew=.12,seed=8):
    with Cam(c,z,540,zy): fundo(c,rua(seed,True)); foco(c,540,1040,500,330); sombra(c,S,p,x,900,1.35,k=.92,skew=skew,cara=cara); boneco(c,DAVI,davi,x,900,1.35)
DM=dict(UP,suor=1,m='zig',treme=1,es=1.15)
def s21(c,t,d): chao(c,t,DAVI,P(t,sq=.05*sin(t*14) if t>1.2 else 0,rot=3*sin(t*14) if t>1.2 else 0),P(t,DM),1+.1*t,900+50*t,cara=False)
def s22(c,t,d):
    k=ss(0,.35,t); S=LIA; q=back(.1,.4,t); chao(c,t,S,P(t,m='fala',mo=.15+.95*lab(t),es=max(.05,q)*1.15,pup=.34,look=(.2*sin(t*2),-.5),tilt=8*sin(t*2.2),pisca=t>.8,sq=.2*sin(k*pi*2)*(1-k),aL=(-70,-60+25*sin(t*7)) if t>1.7 else None,aR=(70,-60+25*sin(t*7+1)) if t>1.7 else None,palma=2 if t>1.7 else 0),P(t,DM),1.32,1010,cara=q>.02)
def s23(c,t,d): raios(c,t,(60,90,190),(48,74,170)); busto(c,DAVI,P(t,m='choro',mw=1.35,mo=.75+.25*sin(t*18),es=1.15,pup=.42,look=(0,-.7),up=.3,br=(1.2,.8),lagrima=1,tilt=4*sin(t*15),hy=5*sin(t*30)),540,720,2.4*punch(t))
def s24(c,t,d):
    if .55<t<1.55: # o livro de regras
        k=t-.55; raios(c,t,(200,60,70),(175,45,65)); c.save(); c.translate(540,700); c.rotate(-5+3*sin(t*4)); q=1.0*punch(k); c.scale(q,q); ink(c,shape(700,880,1,1,12),(120,60,40),14,2); ink(c,shape(620,800,1,1,12),(255,244,215),8,2); text(c,'A REGRA',0,-290,110,(200,40,50),lw=0); [text(c,s,0,y,96,INK,lw=0) for s,y in(('NÃO',-110),('OLHE',20),('PRO CHÃO!',150))]; text(c,'(sério)',0,290,60,(120,100,100),lw=0); c.restore()
    else: raios(c,t,(50,40,120),(40,30,100)); busto(c,DAVI,P(t,m='zig',es=1.1,eo=1 if t<1.8 else .06 if t<2.55 else 1,pisca=False,br=(1,.5),suor=1,treme=1,hy=6*sin(t*40),aL=(20,-40+8*sin(t*40)),aR=(-20,-40+8*sin(t*40)),frente=0),540,720,2.45*punch(t if t<1 else t-1.55))
def s25(c,t,d): k=ss(.2,.75,t); raios(c,t,(255,90,90) if k>.95 else (60,40,120),(225,60,80) if k>.95 else (48,30,104),v=40); busto(c,DAVI,P(t,m='zig' if k<.95 else 'grito',mo=.7,up=.9-1.6*k,look=(0,-.95+1.95*k),es=1.2+.35*k,pup=.22-.06*k,br=(1,1),suor=1,pisca=False,treme=1),540,720,2.4+.9*back(.72,.95,t))
def s26(c,t,d):
    a=back(.15,.4,t); chao(c,t,DAVI,P(t,es=max(.05,a)*1.3,pup=.3,look=(.7*sin((t-1)*11) if 1<t<2.2 else 0,-.4),m='o',mo=.3,tilt=13*sin((t-1)*11) if 1<t<2.2 else 0,pisca=t>.6,br=None),P(t,MEDO,look=(0,1),up=-.7,m='grito',mo=.6),1.16,960)
    for i in range(3):
        a0=1.05+i*.33
        if a0<t: text(c,'NÃO!',(200,880,200)[i],(1000,1090,1200)[i],115,(255,225,60),rot=(-10,10,-6)[i]+3*sin(t*12),sc=back(a0,a0+.15,t))
def s27(c,t,d):
    k=back(.15,.95,t); a=(105*k+10,140-260*k); vira=ss(1.9,2.4,t); chao(c,t,DAVI,P(t,es=1.35,pup=.24,look=(.9*k,-.6*k),m='grito' if t>1.0 else 'o',mo=.55,aR=a,dedo=1 if t>.3 else 0,cot=0,pisca=False,treme=1),P(t,MEDO,look=(0,1-1.0*vira),up=-.7*(1-vira),m='zig'),1.16,960-90*vira)
    if t>1.2: q=back(1.2,1.4,t); c.save(); c.translate(870,520+22*sin(t*14)); c.scale(max(.01,q),max(.01,q)); ink(c,poly((0,-170),(110,-40),(48,-40),(48,130),(-48,130),(-48,-40),(-110,-40)),(255,70,70),12,2); c.restore(); text(c,'ATRÁS!',835,760,120,(255,70,70),rot=-6+3*sin(t*20),sc=q)
def fila(c,t,ord_=None,x=None,passo=0,sorr=SORR):
    r=random.Random(9)
    for j,(y,s,n) in enumerate(((800,.72,8),(880,.95,6),(985,1.22,5))):
        for i in range(n):
            xx=-20+1120*(i+.5)/n+(j%2)*30; S=[LIA,POLICIA,TIO,PROF,VELHO][(i+3)%5] if j==2 else G[(i*5+j*11)%40]; boneco(c,S,P(t+i*.7+j,sorr,tilt=6*sin(i*3+j)),xx,y+passo*(j+1)*26,s*(1+passo*.06))
def s28(c,t,d):
    k=ss(.3,.75,t); z=1.25-.22*back(.55,1.0,t)
    with Cam(c,z,540,850): fundo(c,rua(9,True)); foco(c,540,900,600,130); fila(c,t); y=1360
    c.save(); c.translate(0,0)
    if k<.5: boneco(c,DAVI,P(t,MEDO,look=(.9,0),turn=k*2),540,1390,1.7*max(.12,1-2*k),1)
    else: # de costas
        c.save(); c.translate(540,1390); w=max(.12,2*k-1); c.scale(1.7*w,1.7); S=dict(DAVI,extra=()); silh=P(t,rot=2.5*sin(t*45)*(1-ss(1,2,t)*.6)); hx,hyy=corpo(c,S,silh,True); ink(c,shape(S['hw']*1.12,S['hh']*.92,1.05,.8,2.2,hx,hyy-14),S['hc'],9,6); c.restore()
    c.restore()
def s29(c,t,d): raios(c,t,(60,20,90),(44,12,70),v=30); busto(c,LIA,P(t,SORR,mw=2.0,mo=.85,es=1.35,pup=.14,tilt=12*ss(0,.7,t)),540,740,2.5+.9*t)
def s30(c,t,d):
    with Cam(c,1.9,300+480*ss(0,1.8,t),1010): fundo(c,rua(9,True)); foco(c,540,985,640,150); fila(c,t)
    for i,x in enumerate((250,540,830)):
        if t>.65+i*.22: text(c,'X',x,1190,190,(255,60,60),sc=back(.65+i*.22,.8+i*.22,t))
def s31(c,t,d):
    z=2.0-1.12*ss(0,1.5,t)
    with Cam(c,z,540,880,rot=-6+7*ss(0,2,t)):
        g=(72,64,150); c.drawColor(C(g)); ln=skia.Paint(AntiAlias=True,Color=C(mix(g,(30,18,80),.5)),Style=skia.Paint.kStroke_Style,StrokeWidth=6,PathEffect=fx(2)); [c.drawPath(oval(540,880,q,q*.72),ln) for q in range(150,1700,120)]; foco(c,540,890,420,300)
        L=[]
        for R,n,o in((430,11,0),(620,16,.2)):
            for i in range(n): a=2*pi*(i+o)/n; L.append((880+R*.78*sin(a),540+R*cos(a),i+n,a))
        L.append((840,540,-1,0)); L.sort(key=lambda q:q[0])
        sombra(c,DAVI,P(t,es=1.2,pup=.3,m='o',mo=.3,look=(.8*sin(t*5),0)),540,840,.62,k=.95,skew=.25,cara=True)
        for y,x,i,a in L:
            if i<0: boneco(c,DAVI,P(t,MEDO,look=(sin(t*9),0)),x,y,.62)
            else: boneco(c,([LIA,POLICIA,TIO,PROF,VELHO,MENINO,MENINA,MOCA]+G)[i],P(t+i,SORR,turn=-cos(a)*.8,look=(-cos(a),-sin(a)*.6)),x,y,.5)
def s32(c,t,d):
    k=ss(.55,1.5,t); j=t>1.55
    with Cam(c,1+.1*k,540,850,dx=14*sin(t*75) if j else 0,dy=10*sin(t*60) if j else 0):
        fundo(c,rua(9,True)); foco(c,540,960,640,170); fila(c,t,passo=k*1.4)
        boneco(c,DAVI,P(t,MEDO,m='grito',mo=.5+.5*k,pernas=1 if t>.9 else 0,aL=(-75,-120+30*sin(t*30)),aR=(75,-120+30*sin(t*30+2)),palma=2,look=(-.8 if t<.5 else 0,0),es=1.4),540,1330,1.75)
def final(c,t,d):
    c.drawColor(C((14,8,26))); a=back(.35,.6,t)*(1-ss(3.75,3.95,t)); S=DAVI
    if a>.02: c.save(); c.translate(540,470); c.scale(2.0,2.0); rosto(c,S,P(t,es=max(.05,a)*1.25,pup=.3,look=(.8*sin(t*2.4),.5),m='o' if t<1.9 else 'sorrisao',mo=.35 if t<1.9 else .6,mw=1.3,pisca=t>1),True); c.restore()
    if t>.9: text(c,'EPISÓDIO 2',540,960,215,(255,225,60),rot=-3,sc=back(.9,1.15,t))
    if t>1.3: text(c,'O ÚLTIMO COM SOMBRA',540,1130,92,(255,80,80),sc=back(1.3,1.5,t))
    if t>1.9: text(c,'Você olharia pra baixo?',540,1290,74,(255,255,255),sc=back(1.9,2.1,t))
PL=[s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20,s21,s22,s23,s24,s25,s26,s27,s28,s29,s30,s31,s32,final]
CUTS=[0,3.66,4.74,6.0,7.22,10.66,14.75,17.78,19.4,20.87,24.75,28.9,31.38,34.95,37.54,40.1,42.28,45.0,48.25,51.55,54.1,57.0,60.6,63.45,66.4,67.64,70.14,73.59,75.99,76.9,78.83,81.38,83.3,87.4]

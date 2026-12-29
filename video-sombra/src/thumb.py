"""thumb.py saida.png: capa 1080x1920; o essencial fica no miolo 3:4, que o perfil não corta."""
import sys,toon,planos
from toon import *
from planos import P,MEDO
toon.SEED=5; sf=skia.Surface(W,H); c=sf.getCanvas()
raios(c,.4,(255,70,90),(225,40,85),x=540,y=800,n=16)
hz=1050; flat(c,poly((-20,hz),(1100,hz),(1100,1940),(-20,1940)),(255,214,90)); ink(c,poly((-40,hz),(1120,hz),close=False),None,12,2)
S=DAVI; y=1110; t=.9; Y=1425
# sombra gigante: pernas finas saindo dos pés do Davi, cabeção com cabelo espetado e mãos abertas
for s in(-1,1):
    flat(c,poly((540+s*20,y-10),(540+s*62,y-10),(540+s*150,Y-150),(540+s*20,Y-150)),SOMB)
    for w,p in((58,curve((540+s*250,Y),(540+s*430,Y+40),(540+s*425,Y-130))),*((30,curve((540+s*425,Y-130),(540+s*425+90*cos(a),Y-130+90*sin(a)))) for a in(-2.5,-1.9,-1.25,-.6))): c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(SOMB),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
flat(c,shape(640,480,1,.92,2.5,540,Y),SOMB)
flat(c,poly((300,Y+150),(290,Y+330),(400,Y+240),(480,Y+350),(560,Y+240),(660,Y+340),(700,Y+235),(810,Y+310),(780,Y+130)),SOMB)
c.save(); c.translate(540,Y-10); c.scale(2.35,2.35); rosto(c,dict(S,sep=47),P(t,es=1.15,pup=.33,look=(0,-.8),m='sorrisao',mw=2.8,mo=.5,pisca=False),True); c.restore()
boneco(c,S,P(t,MEDO,suor=0,m='grito',mo=.8,es=1.4,pup=.18,look=(0,1),up=-.05,pisca=False,aL=(-105,-85),aR=(105,-85),palma=2),540,y,1.07)
for sx,sy,r in((345,640,-35),(320,730,-60),(735,640,35),(760,730,60)): # gotas de susto
    c.save(); c.translate(sx,sy); c.rotate(r); p=skia.Path(); p.moveTo(0,-34); p.quadTo(26,10,0,16); p.quadTo(-26,10,0,-34); ink(c,p,(130,215,255),8,.5); c.restore()
text(c,'NÃO OLHE',540,372,176,(255,225,60),rot=-3,lw=.2); text(c,'PRA BAIXO!',540,528,142,(255,255,255),rot=-3,lw=.22)
c.save(); c.translate(880,930); c.rotate(9); ink(c,shape(240,125,1,1,6),(255,225,60),11,2); text(c,'EP. 1',0,0,92,INK,lw=0); c.restore()
sf.makeImageSnapshot().save(sys.argv[1],skia.kPNG)

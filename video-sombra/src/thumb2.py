"""thumb2.py saida.png: capa do episódio 2, 1080x1920; o essencial fica no miolo 3:4."""
import sys,toon
from toon import *
from planos import P,MEDO,SORR
toon.SEED=5; sf=skia.Surface(W,H); c=sf.getCanvas()
raios(c,.4,(40,190,215),(24,150,190),x=540,y=800,n=16); t=.9
flat(c,poly((-20,1130),(1100,1130),(1100,1940),(-20,1940)),(255,214,90)); ink(c,poly((-40,1130),(1120,1130),close=False),None,12,2)
for S,x,y,s in((TIO,150,1190,1.25),(PROF,930,1190,1.2),(POLICIA,300,1230,1.4),(LIA,790,1230,1.45)): boneco(c,S,P(t+x,SORR,mw=2,mo=.85,es=1.3,pup=.17,pisca=False,look=((540-x)/500,.3),aL=(-70,-60),aR=(70,-60),palma=2),x,y,s)
sombra(c,DAVI,P(t,MEDO,m='grito',mo=.8,es=1.5,pup=.25,look=(0,0),pisca=False,aL=(-118,30),aR=(118,30),palma=2),540,1330,1.7,k=.66,skew=0,cara=True)
boneco(c,DAVI,P(t,MEDO,suor=0,m='grito',mo=1,es=1.45,pup=.17,look=(0,.1),pisca=False,aL=(-118,30),aR=(118,30),palma=2),540,1330,1.75)
text(c,'ELES QUEREM',540,345,150,(255,255,255),rot=-3,lw=.22); text(c,'MINHA SOMBRA!',540,500,158,(255,225,60),rot=-3,lw=.2)
c.save(); c.translate(905,1390); c.rotate(9); ink(c,shape(240,125,1,1,6),(255,70,90),11,2); text(c,'EP. 2',0,0,92,(255,255,255),lw=.14); c.restore()
sf.makeImageSnapshot().save(sys.argv[1],skia.kPNG)

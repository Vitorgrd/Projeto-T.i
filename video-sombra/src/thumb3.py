"""thumb3.py saida.png: capa do episódio 3, 1080x1920; o essencial fica no miolo 3:4."""
import sys,toon
from toon import *
from planos import P,MEDO
from planos3 import dividido
toon.SEED=5; sf=skia.Surface(W,H); c=sf.getCanvas(); t=.9; dividido(c,.4)
for x,sg in((235,1),(845,-1)): c.save(); c.translate(x,1420); c.scale(2.05*sg,2.05); corpo(c,DAVI,P(t,m='grito',mo=.8,es=1.4,pup=.22,look=(.9,0),br=(-1.1,.2),aR=(58,-52),aL=(-50,60),dedo=1,cot=6,rot=4,pisca=False)); c.restore()
boneco(c,LIA,P(t,MEDO,suor=0,m='zig',es=1.35,pup=.2,look=(0,-.1),pisca=False,aL=(-52,-70),aR=(52,-70),palma=2),540,1640,1.5)
text(c,'QUAL É O',545,322,135,(255,255,255),rot=-3,lw=.22); text(c,'FALSO?',540,515,215,(255,225,60),rot=-3,lw=.2)
c.save(); c.translate(905,1560); c.rotate(9); ink(c,shape(240,125,1,1,6),(255,225,60),11,2); text(c,'EP. 3',0,0,92,INK,lw=0); c.restore()
sf.makeImageSnapshot().save(sys.argv[1],skia.kPNG)

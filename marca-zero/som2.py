"""Trilha e efeitos do episodio 2."""
from som import *
import json
def montar(TL,fala,total,saida):
    mus,fx,vz=Faixa(total),Faixa(total),Faixa(total);I=lambda n:TL[n][0];F=lambda n:sum(TL[n]);fim=F('C6')
    bip=lambda f,d=.09:np.sin(2*np.pi*f*tt(d))*env(d,.004,d*.6)
    def tiro(t,p=0):fx.add(sibilo(.22)*1.2+tambor(130,.22)*.9,t,.95,p);fx.add(varre(.25,400,1500)*env(.25,.01,.1),t,.10,p)
    def explode(t,g=1.,p=0):
        fx.add(impacto(1.6),t,.62*g,p);fx.add(bp(ruido(.9),700,6000)*exp(.9,5),t,.75*g,p);fx.add(passo(True)*1.2,t+.02,.9*g,-p)
        for k in range(5):fx.add(bp(ruido(.05),2500,7000)*exp(.05,60),t+.12+rg.uniform(0,.7),.35*g,rg.uniform(-.6,.6))
    def queda(t,p=0):fx.add(verb(lamp(),SALA,.4),t,.9,p);fx.add(passo(True),t+.28,.5,p)
    # ambiente
    d=fim;h=np.stack([lp(ruido(d),130),lp(ruido(d),130)],1)*2+.10*np.sin(2*np.pi*49*tt(d))[:,None];fx.add(h*env(d,.05,.01)[:,None],0,.20)
    def alarme(a,b,g):
        d=b-a;t=tt(d);al=np.tanh(2*np.sin(2*np.pi*np.cumsum(np.where((t*1.19)%1<.5,466,349))/SR))*env(d,.02,.5);fx.add(verb(lp(al,1500),SALA,.6)[:len(al)],a,g)
    alarme(0,I('A5')+2.2,.045);alarme(I('C4')+1.8,F('C5'),.022)
    d=I('A5')-.2;t=tt(d)
    for f,p in((91,-.4),(103,.4),(118,0)):fx.add(lp((((t*f*(1+.02*np.sin(t*2+f)))%1)*2-1),700)*(1+.4*np.sin(t*31))*env(d,.05,.3),0,.09,p)
    # luta
    tiro(.10);explode(.38,1.1);queda(1.13);q=I('A2');tiro(q+.82,-.4);tiro(q+.83,.4);explode(q+1.05,1.,-.4);explode(q+1.06,1.,.4);queda(q+1.9,-.4);queda(q+1.95,.4)
    q=I('A3');d=TL['A3'][1];fx.add(bp(ruido(d),200,1400)*(tt(d)/d)*env(d,.3,.3),q,.22)
    q=I('A4');tiro(q+.75);explode(q+.95,.6);t0=1.5;al=[2*np.pi*f for f in(.42,.68,.95,1.35,1.7,2.1)]
    d=4.1;t=tt(d);an=2.2*t**1.55;fx.add(bp(ruido(d),250,1800)*(.35+.65*np.sin(an)**2)*env(d,.4,.3)*(.4+.6*t/d),q+t0,.65)
    for i,a in enumerate(al):x=q+t0+(a/2.2)**(1/1.55);explode(x,.75,.6*np.cos(a-1.4));queda(x+.85,.5*(-1)**i)
    q=I('A5');fx.add(sibilo(2.5),q+.1,.25);
    for k in range(5):fx.add(bp(ruido(.45),500,2600)*env(.45,.15,.2),q+.5+k*.6,.13,.3*(-1)**k)
    for x in(.5,2.6):fx.add(bp(ruido(.3),2500,7000)*exp(.3,12),q+x,.35,-.5 if x<1 else .5)
    for k in range(14):fx.add(verb(passo(True),SALA,.3),I('B1')+.1+k*.4,.38,.25*(-1)**k) if .1+k*.4<TL['B1'][1] else None
    # 101
    q=I('B3');fx.add(verb(lamp(),SALA,.5),q+.7,.8,.3);fx.add(bip(2200,.05),q+.86,.10)
    for k in range(3):fx.add(bp(ruido(.38),900,3800)*env(.38,.12,.15),q+2.2+k*.5,.22,-.2)
    q=I('B4')
    for k in range(2):fx.add(bp(ruido(.32),900,3800)*env(.32,.1,.12),q+.95+k*.35,.26)
    fx.add(impacto(3.2),q+1.45,.85);fx.add(verb(passo(True),GRANDE,.6),I('C1')+1.2,.9);fx.add(tambor(60,.6),I('C1')+1.2,.6);fx.add(bp(ruido(.12),300,2000)*exp(.12,30),I('C2')+2.85,.6)
    q=I('C3')
    for i,f in enumerate((880,1320,1760)):fx.add(bip(f),q+.35+i*.07,.13)
    d=TL['C3'][1]-.6;t=tt(d);fx.add(verb((np.sin(2*np.pi*60*t)+.6*np.sin(2*np.pi*120*t)+.3*bp(ruido(d),1500,5000)*(np.sin(t*47)>.6))*env(d,.3,.2),GRANDE,.3),q+.6,.11);fx.add(impacto(2.5),q+.7,.55)
    q=I('C4')
    for x in(1.0,1.12,1.35,1.55):fx.add(bp(ruido(.08),1500,7000)*exp(.08,40)+bip(180,.08)*.6,q+x,.5)
    fx.add(varre(.9,700,70,.5)*env(.9,.01,.4),q+1.75,.35);fx.add(impacto(3.),q+1.75,.8);fx.add(bp(ruido(.15),300,2500)*exp(.15,25),q+2.12,.8)
    d=TL['C5'][1];t=tt(d);fx.add(np.tanh(2*np.sin(2*np.pi*np.cumsum(60+50*t/d+6*np.sin(t*31))/SR))*env(d,.3,.1),I('C5'),.10);fx.add(sibilo(.3),I('C5')+3.1,.4)
    q=I('C6')
    for i in range(7):fx.add(verb(sibilo(1.1)*.8+0*tt(1.1),SALA,.3),q+.1+i*.10,.32,.5*(-1)**i);fx.add(verb(lamp(),SALA,.5),q+.15+i*.11,.5,.5*(-1)**i)
    fx.add(varre(.5,120,680,.6)*env(.5,.02,.3)+bip(1400,.5)*.3,q+1.95,.42);fx.add(impacto(3.5),q+1.95,1.)
    for k in range(5):
        for j in range(4):fx.add(verb(passo(True),SALA,.4),q+2.75+k*.5+j*.018,.45+.08*k,rg.uniform(-.7,.7))
    # musica
    def tema(t0,seq,b,g,oit=0):
        t=t0
        for m,k in seq:
            if m:mus.add(verb(corda(m+oit,2.6),GRANDE,.45),t,g,rg.uniform(-.3,.3))
            t+=k*b
    b=60/138.;t=.40;n=0;fl=I('A5')+.1;ost=[38,38,41,38,39,38,45,44];ca,cb=I('A2')+2.3,I('A2')+4.9
    while t<fl:
        k=n%8;pausa=ca<t<cb;g=.4 if pausa else 1.
        mus.add(lp(np.tanh(3*np.sin(2*np.pi*nota(ost[k])*tt(b/2)))*env(b/2,.004,.08),900),t,.22*g)
        if k in(0,3,6) and not pausa:mus.add(tambor(58,.7),t,.72)
        if k in(2,5,7) and not pausa:mus.add(tambor(96,.4),t,.36,.4*(-1)**n)
        mus.add(tique(),t,.20,-.3)
        if n%16==0 and not pausa:mus.add(verb(metais([(38,45,50),(39,46,51),(41,48,53),(39,46,51)][(n//16)%4],1.5),SALA,.4),t,.5)
        t+=b/2;n+=1
    mus.add(impacto(4.),fl,.5);d=I('B3')-fl;mus.add(pad((26,33,38),d+.6,480,1.5),fl+.4,.5);tema(I('B1')+.3,[(50,1.5),(57,.5),(56,1),(53,1),(50,3)],.72,.32)
    d=I('B4')+1.45-I('B3');mus.add(pad((26,27),d+.1,300),I('B3'),.75);mus.add(subida(2.4),I('B4')+1.45-2.42,.5);t=I('B3')+.4
    while t<I('B4')+1.1:mus.add(tambor(45,.6),t,.45);mus.add(tambor(43,.6),t+.27,.30);t+=1.2
    d=I('C3')+.5-I('B4')-1.6;mus.add(pad((26,38,41,45),d,650,1.2),I('B4')+1.6,.55);mus.add(pad((62,65,69),d-3,1300,3.),I('B4')+3.5,.18);tema(I('B5')+.3,[(62,1),(65,1),(69,1),(68,2),(65,1),(62,3)],.85,.34);tema(I('C1')+.6,[(50,1.5),(57,.5),(60,1),(58,1),(57,3)],.85,.30);tema(I('C2')+2.9,[(62,.7),(66,.7),(69,.7),(74,2)],.8,.36)
    d=I('C4')+1.7-I('C3')-.5;mus.add(pad((26,27,33),d,420,.4),I('C3')+.5,.75);mus.add(verb(metais((26,33,38),2.2),GRANDE,.5),I('C3')+.7,.55);mus.add(subida(2.2),I('C4')+1.75-2.22,.5)
    b=60/126.;t=I('C4')+1.75;n=0;f2=I('C6')+1.95
    while t<f2-.4:
        k=n%16;p=(t-I('C4')-1.75)/(f2-I('C4')-1.75)
        if k in(0,3,6,10,12):mus.add(tambor(56,.7),t,.35+.4*p)
        mus.add(tique(),t,.10+.15*p);mus.add(lp(np.tanh(3*np.sin(2*np.pi*nota([38,38,39,38][k//4]+(12 if k%4==3 else 0))*tt(b/4)))*env(b/4,.004,.05),700+900*p),t,.12+.10*p)
        if k==0:mus.add(verb(metais([(38,45,50),(39,46,51)][(n//16)%2],1.7),SALA,.4),t,.2+.35*p)
        t+=b/4;n+=1
    d=fim-f2;mus.add(verb(metais((26,33,38,39),d),GRANDE,.4),f2,.8)
    for k in range(int(d/.5)):mus.add(tambor(48,.8,1.2),f2+.8+k*.5,.6+.08*k);mus.add(tambor(80,.4),f2+1.05+k*.5,.3)
    mus.add(subida(d),f2,.6);co=int((fim+.02)*SR);mus.x[co:]=0;fx.x[co:]=0
    fx.add(verb(impacto(3.5),GRANDE,.5),fim+.35,.95);mus.add(pad((26,33,38,41),total-fim+.2,600,.5),fim+.35,.6);mus.add(verb(corda(50,3)+corda(57,3)*.7,GRANDE,.5),fim+.9,.4);mus.add(verb(corda(51,3),GRANDE,.5),fim+2.1,.45)
    misturar(mus,fx,vz,fala,total,saida,.74)

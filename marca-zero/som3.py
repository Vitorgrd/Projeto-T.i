"""Trilha e efeitos do episodio 3."""
from som import *
def montar(TL,fala,total,saida):
    from montagem3 import TA
    mus,fx,vz=Faixa(total),Faixa(total),Faixa(total);I=lambda n:TL[n][0];F=lambda n:sum(TL[n]);L=lambda n:TL[n][1];fim=F('C8')
    bip=lambda f,d=.09:np.sin(2*np.pi*f*tt(d))*env(d,.004,d*.6)
    def tiro(t,p=0):fx.add(sibilo(.22)*1.2+tambor(130,.22)*.9,t,.95,p);fx.add(varre(.25,400,1500)*env(.25,.01,.1),t,.10,p)
    def lentes(t,sobe=1):fx.add((varre(.5,120,680,.6) if sobe else varre(.6,680,70,.6))*env(.5 if sobe else .6,.02,.3),t,.34)
    # ambientes
    d=I('A3');h=np.stack([lp(ruido(d),130),lp(ruido(d),130)],1)*2+.10*np.sin(2*np.pi*49*tt(d))[:,None];fx.add(h*env(d,.05,.1)[:,None],0,.20)
    d=fim-I('A3');fx.add(vento(d)*env(d,.3,.02)[:,None],I('A3'),.34)
    # A1-A2
    d=2.9;t=tt(d);fx.add(np.tanh(2*np.sin(2*np.pi*np.cumsum(62+45*t/d+7*np.sin(t*31))/SR))*env(d,.1,.05),0,.10);tiro(2.95,.2);fx.add(bp(ruido(.7),700,6000)*exp(.7,6),3.05,.6,-.5);fx.add(verb(lamp(),SALA,.4),3.08,.7,-.5)
    def tropel(a,b,g,met=False,ate=1.):
        t=a
        while t<b:
            for j in range(4):fx.add(verb(passo(met),SALA,.2) if met else passo(),t+rg.uniform(0,.10),g*rg.uniform(.6,1.),rg.uniform(-.8,.8))
            t+=.17
    tropel(I('A2'),F('A2'),.32,True);tropel(I('A3'),I('A5')+1.5,.42);d=I('A5')+1.5-I('A3');fx.add(areia(d)*0+lp(ruido(d),170)*env(d,.6,.5),I('A3'),.75)
    q=I('A5');tiro(q+.62,-.3);fx.add(bp(ruido(.12),300,2500)*exp(.12,28),q+.80,.9);fx.add(impacto(1.2),q+1.42,.5);fx.add(areia(1.5),q+1.42,.8);fx.add(passo(),q+1.40,1.)
    # B1: parada
    q=I('B1');tropel(q,q+1.95,.46);d=1.95;fx.add(lp(ruido(d),180)*(.4+.6*tt(d)/d)*env(d,.05,.02),q,1.);lentes(q+1.98,0);fx.add(impacto(3.),q+1.98,.8);fx.add(areia(2.2),q+2.0,.45)
    q=I('B3')
    for i,f in enumerate((880,1320,1760)):fx.add(bip(f),q+2.35+i*.07,.13)
    for i in range(6):fx.add(verb(bip(1100*2**(i/12*2),.12),GRANDE,.35),q+5.0+i*.28,.14,.6*(-1)**i)
    d=L('B3')-2.4;t=tt(d);fx.add((np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*240*t))*env(d,.3,.3),q+2.4,.035)
    fx.add(bp(ruido(.12),300,2000)*exp(.12,30),I('B4')+3.75,.5)
    # C1-C4
    q=I('C1');d=L('C1')-.4;t=tt(d);fx.add(impacto(3.5),q+.45,1.);fx.add(verb((np.sin(2*np.pi*48*t)+.6*np.sin(2*np.pi*96*t)+.25*bp(ruido(d),1500,5000)*(np.sin(t*47)>.6))*env(d,.3,.3),GRANDE,.3),q+.4,.15);lentes(q+5.35)
    q=I('C2')
    for x in(3.3,3.9,4.4,4.85):fx.add(bp(ruido(.08),1500,7000)*exp(.08,40)+bip(180,.08)*.6,q+x,.45)
    d=2.2;t=tt(d);fx.add(np.tanh(2*np.sin(2*np.pi*np.cumsum(60+80*t/d+9*np.sin(t*37))/SR))*env(d,.4,.02),q+TA-d,.11);fx.add(impacto(3.),q+TA,.95);lentes(q+TA);fx.add(verb(bip(880,.6)+bip(1320,.6),GRANDE,.5),q+TA,.12)
    for k in range(6):fx.add(passo(),I('C3')+.4+k*.62,.5,.7*(-1)**k)
    q=I('C4');tiro(q+1.15);fx.add(impacto(1.4),q+1.2,.6);fx.add(areia(1.2),q+1.2,.5);d=L('C4')-1.9;fx.add(lp(ruido(d),95)*(tt(d)/d)**1.4*env(d,.2,.02),q+1.9,3.2);fx.add(rugido(1.6,40)*env(1.6,.8,.1),q+L('C4')-1.6,.18)
    q=I('C5');fx.add(impacto(3.5),q+.42,1.25);fx.add(rugido(2.5,52),q+.5,.55,-.2);fx.add(areia(2.6),q+.42,1.2,-.5);fx.add(impacto(2.),q+2.25,.8);fx.add(areia(1.6),q+2.25,1.,.5)
    for k in range(9):fx.add(verb(passo(True),SALA,.2),q+.7+k*.27,.40,rg.uniform(-.8,.8))
    for p,g in(('C6',1.),('C7',.75),('C8',.55)):
        d=L(p);fx.add((lp(ruido(d),220)*1.3+bp(ruido(d),700,3000)*.14*(1+.5*np.sin(tt(d)*5.2)))*env(d,.05,.05),I(p),.55*g)
    fx.add(rugido(1.5,50),I('C6')+.1,.34);fx.add(rugido(1.8,46),I('C7')+4.6,.20)
    q=I('C8')
    for x in(3.55,3.95,4.36):fx.add(bp(ruido(.08),1500,7000)*exp(.08,40)+bip(180,.08)*.6,q+x,.5)
    lentes(q+4.45);fx.add(impacto(1.2),q+4.45,1.1)
    # musica
    def tema(t0,seq,b,g,oit=0):
        t=t0
        for n,k in seq:
            if n:mus.add(verb(corda(n+oit,2.6),GRANDE,.45),t,g,rg.uniform(-.3,.3))
            t+=k*b
    def motor(t,f,bpm,ost,ac,g=1.,cala=()):
        b=60/bpm;n=0
        while t<f:
            k=n%8;h=.45 if any(a<t<e for a,e in cala) else 1.
            mus.add(lp(np.tanh(3*np.sin(2*np.pi*nota(ost[k])*tt(b/2)))*env(b/2,.004,.08),900),t,.22*g*h)
            if k in(0,3,6) and h==1:mus.add(tambor(58,.7),t,.72*g)
            if k in(2,5,7) and h==1:mus.add(tambor(96,.4),t,.36*g,.4*(-1)**n)
            mus.add(tique(),t,.20*g,-.3)
            if n%16==0:mus.add(verb(metais(ac[(n//16)%len(ac)],1.6),SALA,.4),t,.5*g*h)
            t+=b/2;n+=1
    d=2.9;mus.add(pad((26,27,33),d+.2,420,.3),0,.7);mus.add(subida(2.6),.35,.55);t=.2
    while t<2.7:mus.add(tambor(45,.6),t,.5);mus.add(tambor(43,.6),t+.24,.33);t+=.86
    motor(3.05,I('B1')+1.9,144,[38,38,41,38,39,38,45,44],[(38,45,50),(39,46,51),(41,48,53),(39,46,51)],1.)
    mus.add(subida(1.9),I('B1')+.05,.5)
    a=I('B1')+2.4;d=I('B3')+2.4-a;mus.add(pad((26,33,38),d,480,1.2),a,.5);tema(I('B2')+.6,[(50,1.5),(57,.5),(56,1),(53,1),(50,3)],.75,.30)
    q=I('B3');mus.add(verb(metais((26,33,39),2.4),GRANDE,.5),q+2.4,.5);d=I('C1')-q-2.4;mus.add(pad((26,38,41,45),d+.5,650,1.),q+2.4,.55);mus.add(pad((62,65,69),d-2.,1300,2.),q+4.4,.18);tema(q+4.9,[(62,1),(65,1),(69,1),(68,2),(65,1),(62,2)],.8,.32);tema(I('B4')+3.2,[(62,.9),(66,.9),(69,.9),(74,2.5)],.85,.34)
    q=I('C1');d=I('C2')+TA-q;mus.add(pad((26,27,33),d,430,.4),q,.72);mus.add(verb(metais((26,33,38),2.6),GRANDE,.5),q+.45,.7);mus.add(verb(metais((27,34,39),2.2),GRANDE,.5),q+5.35,.5);t=I('C2')
    while t<I('C2')+TA-.5:mus.add(tambor(45,.6),t,.5);mus.add(tambor(43,.6),t+.26,.33);t+=1.0
    mus.add(subida(2.4),I('C2')+TA-2.42,.6);a=I('C2')+TA;mus.add(verb(metais((38,45,50,54),3.),GRANDE,.5),a,.75);tema(a+.3,[(62,.5),(66,.5),(69,.5),(74,2.)],.7,.42)
    motor(I('C3')+.05,I('C4')+1.1,126,[38,38,45,38,42,38,45,47],[(38,45,50),(43,50,54)],.62);q=I('C4')+1.2;d=I('C5')+.42-q;mus.add(pad((26,33),d,300,.5),q,.6);mus.add(subida(2.4),I('C5')+.42-2.42,.8)
    q=I('C5')+.44;b=60/138;mus.add(verb(metais((26,38,45,50),3.),GRANDE,.5),q,.95);e=I('C8')+.2;ac=[(38,45,50,54),(43,50,55,59),(35,42,50,54),(45,52,57,61)]
    motor(q,e,138,[38,38,45,38,50,38,45,42],[x[:3] for x in ac],1.)
    d=e-I('C6');n=int(d/(b*8))+1
    for k in range(n):
        if I('C6')+k*b*8<e:mus.add(pad(tuple(x+12 for x in ac[k%4]),min(b*8.6,e-I('C6')-k*b*8+.4),1600,.3),I('C6')+k*b*8,.42)
    tema(I('C6')+.2,[(74,1),(69,1),(66,1),(69,1),(71,2),(69,2),(66,1),(69,1),(74,2),(73,2),(69,2)],b,.34)
    q=I('C8');mus.add(pad((26,33,38),4.4,500,.8),q+.1,.6);mus.add(pad((27,39),2.6,380,1.6),q+1.9,.55);mus.add(subida(2.2),q+2.25,.6);mus.add(verb(metais((26,33,38,39),fim-q-4.45+.1),GRANDE,.4),q+4.45,.9)
    co=int((fim+.02)*SR);mus.x[co:]=0;fx.x[co:]=0
    fx.add(verb(impacto(3.5),GRANDE,.5),fim+.35,.95);mus.add(pad((26,33,38,41),total-fim+.2,600,.5),fim+.35,.6);mus.add(verb(corda(50,3)+corda(57,3)*.7,GRANDE,.5),fim+.9,.4);mus.add(verb(corda(51,3),GRANDE,.5),fim+2.1,.45)
    misturar(mus,fx,vz,fala,total,saida,.74)

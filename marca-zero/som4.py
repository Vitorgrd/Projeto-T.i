"""Trilha e efeitos do episodio 4."""
from som import *
def montar(TL,fala,total,saida):
    mus,fx,vz=Faixa(total),Faixa(total),Faixa(total);I=lambda n:TL[n][0];F=lambda n:sum(TL[n]);L=lambda n:TL[n][1];fim=F('C8')
    bip=lambda f,d=.09:np.sin(2*np.pi*f*tt(d))*env(d,.004,d*.6)
    def tiro(t,p=0):fx.add(sibilo(.22)*1.2+tambor(130,.22)*.9,t,.95,p);fx.add(varre(.25,400,1500)*env(.25,.01,.1),t,.10,p)
    def lente(t,sobe=1,g=.34):fx.add((varre(.5,120,680,.6) if sobe else varre(.6,680,70,.6))*env(.5 if sobe else .6,.02,.3),t,g)
    def estalo(t,g=.5):fx.add(bp(ruido(.10),1500,8000)*exp(.10,34)+bip(180,.10)*.5,t,g,rg.uniform(-.3,.3))
    def zumbe(t,d,f,g,a=.3):x=tt(d);fx.add(verb((np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*2*f*x)+.18*bp(ruido(d),1500,5000)*(np.sin(x*47)>.6))*env(d,a,.3),GRANDE,.3),t,g)
    def tropel(a,b,g):
        t=a
        while t<b:
            for j in range(4):fx.add(passo(),t+rg.uniform(0,.10),g*rg.uniform(.6,1.),rg.uniform(-.8,.8))
            t+=.19
    fx.add(vento(fim)*env(fim,.05,.02)[:,None],0,.32)
    # A: a fera em disparada, o sinal na lente
    q=I('A4')+.75;d=q;fx.add((lp(ruido(d),180)*1.2+bp(ruido(d),600,2600)*.13*(1+.5*np.sin(tt(d)*5.2)))*env(d,.03,.4),0,.62);tropel(0,q,.30)
    d=4.2;x=tt(d);fx.add(np.sin(2*np.pi*(420+30*np.sin(x*9))*x)*(.5+.5*np.sin(x*18))*env(d,.02,.6),0,.030);lente(.0,1,.4)
    for k in range(5):fx.add(bip(1250,.07),.55+k*.9,.10,.3)
    fx.add(impacto(1.5),0,.55);fx.add(rugido(1.6,50),I('A2')+3.2,.22);fx.add(rugido(2.2,48),I('A4')+.05,.6);fx.add(areia(2.),I('A4')+.55,.9);fx.add(sibilo(1.1),I('A4')+1.3,.45)
    for x_,p in((2.50,-.3),(2.60,.3)):fx.add(impacto(1.4),I('A4')+x_,.75,p);fx.add(lamp(),I('A4')+x_,.5,p);fx.add(areia(1.),I('A4')+x_,.55,p)
    fx.add(impacto(2.5),I('A4')+3.1,.35);fx.add(rugido(1.6,42),I('A4')+3.0,.16)
    # B: o templo
    for k in range(8):fx.add(verb(passo(True),GRANDE,.35),I('B1')+.3+k*.62,.34,.3*(-1)**k)
    zumbe(I('B1'),L('B1'),55,.045,1.);q=I('B2');fx.add(impacto(3.5),q+.4,1.);zumbe(q+.35,L('B2')+L('B3')-.35+2.1,48,.13);lente(q+5.1);fx.add(tambor(70,.6),q+5.25,.6)
    q=I('B3');fx.add(verb(lamp(),SALA,.4),q+.52,.8,-.2);fx.add(areia(.9),q+.52,.4);tiro(q+2.75,.2);fx.add(impacto(1.4),q+2.88,.8,.1)
    for x_ in(2.95,3.1,3.3,3.6):estalo(q+x_,.55)
    q=I('B4')
    for x_ in(.1,.35,.6,.9,1.15,1.4,1.65,1.85):estalo(q+x_,.35)
    fx.add(varre(1.0,700,60,.7)*env(1.,.02,.5),q+1.25,.30);fx.add(impacto(3.),q+2.12,.9);fx.add(verb(bip(1760,.5),GRANDE,.6),q+3.05,.14);lente(q+3.0,1,.28)
    q=I('B5')
    for k in range(5):fx.add(verb(lamp(),GRANDE,.4),q+.3+k*.72,.42)
    fx.add(impacto(3.),q+5.15,.55)
    # C
    for x_ in(1.3,2.0):fx.add(passo(True),I('C2')+x_,.2)
    q=I('C2');lente(q+1.3);d=1.6;x=tt(d);fx.add(np.tanh(2*np.sin(2*np.pi*np.cumsum(70+30*x/d+5*np.sin(x*37))/SR))*env(d,.1,.1),q+1.5,.09,.2);estalo(q+3.05,.3)
    q=I('C3');d=5.2;x=tt(d);fx.add(np.tanh(2*np.sin(2*np.pi*np.cumsum(66+4*np.sin(x*33))/SR))*env(d,.2,.8),q,.035)
    for k in range(6):fx.add(bip(1250,.07),q+.3+k*.85,.07,-.3)
    q=I('C4');fx.add(lamp(),q+.6,.4);d=1.1;x=tt(d);fx.add(np.tanh(2*np.sin(2*np.pi*np.cumsum(90+240*(x/d)**2+12*np.sin(x*41))/SR))*env(d,.1,.01),q+.65,.15);fx.add(impacto(3.),q+1.75,1.1);fx.add(verb(lamp(),SALA,.4),q+1.76,.8);lente(q+1.78,0,.5)
    for x_ in(1.76,1.86,2.05,2.5,3.1,3.7):estalo(q+x_,.6)
    q=I('C5')
    for k in range(5):fx.add(verb(passo(True),SALA,.3),q+.25+k*1.05,.55)
    for x_ in(.35,1.3,1.9,3.0,4.1,5.0):estalo(q+x_,.28)
    lente(q+3.2)
    q=I('C6');tiro(q+.62,-.4);fx.add(verb(lamp(),SALA,.4),q+.74,1.,.1);fx.add(impacto(2.2),q+.75,1.1);fx.add(impacto(1.8),q+1.18,.8,.2);fx.add(areia(1.2),q+1.18,.7,.2);lente(q+.8,0,.35)
    for x_ in(.78,.95,1.2,1.6,2.1):estalo(q+x_,.4)
    q=I('C7');d=fim-q-2.6;x=tt(d);fx.add(lp(ruido(d),80)*(x/d)**1.3*env(d,.2,.05),q+2.6,4.2);fx.add((np.sin(2*np.pi*31*x)+.5*np.sin(2*np.pi*46.5*x))*(x/d)**1.2*env(d,.2,.02),q+2.6,.24)
    q=I('C8')
    for k in range(16):fx.add(verb(tambor(150-3*k,.25)+bip(300+18*k,.25)*.4,GRANDE,.4),q+1.0+k*.185,.26,.6*np.sin(k))
    fx.add(impacto(3.5),q+4.22,1.3);zumbe(q+4.2,fim-q-4.2,37,.22,.05)
    # musica
    def tema(t0,seq,b,g,oit=0):
        t=t0
        for n,k in seq:
            if n:mus.add(verb(corda(n+oit,2.6),GRANDE,.45),t,g,rg.uniform(-.3,.3))
            t+=k*b
    def motor(t,f,bpm,ost,ac,g=1.):
        b=60/bpm;n=0
        while t<f:
            k=n%8;mus.add(lp(np.tanh(3*np.sin(2*np.pi*nota(ost[k])*tt(b/2)))*env(b/2,.004,.08),900),t,.22*g)
            if k in(0,3,6):mus.add(tambor(58,.7),t,.72*g)
            if k in(2,5,7):mus.add(tambor(96,.4),t,.36*g,.4*(-1)**n)
            mus.add(tique(),t,.20*g,-.3)
            if n%16==0:mus.add(verb(metais(ac[(n//16)%len(ac)],1.6),SALA,.4),t,.5*g)
            t+=b/2;n+=1
    P1=[(38,45,50),(39,46,51),(36,43,51),(38,45,53)]
    motor(0,I('A4')+1.3,138,[38,38,41,38,39,38,45,44],P1,.85);tema(I('A3')+.3,[(62,1),(65,1),(69,1.5),(68,.5),(65,1),(62,1),(63,1),(62,2)],60/92,.34);mus.add(subida(1.9),I('A4')-.55,.5)
    q=I('A4')+2.52;mus.add(verb(metais((26,38,45,50),2.6),GRANDE,.5),q,.7);d=I('B2')+.4-q;mus.add(pad((26,33,38),d,480,1.),q,.55);tema(I('B1')+.3,[(74,1.5),(75,1.5),(74,3)],.75,.20)
    q=I('B2')+.4;d=I('B3')+2.88-q;mus.add(pad((26,27,33),d,430,.3),q,.7);mus.add(verb(metais((26,33,38,39),3.),GRANDE,.5),q,.75);mus.add(verb(metais((27,34,39),2.2),GRANDE,.5),I('B2')+5.2,.6);t=q+.6
    while t<I('B3')+2.4:mus.add(tambor(45,.6),t,.45);mus.add(tambor(43,.6),t+.26,.30);t+=.9
    mus.add(verb(metais((38,45,50,54),2.),GRANDE,.5),I('B3')+2.88,.65);d=I('B4')+2.12-I('B3')-2.88;mus.add(pad((26,38,42),d,700,.2),I('B3')+2.88,.45)
    # a revelacao: quase silencio, um coracao e uma nota
    q=I('B4')+2.3;d=I('C2')-q;mus.add(pad((26,38),d+.3,340,2.),q,.55);mus.add(pad((62,63),I('B5')+5.1-q,1100,2.5),q,.10);t=I('B5')+.2
    while t<I('B5')+5.:mus.add(tambor(45,.6),t,.42);mus.add(tambor(43,.6),t+.26,.28);t+=1.1
    mus.add(verb(metais((26,33,39,44),3.2),GRANDE,.5),I('B5')+5.15,.7);tema(I('B5')+6.2,[(62,.8),(63,1.6)],.8,.3);mus.add(pad((38,41,45,50),L('C1')+.4,800,1.5),I('C1'),.32);tema(I('C1')+.5,[(65,1),(64,1),(62,2),(60,1),(58,1),(57,2.5)],.95,.28)
    q=I('C2');d=I('C4')+1.75-q;mus.add(pad((26,27,33),d,450,1.),q,.6);t=q+.5
    while t<I('C4')+1.4:u=(t-q)/d;mus.add(tambor(45,.6),t,.38+.2*u);mus.add(tambor(43,.6),t+.24,.26+.12*u);t+=1.15-.40*u
    tema(I('C3')+.4,[(62,1),(66,1),(69,2),(None,1),(67,1),(66,2)],.75,.30);mus.add(subida(2.4),I('C4')+1.75-2.42,.7)
    q=I('C4')+1.75;mus.add(verb(metais((26,38,45,50),3.),GRANDE,.5),q,.95);d=I('C5')+3.2-q;mus.add(pad((38,45,50,54),d,900,.6),q+.2,.40);tema(q+.9,[(62,1),(66,1),(69,1),(74,2),(73,1),(74,3)],.62,.36)
    motor(I('C5')+3.2,I('C6')+.7,126,[38,38,45,38,50,38,45,42],[(38,45,50),(43,50,55)],.8);mus.add(verb(metais((38,45,50,54,57),3.),GRANDE,.5),I('C6')+.75,.9);mus.add(pad((26,38,45),I('C7')+.4-I('C6')-.75,600,.2),I('C6')+.75,.5)
    q=I('C7');mus.add(pad((26,27),I('C8')+4.2-q,360,2.),q,.55);mus.add(pad((38,39,45),I('C8')+4.2-q-3.6,700,3.),q+3.6,.42);mus.add(subida(3.2),I('C8')+1.0,.75)
    q=I('C8');mus.add(verb(metais((26,33,38,39),2.8),GRANDE,.5),q+.05,.55);mus.add(verb(metais((26,33,38,45,51),fim-q-4.22+.1),GRANDE,.4),q+4.22,1.);tema(q+4.6,[(62,.8),(65,.8),(69,.8)],.8,.34)
    co=int((fim+.02)*SR);mus.x[co:]=0;fx.x[co:]=0
    fx.add(verb(impacto(3.5),GRANDE,.5),fim+.35,.95);mus.add(pad((26,33,38,41),total-fim+.2,600,.5),fim+.35,.6);mus.add(verb(corda(50,3)+corda(57,3)*.7,GRANDE,.5),fim+.9,.4);mus.add(verb(corda(51,3),GRANDE,.5),fim+2.1,.45)
    misturar(mus,fx,vz,fala,total,saida,.74)

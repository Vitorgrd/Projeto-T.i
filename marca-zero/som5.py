"""Trilha e efeitos do episodio 5."""
from som import *
def montar(TL,fala,total,saida):
    mus,fx,vz=Faixa(total),Faixa(total),Faixa(total);I=lambda n:TL[n][0];F=lambda n:sum(TL[n]);L=lambda n:TL[n][1];fim=F('D3')
    bip=lambda f,d=.09:np.sin(2*np.pi*f*tt(d))*env(d,.004,d*.6)
    def tiro(t,p=0):fx.add(sibilo(.22)*1.2+tambor(130,.22)*.9,t,.95,p);fx.add(varre(.25,400,1500)*env(.25,.01,.1),t,.10,p)
    def lente(t,sobe=1,g=.34):fx.add((varre(.5,120,680,.6) if sobe else varre(.6,680,70,.6))*env(.5 if sobe else .6,.02,.3),t,g)
    def estalo(t,g=.5):fx.add(bp(ruido(.10),1500,8000)*exp(.10,34)+bip(180,.10)*.5,t,g,rg.uniform(-.3,.3))
    def zumbe(t,d,f,g,a=.3):x=tt(d);fx.add(verb((np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*2*f*x)+.18*bp(ruido(d),1500,5000)*(np.sin(x*47)>.6))*env(d,a,.3),GRANDE,.3),t,g)
    def tropel(a,b,g,met=False,p=.17):
        t=a
        while t<b:
            for j in range(4):fx.add(verb(passo(met),SALA,.2) if met else passo(),t+rg.uniform(0,.10),g*rg.uniform(.6,1.),rg.uniform(-.8,.8))
            t+=p
    noite_=F('C7');fx.add(vento(noite_)*env(noite_,.05,.4)[:,None],0,.34);d=fim-I('D1');fx.add(vento(d)*env(d,1.2,.4)[:,None],I('D1'),.22)
    d=I('C5')+2.7;x=tt(d);fx.add((np.sin(2*np.pi*37*x)+.5*np.sin(2*np.pi*55.5*x)+.25*np.sin(2*np.pi*74.3*x))*(.8+.2*np.sin(x*1.9))*env(d,.1,.3),0,.13)
    # A: a coluna desce; a marcha dos cem
    fx.add(varre(1.0,900,60,.6)*env(1.,.4,.1),.15,.12);fx.add(impacto(3.5),1.12,1.35);fx.add(areia(2.4),1.15,.9);zumbe(1.15,I('B5')-1.15,48,.045,.1)
    q=I('A3');d=L('A3');tropel(q+.2,q+d,.24,False,.52);fx.add(lp(ruido(d),150)*env(d,1.2,.3),q,.55)
    for k in range(int(d/1.04)):fx.add(tambor(48,.7),q+.4+k*1.04,.42)
    # B: a peca, a chave, a escolha
    q=I('B1');fx.add(verb(bip(660,.5)+bip(990,.5)*.6,GRANDE,.5),q+3.75,.14)
    for k in range(5):fx.add(bip(1320,.08),q+5.65+k*.70,.10,.3)
    q=I('B2');fx.add(lamp(),q+2.95,.35);fx.add(verb(lamp(),SALA,.4),q+3.56,.8);fx.add(passo(True),q+4.25,.5);fx.add(verb(bip(440,1.2)+bip(660,1.2)+bip(880,1.2)*.5,GRANDE,.6),q+3.58,.22);lente(q+3.55,1,.4)
    q=I('B3');lente(q+8.7,1,.22);q=I('B4');fx.add(varre(5.,70,240,1.6)*env(5.,.5,1.),q+.3,.09);fx.add(passo(True),q+4.6,.4);fx.add(passo(True),q+4.8,.4)
    q=I('B5');tropel(q,q+L('B5'),.42,True);d=L('B5');fx.add(lp(ruido(d),180)*env(d,.05,.1),q,.8)
    for i,h in enumerate((.55,.95,1.45,1.9,2.35,2.8)):p=(-.4)*(1 if i%2==0 else -1);tiro(q+h-.12,p);fx.add(verb(lamp(),SALA,.3),q+h,.8,p);fx.add(impacto(1.),q+h+.02,.45,p);fx.add(lamp(),q+h+.75,.35,p)
    # C: la em cima
    a=I('C1');d=I('C4')-a;fx.add(bp(ruido(d),250,1400)*(.7+.3*np.sin(tt(d)*1.3))*env(d,.3,.05),a,.16);q=I('C2');fx.add(verb(impacto(3.),GRANDE,.4),q+.1,.55)
    for k,x_ in enumerate((2.6,3.4,4.2,4.9)):fx.add(verb(lamp()+tambor(70,.35),GRANDE,.45),q+x_,.55,.5*(-1)**k)
    q=I('C3');lente(q+1.2,1,.3)
    for k in range(4):fx.add(bip(1250,.07),q+1.4+k*.7,.07)
    d=1.3;fx.add(varre(d,200,1600,2.)*env(d,.4,.02),q+L('C3')-d,.11);q=I('C4');tropel(q,q+1.12,.5,True);fx.add(impacto(3.),q+1.17,1.15);fx.add(verb(varre(1.4,1500,120,.5)*env(1.4,.01,.8),GRANDE,.5),q+1.17,.24)
    q=I('C5')
    for i in range(9):fx.add(verb(lamp()+tambor(80-4*i,.35),GRANDE,.4),q+.75+i*.20,.5,.7*np.sin(i*.8))
    fx.add(subida(1.3),q+1.45,.5);fx.add(impacto(3.5),q+2.75,1.6);fx.add(verb(impacto(3.5),GRANDE,.6),q+2.95,.7);d=2.6;fx.add(lp(ruido(d),110)*exp(d,.9),q+2.75,3.);fx.add(rugido(2.4,38),q+3.0,.25)
    q=I('C6')
    for i,x_ in enumerate((1.0,1.55,2.05,2.5,2.9)):lente(q+x_-.35,0,.14);lente(q+x_,1,.28);fx.add(verb(bip(523*2**([0,4,7,11,12][i]/12),.7),GRANDE,.6),q+x_,.13,.6*(-1)**i)
    q=I('C7')
    for k in range(6):fx.add(bp(ruido(1.6),200,2200)*env(1.6,.6,.6),q+.1+k*.55,.30,.8*(-1)**k)
    fx.add(sibilo(1.5),q+.3,.35);tiro(q+1.27,-.2);fx.add(verb(lamp(),SALA,.4),q+1.55,.9);fx.add(impacto(2.2),q+3.05,1.1);fx.add(areia(1.3),q+3.05,.8);fx.add(verb(impacto(3.),GRANDE,.6),q+3.7,.35,.6)
    # D: o dia
    q=I('D1');fx.add(passo(True),q+2.65,.22);fx.add(verb(passo(True),SALA,.3),q+3.5,.45);lente(q+3.55,1,.3);fx.add(verb(bip(587,1.)+bip(880,1.)*.6,GRANDE,.6),q+3.6,.14);tropel(I('D2'),F('D2'),.10,False,.56)
    for k in range(int(L('D3')/.64)):fx.add(passo(),I('D3')+.3+k*.64,.26,.2*(-1)**k)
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
    mus.add(pad((26,33,38),I('A3')-1.1,440,.2),1.1,.62);mus.add(verb(metais((26,33,38,45,51),3.4),GRANDE,.5),1.12,.95);mus.add(pad((62,63,69),I('A3')-3.,1100,1.5),3.,.12)
    q=I('A3');mus.add(verb(metais((26,38,45),2.6),GRANDE,.5),q+.1,.7);mus.add(pad((26,33,38,41),I('B1')-q+.5,560,.5),q,.55);tema(q+.4,[(62,1),(65,1),(69,1.5),(68,.5),(65,1),(62,2)],.78,.34)
    q=I('B1');d=I('B2')+3.55-q;mus.add(pad((26,27,38),d,420,1.),q,.55);tema(q+4.2,[(74,1.5),(75,1.5),(74,1),(70,2)],.72,.18);mus.add(subida(2.),I('B2')+1.5,.4)
    q=I('B2')+3.56;mus.add(verb(metais((26,38,45,50,57),3.2),GRANDE,.5),q,.95);mus.add(pad((38,45,50,53),I('B3')+.4-q,800,.3),q,.45)
    q=I('B3');d=I('B4')-q;mus.add(pad((38,41,45),d*.55,620,1.2),q,.38);mus.add(pad((34,41,46,50),d*.5+.4,760,1.2),q+d*.5,.40);tema(q+.4,[(65,1.2),(64,1.2),(62,2.),(58,1.2),(62,1.2),(65,1),(69,2.5)],.98,.28)
    q=I('B4');mus.add(pad((36,43,48,52),L('B4')+.2,880,.8),q,.42);tema(q+.3,[(64,1),(67,1),(72,2),(71,1),(67,2)],.75,.30);mus.add(subida(2.2),F('B4')-2.2,.6)
    motor(I('B5'),I('C1')-.05,152,[38,38,45,38,39,38,45,44],P1,1.);tema(I('B5'),[(74,1),(69,1),(74,1),(77,1.5),(76,.5),(74,2)],60/152*1.3,.30)
    q=I('C1');d=I('C2')-q;mus.add(pad((38,45,50,57,62),d+.6,1300,.6),q,.50);tema(q+.3,[(62,1),(66,1),(69,1),(74,2),(73,1),(69,2)],.80,.38)
    q=I('C2');d=I('C3')+1.-q;mus.add(pad((26,27,33,39),d,460,.6),q,.68);mus.add(verb(metais((26,33,39,45),3.),GRANDE,.5),q+.1,.7);t=q+.8
    while t<I('C3')+.8:mus.add(tambor(45,.6),t,.45);mus.add(tambor(43,.6),t+.26,.30);t+=.92
    q=I('C3')+1.;mus.add(pad((38,45,50,54),F('C3')-q+.1,900,1.2),q,.42);tema(q+.2,[(62,.8),(66,.8),(69,.8),(74,2.4)],.8,.34);mus.add(subida(2.6),I('C4')+1.15-2.6,.8)
    q=I('C4')+1.17;mus.add(verb(metais((38,45,50,57,62),3.),GRANDE,.5),q,.9);mus.add(subida(2.5),I('C5')+.25,.7);q=I('C5')+2.76;mus.add(verb(metais((26,38,45,50,54,57),4.2),GRANDE,.6),q,1.1);d=I('C7')-q;mus.add(pad((38,45,50,54,62),d+.3,1100,1.5),q+.2,.46)
    tema(I('C6')+.6,[(62,1),(66,1),(69,1),(73,1),(74,3)],.55,.30);q=I('C7');motor(q,q+3.0,138,[38,38,45,38,42,38,45,47],[(38,45,50),(43,50,55)],.75);mus.add(verb(metais((38,45,50,54,57),3.),GRANDE,.5),q+3.06,.9);mus.add(pad((38,45,54),I('D1')+.6-q-3.06,700,.2),q+3.06,.4)
    # amanhecer: o tema inteiro em maior
    q=I('D1');b=.86;ac=[(38,45,54,57),(43,50,55,59),(35,42,50,54),(45,52,57,61)];e=fim+.1;k=0;t=q+.3
    while t<e:mus.add(pad(tuple(x_+12 for x_ in ac[k%4]),min(b*4.6,e-t+.3),1000+90*min(k,8),.9),t,.30+.02*min(k,6));mus.add(corda(ac[k%4][0],3.),t,.34);t+=b*4;k+=1
    tema(q+1.6,[(66,1),(69,1),(74,2),(73,1),(69,1),(71,2),(69,1),(66,2)],b,.28);tema(I('D2')+.4,[(74,1),(78,1),(76,1),(74,1),(71,2),(69,2)],b,.28)
    q=I('D3');mus.add(verb(metais((38,45,50,54),3.),GRANDE,.5),q+.05,.5);tema(q+.2,[(62,1),(66,1),(69,1),(74,2),(73,1),(74,1),(78,2),(76,1),(74,3)],b,.36)
    t=q+.05
    while t<fim-1.:mus.add(tambor(50,.8),t,.40);mus.add(tambor(75,.5),t+b*2,.24);t+=b*4
    mus.add(verb(metais((38,45,50,54,57,62),4.6),GRANDE,.6),fim+.35,.8);mus.add(pad((38,45,50,54,62),total-fim+.2,900,.5),fim+.2,.6);tema(fim+.9,[(74,1),(78,1),(81,2.5)],.55,.38)
    misturar(mus,fx,vz,fala,total,saida,.74)

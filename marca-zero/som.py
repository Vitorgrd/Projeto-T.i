"""Trilha, efeitos e mixagem - tudo sintetizado do zero (numpy)."""
import numpy as np, soundfile as sf, json, sys
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;rg=np.random.RandomState(11)
def filt(x,t,f,o=2):return sosfilt(butter(o,np.array(f)/(SR/2),t,output='sos'),x)
def lp(x,f,o=2):return filt(x,'low',f,o)
def hp(x,f,o=2):return filt(x,'high',f,o)
def bp(x,a,b,o=2):return filt(x,'band',[a,b],o)
def tt(d):return np.arange(int(d*SR))/SR
def ruido(d):return rg.randn(int(d*SR))
def env(d,a,r):
    t=tt(d);return np.clip(t/max(a,1e-4),0,1)*np.clip((d-t)/max(r,1e-4),0,1)
def exp(d,k):return np.exp(-tt(d)*k)
def varre(d,f0,f1,p=1.):t=tt(d)/d;return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t**p)/SR)
class Faixa:
    def __init__(s,d):s.x=np.zeros((int(d*SR)+SR,2))
    def add(s,x,t,g=1.,pan=0.):
        i=int(t*SR)
        if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
        if i<0:x=x[-i:];i=0
        n=min(len(x),len(s.x)-i)
        if n>0:s.x[i:i+n]+=x[:n]*g
def ir(d,k,f=5000):x=np.stack([lp(ruido(d),f),lp(ruido(d),f)],1)*exp(d,k)[:,None];return x/np.sqrt((x**2).sum(0))
SALA=ir(1.6,3.8);GRANDE=ir(4.,1.4,3800)
def verb(x,i,w):
    x=x if x.ndim==2 else np.stack([x,x],1);y=np.stack([fftconvolve(x[:,c],i[:,c]) for c in(0,1)],1);y[:len(x)]=y[:len(x)]*w+x;y[len(x):]*=w;return y
nota=lambda m:440*2**((m-69)/12)
def corda(m,d=2.5,b=.5):
    p=int(SR/nota(m));b=lp(rg.uniform(-1,1,p),3800+1500*b);n=int(d*SR);y=np.empty(n)
    for i in range(0,n,p):
        y[i:i+p]=b[:min(p,n-i)];b=.4975*(b+np.roll(b,1))
    return y*env(d,.002,.2)
def pad(ms,d,f=700,a=1.5):
    t=tt(d);y=np.zeros((len(t),2))
    for m in ms:
        for c in(0,1):
            for dt in(-.09,.07,.02*(c*2-1)):y[:,c]+=((t*nota(m+dt)+rg.rand())%1.)*2-1
    y=np.stack([lp(y[:,c],f*1.,4) for c in(0,1)],1)/len(ms)/3;return y*env(d,a,a)[:,None]
def tambor(f=62,d=.9,g=1.):t=tt(d);return g*(np.sin(2*np.pi*np.cumsum(f*(1+1.8*np.exp(-t*28)))/SR)*np.exp(-t*6)+.35*bp(ruido(d),150,1800)*np.exp(-t*32))
def tique(d=.09):return hp(ruido(d),4500)*exp(d,60)*.5
def metais(ms,d):
    t=tt(d);y=sum(np.tanh(2.2*(((t*nota(m+x)+.3)%1)*2-1)) for m in ms for x in(-.05,.06));c=lp(y,1300,2)*.7+lp(y,420)*.6;return c/len(ms)*env(d,.03,d*.6)
def impacto(d=3.):return tambor(38,d,1.4)+lp(ruido(d),220)*exp(d,3.)*1.5+varre(d,75,26,.4)*exp(d,1.6)
def subida(d):t=tt(d)/d;return (bp(ruido(d),500,6000)*t**3*.5+varre(d,90,620,2.2)*t**2.5*.22)
def rugido(d,f=48):
    t=tt(d);m=np.sin(2*np.pi*(27+6*np.sin(t*3))*t);p=f*(1+.5*np.sin(np.pi*t/d))+4*np.sin(t*17);s=np.tanh(3*np.sin(2*np.pi*np.cumsum(p)/SR+2.2*m)+1.4*lp(ruido(d),900));y=s+.55*bp(s*(1+m),300,1300)+.5*bp(ruido(d)*(.5+.5*m),500,2400);return np.tanh(y)*env(d,.12,d*.55)
def areia(d,g=1.):return (lp(ruido(d),1500)*.8+bp(ruido(d),1500,6000)*.35)*env(d,.04,d*.85)*g
def passo(met=False):
    if met:t=tt(.35);return (sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((168,24),(411,30),(733,42),(1290,55)))*.28+bp(ruido(.35),200,3000)*exp(.35,45)*.6)*rg.uniform(.8,1.1)
    return (bp(ruido(.26),350,3400)*env(.26,.018,.2)*.5+tambor(70,.26)*.35)*rg.uniform(.75,1.1)
def sibilo(d):return hp(ruido(d),2500)*env(d,.03,d*.8)*.5
def lamp():return .7*passo(True)+.35*np.sin(2*np.pi*98*tt(.35))*exp(.35,8)
def vento(d):
    x=np.stack([bp(ruido(d),160,900) for _ in(0,1)],1);t=tt(d)[:,None];return x*(.55+.3*np.sin(t*.7)+.2*np.sin(t*1.9+1))
def pitch(x,st):
    r=2**(st/12);idx=np.arange(0,len(x)-1,r);return np.interp(idx,np.arange(len(x)),x)
def montar(TL,fala,total,saida):
    """TL: plano->(inicio,dur); fala: lista (arquivo,t,tipo)"""
    mus,fx,vz=Faixa(total),Faixa(total),Faixa(total);I=lambda n:TL[n][0];F=lambda n:sum(TL[n])
    # ---------- ambiente e efeitos
    a,b=0,F('C1');v=vento(b-a);v*=env(b-a,1.,1.2)[:,None];fx.add(v,a,.16);d=F('D4')-I('C2');h=np.stack([lp(ruido(d),130),lp(ruido(d),130)],1)*2+.10*np.sin(2*np.pi*49*tt(d))[:,None];fx.add(h*env(d,.6,.01)[:,None],I('C2'),.20)
    def passos(n,v_,L,x0,met=0,g=.5,ate=99,sf_=0):
        k=0
        while True:
            t=(k*L/2-x0)/v_;k+=1
            if t>min(TL[n][1],ate):break
            if t>=0:fx.add(passo(met),I(n)+t,g,.15*(-1)**k)
    passos('A1',1.35,1.35,6.6,0,.22);passos('A2',1.35,1.35,10,0,.55);passos('A3',1.35,1.35,8.8,0,.9);passos('C1',1.25,1.38,10,0,.5);passos('B2',6.,2.7,20,0,.9);passos('B3',6.,2.7,20,0,.7);passos('B4',6.,2.7,20,0,.8,1.)
    passos('C2',1.05,1.25,8.8,1,.75);passos('C3',.8,1.15,10.,1,.5,1.3)
    bip=lambda f,d=.09:np.sin(2*np.pi*f*tt(d))*env(d,.004,d*.6)
    for n,q in(('A4',.7),('D1',.3)):
        for i,f in enumerate((880,1320,1760)):fx.add(bip(f),I(n)+q+i*.07,.13)
        dd=TL[n][1]-q-(1. if n=='D1' else 0);t=tt(dd);fx.add((np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*363*t)+.3*bp(ruido(dd),2000,5000)*(np.sin(t*47)>.6))*env(dd,.2,.1),I(n)+q,.045)
    fx.add(varre(.3,1500,200)*env(.3,.01,.2),I('A5')+3.,.13)
    d=TL['B1'][1];fx.add(lp(ruido(d),75,4)*(tt(d)/d)**1.2*env(d,.3,.2),I('B1'),5.);fx.add(rugido(1.8,38)*.6,I('B1')+2.4,.35)
    d=TL['B2'][1];fx.add(areia(d+.4,1.)*1.,I('B2')-.2,.45);fx.add(lp(ruido(d),90,4)*env(d,.2,.2),I('B2'),4.);fx.add(rugido(1.7,46),I('B2')+1.3,.42,.3)
    fx.add(areia(1.8),I('B3')+.75,.95,.3);fx.add(rugido(2.1,56),I('B3')+.8,.62,.3);fx.add(areia(2.2),I('B3')+2.5,1.,.5);fx.add(impacto(2.),I('B3')+2.55,.35)
    fx.add(areia(1.5),I('B4')+.12,1.);fx.add(rugido(2.9,62),I('B4')+.3,.95);fx.add(sibilo(.25)*1.2+tambor(120,.25)*.8,I('B4')+1.12,.9);fx.add(varre(1.4,300,900,.5)*bp(ruido(1.4),800,4000)*env(1.4,.02,.4),I('B4')+1.15,.35);fx.add(passo(True),I('B4')+1.75,.8,.3)
    fx.add(bp(ruido(1.6),250,1500)*env(1.6,.7,.7),I('B5')+.2,.75);fx.add(rugido(1.6,50),I('B5')+.2,.6,-.2);fx.add(tambor(95,.4)*1.4,I('B5')+1.58,.9);fx.add(areia(2.6),I('B5')+2.25,1.3,.4);fx.add(impacto(2.6),I('B5')+2.3,.6)
    d=TL['C1'][1];t=tt(d);fx.add(np.sin(2*np.pi*740*t)*((t*4.2/6.283)%1<.12)*.5,I('C1'),.05,-.2)
    for k in range(3):fx.add(bp(ruido(.38),900,3800)*env(.38,.12,.15)*(1+.6*np.sin(2*np.pi*np.cumsum(300+200*tt(.38))/SR)),I('C3')+1.8+k*.63,.22)
    fx.add(varre(.5,120,680,.6)*env(.5,.02,.3)+bip(1400,.5)*.3,I('C4')+1.55,.42);fx.add(impacto(3.2),I('C4')+1.55,.85)
    fx.add(sibilo(2.4),I('C5')+.1,.42);fx.add(varre(1.2,60,95)*env(1.2,.1,.2),I('C5')+.15,.35)
    for i in range(7):fx.add(verb(lamp(),SALA,.5),I('C6')+1.5+i*.42,.85+.05*i,.4*(-1)**i)
    fx.add(impacto(3.5),I('C6')+1.5+6*.42,.75)
    d=F('D4')-.35-I('D1')-3.1;t=tt(d);al=np.tanh(2*np.sin(2*np.pi*np.cumsum(np.where((t*1.19)%1<.5,466,349))/SR))*env(d,.02,.01);fx.add(verb(lp(al,1500),SALA,.6)[:len(al)],I('D1')+3.1,.055);fx.add(impacto(2.),I('D1')+3.05,.7)
    d=F('D4')-.3-I('D2');t=tt(d)
    for f,p in((91,-.4),(103,.4),(118,0)):fx.add(lp((((t*f*(1+.02*np.sin(t*2+f)))%1)*2-1),700)*(1+.4*np.sin(t*31))*env(d,1.6,.02),I('D2'),.10,p)
    fx.add(sibilo(.2)+tambor(130,.2),I('D4')+1.35,1.1)
    # ---------- musica
    E=[(0,38),(0,45)]
    def tema(t0,seq,b,g,oit=0):
        t=t0
        for m,k in seq:
            if m:mus.add(verb(corda(m+oit,2.6),GRANDE,.45),t,g,rg.uniform(-.3,.3))
            t+=k*b
    d=I('A4');mus.add(pad((26,33,38),d+1,420),0,.55);mus.add(pad((50,57,62),d-3,900,3.),3,.20);mus.add(impacto(3.5),0.05,.6)
    tema(1.2,[(50,1.5),(57,.5),(56,1),(53,1),(50,2),(0,.5),(51,.5),(53,1),(50,3),(0,1),(50,1.5),(57,.5),(60,1),(58,1),(57,2),(53,1),(51,1),(50,3)],.62,.42)
    t=I('A2')
    while t<I('A4')-.3:mus.add(tambor(55,.9),t,.42);mus.add(tambor(82,.4),t+1.0,.16,.3);mus.add(tambor(82,.4),t+1.33,.12,-.3);t+=1.333*2/2*2/2
    d=I('B1')-I('A4');mus.add(pad((26,33,39),d+1.5,480),I('A4'),.55);mus.add(pad((62,65,69),TL['A5'][1],1100,2.),I('A5'),.15);tema(I('A5')+.4,[(62,1),(60,1),(57,2),(58,1),(57,3)],.7,.30)
    d=TL['B1'][1];mus.add(pad((26,27,38),d+.3,600,.6),I('B1'),.7);mus.add(subida(d-.05),I('B1'),.5)
    # perseguicao: 138 bpm, 7/8+... ostinato
    b=60/138.;t0=I('B2');fim=F('B5')-1.6;n=0;t=t0;ost=[38,38,41,38,39,38,45,44]
    while t<fim:
        k=n%8;baixo=np.tanh(3*np.sin(2*np.pi*nota(ost[k]-0)*tt(b/2))+.0)*env(b/2,.004,.08);mus.add(lp(baixo,900),t,.24)
        if k in(0,3,6):mus.add(tambor(58,.7),t,.75)
        if k in(2,5,7):mus.add(tambor(96,.4),t,.38,.4*(-1)**n)
        mus.add(tique(),t,.22,-.3)
        if n%16==0:mus.add(verb(metais([(38,45,50),(39,46,51),(41,48,53),(39,46,51)][(n//16)%4],1.5),SALA,.4),t,.55)
        if n%16==11:mus.add(verb(metais((50,56,62),.5),SALA,.4),t,.4)
        t+=b/2;n+=1
    mus.add(impacto(4.),fim,.5);d=F('C1')-fim;mus.add(pad((26,33,38,50),d+1,520),fim+.2,.55);tema(I('C1')+.3,[(50,1.5),(57,.5),(56,1),(53,1),(50,3),(51,1),(50,3)],.72,.40)
    d=I('C4')+1.5-I('C2');mus.add(pad((26,27),d+.1,300),I('C2'),.8);mus.add(subida(2.6),I('C4')+1.55-2.62,.55)
    t=I('C2')+.5
    while t<I('C4')+1.:mus.add(tambor(45,.6),t,.5);mus.add(tambor(43,.6),t+.27,.33);t+=1.25
    d=I('D1')+3.-I('C4')-1.7;mus.add(pad((26,38,41,45),d,650,1.2),I('C4')+1.7,.6);mus.add(pad((62,65,69,74),d-3,1500,3.),I('C5')+1.,.22);tema(I('C6')+1.5,[(62,.84),(65,.84),(69,.84),(68,1.7),(65,.84),(62,2)],1.,.40)
    b=60/126.;t=I('D1')+3.1;n=0;fim=I('D4')+1.35
    while t<fim-.02:
        k=n%16;p=(t-I('D1')-3.)/(fim-I('D1')-3.)
        if k in(0,3,6,10,12):mus.add(tambor(56,.7),t,.4+.4*p)
        if p>.45 and k%2:mus.add(tambor(100,.3),t,.15+.25*p,.4*(-1)**k)
        mus.add(tique(),t,.12+.15*p);mus.add(lp(np.tanh(3*np.sin(2*np.pi*nota([38,38,39,38][k//4]+(12 if k%4==3 else 0))*tt(b/4)))*env(b/4,.004,.05),700+900*p),t,.14+.10*p)
        if k==0:mus.add(verb(metais([(38,45,50),(39,46,51)][(n//16)%2],1.7),SALA,.4),t,.25+.35*p)
        t+=b/4;n+=1
    mus.add(subida(3.2),fim-3.2,.6)
    corte=int(fim*SR);co=int((fim+.28)*SR);mus.x[corte:]=0
    q=F('D4');fx.x[co:]=0;fx.add(verb(impacto(3.5),GRANDE,.5),q+.35,.95);mus.add(pad((26,33,38,41),total-q+.2,600,.5),q+.35,.6);mus.add(verb(corda(50,3)+corda(57,3)*.7,GRANDE,.5),q+.9,.4);mus.add(verb(corda(51,3),GRANDE,.5),q+2.1,.45)
    # ---------- vozes
    duck=np.ones(len(vz.x))
    for arq,t0,tipo in fala:
        x,sr=sf.read(arq);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR//1000,sr//1000) if sr%1000==0 else x;x=hp(x,75);x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2))+1e-9;x*=.125;x=np.tanh(x*1.6)/1.6
        x=x+.35*lp(x,180)+.12*hp(x,3500)
        if tipo=='narra':y=verb(x,SALA,.05)
        elif tipo=='fora':y=verb(.72*x+.45*bp(x,350,3600),SALA,.10)
        elif tipo=='dentro':y=verb(.70*x+.45*bp(x,350,3600),GRANDE,.22)
        elif tipo=='zero':z=pitch(x,-.7);y=verb(.6*z+.5*np.tanh(4*bp(z,300,3000))/3,GRANDE,.32)
        elif tipo=='alien':
            z=pitch(x,-2.5);t=tt(len(z)/SR+.01)[:len(z)];z=z+.45*np.interp(np.arange(len(z))-SR*(.012+.003*np.sin(t*5)),np.arange(len(z)),z);z=z+.6*pitch(x,-7)[:len(z)] if len(pitch(x,-7))>=len(z) else z;y=verb(bp(z,170,4800)*1.05,SALA,.25)
        vz.add(y,t0);i=int(t0*SR);duck[max(0,i-SR//12):i+len(x)]=.42
    k=int(.12*SR);duck=np.convolve(duck,np.ones(k)/k,'same')[:,None];y=vz.x*1.25+mus.x*.42*duck+fx.x*.50*(.35+.65*duck);n=int(total*SR);y=y[:n];y[-SR:]*=np.linspace(1,0,SR)[:,None]
    y=np.stack([hp(y[:,c],28) for c in(0,1)],1);y=np.tanh(y*1.25)*.86;sf.write(saida,y,SR)

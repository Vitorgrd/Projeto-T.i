"""MARCA ZERO - Episodio 1: O ALVO. Uso: python episodio1.py SAIDA PLANO[:ini:fim:passo] ..."""
import sys,os,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mundo import *
FPS=24
def vale(x,y):
    s=np.clip((np.abs(x)-5)/26,0,1);s=s*s*(3-2*s);return dunas(x,y)*s+.10*np.sin(x*.5+1.3*np.sin(y*.21))*np.sin(y*.41+.5)+2.5*s
def crista(x,y):return dunas(x,y)*.45+3.4*np.exp(-((y-.6*np.sin(x*.12))/6.5)**2)
Z=lambda hf:(lambda x,y:float(hf(np.float64(x),np.float64(y))))
class Po:
    """poeira dos passos e jatos de areia: tudo funcao de t"""
    def __init__(s,n,mat='poeira'):s.c=poeira_cards(n,mat);s.i=0;s.r=np.random.RandomState(3);s.k=s.r.uniform(-1,1,(n,5))
    def ini(s,cam):s.i=0;s.cam=cam
    def puff(s,p,idade,vida,tam,alfa,vel=(0,0,0)):
        if s.i>=len(s.c):return
        o=s.c[s.i];k=s.k[s.i];s.i+=1
        if not 0<=idade<vida:o.hide_render=True;return
        q=idade/vida;v=V(vel);e=(1-math.exp(-2.5*idade))/2.5
        card(o,V(p)+v*e+V((k[0],k[1],abs(k[2])*.6))*tam*.45*(.3+q),tam*(.35+.9*q**.6),alfa*(1-q)**1.3*min(1,idade*14),s.cam,k[3]*3)
    def fim(s):
        for o in s.c[s.i:]:o.hide_render=True
    def passos(s,d,v,L,pos0,yaw,z,n=6,tam=.35,alfa=.5,vento=(0,0,0)):
        """d atual, pos0 = posicao em d=0"""
        dv=V((-math.sin(yaw),math.cos(yaw),0));lv=V((math.cos(yaw),math.sin(yaw),0));u=int(math.floor(d/L*2))
        for j in range(n):
            m=u-j;sd=1 if m%2==0 else -1;dd=m*L/2;id=(d-dd)/v;p=pos0+dv*(dd+(.45 if L<2 else .2))+lv*sd*.08;p.z=z(p.x,p.y)+.05
            for q in range(3):s.puff(p,id,.9,tam*(.7+.3*q),alfa,V(vento)+dv*(-.3)+V((0,0,.35)))
class Graos:
    def __init__(s,n,r=.05):
        r*=.42
        b=B().sph(r,Matrix(),'areia',6,4).ob('g');b.hide_render=True;s.o=[inst(b,Matrix()) for _ in range(n)];s.k=np.random.RandomState(5).uniform(-1,1,(n,6))
    def jato(s,a,b,p,t,v=(0,0,6),esp=2.5,esc=1.):
        for o,k in zip(s.o[a:b],s.k[a:b]):
            tt=t-abs(k[5])*.35
            if tt<0:o.hide_render=True;continue
            q=V(p)+V((k[0]*esp*.5,k[1]*esp*.5,0))+V((v[0]+k[0]*esp,v[1]+k[1]*esp,v[2]*(.45+.55*abs(k[2]))))*tt+V((0,0,-4.9*tt*tt));o.hide_render=q.z<p[2]-1.;o.matrix_world=T(*q)@S(esc*(.5+abs(k[3])*1.6))
class Holo:
    def __init__(s,esc=.42):
        s.o=corretor();s.b=B();s.b.loft([(0,.012,.012),(.16,.10,.10)],'feixe_c',sub=1,seg=24);s.c=s.b.ob('cone',180);s.c.visible_shadow=False;s.o.visible_shadow=False;s.e=esc
        s.l=luz('POINT',(0,0,0),(0,0,1),4,(.1,.7,1),.05)
    def set(s,p,cam,on,t,fala=0):
        s.o.hide_render=s.c.hide_render=on<.03;s.l.data.energy=5*on*(.85+.15*math.sin(t*40));s.l.location=V(p)+V((0,0,.15));d=cam-V(p);yaw=math.atan2(-d.x,d.y)
        g=.004*(math.sin(t*61)>.93);s.o.matrix_world=T(p[0]+g,p[1],p[2]+.075+.36*s.e)@Rz(yaw+.16*math.sin(t*1.1))@Rx(.05*math.sin(t*2.3)*fala)@Ry(.05*math.sin(t*1.7))@S(s.e*on,s.e*on,s.e*(.2+.8*on)*(1+.012*fala*math.sin(t*19)));s.c.matrix_world=T(*p);s.c.color=(1,1,1,.5*on)

# =============================================================== PLANOS (setup -> funcao quadro(t))
P={}
def plano(nome,dur):
    def f(g):P[nome]=(dur,g);return g
    return f
SOL=dict(sol_az=2.3,sol_el=.30)

@plano('A1',6.6)
def _(D):   # cacador minusculo na crista, planeta gigante
    ceu(sol_az=.55,sol_el=.24,forca=4.5,planeta=(pi/2+.10,.30,3000,820));Terreno(crista,0,0);z=Z(crista);c=Cacador();po=Po(24)
    def q(t):
        x=-3.4+1.35*t;pos=V((x,.6*math.sin(x*.12),0));k=smooth(t,0,D)
        cam=camera((lerp(-2.8,3.0,k),lerp(-15.5,-10.5,k),z(0,-12)+lerp(1.2,2.3,k)),(lerp(-1.4,3.4,k),0,z(0,0)+lerp(3.1,2.2,k)),36)
        andar(c,t,pos,-pi/2,x+10,z,vento=(-.75,-.3,.05),vf=1.1);po.ini(cam);po.passos(x+10,1.35,1.35,V((-10,0,0)),-pi/2,z,8,.45,.6,(-.6,0,.1));po.fim()
    return q
def costelas(z,ys,abre=7.,h=12,so=0):
    for i,y in enumerate(ys):
        a=costela(h+1.5*math.sin(i*1.7),abre+math.sin(i*2.3)*.5,i);a.matrix_world=T(0,y,z(0,y)-.3)@Rz(.06*math.sin(i*3))@S(-1 if so else 1,1,1);e=so or inst(a,T(0,y+.4,z(0,y)-.3)@Rz(.07*math.sin(i*2))@S(-1,1,1))
def pedras(z,n,seed=1,x0=7,x1=40,y0=-20,y1=70,esc=1.):
    r=random.Random(seed);b=[rocha(i) for i in range(3)]
    for o in b:o.hide_render=True
    for i in range(n):
        x=r.choice([-1,1])*r.uniform(x0,x1);y=r.uniform(y0,y1);s=r.uniform(.3,1.6)*esc*(1+abs(x)*.05);inst(b[i%3],T(x,y,z(x,y))@Rz(r.uniform(0,6))@S(s,s*r.uniform(.7,1.2),s*r.uniform(.6,1.2)))
@plano('A2',8.6)
def _(D):   # acompanhamento lateral/frontal
    ceu(**SOL,planeta=(-1.95,.42,3000,560));Terreno(vale,0,5);z=Z(vale);c=Cacador();costelas(z,[-26,-19,-12,-5,3],8.5,13);pedras(z,26,2,6,30,-45,25);po=Po(24)
    def q(t):
        y=1.35*t;k=smooth(t,0,D);a=lerp(.35,1.12,k);r=lerp(3.9,2.5,k);h=lerp(.75,1.35,k);gz=z(0,y)
        cam=camera((r*math.cos(a),y+.35+r*math.sin(a),gz+h),(0,y+.05,gz+lerp(1.0,1.42,k)),38,treme=.03,t=t,foco=(0,y,gz+1.3),fstop=2.2)
        andar(c,t,V((0,y,0)),0,y+10,z,vento=(.55,-.8,.05),vf=1.);po.ini(cam);po.passos(y+10,1.35,1.35,V((0,-10,0)),0,z,6,.32,.45,(.3,-.4,.1));po.fim()
    return q
@plano('A3',3.6)
def _(D):   # botas
    ceu(sol_az=1.9,sol_el=.26,planeta=(-1.4,.35,3000,500));Terreno(vale,0,2);z=Z(vale);c=Cacador();costelas(z,[-30,-21,-13],9,13);po=Po(30)
    def q(t):
        y=1.35*t-1.2;k=t/D;cam=camera((.75,4.4+.25*k,z(.75,4.4)+.24),(.05,y+.2,z(0,y)+.42+.35*k),40,treme=.012,t=t,foco=(0,y+.3,z(0,y)+.3),fstop=2.)
        andar(c,t,V((0,y,0)),0,y+10,z,vento=(.5,-.8,.05),vf=1.);po.ini(cam);po.passos(y+10,1.35,1.35,V((0,-10,0)),0,z,7,.34,.75,(.35,-.3,.15));po.fim()
    return q
def parado(c,t,pos,yaw,z,**k):
    r=math.sin(t*1.7);a=dict(raiz=(pos[0],pos[1],z(pos[0],pos[1])),yaw=yaw,h=.948+.004*r,pes=[(.15,.10,.092),(-.15,-.10,.092)],coluna=(.03+.012*r,0,0),bracoD=(.06,.17,0,.28+.02*r),bracoE=(.06,.17,0,.28+.02*r),vento=(.55,-.75,.05),vf=.75);a.update(k);c.pose(t,**a)
@plano('A4',7.6)
def _(D):   # holograma do corretor
    ceu(**SOL,forca=3.6,planeta=(-1.95,.50,3000,520));Terreno(vale,0,0);z=Z(vale);c=Cacador();costelas(z,[-24,-16,-8],8.5,13);H=Holo(.62);g=z(0,0)
    def q(t):
        k=smooth(t,0,D);u=smooth(t,.1,.9);cam=camera((lerp(.95,.55,k),lerp(2.05,1.62,k),g+1.50),(-.10,.12,g+lerp(1.44,1.50,k)),42,treme=.018,t=t,foco=(-.12,.34,g+1.42),fstop=2.6)
        mE=V((-.22,.36,g+lerp(.95,1.20,u)));parado(c,t,(0,0),0,z,cabeca=(-.24*u+.03*math.sin(t*2.1),.20*u,.04),maoE=mE if u>.01 else None,poloE=(-.9,-.3,-.7),bracoD=(.05,.2,0,.35))
        p=c.anteE@V((0,.085,-.145));H.set(p+V((0,.0,.01)),cam,smooth(t,.8,1.2)*(1-.0*t),t,1. if 1<t<D-.4 else 0)
    return q
@plano('A5',6.4)
def _(D):   # close do capacete
    ceu(**SOL,planeta=(-2.05,.30,3000,620));Terreno(vale,0,0);z=Z(vale);c=Cacador();costelas(z,[-24,-15],8.5,13);g=z(0,0);l=luz('POINT',(-.15,.45,g+1.25),(0,0,0),1.2,(.1,.7,1),.08)
    def q(t):
        k=smooth(t,0,D);off=smooth(t,3.0,3.3);l.data.energy=1.5*(1-off)
        camera((lerp(.62,.42,k),lerp(1.10,.86,k),g+1.55),(.0,.04,g+1.585),48,treme=.012,t=t,foco=(.03,.13,g+1.6),fstop=2.4)
        up=smooth(t,2.9,3.9);parado(c,t,(0,0),0,z,cabeca=(lerp(-.26,.04,up)+.02*math.sin(t*2.6),lerp(.22,-.30,up),.03*math.sin(t*1.3)))
    return q
@plano('B1',4.6)
def _(D):   # algo se mexe atras
    ceu(**SOL,planeta=(-1.9,.40,3000,560));tr=Terreno(vale,0,-6);z=Z(vale);c=Cacador();costelas(z,[-46,-36,-26],9,13);po=Po(60);f=Fera(.8);g=z(0,0)
    def q(t):
        yb=lerp(-36,-8,(t/D)**1.4);cam=camera((.95,2.6,g+1.45),(.10,-1.,g+1.42),36,treme=.02+.10*smooth(t,1.5,D),t=t*2,foco=(0,0,g+1.5) if t<2.4 else (0,lerp(0,-20,smooth(t,2.4,3.0)),g+1.),fstop=1.8)
        tr.up(lambda x,y:1.7*np.exp(-(x+1.4*np.sin(y*.15))**2/5.)*np.where(y<yb,np.exp(-((y-yb)/13)**2),np.exp(-((y-yb)/2.2)**2)))
        f.set(lambda s:np.array([-1.4*math.sin(s*.15),s,-.55]),yb-1.5,20,0,t)
        gi=smooth(t,1.1,1.75);parado(c,t,(0,0),0,z,cabeca=(.02-.12*smooth(t,.4,.9)*(1-gi),lerp(-.1,1.25,gi),0),coluna=(.05+.05*gi,.45*gi,0),quad=(0,.15*gi,0),bracoD=(.25*gi,.25,0,.4+.5*gi))
        po.ini(cam)
        for i in range(20):
            a=(t*1.4+i/20*1.0)%1.0;y=yb+1.-a*7;x=-1.4*math.sin(y*.15)
            for sd in(-1,1):po.puff((x+sd*1.2,y,z(x,y)+.8),a*1.2,1.2,1.7,.8,(sd*1.6,0,1.8))
        po.fim()
    return q
@plano('B2',4.2)
def _(D):   # corrida de frente
    ceu(**SOL,planeta=(-1.75,.42,3000,560));tr=Terreno(vale,0,6);z=Z(vale);c=Cacador();costelas(z,[-34,-24,-14,-4,6,16,26],8,13);po=Po(80);f=Fera(.95);pedras(z,20,4,5,20,-20,50,.8);gr=Graos(120,.06)
    def q(t):
        y=6.*t;yb=y-12.5+1.35*t;cam=camera((.9*math.sin(t*.8)+.55,y+4.1,z(0,y+4)+.85),(-.05,y-1.5,z(0,y)+1.25),30,treme=.14,t=t*2.2)
        tr.up(lambda x,yy:2.3*np.exp(-(x-.6)**2/6.)*np.where(yy<yb,np.exp(-((yy-yb)/15)**2),np.exp(-((yy-yb)/2.)**2)))
        f.set(lambda s:np.array([.6+.5*math.sin(s*.3),s,-.15]),yb-1.,20,.0,t)
        andar(c,t,V((0,y,0)),0,y+20,z,1.,vento=(.2,-1,.12),vf=1.25,cabeca=(-.25,1.0*smooth(t,1.5,1.8)*(1-smooth(t,2.4,2.7)),0))
        po.ini(cam);po.passos(y+20,6.,2.7,V((0,-20,0)),0,z,5,.6,.8,(0,-.5,.5))
        for i in range(30):
            a=(t*1.7+i/30)%1.0;yy=yb+1.2-a*6
            for sd in(-1,1):po.puff((.6+sd*1.3,yy,z(0,yy)+1.),a*1.1,1.1,2.1,.9,(sd*2.6,1,2.8))
        po.fim()
        for i in range(6):
            a=(t*1.6+i/6)%1.;gr.jato(i*20,i*20+20,(.6,yb+1.-a*3,z(0,yb)+1.2),a*.9,(0,5,5),3.)
    return q
@plano('B3',4.0)
def _(D):   # lateral: a fera salta em paralelo
    ceu(**SOL,planeta=(2.95,.33,3000,600));tr=Terreno(vale,0,10);z=Z(vale);c=Cacador();po=Po(90);f=Fera(1.);gr=Graos(260,.08);pedras(z,22,5,16,40,-10,70)
    cur=lambda s:np.array([-7.5,s,6.4*math.cos((s-13.5)*2*pi/36.)-2.3-.0*s])
    se,ss=13.5-36*.5*(math.acos(2.3/6.4)/pi),13.5+36*.5*(math.acos(2.3/6.4)/pi)
    def q(t):
        y=6.*t;s0=1.+8.*t;cam=camera((5.6,y+1.6,z(5.6,y)+1.15),(-1.5,y+.2+.9*smooth(t,.5,2),z(0,y)+lerp(1.5,2.6,smooth(t,.4,1.6))),27,treme=.10,t=t*2)
        tr.up(lambda x,yy:1.6*np.exp(-(x+7.5)**2/5.)*np.exp(-((yy-min(s0,se))/3.)**2)*(1-smooth(t,.8,2)))
        f.set(cur,s0,15.5,.25+.3*math.sin(t*3)**2,t);andar(c,t,V((0,y,0)),0,y+20,z,1.,vento=(.1,-1,.12),vf=1.25,cabeca=(-.25,.9*smooth(t,.9,1.2)*(1-smooth(t,2.2,2.6)),0))
        po.ini(cam);po.passos(y+20,6.,2.7,V((0,-20,0)),0,z,5,.55,.8,(0,-.5,.5));te=(se-1.)/8.;ts=(ss-1.)/8.
        for i in range(34):
            po.puff((-7.5,se+.3*(i%7-3),z(-7.5,se)),t-te-(i%17)*.09,1.7,3.,1.,(1.5*math.sin(i*2.1),2.*math.cos(i*1.3),4.5))
            po.puff((-7.5,ss+.3*(i%7-3),z(-7.5,ss)),t-ts-(i%17)*.07,1.7,3.2,1.,(1.8*math.sin(i*2.1),2.*math.cos(i*1.3),4.))
        po.fim();gr.jato(0,150,(-7.5,se,z(-7.5,se)),t-te+.1,(1,3,9),3.5);gr.jato(150,260,(-7.5,ss,z(-7.5,ss)),t-ts,(1,3,8),4.)
    return q
def ar(c,t,m,**k):
    a=dict(raiz=(0,0,0),m4=m,h=.93,pes=[(.14,.34,.42),(-.12,-.42,.34)],pes_rot=(-.3,-.9),coluna=(.05,0,0),cabeca=(0,0,0),bracoE=(-.7,.5,0,.7),vento=(0,-1,.1),vf=1.2);a.update(k);c.pose(t,**a)
class Cabo:
    def __init__(s):s.o=B().cyl(.016,.016,1,T(0,0,.5),'metal',8).ob('cabo');s.g=B().cyl(.05,.0,.22,T(0,0,.1),'cobre',10).ob('ponta')
    def set(s,a,b,k=1.):
        b=a+(b-a)*k;d=b-a;L=max(d.length,.01);R=T(*a)@d.to_track_quat('Z','Y').to_matrix().to_4x4();s.o.matrix_world=R@S(1,1,L);s.g.matrix_world=R@T(0,0,L-.1);h=k<=.01;s.o.hide_render=s.g.hide_render=h
@plano('B4',3.2)
def _(D):   # bocarra + salto com arpao (camera lenta no meio)
    ceu(**SOL,planeta=(-1.7,.5,3000,520));tr=Terreno(vale,0,6);z=Z(vale);c=Cacador();costelas(z,[-16,-7],8,13);po=Po(70);f=Fera(1.15);gr=Graos(260,.07);cb=Cabo();g=z(0,8)
    def q(t):
        w=t if t<1.2 else 1.2+(t-1.2)*.42;tj=1.0;y=6.*w;cam=camera((1.5-.3*w,y*.55+7.0,g+.55),(-.15,y*.9+.2,g+1.7+.8*smooth(t,.8,1.8)),25,treme=.12,t=t*2)
        cur=lambda s:np.array([-.5,s,g-4.2+4.9*math.sin(clamp((s+13.)/17.,0,1)*pi*.62)*1.25]);s0=-9+9.3*w;f.set(cur,s0,17,clamp((w-.15)*1.5),t)
        tr.up(lambda x,yy:1.5*np.exp(-((x+.5)**2+(yy+7)**2)/9.))
        if w<tj:andar(c,t,V((0,y,0)),0,y+20,z,1.,vento=(.1,-1,.15),vf=1.25)
        else:
            a=w-tj;m=T(0,y,g+3.6*a-4.2*a*a+.02)@Rz(.35*smooth(a,0,.5))@Rx(-.12+.45*a);u=smooth(a,.0,.18)
            ar(c,t,m,maoD=(.22,.30*u+.15,1.55+.35*u),poloD=(.6,-.5,-.4),cabeca=(.35*u,-.1,0));p=c.anteD@V((0,.066,-.32));cb.set(p,V((3.2,y+9,g+12)),clamp((a-.14)*2.6))
        if w<tj:cb.set(V((0,0,0)),V((0,0,1)),0)
        po.ini(cam);po.passos(y+20,6.,2.7,V((0,-20,0)),0,z,4,.55,.8,(0,-.5,.5))
        for i in range(54):po.puff((-.5+1.8*math.sin(i*2.4),-6.5+1.5*math.cos(i*1.7),g+.3),w-.12-(i%18)*.05,1.9,2.7,1.,(2.5*math.sin(i*2.4),2+2.*math.cos(i*1.7),4.5))
        po.fim();gr.jato(0,260,(-.5,-6,g),w-.05,(0,4,8.5),4.5)
    return q
@plano('B5',4.4)
def _(D):   # balanco no cabo, a fera passa por baixo
    ceu(**SOL,planeta=(-2.6,.30,3000,560));tr=Terreno(vale,0,10);z=Z(vale);c=Cacador();[costelas(z,[y],8,14,1) for y in(-13,-3,8,19,30)];po=Po(80);f=Fera(1.15);gr=Graos(200,.08);cb=Cabo();g=z(0,8);A=V((1.2,8,g+14.5))
    def q(t):
        w=t*.92;th=-.95*math.cos(min(w*1.25,3.0));L=9.3-1.0*smooth(w,0,2.5);p=A+V((-.15,math.sin(th)*L,-math.cos(th)*L));vy=math.sin(min(w*1.25,3.0))
        m=T(*(p+V((-.12,0,-2.05))))@Rz(.10+.25*math.sin(t))@Rx(th*.55+.10);ar(c,t,m,maoD=(.12,.06,1.93),poloD=(.8,-.3,-.3),cabeca=(-.45*(1-smooth(t,1.6,2.6)),-.5,0),
            pes=[(.13,.30+.12*math.sin(t*3),.38),(-.12,-.18-.1*math.sin(t*3+.5),.22)],pes_rot=(-.4,-.8),bracoE=(-.4+.5*math.sin(t*2),.75,0,.6),vento=(.2,-vy-.15,.15),vf=.5+.8*vy)
        cb.set(c.anteD@V((0,.066,-.32)),A);k=smooth(t,0,D)
        cam=camera((9.5,lerp(7,15.5,k),g+lerp(3.2,4.4,k)),p*.72+V((0,5.5*.28,g*.28+.28*2.4))+V((0,0,-.9)),27,treme=.09,t=t*1.6)
        cur=lambda s:np.array([-.4,s,g-3.6+5.7*math.sin(clamp((s+9)/27.,0,1)*pi)]);f.set(cur,-3.+8.6*t,17,.85*(1-smooth(t,1.35,1.62)),t);ti=(18-1.6+3)/8.6
        tr.up(lambda x,yy:1.2*np.exp(-((x+.4)**2+(yy-16.5)**2)/9.)*smooth(t,1.8,2.4))
        po.ini(cam)
        for i in range(24):po.puff((-.4+1.6*math.sin(i*2.4),-6.+1.4*math.cos(i*1.7),g+.3),t+.3-(i%12)*.08,2.,3.,.9,(2*math.sin(i*2.4),2,3.5))
        for i in range(56):po.puff((-.4+1.8*math.sin(i*2.4),16.6+1.5*math.cos(i*1.7),g+.3),t-ti-(i%19)*.07,2.,3.3,1.,(3.*math.sin(i*2.4),2.5*math.cos(i*1.7),4.6))
        po.fim();gr.jato(0,200,(-.4,16.6,g),t-ti,(0,2,8.5),5.)
    return q
@plano('C1',7.0)
def _(D):   # a nave
    FOG.update(cor=(.70,.36,.24),dist=190);ceu(sol_az=1.15,sol_el=.17,forca=4.2,cor=(1.,.6,.34),hor=(.95,.40,.2),topo=(.05,.12,.20),planeta=(2.35,.34,3000,560));Terreno(vale,0,10);z=Z(vale);c=Cacador();n=nave();n.matrix_world=T(1.8,40,5.2)@Rz(pi-.62)@Rx(.30)@Ry(.16)
    pedras(z,16,6,8,30,-5,60);r=rocha(9);r.matrix_world=T(-4.2,19,-.4)@S(1.8,1.4,1.0);po=Po(40);v=luz('POINT',(-4.5,27.,5.),(0,0,0),500,(1,.05,.02),.3)
    def q(t):
        y=1.25*t;k=smooth(t,0,D);v.data.energy=900*(math.sin(t*4.2)>.2);cam=camera((lerp(.5,1.3,k),y-lerp(2.0,4.3,k),z(0,y)+lerp(1.5,1.15,k)),(lerp(.15,.6,k),y+8,z(0,y)+lerp(1.75,3.2,k)),lerp(34,25,k),treme=.03,t=t)
        andar(c,t,V((0,y,0)),0,y+10,z,L=1.38,vento=(.8,-.35,.05),vf=.9);po.ini(cam);po.passos(y+10,1.25,1.38,V((0,-10,0)),0,z,5,.32,.5,(.4,0,.1))
        for i in range(16):
            a=(t*.35+i/16)%1.;po.puff((.5+1.5*math.sin(i),27+math.cos(i*2.),8.6),a*4,4,2.4,.3,(1.6,0,1.9))
        po.fim()
    return q
# ---------------- interior
YP=20.
class Int:
    def __init__(s,copias=False,frente=0.):
        FOG['on']=False;ceu(sol_az=-pi/2-.12,sol_el=.20,forca=5.,cor=(1.,.62,.36),hor=(1.,.5,.28),amb=.5);camara();s.casu=casulo();s.casu.matrix_world=T(0,YP,.05)@Rz(pi);s.tampas=tampa()
        b=B();b.box((60,60,.2),T(0,-31.,-.3),'areia',.01);b.ob('chao')
        s.lz=[luz('AREA',(0,y,4.2),(0,y,0),130,(.25,.75,1.),1.6) for y in(5,11,16.5)]
        s.pl=luz('SPOT',(0,YP-.3,2.3),(0,YP-.35,0),25,(.35,.85,1.),.12,2.2);s.key=luz('SPOT',(1.8,YP-3.6,3.6),(0,YP-.8,1.3),190,(1,.72,.45),.25,1.0);s.rim=luz('AREA',(-2.6,YP-.8,2.6),(0,YP-1.2,1.2),45,(.2,.7,1),.8)
        s.e0=130;s.po=Po(26,'vapor');s.al=0;s.f=feixe(1.9,16,'feixe');s.f.matrix_world=T(0,-1.2,2.3)@Rx(1.52)@S(1,1,1);s.f.color=(1,1,1,.16)
        s.cop=[];r=random.Random(3)
        if copias:
            m=Cacador(True,False);m.pose(0,(0,0,0),h=.945,cabeca=(-.32,.1,.06),coluna=(.08,0,0),bracoD=(.03,.1,0,.18),bracoE=(.03,.1,0,.18),pes=[(.12,.02,.092),(-.12,.0,.092)])
            for i in range(14):
                x=(1 if i%2 else -1)*2.95;y=YP-3.6-(i//2)*2.3;G=T(x,y,.05)@Rz(pi/2 if x>0 else -pi/2);inst(s.casu,G)
                for o in m.p.values():inst(o,G@T(0,.05,.22)@Rz(r.uniform(-.1,.1))@o.matrix_world)
                for w in s.tampas[:1]:inst(w,G)
                l=luz('POINT',G@V((0,.38,2.15)),(0,0,0),0,(.3,.85,1),.10);l2=luz('POINT',G@V((0,.95,1.9)),(0,0,0),0,(.3,.85,1),.25);s.cop.append((l,l2,i//2))
            m.esconder()
    def tampa(s,abre=0,limpo=0):
        for o in s.tampas:o.matrix_world=T(0,YP,.05+1.9*abre)@Rz(pi)
        s.tampas[1]['limpo']=limpo;s.tampas[1].update_tag()
    def alarme(s,t,on=1.):
        k=.25+.75*(.5+.5*math.sin(t*7.5))
        for l in s.lz:l.data.color=(lerp(.25,1,on),lerp(.75,.04,on),lerp(1.,.02,on));l.data.energy=lerp(s.e0,190*k,on)
        for a,b,_ in s.cop:a.data.color=b.data.color=(lerp(.3,1,on),lerp(.85,.08,on),lerp(1,.05,on))
chao0=lambda x,y:.06
@plano('C2',5.2)
def _(D):   # silhueta na porta
    I=Int();c=Cacador();I.tampa();I.key.data.energy=0
    def q(t):
        y=-1.2+1.05*t;k=smooth(t,0,D);cam=camera((.55,lerp(8.2,9.6,k),lerp(.75,1.35,k)),(0,y,1.35),lerp(34,38,k),treme=.02,t=t,foco=(0,y,1.3),fstop=2.2)
        andar(c,t,V((0,y,0)),0,y+10,chao0,L=1.25,vento=(.1,.5,0),vf=.35,cabeca=(-.02,.5*math.sin(t*1.3),0),bracoD=(1.15*smooth(t,.6,1.6)+.1,.12,0,.5));I.po.ini(cam)
        for i in range(12):I.po.puff((1.2*math.sin(i*2.),y+1.5*math.cos(i*3.)-1,.3),(t*.5+i/12)%1*2.5,2.5,1.3,.25,(.2,.4,.15))
        I.po.fim()
    return q
@plano('C3',5.0)
def _(D):   # limpa a geada
    I=Int();c=Cacador();z=Cacador(True,False);MATS['luz_ambar'].node_tree.nodes['Emission'].inputs[1].default_value=0;z.pose(0,(0,YP-.02,.22),pi,h=.945,cabeca=(-.30,0,.05),coluna=(.06,0,0),bracoD=(.03,.1,0,.18),bracoE=(.03,.1,0,.18))
    def q(t):
        k=smooth(t,0,D);w=smooth(t,1.7,3.6);I.tampa(0,.05+.36*w);y=YP-lerp(2.3,1.22,smooth(t,0,1.4))
        camera((lerp(-1.55,-1.05,k),YP-lerp(3.2,2.55,k),lerp(1.35,1.72,k)),(.05,YP-.75,1.35),lerp(30,38,k),treme=.02,t=t,foco=(0,YP-.65,1.55),fstop=2.4)
        u=smooth(t,1.1,1.75);wx=.20*math.sin(max(0,t-1.75)*5.0);mao=V((.10+wx,YP-.64,1.50+.09*math.cos(max(0,t-1.75)*5.0)))
        kw=dict(vento=(0,-.3,0),vf=.15,cabeca=(-.05,0,.05*math.sin(t*2)))
        if t<1.4:andar(c,t,V((0,y,0)),0,(y-YP)*1.+12,chao0,L=1.15,**kw)
        else:parado(c,t,(0,y),0,chao0,coluna=(.12*u,.12*u,0),maoD=V((.25,y+.3,1.1)).lerp(mao,u),poloD=(.7,-.4,-.7),maorD=(.5*u,0,0),**kw)
    return q
@plano('C4',4.6)
def _(D):   # o rosto e o dele
    I=Int();z=Cacador(True,False);I.key.data.energy=35;MATS['luz_ambar'].node_tree.nodes['Emission'].inputs[1].default_value=0;gl=luz('POINT',(.0,YP-.45,1.75),(0,0,0),0,(1.,.4,.08),.06)
    def q(t):
        on=smooth(t,1.55,1.62)*(.35 if 1.7<t<1.8 else 1)*(.2 if 1.95<t<2.02 else 1);MATS['luz_ambar'].node_tree.nodes['Emission'].inputs[1].default_value=3.6*on;gl.data.energy=1.2*on
        I.tampa(0,.82);r=smooth(t,1.6,2.5);z.pose(t,(0,YP-.02,.22),pi,h=.945,cabeca=(lerp(-.30,.02,r),0,lerp(.09,-.03,r)),coluna=(.05,0,0),bracoD=(.03,.1,0,.18),bracoE=(.03,.1,0,.18))
        k=smooth(t,0,D);camera((lerp(-.32,-.10,k),YP-lerp(1.75,1.22,k),lerp(1.78,1.80,k)),(0,YP,1.79),45,treme=.010+.05*(1.55<t<1.85),t=t*2,foco=(0,YP-.15,1.8),fstop=3.2)
    return q
@plano('C5',5.0)
def _(D):   # frente a frente
    I=Int();c=Cacador();z=Cacador(True);I.key.data.energy=330
    def q(t):
        a=smooth(t,.15,1.3);I.tampa(a,.82);k=smooth(t,0,D);s=smooth(t,1.2,2.5);yz=YP-.02-.42*s;yv=YP-1.62-.22*smooth(t,.5,1.1)
        cam=camera((lerp(3.45,3.1,k),YP-lerp(1.75,1.35,k),1.50),(0,YP-lerp(.95,1.08,k),1.38),30,treme=.018,t=t,foco=(0,YP-1.,1.5),fstop=3.)
        parado(c,t,(0,yv),0,chao0,cabeca=(.03,0,.04),coluna=(-.06*a,0,0),bracoD=(.9*a,.2,0,.8),vento=(0,-1,0),vf=.15+.5*a*(1-smooth(t,1.5,3)))
        z.pose(t,(0,yz,lerp(.22,.06,s)),pi,h=.94,cabeca=(.02,.05*math.sin(t),.10*math.sin(t*1.1)),coluna=(lerp(.05,.16,s)+.03*math.sin(t*2),0,.04*s),bracoD=(.1,.15,0,.4),bracoE=(.1,.15,0,.4),pes=[(.13,.12*s,.092),(-.13,-.08*s,.092)],vento=(0,-.4,0),vf=.2);I.po.ini(cam)
        for i in range(26):I.po.puff((.5*math.sin(i*2.),YP-.55,.35+.075*i),t-.1-(i%6)*.12,2.4,.8,.45,(-.5+.4*math.sin(i*3.),-.9,-.6))
        I.po.fim()
    return q
@plano('C6',7.6)
def _(D):   # a camara dos cem
    I=Int(True);c=Cacador();z=Cacador(True);I.key.data.energy=30
    for l in I.lz:l.data.energy=45
    def q(t):
        I.tampa(1,.8);k=smooth(t,1.2,D)
        for a,b,i in I.cop:
            on=smooth(t,1.5+i*.42,1.56+i*.42);a.data.energy=20*on;b.data.energy=38*on
        giro=smooth(t,.5,1.4);cam=camera((lerp(.75,.05,k),YP-lerp(.45,.80,k),lerp(1.75,2.95,k)),(lerp(.05,0,k),YP-lerp(2.6,8,k),lerp(1.5,.75,k)),lerp(30,21,k),treme=.02,t=t)
        parado(c,t,(.28,YP-2.45),pi*giro,chao0,vento=(0,-.2,0),vf=.12,cabeca=(.05,lerp(0,.55*math.sin((t-2)*1.1),smooth(t,1.6,2.2)),0),coluna=(-.03,0,0));z.pose(t,(-.55,YP-1.75,.06),pi-.25,h=.94,cabeca=(-.05,-.15,.05),coluna=(.12,0,0),vento=(0,-.2,0),vf=.12)
    return q
@plano('D1',5.6)
def _(D):   # corretor: queima de arquivo
    I=Int(True);c=Cacador();z=Cacador(True);H=Holo(.60)
    for a,b,i in I.cop:a.data.energy=16;b.data.energy=14
    def q(t):
        I.tampa(1,.8);al=smooth(t,3.0,3.2);I.alarme(t,al);I.key.data.energy=lerp(45,12,al);k=smooth(t,0,D);cam=camera((lerp(1.0,.7,k),YP-lerp(4.3,3.9,k),1.35),(-.18,YP-1.6,1.50),lerp(31,35,k),treme=.02+.05*al,t=t*2)
        u=smooth(t,.0,.5);parado(c,t,(.30,YP-1.9),pi+.12,chao0,maoE=V((.10,YP-2.32,lerp(1.,1.18,u))),poloE=(-.9,-.3,-.7),cabeca=(lerp(-.2,.05,al),.15*(1-al)+.5*al,0),vento=(0,-.2,0),vf=.12)
        z.pose(t,(-.55,YP-1.55,.06),pi-.12,h=.94,cabeca=(-.05,lerp(-.35,0,al),.05),coluna=(.08,0,0),vento=(0,-.2,0),vf=.12);H.set(c.anteE@V((0,.085,-.145)),cam,smooth(t,.4,.7)*(1-smooth(t,D-1.0,D-.85)),t,1.)
    return q
@plano('D2',4.4)
def _(D):   # drones entram
    I=Int(True);ds=[drone()];ds+=[inst(ds[0],Matrix()) for _ in range(4)];fx=[feixe(.75,7,'feixe_v') for _ in ds];sp=[luz('SPOT',(0,0,0),(0,1,0),420,(1,.08,.04),.06,.34) for _ in ds]
    for a,b,i in I.cop:a.data.energy=10;b.data.energy=9
    c=Cacador();z=Cacador(True)
    def q(t):
        I.tampa(1,.8);I.alarme(t);cam=camera((.0,16.9,lerp(1.35,1.55,t/D)),(0,4,lerp(1.7,2.05,t/D)),29,treme=.05,t=t*1.5)
        for i,(d,f,s) in enumerate(zip(ds,fx,sp)):
            tt=t-.25-i*.32;u=1-(1-clamp(tt/2.6))**2.2;x=[0,-1.5,1.5,-.8,.95][i];zz=[2.1,2.5,2.35,3.3,3.2][i];p=V((x*smooth(u,.25,.7),lerp(-7,[8.6,7.2,6.6,5.,4.6][i],u),lerp(1.9,zz,smooth(u,.3,.8))+.06*math.sin(t*3+i*2)))
            m=T(*p)@Rz(.35*math.sin(t*1.6+i*1.9))@Rx(-.30+.12*math.sin(t*2+i)+.25*(1-u));d.matrix_world=m@S(1.05);q2=m@T(0,.36,-.02)@Rx(pi/2);f.matrix_world=q2;f.color=(1,1,1,.55);s.matrix_world=q2
        parado(c,t,(.55,14.4),pi,chao0,bracoD=(.5+.9*smooth(t,1,1.8),.15,0,.4),vento=(0,.6,0),vf=.04);z.pose(t,(-.55,14.6,.06),pi,h=.92,bracoD=(.5+.9*smooth(t,1.3,2.1),.15,0,.4),vento=(0,.6,0),vf=.04)
    return q
@plano('D3',6.6)
def _(D):   # costas com costas
    I=Int(True);c=Cacador();z=Cacador(True);d0=drone();ds=[d0]+[inst(d0,Matrix()) for _ in range(3)];sp=[luz('SPOT',(0,0,0),(0,1,0),240,(1,.10,.05),.06,.5) for _ in ds];Y=13.
    for a,b,i in I.cop:a.data.energy=12;b.data.energy=12
    wl=luz('AREA',(0,Y-3.4,2.6),(0,Y,1.3),120,(1,.75,.55),1.2)
    def q(t):
        I.tampa(1,.8);I.alarme(t);k=t/D;a=-1.95+.85*smooth(k);r=lerp(3.5,2.9,k);cam=camera((r*math.cos(a),Y+r*math.sin(a),lerp(1.15,1.35,k)),(0,Y,1.42),31,treme=.03,t=t*1.4)
        u=smooth(t,.2,1.0);w=smooth(t,3.6,4.1)
        parado(c,t,(.23,Y),-pi/2-.35,chao0,maoD=V((.72,Y-.42,lerp(1.05,1.42,u))),poloD=(.6,-.4,-.7),bracoE=(.5,.3,0,1.1),cabeca=(0,.75*smooth(t,.9,1.3)*(1-w)+.1,0),coluna=(-.02,-.1,0),h=.90,pes=[(.17,.2,.092),(-.17,-.16,.092)],vento=(0,.5,0),vf=.2)
        parado(z,t+1,(-.23,Y),pi/2+.35,chao0,maoD=V((-.75,Y-.30,lerp(1.05,1.40,u))),poloD=(.6,-.4,-.7),bracoE=(.5,.3,0,1.1),cabeca=(0,-.7*smooth(t,3.0,3.4)*(1-smooth(t,5.6,6.)),.05),coluna=(.02,.1,0),h=.90,pes=[(.17,.2,.092),(-.17,-.16,.092)],vento=(0,.5,0),vf=.2)
        for i,(d,s) in enumerate(zip(ds,sp)):
            an=[1.2,1.95,2.6,.55][i]+.15*math.sin(t*.7+i);p=V((2.9*math.cos(an),Y+4.6*math.sin(an),2.75+.4*(i%2)+.08*math.sin(t*3+i)));m=T(*p)@Matrix.Rotation(math.atan2(-(0-p.x),(Y-p.y)),4,'Z')@Rx(-.38);d.matrix_world=m;s.matrix_world=m@T(0,.36,0)@Rx(pi/2)
    return q
@plano('D4',1.9)
def _(D):   # arpao na camera
    I=Int(True);c=Cacador();z=Cacador(True);Y=13.
    for a,b,i in I.cop:a.data.energy=14;b.data.energy=14
    luz('AREA',(0,Y-3,2.4),(0,Y,1.4),120,(1,.75,.55),1.2);cb=Cabo()
    def q(t):
        I.tampa(1,.8);I.alarme(t+.3);camera((.05,Y-1.95,1.35),(0,Y,1.50),30,treme=.03+.2*(t>1.35),t=t*3,foco=(0,Y-.5,1.5),fstop=3.);u=smooth(t,.0,.45);rec=.12*math.exp(-9*(t-1.35)) if t>1.35 else 0
        parado(c,t,(.30,Y),pi+.12,chao0,maoD=V((.10,Y-.60*u-.1+rec,1.44)),poloD=(.8,-.2,-.6),coluna=(.05,.2,0),h=.92,vento=(0,.6,0),vf=.3)
        parado(z,t+1,(-.36,Y+.05),pi-.10,chao0,maoD=V((-.50,Y-.58*u-.1+rec,1.42)),poloD=(.8,-.2,-.6),coluna=(.05,.2,0),h=.92,vento=(0,.6,0),vf=.3)
        p=c.anteD@V((0,.066,-.33));cb.set(p,V((.05,Y-1.95,1.42)),clamp((t-1.35)*5.5,0,.93))
    return q
ORDEM=['A1','A2','A3','A4','A5','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6','D1','D2','D3','D4']
def rodar(P,args):
    out=args[0];os.makedirs(out,exist_ok=True);am=int(os.environ.get('AM','12'));esc=float(os.environ.get('ESC','1'))
    import json;DU=json.load(open(os.environ['DUR'])) if 'DUR' in os.environ else {}
    for a in args[1:]:
        q=a.split(':');nm=q[0];d=DU.get(nm,P[nm][0]);n=round(d*FPS);r=range(*(int(x) if x else e for x,e in zip((q[1:]+['','',''])[:3],(0,n,1))))
        falta=[i for i in r if i<n and not os.path.exists(f'{out}/{nm}_{i:04d}.png')]
        if not falta:continue
        FOG.update(cor=(.80,.42,.24),dist=230.,on=True);sc=limpar();sc.cycles.samples=am;sc.render.resolution_x=int(720*esc);sc.render.resolution_y=int(1280*esc);f=P[nm][1](d)
        for i in falta:
            t0=time.time();f(i/FPS);sc.cycles.seed=i;sc.render.filepath=f'{out}/tmp_{nm}.png';bpy.ops.render.render(write_still=True);os.replace(f'{out}/tmp_{nm}.png',f'{out}/{nm}_{i:04d}.png');print('Q',nm,i,n,round(time.time()-t0,2),flush=True)
if __name__=='__main__':rodar(P,sys.argv[1:])

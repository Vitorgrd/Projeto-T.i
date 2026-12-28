"""MARCA ZERO - Episodio 4: O PRECO. Uso: python episodio4.py SAIDA PLANO[:ini:fim:passo] ..."""
import episodio3 as e3
from episodio3 import *
P={}
def plano(nome,dur):
    def f(g):P[nome]=(dur,g);return g
    return f
AMB,CIA,VER,BRA,LAR=(1.,.25,.015),(.05,.60,1.),(1.,.03,.015),(.80,.90,1.),(1.,.33,.06);FL=.08
mix=lambda a,b,k:tuple(lerp(p,q,k) for p,q in zip(a,b))
def pinta(l,cor,f):l.e.inputs[0].default_value=(*cor,1);l.e.inputs[1].default_value=f
def poco(x,y):
    k=np.clip((np.hypot(x,y)-12)/14,0,1);k=k*k*(3-2*k);return vale(x,y)*k
def tinge(obs,nome,f,lasca=None):
    """copia do material com a cor escurecida, so nestes objetos"""
    b=M(nome);m=b.copy()
    for n in m.node_tree.nodes:
        if n.type=='VALTORGB':
            for e in n.color_ramp.elements:
                r,g,bl,_=e.color
                if abs(r-bl)>.01:e.color=(r*f[0],g*f[1],bl*f[2],1)
        if lasca and n.type=='MIX' and not n.inputs[7].is_linked:n.inputs[7].default_value=(*lasca,1)
    for me in {o.data for o in obs}:
        for i,q in enumerate(me.materials):
            if q==b:me.materials[i]=m
class Faisca(Fagulhas):
    """fagulhas finas, para planos fechados"""
    def fim(s,e=.30):
        super().fim()
        for o in s.o[:s.i]:o.matrix_world=o.matrix_world@S(e)
class Um:
    """a primeira copia: ceramica queimada, capa preta, lente branca"""
    def __init__(s):
        s.c=c=Cacador(True);ob=list(c.p.values());tinge(ob,'ceramica2',(.16,.12,.11),(.30,.10,.04));tinge(ob+[p.o for p in c.lenco],'lenco',(.07,.10,.30));tinge(ob,'laranja',(.25,.12,.2));tinge(ob+[c.saia.o],'tecido2',(.3,.3,.32))
        s.l=Lente(ob,'luz_ambar');s.s=Selo('1');s.s.on(True);s.luz(1.)
    def luz(s,f,cor=BRA):pinta(s.l,cor,5.*f)
    def pose(s,*a,**k):s.c.pose(*a,**k);s.s.set(s.c)
    def on(s,v):s.c.esconder(not v);s.s.on(v)
def elenco(um=True):
    """Vask (cabeca e corpo com luzes separadas), Zero, Um"""
    c=Cacador();z=Cacador(True);lh=Lente([c.p['cabeca']],'luz_ciano');lb=Lente([o for n,o in c.p.items() if n!='cabeca'],'luz_ciano');sv=Selo('101');sz=Selo('0');sv.on(True);sz.on(True);u=None
    if um:u=Um()
    def fim():sv.set(c);sz.set(z)
    return c,z,lh,lb,fim,u
class Templo:
    """monolitos em circulo; no chao, a marca: um anel cortado"""
    def __init__(s,m4=Matrix(),n=13,falta=lambda a:False):
        b=B();b.cyl(9.2,9.0,.5,T(0,0,FL-.25),'casco_int',96);b.torus(9.1,.10,T(0,0,FL-.03),'escuro',96,8);b.torus(5.5,.30,T(0,0,FL-.24)@Rz(.62),'escuro',96,10,5.1);b.torus(3.1,.06,T(0,0,FL-.02),'escuro',72,8)
        b.cyl(1.55,1.45,.22,T(0,0,FL+.11),'escuro',64);b.cyl(1.12,1.05,.22,T(0,0,FL+.33),'metal',64);b.torus(1.12,.03,T(0,0,FL+.44),'cobre',64,8);s.ch=b.ob('piso');s.ch.matrix_world=m4
        b=B();b.torus(5.5,.10,T(0,0,FL+.01)@Rz(.62),'luz_ambar',96,8,5.1);b.torus(1.50,.022,T(0,0,FL+.22),'luz_ambar',64,8);b.cyl(.34,.34,.03,T(0,0,FL+.445),'luz_ambar',40);a=b.ob('marca');a.matrix_world=m4;s.la=Lente([a],'luz_ambar');s.a=a
        b=B();b.loft([(-1.5,1.25,.75),(0,1.2,.70),(4.5,1.02,.58),(7.6,.80,.42),(8.6,.42,.20)],'couraca',p=5.,seg=40);mo=b.ob('mono',30);b=B()
        for z0,h in((.6,1.7),(2.7,.5),(3.6,2.6)):b.box((.07,.05,h),T(0,.725-.030*(z0+h/2),z0+h/2)@Rx(.030),'luz_ambar',.01)
        li=b.ob('risco');s.ll=Lente([li],'luz_ambar');r=random.Random(3);s.m=[];pr=True
        for i in range(n):
            a=-pi/2+2*pi*(i+.5)/n
            if falta(a):continue
            R=11.4+r.uniform(-.4,.4);e=r.uniform(.86,1.14);m=m4@T(R*math.cos(a),R*math.sin(a),0)@Rz(a+pi/2+r.uniform(-.08,.08))@Rx(.07+r.uniform(-.02,.04))@S(1,1,e)
            if pr:mo.matrix_world=li.matrix_world=m;pr=False
            else:inst(mo,m);inst(li,m)
    def cor(s,c,f=1.,g=None):pinta(s.ll,c,3.*f);pinta(s.la,c,3.4*(f if g is None else g))
def sitio(sol_az=2.2,sol_el=.20,planeta=(1.35,.36,3000,600),um=True,po=40,forca=4.4,**k):
    ceu(sol_az=sol_az,sol_el=sol_el,forca=forca,planeta=planeta);Terreno(poco,0,0);t=Templo(**k);t.cor(AMB,.8);return (t,*elenco(um),Po(po))
chao=lambda x,y:FL
def ajoelha(c,t,pos,yaw,k=1.,**q):
    a=dict(h=lerp(.93,.48,k),coluna=(.05+.42*k,0,0),cabeca=(-.05-.2*k,0,0),pes=[(.16,.05+.30*k,.092),(-.16,-.05-.32*k,.092+.05*k)],pes_rot=(0,-.9*k),bracoD=(.05+.35*k,.18,0,.3),bracoE=(.05+.45*k,.2,0,.4),vento=(.4,-.4,.05),vf=.5);a.update(q);c.pose(t,(pos[0],pos[1],FL),yaw,**a)
def vento_chao(po,t,n,R=7.,al=.16):
    for i in range(n):a=(t*.22+i*.171)%1.;an=i*2.4;po.puff((R*math.cos(an)-3+6*a,R*.8*math.sin(an),FL+.2),a*4.5,4.5,2.2,al,(.5,.1,.1))
# ================================================= ATO 1
@plano('A1',5.2)
def _(D):   # a lente vermelha
    ceu(sol_az=2.2,sol_el=.14,forca=4.4,cor=(1.,.62,.36),planeta=(-1.55,.32,3000,560));ter=Terreno(vale,0,20);z=Z(vale);c,zr,lh,lb,mk,_u=elenco(False);X=Montaria(z,v=8.5);costelas(z,[-30,-14,2,18,34,50],10,14);gl=luz('POINT',(0,0,0),(0,0,0),0,VER,.05);po=Po(70)
    def q(t):
        f=.9+.35*math.sin(t*9)*(t<4)+.9*math.exp(-5*t);pinta(lh,VER,5.*f);pinta(lb,VER,3.*f);X.set(t);ter.up(X.bojo);k=smooth(t,0,D);l=smooth(t,2.0,2.5);tr=.02*(math.sin(t*33)+.7*math.sin(t*47))*l
        X.montar(c,zr,t,dict(cabeca=(-.02-.12*l+tr*2,.18*math.sin(t*2.6)*l,.10*math.sin(t*3.1)*l),coluna=(.12+.10*l+tr,0,.03*math.sin(t*2.1))),dict(cabeca=(-.12,-.55*smooth(t,.2,.6),0),coluna=(.22,-.25*smooth(t,.2,.6),.16)));mk()
        L=c.C@V((.03,.17,.14));gl.location=c.C@V((.03,.24,.14));gl.data.energy=1.3*f;m=X.lugar(2.1).to_3x3();cam=camera(L+m@V((lerp(.95,.55,k),lerp(1.85,1.35,k),lerp(.10,.02,k))),L+m@V((lerp(-.16,-.08,k),-.35,-.16)),lerp(30,34,k),treme=.03,t=t*1.6,foco=L,fstop=5.);po.ini(cam);X.poeira(po,t,70);po.fim()
    return q
@plano('A2',5.4)
def _(D):   # toda coleira tem duas pontas
    ceu(sol_az=.75,sol_el=.24,forca=4.6,planeta=(-2.95,.26,3000,600));ter=Terreno(vale,0,20);z=Z(vale);c,zr,lh,lb,mk,_u=elenco(False);X=Montaria(z,v=9.);po=Po(90);pedras(z,26,6,12,36,-20,90,1.);costelas(z,[-20,4,28,52],11,14);pinta(lh,VER,5.);pinta(lb,VER,3.)
    def q(t):
        X.set(t);ter.up(X.bojo);k=smooth(t,0,D);p=X.lugar(2.75).translation;u=smooth(t,1.7,2.2);v=smooth(t,2.6,3.0);mz=X.lugar(3.45)
        kz=dict(cabeca=(-.18,lerp(-.35,-.05,u),0));
        if u>.01:kz.update(maoD=mz@V((lerp(.26,.24,u),lerp(.62,.93,u),lerp(.92,1.26,u))),maorD=(0,0,0))
        X.montar(c,zr,t,dict(cabeca=(-.10+.12*v,-.75*smooth(t,.7,1.1)*(1-v),0)),kz);mk()
        cam=camera((p.x+lerp(3.7,3.0,k),p.y+lerp(1.9,1.1,k),p.z+lerp(.75,1.15,k)),(p.x,p.y+lerp(.25,.10,k),p.z+lerp(.70,.90,k)),lerp(27,31,k),treme=.09,t=t*2.);po.ini(cam);X.poeira(po,t,90);po.fim()
    return q
@plano('A3',6.4)
def _(D):   # os monolitos no horizonte
    YT=118.;ceu(sol_az=pi/2-.16,sol_el=.10,forca=4.8,cor=(1.,.58,.32),hor=(1.,.42,.20),topo=(.05,.11,.20),planeta=(pi/2+.20,.33,3000,680));ter=Terreno(vale,0,44);z=Z(vale);c,zr,lh,lb,mk,_u=elenco(False);X=Montaria(z,v=10.);po=Po(90);te=Templo(T(0,YT,.1)@S(1.35,1.35,1.9));te.cor(VER,1.6);pedras(z,24,8,14,36,0,120,.9);pinta(lh,VER,5.);pinta(lb,VER,3.);costelas(z,[20,42],11,14)
    def q(t):
        X.set(t);ter.up(X.bojo);k=smooth(t,0,D);p=X.lugar(2.6).translation;X.montar(c,zr,t);mk();te.cor(VER,1.6+.8*math.sin(t*5));cam=camera((p.x+lerp(1.1,-.3,k),p.y-lerp(4.2,7.0,k),p.z+lerp(1.3,2.2,k)),(p.x*.5,p.y+12,p.z+lerp(1.7,2.5,k)),lerp(29,33,k),treme=.07,t=t*1.6);po.ini(cam);X.poeira(po,t,90);po.fim()
    return q
def salto(a,b,T0,u):
    """parabola de a ate b em T0 s"""
    g=9.8;v=(b-a)/T0+V((0,0,g*T0/2));u=min(u,T0);return a+v*u-V((0,0,g*u*u/2))
@plano('A4',5.0)
def _(D):   # a fera salta sobre o templo; os dois pulam
    ceu(sol_az=2.45,sol_el=.24,forca=4.6,planeta=(-1.95,.42,3000,600));ter=Terreno(poco,0,0);z=Z(poco);te=Templo();te.cor(VER,1.6);c,zr,lh,lb,mk,_u=elenco(False);pinta(lh,VER,5.);pinta(lb,VER,3.);X=Montaria(z,1.15,13.,-26.);po=Po(120);gr=Graos(200,.07);TJ=1.35;T0=1.15
    X.cur=lambda s:np.array([.0,s,15.5*math.cos(clamp((s+3.)*pi/46.,-1.7,1.7))-1.5])
    X.set(TJ);pv=X.lugar(2.1).translation.copy();X.set(TJ+.10);pz=X.lugar(3.45).translation.copy();AV,AZ=V((.75,-4.3,FL)),V((-.75,-5.2,FL))
    def salta(ch,t,t0,p0,al,yaw):
        a=t-t0
        if a<T0:
            q=salto(p0,al,T0,a);u=a/T0;ar(ch,t,T(*q)@Rz(yaw*u)@Rx(-.25*math.sin(u*pi)),pes=[(.14,lerp(.35,.20,u),lerp(.45,.12,u)),(-.13,lerp(-.35,-.18,u),lerp(.40,.12,u))],pes_rot=(-.3,-.7*(1-u)),bracoD=(.6,.9,0,.7),bracoE=(.5,1.1,0,.6),cabeca=(-.25*u,0,0),vento=(0,-.5,.75),vf=1.2)
        else:
            w=a-T0;d=smooth(w,0,.10)*(1-smooth(w,.55,1.35));ch.pose(t,al,yaw,h=lerp(.93,.50,d),coluna=(.05+.55*d,0,0),cabeca=(-.02-.35*d+.0*w,0,0),pes=[(.17,.10+.18*d,.092),(-.17,-.10-.22*d,.092+.05*d)],pes_rot=(0,-.8*d),maoE=(lerp(-.27,-.24,d),lerp(.12,.40,d),lerp(.88,.14,d)),poloE=(-.9,-.3,-.2),bracoD=(-.2+.0*d,.5*d+.15,0,.4),vento=(.3,-.4,.5*(1-smooth(w,0,.8))+.05),vf=1.-.4*smooth(w,0,1.))
    def q(t):
        X.set(t,.5);ter.up();mv=pv
        if t<TJ+.1:X.montar(c,zr,t)
        if t>=TJ:salta(c,t,TJ,pv,AV,.0)
        if t>=TJ+.1:salta(zr,t,TJ+.1,pz,AZ,.0)
        h=t<TJ;X.cb.o.hide_render=X.cb.g.hide_render=X.cb2.o.hide_render=X.cb2.g.hide_render=not h;mk()
        al=V((0,lerp(-14,-4.6,smooth(t,.3,2.3)),lerp(8.5,1.15,smooth(t,1.2,2.55))));k=smooth(t,2.4,D);cam=camera((lerp(1.0,.35,k),lerp(-.4,-1.0,smooth(t,.9,D)),lerp(.95,1.10,k)),al,lerp(20,28,smooth(t,1.4,2.7)),treme=.08+.25*math.exp(-6*abs(t-TJ-T0))+.12*(t<2.),t=t*2.2);po.ini(cam)
        for i in range(34):an=i*2.4;po.puff((AV.x,AV.y,FL),t-TJ-T0-(i%5)*.02,1.4,.95,.55,(2.2*math.cos(an),2.2*math.sin(an),.7))
        for i in range(34):an=i*2.4+1;po.puff((AZ.x,AZ.y,FL),t-TJ-.1-T0-(i%5)*.02,1.4,.95,.55,(2.2*math.cos(an),2.2*math.sin(an),.7))
        for i in range(40):po.puff((2.*math.sin(i*2.4),-20+1.6*math.cos(i*1.7),.5),t+.45-(i%14)*.06,2.4,3.4,.9,(2.4*math.sin(i*2.4),2.,5.))
        po.fim();gr.jato(0,200,(0,-16,6),t-.1,(0,8.,3.),6.,.8)
    return q
# ================================================= ATO 2
@plano('B1',5.8)
def _(D):   # do alto: o chao e a marca
    te,c,zr,lh,lb,mk,_u,po=sitio(sol_az=2.5,sol_el=.24,um=False);pinta(lh,VER,2.);pinta(lb,VER,2.)
    def q(t):
        k=smooth(t,0,D);cam=camera((lerp(3.6,1.6,k),lerp(-12.5,-11.0,k),lerp(20.,12.5,k)),(0,lerp(-.6,-2.6,k),0),lerp(24,27,k),treme=.02,t=t);te.cor(AMB,.5+.25*math.sin(t*1.8),.9+.4*math.sin(t*1.8));v=.75;y=-7.6+v*t
        andar(c,t,V((.62,y,FL)),0,v*t+9,chao,0.,vento=(.5,-.4,.05),vf=.6,cabeca=(.05,-.35*math.sin(t*1.2),0));andar(zr,t+.4,V((-.62,y-.35,FL)),0,v*t+9.45,chao,0.,vento=(.5,-.4,.05),vf=.6,cabeca=(-.12,.45*math.sin(t*1.1+1),0));mk();po.ini(cam);vento_chao(po,t,30);po.fim()
    return q
class Mascara:
    def __init__(s,e=8.6):s.H=Holo(e);s.H.l.data.energy=0;s.l=luz('POINT',(0,-.6,4.2),(0,0,0),0,(.12,.65,1.),1.2);s.fx=luz('AREA',(0,-1.6,2.),(0,-5,1.2),0,(.12,.65,1.),2.)
    def set(s,cam,on,t,fala=1.,falha=0.,baixa=0.):
        j=falha*math.sin(t*71)*.35;s.H.set((j,.2,.75-baixa),cam,on,t*.7,fala);s.H.c.hide_render=True;s.H.l.data.energy=0;e=on*(.9+.1*math.sin(t*33));s.l.data.energy=420*e;s.fx.data.energy=160*e
        if falha:s.H.o.matrix_world=s.H.o.matrix_world@S(1+.35*falha*abs(math.sin(t*53)),1,1-.25*falha*abs(math.sin(t*37)))
@plano('B2',7.0)
def _(D):   # Orrun surge do pedestal
    te,c,zr,lh,lb,mk,_u,po=sitio(um=False,planeta=(2.35,.30,3000,480));H=Mascara();sol=[o for o in bpy.data.objects if o.name.startswith('sol')][0]
    def q(t):
        on=smooth(t,.35,.95)*(.35 if .60<t<.66 else 1);k=smooth(t,0,D);cam=camera((lerp(.55,-.35,k),lerp(-10.4,-8.6,k),lerp(1.35,.85,k)),(0,0,lerp(2.1,3.2,smooth(t,.2,2.))),lerp(25,26,k),treme=.02+.12*on*math.exp(-1.3*max(0,t-.5)),t=t*1.5);sol.data.energy=lerp(4.4,2.0,on);H.set(cam,on,t,1. if t>1.1 else 0);te.cor(mix(AMB,CIA,on),.8+.9*on)
        r=smooth(t,5.1,5.25);pinta(lh,VER,2.+4*r);pinta(lb,VER,2.+3*r);g=smooth(t,.4,1.);s=.012*math.sin(t*38)*r;b=smooth(t,5.3,6.6)
        c.pose(t,(.62,-5.2,FL),0,h=lerp(.93,.80,b),cabeca=(.30*g-.35*b,.0,.04+s*3),coluna=(-.05*g+s+.25*b,0,0),pes=[(.17,-.10+.25*b,.092),(-.17,.12-.25*b,.092)],pes_rot=(0,-.4*b),bracoD=(.1,.2+.2*r,0,.4+.6*r),bracoE=(.1,.2+.2*r,0,.4+.6*r),vento=(.3,-.7,.05),vf=.7);zr.pose(t,(-.62,-5.0,FL),0,h=.93,cabeca=(.30*g,-.7*smooth(t,5.6,6.)*1.,0),coluna=(-.06*g,0,0),pes=[(.15,-.12,.092),(-.15,.12,.092)],bracoD=(.2,.2,0,.5),bracoE=(.1,.2,0,.4),vento=(.3,-.7,.05),vf=.7);mk()
        po.ini(cam)
        for i in range(40):an=i*2.4;po.puff((1.8*math.cos(an),1.8*math.sin(an),FL+.1),t-.42-(i%8)*.03,2.2,1.6,.5,(3.2*math.cos(an),3.2*math.sin(an),.6))
        po.fim()
    return q
@plano('B3',4.6)
def _(D):   # de joelhos; Zero atira no projetor
    te,c,zr,lh,lb,mk,_u,po=sitio(um=False,planeta=(-1.35,.34,3000,560),po=30);te.cor(CIA,1.7);luz('AREA',(0,-1.2,3.2),(0,-4.8,1.),150,(.12,.65,1.),2.4);cb=Cabo();fg=Fagulhas(70);tf=2.75;ALV=V((-.05,-1.35,.38));pinta(lh,VER,6.);pinta(lb,VER,5.)
    def q(t):
        k=smooth(t,0,D);b=smooth(t,.15,.55);tr=.018*(math.sin(t*35)+.6*math.sin(t*51));cam=camera((lerp(1.45,1.05,k),lerp(-1.75,-2.0,k),lerp(.80,.95,k)),(lerp(.05,-.10,k),-4.9,lerp(.98,1.12,k)),lerp(29,31,k),treme=.02+.16*math.exp(-6*abs(t-.55))+.16*math.exp(-6*abs(t-tf)),t=t*2.)
        ajoelha(c,t,(.62,-5.0),0,.35+.65*b,cabeca=(-.10+tr*2+.25*smooth(t,1.,1.6),.25*math.sin(t*4.3)*smooth(t,.8,1.2),.14*math.sin(t*3.7)),coluna=(.45+tr,.1*math.sin(t*5),0),maoE=(-.30,.42,.16),poloE=(-.9,-.3,-.2),bracoD=(.5,.35,0,.9))
        u=smooth(t,1.7,2.35);rec=.12*math.exp(-8*(t-tf)) if t>tf else 0;zr.pose(t,(-.60,-4.7,FL),lerp(-.6,-.12,u),h=lerp(.93,.86,u),coluna=(.05,.15*u,0),cabeca=(-.05,lerp(-.8,.0,u),0),pes=[(.17,-.16*u-.05,.092),(-.17,.22*u+.05,.092)],maoD=V((-.32,-4.55,.95)).lerp(V((-.40,-4.12,1.36)),u)+V((0,-rec,rec*.3)),poloD=(.8,-.2,-.6),bracoE=(.3,.3,0,.8),vento=(.2,-.6,.05),vf=.7);mk()
        cb.set(zr.anteD@V((0,.066,-.33)),ALV,clamp((t-tf)*9) if t>tf else 0);fg.ini();fg.tiro(ALV,t-tf-.11,70,5.,420);fg.fim();po.ini(cam)
        for i in range(24):an=i*2.4;po.puff((.62,-4.9,FL),t-.5-(i%5)*.02,1.1,.6,.45,(1.5*math.cos(an),1.5*math.sin(an),.5))
        po.fim()
    return q
@plano('B4',5.6)
def _(D):   # a mascara cai
    te,c,zr,lh,lb,mk,u,po=sitio(planeta=(2.35,.30,3000,480),po=50);H=Mascara();fg=Fagulhas(80);tc=2.15;sol=[o for o in bpy.data.objects if o.name.startswith('sol')][0];bk=luz('AREA',(0,2.6,2.6),(0,-.6,1.4),0,(.75,.88,1.),1.4)
    def q(t):
        fa=smooth(t,.1,.5);on=(1-smooth(t,tc-.35,tc))*(1 if t<.2 else (.35+.65*(math.sin(t*43)*math.sin(t*29)>-.25)));k=smooth(t,0,D);cam=camera((lerp(-1.5,-.35,k),lerp(-7.6,-6.3,k),lerp(1.5,1.62,k)),(0,0,lerp(2.7,1.65,smooth(t,1.2,3.2))),lerp(25,33,k),treme=.02+.10*fa*(1-smooth(t,tc,tc+.4)),t=t*1.8);H.set(cam,on,t,1.,fa*(t<tc),2.2*smooth(t,1.2,tc));sol.data.energy=lerp(3.0,2.,on)
        a=smooth(t,tc+.1,tc+.7);te.cor(mix(CIA,VER,smooth(t,tc,tc+.3)),(1.7*on+.25)+.9*smooth(t,3.,3.6));w=smooth(t,3.0,3.15);u.luz(w*(.3 if 3.25<t<3.32 else 1));bk.data.energy=70*a
        u.pose(t,(0,-.25,FL+.44),pi,h=.94,cabeca=(-.25*(1-smooth(t,3.1,3.8)),0,.0),coluna=(.06,0,0),pes=[(.16,.04,.092),(-.16,-.04,.092)],bracoD=(.02,.16,0,.25),bracoE=(.02,.16,0,.25),vento=(.5,.35,.05),vf=.7)
        e=smooth(t,2.0,3.);pinta(lh,VER,lerp(5.,1.2,smooth(t,tc,tc+.3)));pinta(lb,VER,2.);ajoelha(c,t,(.66,-4.6),.1,1-e,cabeca=(.05,0,0));zr.pose(t,(-.62,-4.4,FL),-.12,h=.88,maoD=(.20,lerp(.60,.35,e),lerp(1.30,1.05,e)),poloD=(.8,-.2,-.6),pes=[(.17,-.18,.092),(-.17,.24,.092)],cabeca=(0,0,0),bracoE=(.3,.3,0,.8),vento=(.3,-.6,.05),vf=.7);mk();po.ini(cam)
        for i in range(50):an=i*2.4;po.puff((1.*math.cos(an),1.*math.sin(an),FL+.5),t-tc+.25-(i%10)*.05,2.6,1.7,.42,(1.6*math.cos(an),1.6*math.sin(an),1.2))
        po.fim();fg.ini();fg.tiro((0,-.9,.6),t-.05,30,3.5,200);fg.tiro((0,-.6,1.),t-tc+.05,50,5.,500);fg.fim()
    return q
@plano('B5',8.0)
def _(D):   # VIRADA: a primeira copia
    te,c,zr,lh,lb,mk,u,po=sitio(sol_az=2.0,sol_el=.17,planeta=(1.22,.33,3000,560),po=30);c.esconder();zr.esconder();luz('AREA',(1.6,-4.6,2.2),(0,-2.,1.5),42,(1.,.72,.5),1.2);luz('AREA',(-1.7,-3.6,1.2),(0,-2.,1.5),26,(1.,.08,.04),.8)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')) and o not in(u.s.a,u.s.t):o.hide_render=True
    def q(t):
        v=.55;pa=min(t,3.2);y=-.95-v*pa+.0;te.cor(VER,.9);k=smooth(t,.2,5.4);par=smooth(t,2.8,3.3)
        if t<3.2:andar(u.c,t,V((0,y,FL)),pi,v*t,chao,0.,vento=(.4,.45,.05),vf=.6,cabeca=(-.16,0,0),coluna=(.03,0,0));u.s.set(u.c)
        else:u.pose(t,(0,y,FL),pi,h=.945+.004*math.sin(t*1.7),coluna=(.03+.05*smooth(t,5.,5.6),0,0),cabeca=(lerp(-.16,.02,smooth(t,5.0,5.5)),.10*math.sin(t*.9),.05*smooth(t,3.4,4.)),pes=[(.15,.08,.092),(-.15,-.08,.092)],bracoD=(.05,.18,0,.3),bracoE=(.05,.18,0,.3),vento=(.4,.45,.05),vf=.6)
        u.luz(.9);L=u.c.C@V((.03,.2,.14));cam=camera((lerp(.75,.18,k),lerp(-4.9,-4.05,k),lerp(1.05,1.56,k)),(0,y,lerp(1.12,1.50,k)),lerp(29,39,k),treme=.014,t=t,foco=L,fstop=3.);po.ini(cam);vento_chao(po,t,24,5.);po.fim()
    return q
# ================================================= ATO 3
@plano('C1',9.2)
def _(D):   # criador e primeira copia
    te,c,zr,lh,lb,mk,u,po=sitio(sol_az=2.98,sol_el=.14,planeta=(pi+.42,.31,3000,620),po=30);te.cor(VER,.9);luz('AREA',(2.2,-3.2,2.4),(0,-3.2,1.4),60,(.80,.86,1),1.2);pinta(lh,VER,2.);pinta(lb,VER,2.)
    def q(t):
        k=smooth(t,0,D);a=smooth(t,4.6,5.4);cam=camera((lerp(3.2,2.65,k),lerp(-3.05,-3.10,k),lerp(1.40,1.50,k)),(0,lerp(-3.10,-3.12,k),lerp(1.28,1.38,k)),lerp(30,31,k),treme=.014,t=t,foco=(.05,-3.1,1.5),fstop=3.);y=lerp(-2.50,-2.62,a)
        zr.pose(t,(0,-3.62,FL),0,h=.94,coluna=(.05-.06*a,0,0),cabeca=(lerp(-.02,-.14,smooth(t,2.2,3.)),-.08,.04),pes=[(.15,-.08,.092),(-.15,.12,.092)],maoD=(lerp(.27,.22,smooth(t,.4,.9)*(1-smooth(t,2.4,3.))),lerp(.10,.34,smooth(t,.4,.9)*(1-smooth(t,2.4,3.))),lerp(.90,1.10,smooth(t,.4,.9)*(1-smooth(t,2.4,3.)))),poloD=(.8,-.4,-.6),bracoE=(.05,.15,0,.3),vento=(.2,-.5,.05),vf=.5)
        u.pose(t,(0,y,FL),pi,h=.95,coluna=(.04+.08*a,0,0),cabeca=(.0-.05*a,-.10+.05*math.sin(t*1.3),.05),pes=[(.15,.10,.092),(-.15,-.10,.092)],bracoD=(.05,.16,0,.3),bracoE=(.05+.1*a,.18,0,.4+.7*smooth(t,6.,6.6)),vento=(.2,.45,.05),vf=.5);u.luz(.7+.3*a);ajoelha(c,t,(-1.5,-5.0),-.5,.6);mk();po.ini(cam);vento_chao(po,t,24,5.);po.fim()
    return q
def mira(c,t,x,k,tr,yaw=pi/2,**q):
    """Vask apontando o arpao para -X"""
    a=dict(h=.93,coluna=(.06+tr*2,0,0),cabeca=(-.02+tr*3,0,.0),pes=[(.17,-.15,.092),(-.17,.14,.092)],maoD=(lerp(.27,.10,k),lerp(.10,.60,k)+tr,lerp(.88,1.46,k)+tr),poloD=(.8,-.3,-.6),bracoE=(.25,.3,0,.8),vento=(.4,-.4,.05),vf=.6);a.update(q);c.pose(t,(x,-4.9,FL),yaw,**a)
@plano('C2',6.6)
def _(D):   # o preco
    te,c,zr,lh,lb,mk,u,po=sitio(planeta=(-1.35,.34,3000,560),po=24);te.cor(VER,1.);u.luz(.8);luz('AREA',(-1.2,-2.6,2.6),(0,-4.9,1.4),50,(1.,.75,.55),1.2)
    def q(t):
        k=smooth(t,0,D);h=smooth(t,1.2,2.2);m=smooth(t,1.5,3.1);tr=.012*(math.sin(t*33)+.7*math.sin(t*49))*h;cam=camera((lerp(-.27,-.20,k),lerp(-.22,-.46,k),lerp(1.82,1.76,k)),(lerp(.0,-.03,k),-4.8,lerp(1.25,1.30,k)),lerp(28,30,k),treme=.014,t=t)
        u.pose(t,(.50,-2.05,FL),pi+.10,h=.95,coluna=(.02,.10*h,0),cabeca=(0,.12,.03),pes=[(.15,.08,.092),(-.15,-.08,.092)],maoD=(lerp(.27,.50,h),lerp(.10,.42,h),lerp(.88,1.24,h)),poloD=(.8,-.3,-.6),maorD=(1.0*h,0,0),bracoE=(.05,.18,0,.3),vento=(-.35,.4,.05),vf=.5)
        pinta(lh,VER,lerp(2.,6.,h));pinta(lb,VER,lerp(2.,4.5,h));mira(c,t,.70,m,tr,cabeca=(-.02+tr*3,-.5*(1-m),0));zr.pose(t,(-.72,-4.9,FL),-pi/2,h=.94,cabeca=(0,.75*(1-smooth(t,2.4,2.9)),0),coluna=(-.05*m,0,0),pes=[(.15,.08,.092),(-.15,-.10,.092)],bracoD=(.12,.2,0,.4),bracoE=(.12,.2,0,.4),vento=(-.4,-.4,.05),vf=.5);mk();po.ini(cam);vento_chao(po,t,24,5.);po.fim()
    return q
@plano('C3',6.8)
def _(D):   # eu pago, mas nao com voce
    te,c,zr,lh,lb,mk,u,po=sitio(planeta=(-1.75,.34,3000,560),po=20);u.on(False);te.cor(VER,1.);gl=luz('POINT',(0,0,0),(0,0,0),0,VER,.05);luz('AREA',(.6,-2.6,2.5),(.3,-4.9,1.5),44,(1.,.78,.6),1.)
    def q(t):
        k=smooth(t,1.6,6.2);l=1-smooth(t,5.2,5.8);tr=.014*(math.sin(t*33)+.7*math.sin(t*49))*l;f=1.+.25*math.sin(t*17)*l;pinta(lh,VER,5.5*f);pinta(lb,VER,4.);b=smooth(t,5.6,6.6)
        mira(c,t,.62,1-.0*b,tr,cabeca=(-.04+tr*3-.12*l*smooth(t,2.6,3.2)+.08*b,-.45*smooth(t,3.4,4.2)+.18*math.sin(t*4.7)*l*smooth(t,.5,1.),.12*math.sin(t*3.9)*l),bracoE=(.25+.5*b,.3,0,.8+.9*b));zr.pose(t,(-.60,-4.9,FL),-pi/2,h=.94,cabeca=(.02-.10*smooth(t,1.,1.8),.12,.05),coluna=(-.02,0,0),pes=[(.15,.08,.092),(-.15,-.10,.092)],bracoD=(.15,.15+.45*smooth(t,.4,1.1),0,.35),bracoE=(.15,.15+.45*smooth(t,.4,1.1),0,.35),vento=(-.4,-.4,.05),vf=.5);mk()
        L=c.C@V((.03,.20,.14));gl.location=c.C@V((.03,.24,.14));gl.data.energy=1.2*f;cam=camera((lerp(.05,-.30,k),lerp(-2.45,-3.55,k),lerp(1.55,1.63,k)),(lerp(.0,.52,k),-4.9,lerp(1.42,1.58,k)),lerp(29,38,k),treme=.014+.02*l,t=t*1.6,foco=L if t>1.8 else (0,-4.9,1.5),fstop=3.6);po.ini(cam);vento_chao(po,t,20,5.);po.fim()
    return q
def pedaco():
    """a lente arrancada, na mao"""
    b=B();b.cyl(.047,.041,.034,Matrix(),'cobre',36);b.torus(.041,.007,T(0,0,.017),'escuro');b.sph(.034,T(0,0,.008)@S(1,1,.45),'luz_verm')
    for i in range(3):b.tube([(.012*(i-1),0,-.015),(.02*(i-1),.012,-.05),(.035*(i-1),.0,-.085-.01*i)],.004,'cobre',6)
    return b.ob('lente')
FAIS=(1.75,2.05,2.5,3.1,3.7)
@plano('C4',4.8)
def _(D):   # arranca a propria lente
    te,c,zr,lh,lb,mk,u,po=sitio(planeta=(-1.75,.34,3000,560),po=20);u.on(False);te.cor(VER,1.);gl=luz('POINT',(0,0,0),(0,0,0),0,VER,.05);luz('AREA',(-1.2,-3.2,2.4),(0,-4.9,1.55),40,(1.,.78,.6),1.);fg=Faisca(120);pc=pedaco();ll=Lente([pc],'luz_verm');TR=1.75
    def q(t):
        p=smooth(t,.15,.65);f=smooth(t,.7,TR);s=smooth(t,TR,TR+.16);w=t-TR;tr=.020*(math.sin(t*39)+.7*math.sin(t*57))*(f if w<0 else math.exp(-1.5*w));ap=1. if w<0 else 0.
        kw=dict(h=.93-.10*s*(1-smooth(t,2.6,3.6)),coluna=(.05+tr*2-.14*f+.38*s-.22*smooth(t,2.7,3.7),0,0),cabeca=(-.05+tr*3+.16*f-.45*s+.36*smooth(t,2.8,3.8),.10*math.sin(t*5)*f,.05+tr*2),pes=[(.17,-.15,.092),(-.17,.14,.092)],bracoD=(.25,.3,0,.9),vento=(.4,-.4,.05),vf=.6);c.pose(t,(.35,-4.9,FL),.12,**kw)
        L=c.C@V((.034,.150,.142));fora=c.Tq@V((-.42,.36,.36));mao=c.Tq@V((-.25,.25,.05));alvo=mao.lerp(L+c.C.to_3x3()@V((-.05,.055,-.045)),p);alvo=alvo.lerp(fora,s);alvo=alvo.lerp(c.Tq@V((-.30,.30,-.10)),smooth(t,2.6,3.5));c.pose(t,(.35,-4.9,FL),.12,maoE=alvo,poloE=(-.9,-.1,-.5),maorE=(1.0*p*(1-s),0,0),**kw)
        pinta(lh,VER,(5.5+3*f*abs(math.sin(t*23)))*ap);pinta(lb,VER,4.*ap);gl.location=c.C@V((.03,.24,.14));gl.data.energy=1.4*ap+7*math.exp(-14*abs(w));pc.hide_render=w<0;pc.matrix_world=c.p['maoE'].matrix_world@T(.0,.055,-.115)@Rx(.6);pinta(ll,VER,6.*math.exp(-1.2*max(0,w))*(.4+.6*(math.sin(t*41)>-.2)))
        z_=smooth(t,1.0,1.5);zr.pose(t,(-.95,-5.7,FL),-.75,h=.90,cabeca=(0,0,0),coluna=(.12*z_,0,0),pes=[(.16,-.12,.092),(-.16,.2,.092)],maoD=(.20,lerp(.15,.52,z_),lerp(.95,1.32,z_)),maoE=(-.2,.15,.95),vento=(.3,-.4,.05),vf=.5);mk()
        k=smooth(t,0,D);cam=camera((lerp(.02,.22,k),lerp(-3.05,-3.35,k),lerp(1.60,1.55,k)),(lerp(.24,.27,k),-4.9,lerp(1.52,1.49,k)),lerp(34,36,k),treme=.02+.02*f+.22*math.exp(-6*abs(w)),t=t*2.,foco=L,fstop=3.6);fg.ini();fg.tiro(L,w,60,2.8,260)
        for i,x in enumerate(FAIS[1:]):fg.tiro(L,t-x,14,1.5,60)
        fg.fim();po.ini(cam);po.fim()
    return q
@plano('C5',5.8)
def _(D):   # nunca enxerguei tao bem
    te,c,zr,lh,lb,mk,u,po=sitio(planeta=(-1.55,.33,3000,600),po=24);fg=Faisca(80);pinta(lh,CIA,0);luz('AREA',(-1.3,-2.2,2.5),(0,-4.,1.5),46,(1.,.78,.6),1.)
    def q(t):
        k=smooth(t,0,D);v=.42;y=-5.6+v*t;b=smooth(t,3.2,3.6);pinta(lb,CIA,3.*b*(.4 if 3.3<t<3.36 else 1));te.cor(VER,1.-.5*b);cam=camera((lerp(.55,.30,k),lerp(-1.75,-1.50,k),lerp(1.20,1.42,k)),(lerp(.0,.10,k),-4.4,lerp(1.28,1.40,k)),lerp(29,33,k),treme=.014,t=t,foco=(0,y,1.5),fstop=3.4)
        andar(c,t,V((.25,y,FL)),.05,v*t+4,chao,0.,vento=(.35,-.5,.05),vf=.7,cabeca=(-.10+.08*b,.05,.03),coluna=(.08,0,0));r=smooth(t,.5,2.4);u.pose(t,(-.50,-2.45+.55*r,FL),pi,h=.93,coluna=(-.08*r,0,0),cabeca=(-.02,-.12,0),pes=[(.16,.10,.092),(-.16,-.14,.092)],maoE=(-.32,.36,lerp(1.0,1.28,r)),poloE=(-.8,-.3,-.6),maorE=(.9*r,0,0),bracoD=(.1,.2,0,.4),vento=(.35,.4,.05),vf=.5)
        zr.pose(t,(-1.05,-6.6,FL),-.2,h=.93,pes=[(.15,-.1,.092),(-.15,.1,.092)],vento=(.3,-.4,.05),vf=.5);mk();L=c.C@V((.034,.150,.142));fg.ini()
        for i,x in enumerate((.35,1.3,1.9,3.0,4.1,5.0)):fg.tiro(L,t-x,12,1.3,45)
        fg.fim();po.ini(cam);vento_chao(po,t,24,5.);po.fim()
    return q
@plano('C6',3.4)
def _(D):   # o arpao acerta o Um
    te,c,zr,lh,lb,mk,u,po=sitio(sol_az=.62,sol_el=.27,planeta=(pi-.35,.32,3000,560),po=60);pinta(lh,CIA,0);pinta(lb,CIA,3.);cb=Cabo();fg=Fagulhas(110);tf=.62;th=.74;_=0
    def q(t):
        w=max(0,t-th);v=smooth(w,0,.42);k=smooth(t,0,D);cam=camera((lerp(4.6,3.9,k),lerp(-3.4,-2.6,k),lerp(1.0,.85,k)),(0,lerp(-3.2,-2.2,smooth(t,.4,1.2)),lerp(1.25,1.0,k)),lerp(25,28,k),treme=.02+.24*math.exp(-6*abs(t-th)),t=t*2.2)
        a=smooth(t,.05,.45);rec=.14*math.exp(-8*(t-tf)) if t>tf else 0;c.pose(t,(0,-4.5,FL),0,h=lerp(.92,.84,a),coluna=(.12,.12*a,0),cabeca=(-.05,0,0),pes=[(.18,-.28*a,.092),(-.18,.30*a+.05,.092)],maoD=(.14,lerp(.3,.62,a)-rec,lerp(1.05,1.42,a)+rec*.3),poloD=(.8,-.2,-.6),bracoE=(-.3,.4,0,.9),vento=(.2,-.6,.05),vf=.7)
        y=lerp(-2.35,-1.72,v);hop=.38*math.sin(clamp(w/.42)*pi);q_=smooth(w,.35,.75);u.pose(t,(0,y,FL+hop*.6),pi,h=lerp(.94,.40,max(q_,.35*v)),coluna=(lerp(.02,-.45,v)*(1-q_)+.35*q_,.3*v*(1-q_),0),cabeca=(lerp(0,.5,v)*(1-q_)-.45*q_,0,0),pes=[(.17,lerp(.08,.62,v)*(1-q_)+.36*q_,lerp(.092,.30,v*(1-q_))),(-.17,lerp(-.08,.50,v)*(1-q_)-.24*q_,.12)],pes_rot=(.4*v*(1-q_),-.8*q_),bracoD=(.9*v,.5*v+.15,0,.5),bracoE=(1.*v*(1-q_)+.4*q_,.5*v+.15,0,.5),vento=(.2,.5,.1),vf=.7)
        al=u.c.Tq@V((0,.17,.24));cb.set(c.anteD@V((0,.066,-.33)),al,(clamp((t-tf)/(th-tf)) if t<1.35 else 1-smooth(t,1.35,1.75)) if t>tf else 0);u.luz(1.*(1 if w<=0 else (.25+.75*(math.sin(t*47)>.0))*math.exp(-.6*w)));te.cor(VER,(1. if w<=0 else math.exp(-3*w)*(.3+.7*(math.sin(t*53)>0))));zr.pose(t,(-1.7,-5.6,FL),-.35,h=.92,vento=(.2,-.5,.05),vf=.6);mk()
        fg.ini();fg.tiro(V((0,-2.5,1.35)),t-th,80,5.,600);fg.fim();po.ini(cam)
        for i in range(44):an=i*2.4;po.puff((0,-1.9,FL),t-th-.32-(i%6)*.03,1.5,.8,.24,(2.2*math.cos(an),1.6*math.sin(an),.8))
        po.fim()
    return q
def escurece(k):
    """apaga o dia"""
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type=='BACKGROUND':
            if 'f0' not in n:n['f0']=n.inputs[1].default_value
            n.inputs[1].default_value=n['f0']*lerp(1.,.22,k)
    for o in bpy.data.objects:
        if o.name.startswith('sol'):
            if 'f0' not in o:o['f0']=o.data.energy
            o.data.energy=o['f0']*lerp(1.,.05,k)
@plano('C7',7.0)
def _(D):   # voces acham que eu sou o dono?
    te,c,zr,lh,lb,mk,u,po=sitio(sol_az=-2.2,sol_el=.22,planeta=(1.9,.34,3000,560),po=24);c.esconder();zr.esconder();pinta(lh,CIA,0);an=luz('SUN',(0,0,0),(0,.35,-1.),0,LAR);an.data.angle=.12;bk=luz('AREA',(1.2,-3.6,1.6),(0,-1.7,1.),16,(1.,.75,.55),1.)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')) and o not in(u.s.a,u.s.t):o.hide_render=True
    def q(t):
        k=smooth(t,0,D);ri=smooth(t,.3,.7)*(1-smooth(t,3.3,3.9));j=.022*math.sin(t*21)*ri;r=smooth(t,3.7,4.7);n=smooth(t,3.4,6.6);escurece(n);an.data.energy=2.2*smooth(t,4.4,7.0)*(.92+.08*math.sin(t*9));bk.data.energy=16*(1-.6*n)
        u.pose(t,(0,-1.85,FL),pi,h=.46,coluna=(.42-.30*r+j,0,.10*(1-r)),cabeca=(-.55+.30*smooth(t,.6,1.6)*1.+.72*r+j*2,.08*math.sin(t*1.1)*(1-r),.12*(1-r)),pes=[(.17,.36,.092),(-.17,-.22,.14)],pes_rot=(0,-.9),maoD=(.30,.36,.42),poloD=(.9,-.3,-.2),maoE=(-.12,.20,lerp(.70,.62,r)),poloE=(-.9,-.3,-.3),vento=(.35,.4,.05),vf=.45);u.luz(.55+.35*r+.2*math.sin(t*31)*(math.sin(t*3)>.6));te.cor(LAR,1.3*smooth(t,5.0,6.8))
        cam=camera((lerp(.75,.30,k),lerp(-4.0,-3.45,k),lerp(.95,.72,k)),(0,-1.85,lerp(.86,1.02,k)),lerp(31,34,k),treme=.012+.05*smooth(t,5.0,7.),t=t*1.6,foco=(0,-2.1,1.),fstop=3.6);po.ini(cam);vento_chao(po,t,24,5.,.2);po.fim()
    return q
class Anel:
    """o anel cortado no ceu, maior que o planeta"""
    def __init__(s,az,el,dist=2300.,R=640.,n=56):
        d=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));s.m=T(*(d*dist))@(-d).to_track_quat('Z','Y').to_matrix().to_4x4()@Rz(-.55);A=5.1;s.n=n
        b=B();b.torus(R,R*.095,Matrix(),'escuro',160,14,A);r=random.Random(2)
        for i in range(150):a=r.uniform(.02,A-.02);q=R*(1+r.choice([-1,1])*r.uniform(.07,.12));b.box((R*r.uniform(.02,.07),R*r.uniform(.03,.10),R*r.uniform(.05,.14)),Rz(a)@T(q,0,0),'escuro',.5)
        s.c=b.ob('nau',50);s.c.matrix_world=s.m;b=B();w=A/n
        b.torus(R,R*.045,T(0,0,R*.075),'luz_ambar',5,10,w*.86);g=b.ob('seg');s.s=[g]+[inst(g,Matrix()) for _ in range(n-1)]
        for i,o in enumerate(s.s):o.matrix_world=s.m@Rz(i*w)
        b=B();b.sph(R*.15,Matrix(),'luz_ambar',40,24);s.p=b.ob('nucleo');s.p.matrix_world=s.m;s.l=Lente([g,s.p],'luz_ambar',(*LAR,1))
        for o in [s.c,s.p]+s.s:o.visible_shadow=False
    def set(s,k,f,nuc):
        for i,o in enumerate(s.s):o.hide_render=i>=k*s.n
        s.p.hide_render=nuc<.02;s.p.matrix_world=s.m@S(max(nuc,.01));pinta(s.l,LAR,f)
@plano('C8',7.0)
def _(D):   # a marca no ceu
    AZ,EL=pi/2+.02,.53;te,c,zr,lh,lb,mk,u,po=sitio(sol_az=2.2,sol_el=.12,planeta=(AZ,EL,3000,430),po=40);pinta(lh,CIA,0);pinta(lb,CIA,2.6);N_=Anel(AZ,EL);an=luz('SUN',(0,0,0),(0,-.9,-.75),0,LAR);an.data.angle=.2;te.cor(LAR,1.3);u.luz(.8)
    def q(t):
        k=smooth(t,0,D);a=smooth(t,.7,3.9);nu=smooth(t,4.0,4.35);fl=1.6*math.exp(-3.5*abs(t-4.25));escurece(1.);N_.set(a,lerp(1.6,3.2,nu)+fl*2,nu);an.data.energy=(1.1*a+2.2*nu+3*fl);te.cor(LAR,.5+1.2*nu+fl)
        cam=camera((lerp(.45,.0,k),lerp(-9.6,-8.4,k),lerp(1.05,.75,k)),(0,0,lerp(3.0,4.3,smooth(t,.2,3.))),lerp(23,25,k),treme=.03+.14*math.exp(-3*abs(t-4.25)),t=t*1.6);g=smooth(t,.1,.8)
        c.pose(t,(.66,-4.6,FL),0,h=.93,cabeca=(.36*g,0,.03),coluna=(-.06*g,0,0),pes=[(.17,-.12,.092),(-.17,.12,.092)],bracoD=(.1,.2,0,.4),maoE=(lerp(-.27,-.06,smooth(t,5.2,5.9)),lerp(.10,.24,smooth(t,5.2,5.9)),lerp(.88,1.30,smooth(t,5.2,5.9))),poloE=(-.9,-.2,-.5),vento=(.35,-.8,.05),vf=.7+.3*nu);zr.pose(t,(-.66,-4.4,FL),0,h=.93,cabeca=(.36*g,0,-.03),coluna=(-.07*g,0,0),pes=[(.15,.12,.092),(-.15,-.12,.092)],bracoD=(.15,.2,0,.4),bracoE=(.1,.2,0,.4),vento=(.35,-.8,.05),vf=.7+.3*nu);u.pose(t,(0,-1.85,FL),.15,h=.46,coluna=(-.02,0,0),cabeca=(.35,0,0),pes=[(.17,.36,.092),(-.17,-.22,.14)],pes_rot=(0,-.9),bracoD=(.2,.5,0,.4),bracoE=(.2,.5,0,.4),vento=(.35,-.6,.05),vf=.6);mk();po.ini(cam)
        for i in range(40):b=(t*.5+i*.171)%1.;x=i*2.4;po.puff((6*math.cos(x),6*math.sin(x)-1,FL+.2),b*2.6,2.6,2.,.30*(.4+.6*a),(.4,-1.6,.5))
        po.fim()
    return q
ORDEM=['A1','A2','A3','A4','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6','C7','C8']
if __name__=='__main__':e1.rodar(P,sys.argv[1:])

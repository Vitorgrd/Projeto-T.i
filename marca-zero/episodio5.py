"""MARCA ZERO - Episodio 5: MARCA ZERO (final). Uso: python episodio5.py SAIDA PLANO[:ini:fim:passo] ..."""
import episodio4 as e4
from episodio4 import *
from types import SimpleNamespace as NS
P={}
def plano(nome,dur):
    def f(g):P[nome]=(dur,g);return g
    return f
AZ,EL=pi/2+.02,.53;DIR=V((math.cos(AZ)*math.cos(EL),math.sin(AZ)*math.cos(EL),math.sin(EL)));BASE=V((0,0,FL+.45));DOU=(1.,.42,.06)
_el=e4.elenco
def elenco(um=True):
    r=_el(um)
    for c in(r[0],r[1])+((r[5].c,) if um else ()):c.pose(0,(0,0,-60),0)   # longe da vista ate a cena posicionar
    return r
e4.elenco=elenco
def luz_solida():
    """luz translucida, mais densa no meio; forca pelo alfa do objeto"""
    m=bpy.data.materials.new('coluna');m.use_nodes=True;t=m.node_tree;t.nodes.clear();n=lambda k:t.nodes.new('ShaderNode'+k);l=t.links.new;e=n('Emission');e.name='E';e.inputs[1].default_value=2.2;tr=n('BsdfTransparent');lw=n('LayerWeight');lw.inputs[0].default_value=.5;iv=n('Math');iv.operation='SUBTRACT';iv.inputs[0].default_value=1.;l(lw.outputs['Facing'],iv.inputs[1]);pw=n('Math');pw.operation='POWER';l(iv.outputs[0],pw.inputs[0]);pw.inputs[1].default_value=1.6
    oi=n('ObjectInfo');mu=n('Math');mu.operation='MULTIPLY';l(pw.outputs[0],mu.inputs[0]);l(oi.outputs['Alpha'],mu.inputs[1]);mx=n('MixShader');l(mu.outputs[0],mx.inputs[0]);l(tr.outputs[0],mx.inputs[1]);l(e.outputs[0],mx.inputs[2]);o=n('OutputMaterial');l(mx.outputs[0],o.inputs[0]);return m
class Ruina:
    """pedaco do anel cravado no deserto"""
    def __init__(s,x,y,e,arco=1.9,giro=0.,ini=0.,z=0.):
        b=B();b.torus(1.,.095,Matrix(),'escuro',64,14,arco);r=random.Random(int(e*7))
        for i in range(int(30*arco)):a=r.uniform(.02,arco-.02);q=1+r.choice([-1,1])*r.uniform(.07,.12);b.box((r.uniform(.02,.07),r.uniform(.03,.10),r.uniform(.05,.14)),Rz(a)@T(q,0,0),'escuro',.0)
        s.o=b.ob('ruina',50);s.o.matrix_world=T(x,y,z)@Rz(giro)@Rx(pi/2+.10)@Rz(ini)@S(e)
class Coluna:
    """feixe do nucleo ate o pedestal"""
    def __init__(s,cor=LAR,r=1.05,L=2000.,ab=.030):
        b=B();b.loft([(0,r,r),(L,r+L*ab,r+L*ab)],'feixe_c',seg=48,sub=1)
        for f in [f for f in b.bm.faces if len(f.verts)>4]:b.bm.faces.remove(f)
        s.o=b.ob('coluna',180);s.o.visible_shadow=s.o.visible_diffuse=s.o.visible_glossy=False;s.m=luz_solida();s.o.data.materials[0]=s.m;s.e=s.m.node_tree.nodes['E'];s.mt=T(*BASE)@DIR.to_track_quat('Z','Y').to_matrix().to_4x4();s.o.matrix_world=s.mt;s.l=luz('POINT',BASE+V((0,0,.7)),BASE,0,cor,.7);s.cor(cor)
    def cor(s,c):s.e.inputs[0].default_value=(*c,1);s.l.data.color=c
    def set(s,k,r=1.):s.o.hide_render=k<.02;s.o.color=(1,1,1,.55*k);s.o.matrix_world=s.mt@S(max(r,.02),max(r,.02),1);s.l.data.energy=260*k
class Marca:
    """a marca do peito, acesa"""
    def __init__(s):
        b=B();b.torus(.030,.0068,Rz(1.1),'luz_ambar',40,10,5.1);b.sph(.0105,Matrix(),'luz_ambar',14,10);s.o=b.ob('marca_p');s.l=Lente([s.o],'luz_ambar');s.g=luz('POINT',(0,0,0),(0,0,1),0,LAR,.03);s.set(None,0)
    def set(s,c,f):
        s.o.hide_render=f<.02;s.g.data.energy=1.1*f
        if c:s.o.matrix_world=c.Tq@T(-.072,.160,.335)@Rz(.22)@Rx(pi/2+.08);s.g.location=c.Tq@V((-.09,.25,.335));pinta(s.l,LAR,5.*f)
def noite(dist=2300.,R=640.,planeta=(AZ,EL,3000,430),anel=True,col=1.,po=50,k=1.,an=2.6,um=True,**kw):
    """templo sob o anel aceso"""
    te,c,z,lh,lb,mk,u,p=sitio(sol_az=2.2,sol_el=.12,planeta=planeta,po=po,um=um,**kw);n=NS(te=te,c=c,z=z,lh=lh,lb=lb,mk=mk,u=u,po=p);n.N=Anel(AZ,EL,dist,R) if anel else None
    if anel:n.N.set(1.,3.0,1.)
    n.an=luz('SUN',(0,0,0),(0,-.9,-.75),an,LAR);n.an.data.angle=.2;te.cor(LAR,1.5);escurece(k);n.co=Coluna();n.co.set(col);pinta(lh,CIA,0);pinta(lb,CIA,2.6);n.ma=Marca()
    if um:u.luz(.8)
    return n
def semselo(n):
    for o in (n.a,n.t):o.hide_render=True
def tropa5(n=100,cor=VER,f=5.):
    tr=Tropa(n)
    for l in tr.l:pinta(l,cor,f)
    return tr
def chuva(po,t,n,R=6.,vz=-3.,al=.25,c=(0,0,0)):
    for i in range(n):a=(t*.6+i*.171)%1.;x=i*2.4;po.puff((c[0]+R*math.cos(x)*(.3+.7*((i*.37)%1)),c[1]+R*math.sin(x)*(.3+.7*((i*.37)%1)),c[2]+3.),a*1.6,1.6,1.4,al,(0,0,vz))
def redemoinho(po,t,n,al=.35):
    for i in range(n):a=(t*.55+i*.171)%1.;x=i*2.4+t*1.6;R=1.9+3.2*(1-a);po.puff((R*math.cos(x),R*math.sin(x),FL+.1+.5*a),a*1.8,1.8,1.1,al,(-1.2*math.sin(x),1.2*math.cos(x),1.2*a))
# ================================================= ATO 1
@plano('A1',5.0)
def _(D):   # a coluna de luz desce
    n=noite(col=0,po=70);tc=1.15
    def q(t):
        k=smooth(t,0,D);b=smooth(t,tc-.12,tc);fl=math.exp(-4*abs(t-tc))*(t>tc-.15);n.co.set(b*(.85+.15*math.sin(t*31)),lerp(.15,1.,smooth(t,tc-.1,tc+.5)));n.an.data.energy=2.4+3.5*fl;n.te.cor(LAR,1.2+1.6*fl,1.4+2.*fl);n.N.set(1.,3.+3*fl,1.)
        g=smooth(t,tc-.05,tc+.25);v=1.*g;cam=camera((lerp(-.5,-.1,k),lerp(-9.4,-8.0,k),lerp(.8,1.1,k)),(0,0,lerp(4.2,3.6,k)),lerp(24,27,k),treme=.03+.30*math.exp(-3.5*abs(t-tc))+.04*b,t=t*2.)
        for ch,x,s in((n.c,.80,1),(n.z,-.80,-1)):ch.pose(t,(x,-4.5-.25*g,FL),0,h=lerp(.93,.84,g),cabeca=(lerp(.34,.05,g),-.3*s*g,0),coluna=(-.06*(1-g)+.16*g,.2*s*g,0),pes=[(.17,-.12-.12*g,.092),(-.17,.12+.10*g,.092)],maoE=(lerp(-.27,-.10,g*(s<0)),lerp(.10,.34,g*(s<0)),lerp(.88,1.62,g*(s<0))),poloE=(-.9,-.2,-.3),bracoD=(lerp(.1,1.5,g*(s>0)),.3,0,lerp(.4,1.5,g*(s>0))),vento=(.2,-1.-.5*g,.1),vf=.8+.5*g)
        n.u.pose(t,(-.1,-2.55,FL),.15,h=.46,coluna=(.1+.3*g,0,0),cabeca=(.35-.4*g,0,0),pes=[(.17,.36,.092),(-.17,-.22,.14)],pes_rot=(0,-.9),bracoD=(.5*g,.5,0,.4+.6*g),bracoE=(.2,.5,0,.4),vento=(.2,-.9,.05),vf=.8);n.mk();n.po.ini(cam)
        for i in range(40):x=i*2.4;n.po.puff((1.3*math.cos(x),1.3*math.sin(x),FL+.3),t-tc-(i%8)*.03,2.2,1.5,.6,(4.5*math.cos(x),4.5*math.sin(x),.7))
        redemoinho(n.po,t,30,.35*b);n.po.fim()
    return q
@plano('A2',5.8)
def _(D):   # a voz do dono
    n=noite(anel=False,um=False,an=3.2);n.co.set(0);luz('AREA',(.9,-1.5,2.6),(.3,-4.6,1.5),46,(1.,.50,.20),1.4)
    def q(t):
        k=smooth(t,0,D);g=1.+.35*math.sin(t*5.3)*smooth(t,.9,1.4)*(1-smooth(t,4.6,5.2));n.an.data.energy=3.2*g;n.te.cor(LAR,1.4*g)
        w=smooth(t,3.2,3.9);n.c.pose(t,(.30,-4.7,FL),.05,h=.94,cabeca=(.24-.10*w,.10*math.sin(t*.8),.05),coluna=(-.05,0,0),pes=[(.17,-.12,.092),(-.17,.12,.092)],bracoD=(.1,.2,0,.4),maoE=(lerp(-.27,-.07,w),lerp(.10,.24,w),lerp(.88,1.28,w)),poloE=(-.9,-.2,-.5),vento=(.3,-.8,.05),vf=.8);n.z.pose(t,(-.55,-5.3,FL),-.05,h=.93,cabeca=(.20,-.55*w,0),coluna=(-.04,0,0),pes=[(.15,.12,.092),(-.15,-.12,.092)],bracoD=(.15,.2,0,.4),bracoE=(.1,.2,0,.4),vento=(.3,-.8,.05),vf=.8);n.mk()
        L=n.c.C@V((.03,.2,.14));cam=camera((lerp(-.35,.22,k),lerp(-1.7,-2.75,k),lerp(1.05,1.30,k)),(lerp(-.02,.24,k),-4.7,lerp(1.42,1.55,k)),lerp(28,36,k),treme=.02,t=t,foco=L,fstop=3.6);n.po.ini(cam);redemoinho(n.po,t,24,.2);n.po.fim()
    return q
@plano('A3',6.4)
def _(D):   # cem lentes nas dunas
    n=noite(anel=False,an=3.0,po=80);n.co.set(0);n.u.on(False);n.an.matrix_world=(V((.1,-.95,-.45))).to_track_quat('-Z','Y').to_matrix().to_4x4();tr=tropa5(100,VER,4.);r=tr.r;z=Z(poco);pos=[((j%10-4.5)*2.1+.7*r[j][0]+(1. if (j//10)%2 else 0),-(j//10)*3.1-1.*r[j][1]) for j in range(100)]
    def q(t):
        k=smooth(t,0,D);v=1.35;cam=camera((lerp(.0,.0,k),lerp(-.2,-1.5,k),lerp(1.45,2.15,k)),(0,-20,lerp(2.4,2.0,k)),lerp(31,29,k),treme=.02,t=t);tr.corre(t,v*t,0.)
        for j,(a,b) in enumerate(pos):y=-15.5+b+v*t;tr.por(j,T(a,y,z(a,y))@Rz(.04*r[j][2]))
        g=smooth(t,3.6,4.3);n.c.pose(t,(.72,-4.9,FL),pi,h=lerp(.94,.90,g),cabeca=(-.03,.08*math.sin(t*.9),0),coluna=(.03+.05*g,0,0),pes=[(.17,.10+.08*g,.092),(-.17,-.10-.1*g,.092)],bracoD=(.1+.2*g,.2,0,.4+.6*g),bracoE=(.1,.2,0,.4),vento=(-.2,.6,.05),vf=.7);n.z.pose(t,(-.72,-4.7,FL),pi,h=.93,cabeca=(-.02,-.5*smooth(t,2.4,2.8)*(1-smooth(t,3.8,4.2)),0),coluna=(.04,0,0),pes=[(.15,-.12,.092),(-.15,.12,.092)],bracoD=(.15,.2,0,.4+.5*g),bracoE=(.1,.2,0,.4),vento=(-.2,.6,.05),vf=.7);n.mk();n.po.ini(cam)
        for i in range(80):a=(t*.6+i*.137)%1.;x=(i%11-5)*2.1;y=-14.5+v*t-(i%7)*3.6;n.po.puff((x,y,z(x,y)+.3),a*2.,2.,2.4,.30,(.4,-.3,.7))
        n.po.fim()
    return q
# ================================================= ATO 2
class Mini:
    """o anel em miniatura, com o pedaco que falta piscando"""
    def __init__(s,R=.17):
        b=B();b.torus(R,R*.085,Matrix(),'luz_ambar',72,10,5.1);b.sph(R*.15,Matrix(),'luz_ambar',18,12);s.a=b.ob('mini');s.l=Lente([s.a],'luz_ambar');b=B();b.torus(R,R*.10,Rz(5.1),'luz_ambar',24,10,2*pi-5.1);s.b=b.ob('falta');s.k=Lente([s.b],'luz_ambar');s.g=luz('POINT',(0,0,0),(0,0,1),0,LAR,.12)
    def set(s,p,cam,on,pis,t):
        d=(cam-V(p));m=T(*p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Rz(-.55+.05*math.sin(t))@Ry(.35*math.sin(t*1.1))@S(max(on,.01));s.a.matrix_world=m;s.b.matrix_world=m;s.a.hide_render=on<.03;s.b.hide_render=pis<.05;pinta(s.l,LAR,2.6*on);pinta(s.k,VER,5.*pis);s.g.location=p;s.g.data.energy=2.2*on
@plano('B1',8.4)
def _(D):   # o que o anel quer
    n=noite(um=True,an=.7);n.c.esconder();n.N.set(1.,2.4,1.);mi=Mini();luz('AREA',(1.3,-5.0,2.2),(0,-3.,1.),26,(1.,.70,.45),1.2)
    def q(t):
        k=smooth(t,0,D);on=smooth(t,3.7,4.3);pis=smooth(t,5.6,5.8)*(.55+.45*math.sin(t*9));a=smooth(t,3.3,4.1);n.co.set(.75+.08*math.sin(t*19));cam=camera((lerp(.95,.35,k),lerp(-5.7,-5.1,k),lerp(1.05,1.15,k)),(lerp(.0,-.12,k),-2.9,lerp(1.05,1.12,k)),lerp(29,33,k),treme=.014,t=t)
        n.u.pose(t,(.12,-2.9,FL),pi,h=.50,coluna=(.22-.14*a,0,.06*(1-a)),cabeca=(-.30+.16*a,.12*math.sin(t*1.2),.06),pes=[(.17,.36,.092),(-.17,-.22,.14)],pes_rot=(0,-.9),maoD=(lerp(.30,.12,a),lerp(.34,.46,a),lerp(.42,.98,a)),poloD=(.9,-.3,-.4),maorD=(1.3*a,0,0),maoE=(-.14,.24,.66),poloE=(-.9,-.3,-.3),vento=(.4,.3,.05),vf=.7);n.u.luz(.8+.15*math.sin(t*27))
        b=smooth(t,3.9,4.7);n.z.pose(t,(-.78,-3.15,FL),-2.2,h=lerp(.93,.80,b),cabeca=(-.18,-.15,.0),coluna=(.12+.22*b,0,0),pes=[(.17,.16*b+.05,.092),(-.17,-.16*b-.05,.092)],bracoD=(.15,.2,0,.4),bracoE=(.1+.3*b,.2,0,.5+.4*b),vento=(.4,.2,.05),vf=.6);n.mk()
        mi.set(n.u.c.Tq@V((.10,.52,.50)),cam,on,pis,t);n.po.ini(cam);redemoinho(n.po,t,24,.2);n.po.fim()
    return q
@plano('B2',7.0)
def _(D):   # VIRADA: a peca e ele
    n=noite(anel=False,um=False,an=1.6);n.co.set(0);n.z.esconder();sv=[o for o in bpy.data.objects if o.name.startswith(('selo','tx'))];s0=None;TR=3.55;luz('AREA',(-.8,-2.4,2.3),(.2,-4.6,1.5),30,(1.,.66,.40),1.);kl=luz('POINT',(0,0,0),(0,0,1),0,LAR,.1)
    selo,tx=[o for o in sv if o.name.startswith('selo')],[o for o in sv if o.name.startswith('tx')];sa,st=selo[0],tx[0];selo[1].hide_render=tx[1].hide_render=True
    def q(t):
        k=smooth(t,.2,D);p=smooth(t,2.5,3.1);s=smooth(t,TR,TR+.18);w=t-TR;ac=smooth(t,1.6,2.4)*(.35+.3*math.sin(t*11));f=ac if w<0 else 1.+1.5*math.exp(-3*w)+.12*math.sin(t*7);kw=dict(h=.94,coluna=(.02+.05*s*(1-smooth(t,4.,4.8)),0,0),cabeca=(-.42*smooth(t,1.3,1.9)+.34*smooth(t,5.2,5.9),.06,.04),pes=[(.17,.10,.092),(-.17,-.10,.092)],bracoD=(.1,.2,0,.4),vento=(.3,-.7,.05),vf=.7)
        n.c.pose(t,(.2,-4.7,FL),0,**kw);alvo=n.c.Tq@V((-.27,.12,-.02));alvo=alvo.lerp(n.c.Tq@V((-.115,.235,.265)),p);alvo=alvo.lerp(n.c.Tq@V((-.34,.36,.12)),s);n.c.pose(t,(.2,-4.7,FL),0,maoE=alvo,poloE=(-.9,-.1,-.5),maorE=(.8*p,0,0),**kw);n.mk()
        n.ma.set(n.c,f if w>=0 else 0);n.ma.g.data.energy=1.2*f;n.ma.g.location=n.c.Tq@V((-.09,.27,.335));kl.location=n.c.Tq@V((-.05,.55,.30));kl.data.energy=1.6*max(0,f-.3)
        if w>=0:m=cai(n.c.Tq@V((-.30,.40,.13)),(-.35,.7,.6),w,(5.,3.,2.),FL+.02);sa.matrix_world=m;st.matrix_world=m@T(0,.009,0)@VIRA
        C=n.c.Tq@V((-.05,.16,.33));H=n.c.C@V((.02,.16,.13));u=smooth(t,4.7,5.9);al=C.lerp(H,.25+.65*u);cam=camera((lerp(-.25,.05,k),lerp(-3.2,-3.35,k),lerp(1.40,1.50,k)),al,lerp(46,40,u) if t>1. else 46,treme=.012+.10*math.exp(-6*abs(w)),t=t,foco=C.lerp(H,u),fstop=3.4);n.po.ini(cam);n.po.fim()
    return q
@plano('B3',11.0)
def _(D):   # ta na hora
    n=noite(um=False,an=1.2);luz('AREA',(.6,-7.2,2.4),(0,-3.7,1.4),52,(1.,.66,.42),1.6);pc=pedaco();ll=Lente([pc],'luz_verm')
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    def q(t):
        k=smooth(t,0,D);v=smooth(t,3.8,4.6);h=smooth(t,8.6,9.3);n.co.set(.8+.08*math.sin(t*17));cam=camera((lerp(-.55,.35,k),lerp(-7.1,-6.2,k),lerp(1.45,1.50,k)),(lerp(-.05,.10,k),-3.6,lerp(1.50,1.52,k)),lerp(29,33,k),treme=.016,t=t)
        n.z.pose(t,(-.62,-3.75,FL),-pi/2+.25,h=.94,cabeca=(-.03+.04*math.sin(t*2.1)*(t<3.8),.10,.03),coluna=(.05,0,0),pes=[(.15,.10,.092),(-.15,-.10,.092)],maoD=(lerp(.27,.18,smooth(t,.4,1.)*(1-smooth(t,3.4,4.))),lerp(.10,.42,smooth(t,.4,1.)*(1-smooth(t,3.4,4.))),lerp(.88,1.18,smooth(t,.4,1.)*(1-smooth(t,3.4,4.)))),poloD=(.8,-.4,-.6),bracoE=(.1,.2,0,.4),vento=(.5,.1,.05),vf=.7)
        n.c.pose(t,(.55,-3.70,FL),pi/2-.25-.95*v*(1-smooth(t,5.6,6.3)),h=.945,cabeca=(.02+.22*v*(1-smooth(t,5.6,6.3))-.30*h*(1-smooth(t,10.0,10.5)),.0,-.02),coluna=(.0,0,0),pes=[(.17,-.08,.092),(-.17,.10,.092)],maoE=(lerp(-.27,-.12,h),lerp(.10,.40,h),lerp(.88,1.12,h)),poloE=(-.9,-.2,-.5),maorE=(1.2*h,0,0),bracoD=(.1,.2,0,.4),vento=(-.4,.2,.05),vf=.7);n.ma.set(n.c,.8+.15*math.sin(t*4))
        pc.hide_render=h<.05;pc.matrix_world=n.c.p['maoE'].matrix_world@T(.0,.055,-.115)@Rx(.6);pinta(ll,VER,1.4*h*(.7+.3*math.sin(t*13)));n.po.ini(cam);redemoinho(n.po,t,30,.25);n.po.fim()
    return q
@plano('B4',7.4)
def _(D):   # vask sobe; zero e um ficam
    n=noite(an=.7,po=60);luz('AREA',(.5,-8.2,2.),(0,-4.8,1.4),60,(1.,.60,.36),1.6)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')) and o not in(n.u.s.a,n.u.s.t):o.hide_render=True
    def q(t):
        k=smooth(t,0,D);n.co.set(.9+.1*math.sin(t*21));cam=camera((lerp(-.9,.25,k),lerp(-7.9,-7.3,k),lerp(.95,.85,k)),(0,-3.5,lerp(1.75,2.05,k)),lerp(26,29,k),treme=.02+.05*smooth(t,4.6,5.),t=t*1.5)
        s=.3+3.6*(t/6.)**1.8;p=BASE+DIR*s;ar(n.c,t,T(*p)@Rz(pi+.5*math.sin(t*.5))@Rx(-.10),pes=[(.10,.02,.05),(-.10,-.08,.0)],pes_rot=(-.5,-.7),h=.95,bracoD=(.1,.45,0,.3),bracoE=(.0,.5,0,.3),cabeca=(.22,0,0),coluna=(-.10,0,0),vento=(.4,.5,-.2),vf=.9);n.ma.set(n.c,1.)
        a=smooth(t,1.6,2.3);b=smooth(t,4.4,5.0);n.z.pose(t,(-.45,-4.75,FL),pi+.45-.2*b,h=lerp(.93,.87,b),cabeca=(0,-.75*a*(1-smooth(t,3.9,4.4)),0),coluna=(.05+.08*b,0,0),pes=[(.17,.10+.15*b,.092),(-.17,-.10-.15*b,.092)],maoD=(lerp(.27,.16,b),lerp(.10,.56,b),lerp(.88,1.30,b)),poloD=(.8,-.3,-.6),bracoE=(.2,.3,0,.7),vento=(.4,.3,.05),vf=.7)
        r=smooth(t,.2,1.4);n.u.pose(t,(.48,-4.70,FL),pi-.45+.2*b,h=lerp(.60,.94,r)-.07*b,cabeca=(-.05,.55*smooth(t,2.8,3.3)*(1-smooth(t,4.3,4.7)),0),coluna=(.35*(1-r)+.05+.08*b,0,0),pes=[(.17,.10+.2*(1-r)+.12*b,.092),(-.17,-.12-.12*b,.092)],maoD=(lerp(.27,.18,b),lerp(.12,.58,b),lerp(.86,1.32,b)),poloD=(.8,-.3,-.6),bracoE=(.2,.3,0,.7),vento=(-.4,.3,.05),vf=.7);n.mk();n.po.ini(cam);redemoinho(n.po,t,50,.3);n.po.fim()
    return q
@plano('B5',3.8)
def _(D):   # dois contra cem
    n=noite(anel=False,an=3.4,po=80);n.co.set(0);n.c.esconder();n.an.matrix_world=(V((.1,-.9,-.42))).to_track_quat('-Z','Y').to_matrix().to_4x4();tr=tropa5(60,VER,4.);r=tr.r;fg=Fagulhas(160);ca,cb=Cabo(),Cabo();v=4.6;z=Z(poco);luz('AREA',(0,-.2,3.2),(0,-4.6,1.),70,(1.,.60,.36),2.)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    al=[(-1.0,.55),(1.1,.95),(-.3,1.45),(1.7,1.9),(-1.8,2.35),(.5,2.8)];y0=[-9.6-v*(h-.55)*.75 for _,h in al];pos=[((j%9-4)*1.45+.5*r[j][0],-15.-(j//9)*2.3-.8*r[j][1]) for j in range(54)];alt=lambda x,y:max(z(x,y),FL if math.hypot(x,y)<9.2 else -9)
    def q(t):
        k=smooth(t,0,D);cam=camera((lerp(.45,-.25,k),lerp(-1.6,-1.9,k),lerp(1.75,1.60,k)),(lerp(-.1,.1,k),-9,lerp(1.15,1.05,k)),lerp(25,27,k),treme=.07+.14*max(math.exp(-9*abs(t-h)) for _,h in al),t=t*2.4);tr.corre(t,v*t);fg.ini()
        for i,(x,h) in enumerate(al):
            y=y0[i]+v*min(t,h);p=V((x,y,alt(x,y)));w=t-h
            if w<0:tr.por(i,T(*p)@Rz(-.08*x))
            else:tr.por(i,T(0,0,1.0)@cai(p,(.6*x,-4.2,3.1),w,(2.6,.6,1.5),-.72)@T(0,0,-1.0));fg.tiro(p+V((0,.2,1.3)),w,26,4.,420)
        for j,(a,b) in enumerate(pos):yy=b+v*t;tr.por(6+j,T(a,yy,alt(a,yy))@Rz(.05*r[j][2]))
        for ch,cbo,s,x,ids in((n.z,ca,-1,-.62,(0,2,4)),(n.u.c,cb,1,.62,(1,3,5))):
            j=next((i for i in ids if t<al[i][1]+.22),ids[-1]);hx,h=al[j];Y=y0[j]+v*h;d=V((hx,Y,1.3))-V((x,-4.3,1.4));yw=math.atan2(-d.x,d.y);rc=.16*math.exp(-9*(t-h+.1)) if t>h-.1 else 0;ch.pose(t,(x,-4.3,FL),yw,h=.86,coluna=(.10,.1,0),cabeca=(-.04,0,0),pes=[(.18,-.24,.092),(-.18,.28,.092)],maoD=(.14,.62-rc,1.40+rc*.3),poloD=(.8,-.2,-.6),bracoE=(-.2,.4,0,.9),vento=(.2*s,.8,.05),vf=.9);cbo.set(ch.anteD@V((0,.066,-.33)),V((hx,Y+.15,alt(hx,Y)+1.3)),clamp((t-h+.11)/.10)*(1-smooth(t,h+.06,h+.22)))
        n.mk();semselo(n.u.s);n.u.luz(.9);fg.fim();n.po.ini(cam)
        for i in range(70):a=(t*1.1+i*.137)%1.;x=(i%11-5)*1.4;y=-15+v*t-(i%6)*2.4;n.po.puff((x,y,alt(x,y)+.3),a*1.3,1.3,1.7,.4,(.2,-.6,1.))
        n.po.fim()
    return q
# ================================================= ATO 3
def alto(dist,R,planeta=(AZ,EL,3000,560),an=1.,po=50,sol=.10,az=2.2):
    """la em cima: so ceu, anel, vask"""
    ceu(sol_az=az,sol_el=sol,forca=4.4,planeta=planeta,topo=(.012,.035,.075),hor=(.55,.22,.12));FOG['on']=False;c,z,lh,lb,mk,_u=elenco(False);z.esconder();escurece(.55);pinta(lh,CIA,0);pinta(lb,CIA,2.6);n=NS(c=c,z=z,lh=lh,lb=lb,ma=Marca(),po=Po(po),N=Anel(AZ,EL,dist,R))
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    n.N.set(1.,3.,1.);n.an=luz('SUN',(0,0,0),-DIR,an,LAR);n.an.data.angle=.25;return n
lo_=lambda o:o.matrix_world.translation.copy()
FLU=dict(h=.95,pes=[(.10,.02,.05),(-.10,-.10,.0)],pes_rot=(-.5,-.7),bracoD=(.05,.55,0,.3),bracoE=(-.05,.6,0,.3),cabeca=(.24,0,0),coluna=(-.10,0,0),vento=(.55,-.55,.15),vf=.9)
@plano('C1',6.0)
def _(D):   # subindo, maior que o mundo
    n=alto(1500.,900.,an=1.4,po=60);n.co=Coluna(r=1.5);n.co.mt=T(*(-DIR*40))@DIR.to_track_quat('Z','Y').to_matrix().to_4x4();n.co.l.data.energy=0;H=V((0,0,0))
    def q(t):
        k=smooth(t,0,D);n.co.set(0);n.co.l.data.energy=0;p=DIR*(1.6*t);c=p-DIR*lerp(2.6,8.5,k)+V((lerp(.9,.2,k),-.4,lerp(-.35,-.9,k)));ar(n.c,t,T(*p)@Rz(.35*math.sin(t*.6))@Rx(-.25),**FLU);n.ma.set(n.c,1.);cam=camera(c,p+DIR*lerp(6,60,k)+V((0,0,lerp(.7,6.,k))),lerp(28,22,k),treme=.05,t=t*1.6);n.po.ini(cam)
        for i in range(60):a=(t*.9+i*.171)%1.;x=i*2.4;R=1.2+2.5*((i*.37)%1);q0=p+V((R*math.cos(x),0,R*math.sin(x)))+DIR*3.;n.po.puff(q0,a*1.1,1.1,.5,.35,-DIR*9.)
        n.po.fim()
    return q
class Fechos:
    """tres aros cortados que giram e se fecham em volta dele"""
    def __init__(s):
        s.o=[]
        for i,R in enumerate((1.75,2.25,2.85)):
            b=B();b.torus(R,.085,Matrix(),'escuro',96,12,5.1);b.torus(R-.075,.022,Matrix(),'luz_ambar',96,8,5.1)
            for j in range(16):a=j*.32+.1;b.box((.20,.13,.26),Rz(a)@T(R+.04,0,0),'metal',.02)
            s.o.append(b.ob('fecho%d'%i))
        s.l=Lente(s.o,'luz_ambar')
    def set(s,p,t,k,f=3.):
        for i,o in enumerate(s.o):o.matrix_world=T(*p)@Rx(pi/2+(1-k)*(.9-.5*i)+.10*math.sin(t+i))@Ry((1-k)*(.7*(i-1)))@Rz((1-k)*(3.+i)+t*(.5+.25*i)*(1 if i%2 else -1)*(1-.8*k))@S(lerp(1.7,1.,k))
        pinta(s.l,LAR,f)
@plano('C2',6.4)
def _(D):   # diante do nucleo
    n=alto(150.,58.,an=2.0,po=50);n.N.p.matrix_world=n.N.m;fe=Fechos();b=B()
    for i,R in enumerate((11.5,15.,19.)):
        b.torus(R,.55+.12*i,Matrix(),'escuro',96,12,5.1-.4*i)
        for j in range(30):b.box((1.5,1.0,1.4),Rz(j*.165+i)@T(R+.4,0,0),'metal',.1)
    nu=b.ob('aros',50);nu.visible_shadow=False
    def q(t):
        k=smooth(t,0,D);fl=.25*math.sin(t*5.3)*smooth(t,1.2,1.6)*(1-smooth(t,5.0,5.5));n.N.set(1.,3.+4*fl,1.);n.an.data.energy=2.*(1+fl);nu.matrix_world=n.N.m@Rz(t*.12);p=DIR*(.5*t);ar(n.c,t,T(*p)@Rx(-.12),**FLU);n.ma.set(n.c,1.);fe.set(p+V((0,0,1.1)),t,smooth(t,2.6,6.6)*.8,2.6);e=DIR.cross(V((0,0,1))).normalized();cam=camera(p-DIR*lerp(4.6,6.4,k)+e*lerp(.9,.2,k)+V((0,0,lerp(.4,.8,k))),p+DIR*20+V((0,0,lerp(1.4,1.1,k))),lerp(24,23,k),treme=.03,t=t*1.4);n.po.ini(cam);chuva(n.po,t,30,3.,-1.5,.2,p);n.po.fim()
    return q
@plano('C3',7.6)
def _(D):   # toda coleira tem duas pontas
    n=alto(150.,58.,planeta=(-pi/2-.35,.10,3000,900),an=3.4,po=30,sol=.12,az=-1.15);n.N.c.hide_render=True;n.N.set(0,0,0);fe=Fechos();pc=pedaco();ll=Lente([pc],'luz_verm');rl=luz('POINT',(0,0,0),(0,0,1),0,VER,.05);TZ=4.7;semv=0
    def q(t):
        a=smooth(t,.5,1.5);s=smooth(t,TZ-.35,TZ);k=smooth(t,0,D);g=smooth(t,TZ,TZ+.5);cz=.12*math.sin(t*1.3);m=T(0,0,cz)@Rz(.06*math.sin(t*.8));kw=dict(FLU);kw.update(cabeca=(-.30*a*(1-s)+.14*s+.04,.05,.0),bracoD=(.05-.2*s,.55+.3*s,0,.3+.3*s),coluna=(-.04+.12*a-.20*s,0,0));ar(n.c,t,m,**kw);mao=n.c.Tq@V((-.32,.05,-.02));mao=mao.lerp(n.c.Tq@V((-.10,.42,.24)),a);mao=mao.lerp(n.c.Tq@V((-.20,.38,.80)),s);kw.pop('bracoE');ar(n.c,t,m,maoE=mao,poloE=(-.9,-.2,-.5),maorE=(1.3*a*(1-s)+.2*s,0,0),**kw);n.ma.set(n.c,1.+.2*math.sin(t*6))
        f=(1.1+.5*math.sin(t*13))*(1+3.*g);pinta(ll,VER,f);pc.matrix_world=n.c.p['maoE'].matrix_world@T(.0,.055,-.115)@Rx(.6);rl.location=pc.matrix_world@V((0,.12,.12));rl.data.energy=.8*f;fe.set(V((0,0,1.1+cz)),t,.8+.2*k,2.6);H=n.c.C@V((.03,.2,.14));cam=camera((lerp(.55,.10,k),lerp(2.75,2.15,k),lerp(1.25,1.32,k)),(lerp(-.05,-.06,k),0,lerp(1.38,1.46,k)+cz),lerp(33,38,k),treme=.02+.06*s,t=t*1.5,foco=H.lerp(pc.matrix_world.translation,a*(1-s)),fstop=4.);lo=pc.matrix_world.translation.copy()+(V(cam)-lo_(pc)).normalized()*.05;pc.matrix_world=T(*lo)@(V(cam)-lo).to_track_quat('Z','Y').to_matrix().to_4x4()@S(1.25);rl.location=lo+(V(cam)-lo).normalized()*.14;rl.data.energy=1.6*f;n.po.ini(cam);n.po.fim()
    return q
@plano('C4',3.2)
def _(D):   # KADUM
    n=noite(anel=False,um=True,an=3.2,po=60);n.co.set(0);n.c.esconder();tr=tropa5(70,VER,4.);r=tr.r;z=Z(poco);alt=lambda x,y:max(z(x,y),FL if math.hypot(x,y)<9.2 else -9);TF=1.15;v=4.8;luz('AREA',(-.8,-1.6,1.6),(0,-3.6,1.4),40,(1.,.62,.36),1.);on=[]
    for i in range(3):b=B();b.torus(1.,.018-.004*i,Matrix(),'luz_verm',96,8);o=b.ob('onda%d'%i);o.visible_shadow=False;on.append(o)
    pos=[((j%9-4)*1.05+.35*r[j][0]+(.5 if (j//9)%2 else 0),-(j//9)*1.55-.5*r[j][1]) for j in range(70)]
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    def q(t):
        w=t if t<TF else TF+.05*(1-math.exp(-(t-TF)*14));k=smooth(t,0,D);tr.corre(w,v*w);u=smooth(t,.35,.85)
        for j,(a,b) in enumerate(pos):
            y=-4.95+b-v*(TF+.05-w);tr.por(j,T(a,y,alt(a,y))@Rz(-.04*a),not(j<9 and abs(a)<.75 and b>-.9))
        n.z.pose(t,(0,-3.7,FL),0,h=.90,cabeca=(.30*u,0,0),coluna=(-.08*u,0,0),pes=[(.18,-.16,.092),(-.18,.18,.092)],maoE=(lerp(-.27,-.22,u),lerp(.15,.30,u),lerp(.9,2.02,u)),poloE=(-.9,-.1,-.2),bracoD=(-.4*u,.5*u+.2,0,.8),vento=(.1,-.8,.05),vf=.8);n.u.pose(t,(1.0,-3.9,FL),2.6,h=.86,maoD=(.14,.6,1.4),poloD=(.8,-.2,-.6),pes=[(.18,-.2,.092),(-.18,.2,.092)],vento=(.1,.8,.05),vf=.7);n.mk();semselo(n.u.s)
        m=n.z.p['maoE'].matrix_world.translation
        for i,o in enumerate(on):a=t-TF-.10*i;o.hide_render=a<0 or a>.8;o.matrix_world=T(*m)@Rx(.15)@S(.1+7.*max(a,0))
        cam=camera((lerp(.55,.20,k),lerp(-1.25,-1.55,k),lerp(1.05,1.15,k)),(0,-3.7,lerp(1.55,1.68,k)),lerp(26,28,k),treme=.08*(t<TF)+.015+.20*math.exp(-7*abs(t-TF)),t=t*2.2);n.po.ini(cam)
        for i in range(50):a=(i%10)*.05;x=(i%9-4)*1.1;y=-5.2-(i%5)*1.4;n.po.puff((x,y,FL+.1),t-TF-a+.3,1.9,1.5,.45,(.2,1.6,.5))
        n.po.fim()
    return q
class Quebra:
    """o anel em 9 pedacos"""
    def __init__(s,dist=2300.,R=640.,n=9,az=AZ,el=EL):
        d=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));s.m=T(*(d*dist))@(-d).to_track_quat('Z','Y').to_matrix().to_4x4()@Rz(-.55);A=5.1;w=A/n;s.n=n;s.p=[];r=random.Random(2);s.R=R
        for i in range(n):
            b=B();b.torus(R,R*.095,Matrix(),'escuro',24,14,w*.985);L=[]
            for j in range(16):a=r.uniform(.02,w-.02);q=R*(1+r.choice([-1,1])*r.uniform(.07,.12));b.box((R*r.uniform(.02,.07),R*r.uniform(.03,.10),R*r.uniform(.05,.14)),Rz(a)@T(q,0,0),'escuro',.5)
            o=b.ob('ped%d'%i,50);b=B()
            for j in range(6):b.torus(R,R*.045,T(0,0,R*.075)@Rz(j*w/6),'luz_ambar',5,10,w/6*.86)
            l=b.ob('pl%d'%i)
            for x in(o,l):x.visible_shadow=False
            s.p.append((o,l,Lente([l],'luz_ambar'),w*(i+.5),[r.uniform(-1,1) for _ in range(5)]))
        b=B();b.sph(R*.15,Matrix(),'luz_ambar',40,24);s.nu=b.ob('nuc');s.nu.visible_shadow=False;s.ln=Lente([s.nu],'luz_ambar')
    def set(s,luz_,sep,nuc,fn):
        """luz_(i)->(cor,f); sep = segundos desde a quebra"""
        for i,(o,l,le,a,k) in enumerate(s.p):
            c=V((math.cos(a),math.sin(a),0))*s.R;e=max(0,sep);m=s.m@T(c*(.05*e+.018*e*e)+V((0,0,20*k[0]*e)))@T(c)@Matrix.Rotation(.10*e*k[1],4,'X')@Matrix.Rotation(.10*e*k[2],4,'Y')@Rz(.07*e*k[3])@T(-c);m=T(0,0,-9*e*e*(1+.5*k[4]))@m;cor,f=luz_(i);o.matrix_world=m;l.matrix_world=m@Rz(w0(s,i));o.matrix_world=m@Rz(w0(s,i));l.hide_render=f<.02;pinta(le,cor,f)
        s.nu.matrix_world=s.m@S(max(nuc,.01));s.nu.hide_render=nuc<.02;pinta(s.ln,*fn)
def w0(s,i):return i*5.1/s.n
@plano('C5',5.4)
def _(D):   # o anel se apaga e se parte
    n=noite(anel=False,po=60);qb=Quebra();TB=2.75;n.c.esconder();tr=tropa5(40,VER,7.);r=tr.r;tr.corre(1.2,5.5);fg=luz('SUN',(0,0,0),-DIR,0,(1.,.8,.6));fg.data.angle=.1;z=Z(poco);alt=lambda x,y:max(z(x,y),FL if math.hypot(x,y)<9.2 else -9);A=[(3.0+1.6*(j//10),-pi/2+((j%10)-4.5)*.42+.1*r[j][0]) for j in range(40)]
    for j,(R,a) in enumerate(A):x,y=(R+1.6)*math.cos(a),(R+1.6)*math.sin(a)-.5;tr.por(j,T(x,y,alt(x,y))@Rz(a+pi/2),abs(x)>1.6)
    def q(t):
        k=smooth(t,0,D);u=t-.35;ver=smooth(t,.25,.7);n.co.cor(mix(LAR,VER,ver));n.co.set((1-smooth(t,TB-.2,TB))*(.9+.1*math.sin(t*37)));fl=math.exp(-3.2*max(0,t-TB))*(t>TB-.08)
        def L(i):
            a=.75+i*.20;return (mix(LAR,VER,smooth(t,.55,.75+.05*i)),3.*(1-smooth(t,a+.0,a+.12))*(1 if math.sin(t*61+i*3)>-.6 or t<a-.25 else .2))
        qb.set(L,t-TB,(1+1.1*smooth(t,TB-.5,TB)) if t<TB else 2.1+2.8*(1-math.exp(-7*(t-TB))) if t<TB+.35 else 0,(mix(VER,(1.,.8,.55),smooth(t,TB-.5,TB)),3.+9*smooth(t,TB-.5,TB)))
        n.an.data.energy=2.4*(1-smooth(t,.8,2.5));fg.data.energy=9*fl;n.te.cor(mix(LAR,VER,ver),1.5*(1-smooth(t,2.,TB)));n.z.pose(t,(-.55,-4.3,FL),0,h=.92,cabeca=(.34,.1,0),coluna=(-.08,0,0),pes=[(.17,-.14,.092),(-.17,.14,.092)],maoE=(lerp(-.22,-.27,smooth(t,1.,2.)),.25,lerp(1.95,.95,smooth(t,1.,2.))),poloE=(-.9,-.1,-.2),bracoD=(.1,.2,0,.5),vento=(.2,-.9-1.*fl,.05),vf=.8);n.u.pose(t,(.60,-4.5,FL),0,h=.92,cabeca=(.34,-.1,0),coluna=(-.08,0,0),pes=[(.17,.12,.092),(-.17,-.14,.092)],bracoD=(.1,.2,0,.4),bracoE=(.1,.2,0,.4),vento=(.2,-.9-1.*fl,.05),vf=.8);n.mk()
        cam=camera((lerp(.3,-.1,k),lerp(-9.0,-9.6,k),lerp(.9,.8,k)),(0,0,lerp(4.5,4.7,k)),lerp(25,23.5,k),treme=.03+.30*fl,t=t*2.);n.po.ini(cam)
        for i in range(50):x=i*2.4;n.po.puff((6*math.cos(x),6*math.sin(x)+2,FL+.2),t-TB-.35-(i%8)*.03,2.4,2.2,.5,(1.,-6.,.6))
        n.po.fim()
    return q
@plano('C6',5.0)
def _(D):   # vermelho vira azul
    n=noite(anel=False,um=False,an=.9,po=30);n.co.set(0);n.te.cor(LAR,0.);n.z.esconder();n.c.esconder();tr=tropa5(50,VER,6.);r=tr.r;luz('AREA',(-2.6,-1.6,2.6),(0,-5,1.4),110,(1.,.55,.30),1.6);bl=luz('AREA',(2.2,-2.6,2.4),(0,-5.4,1.4),0,(.10,.65,1.),1.6)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    for i,m in enumerate(tr.m):andar(m,1.3,V((0,0,0)),0,5.9+i*.61,lambda x,y:0.,1.)
    TT=[1.0,1.55,2.05,2.5,2.9]
    def q(t):
        k=smooth(t,0,D)
        for i,l in enumerate(tr.l):
            a=TT[i];o=1-smooth(t,a-.35,a-.25);b=smooth(t,a,a+.12)*(.4 if a+.16<t<a+.22 else 1);pinta(l,CIA if t>a-.1 else VER,6.*o*(.5+.5*(math.sin(t*50+i)>-.4))+5.*b);m=tr.m[i];e=smooth(t,a+.25,a+1.4)
            m.pose(t,(0,0,0),0,h=lerp(.86,.93,e)+.004*math.sin(t*2+i),coluna=(lerp(.24,.03,e),lerp(.25,0,e),0),cabeca=(lerp(-.25,-.02,e)-.30*e*(1-smooth(t,a+1.5,a+2.2)),.05*(i-2),0),pes=[(.13,lerp(.30,.08,e),.092),(-.13,lerp(-.35,-.08,e),lerp(.16,.092,e))],pes_rot=(0,-.8*(1-e)),bracoD=(lerp(.9,.05,e),.16,0,lerp(1.4,.3,e)),bracoE=(lerp(-.8,.05,e),.16,0,lerp(1.4,.3,e)))
        for j in range(50):
            q_=j//5;f=j%5;x=(q_-4.5)*1.02+(.5 if f%2 else 0)+.10*r[j][0];tr.por(j,T(x,-4.6-f*1.25-.2*r[j][1],FL)@Rz(.10*r[j][2]))
        bl.data.energy=130*smooth(t,1.2,3.4);cam=camera((lerp(-1.5,1.0,k),lerp(-2.3,-1.9,k),lerp(1.50,1.58,k)),(lerp(-.7,.45,k),-6,lerp(1.40,1.45,k)),lerp(31,28,k),treme=.012,t=t,foco=(0,-4.7,1.5),fstop=4.);n.po.ini(cam);n.po.fim()
    return q
@plano('C7',4.6)
def _(D):   # te peguei
    n=noite(anel=False,um=False,an=.8,po=70,planeta=(AZ,.62,3000,430));n.co.set(0);n.te.cor(LAR,0.);cb=Cabo();fg=Fagulhas(60);luz('AREA',(-1.8,-7.4,2.6),(0,-4.,1.6),90,(1.,.62,.36),1.6);qb=Quebra(2300.,640.);TT_=1.55;TP=3.05;deb=[]
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    r=random.Random(4)
    for i in range(16):o=rocha(20+i,3,'escuro');b=B();b.loft([(0,.75,.75),(9,.03,.03)],'luz_ambar',seg=16,sub=2);f=b.ob('rastro');f.visible_shadow=o.visible_shadow=False;deb.append((o,f,V((r.uniform(-55,55),r.uniform(60,170),r.uniform(60,150))),r.uniform(1.5,4.),r.uniform(.8,1.5)))
    QD=V((-.35,-.12,-.9)).normalized()
    def q(t):
        k=smooth(t,0,D);qb.set(lambda i:(VER,0),2.6+t,0,(VER,0))
        for o,f,p,e,v in deb:w=p+QD*(34*v*t);o.matrix_world=T(*w)@Rx(t*2)@S(e*.55);f.matrix_world=T(*w)@(-QD).to_track_quat('Z','Y').to_matrix().to_4x4()@S(e*.75,e*.75,e*1.1)
        A,Bz=V((3.2,20.,36.)),V((.75,2.8,FL+3.0))
        if t<TT_+.3:p=A.lerp(Bz,(t/(TT_+.6))**1.25)
        else:
            u=clamp((t-TT_-.3)/(TP-TT_-.3));p0=A.lerp(Bz,((TT_+.3)/(TT_+.6))**1.25);p1=V((.55,-1.9,FL));p=p0.lerp(p1,u);p.z=lerp(p0.z,p1.z,u**1.6)
        d=smooth(t,TP,TP+.12);e=smooth(t,TP+.35,TP+1.1)
        if t<TP:g=1-smooth(t,TP-.7,TP);ar(n.c,t,T(*p)@Rz(pi-.25+1.4*g*math.sin(t*2.1))@Rx(-1.0*g),h=.93,pes=[(.16,.25*g+.1,.10+.25*g),(-.16,-.25*g-.1,.10+.2*g)],bracoE=(.5+.6*math.sin(t*7)*g,1.0*g+.3,0,.6),maoD=(lerp(.45,.12,smooth(t,TT_,TT_+.2)),.30,lerp(1.5,1.85,smooth(t,TT_,TT_+.2))),poloD=(.8,-.3,-.3),cabeca=(-.2,0,0),vento=(0,-.3,1.3*g+.1),vf=1.3)
        else:ajoelha(n.c,t,(.55,-1.9),pi-.25,lerp(1.,.9,e),maoE=(-.24,.40,.14),poloE=(-.9,-.3,-.2),cabeca=(-.45+.30*e,0,0))
        a=smooth(t,.7,1.3);h=smooth(t,TT_+.3,TP);n.z.pose(t,(-.55,-5.0,FL),-.18,h=lerp(.93,.84,a)-.05*h,coluna=(-.10*a+.02-.18*h,.1*a,0),cabeca=(.36*(1-h)+.02,.0,0),pes=[(.18,.26*a,.092),(-.18,-.26*a,.092)],maoD=V((-.30,-4.70,FL+1.0)).lerp(V((-.36,-4.52,FL+1.86)),a).lerp(V((-.40,-4.86,FL+1.30)),h),poloD=(.8,-.2,-.6),bracoE=(.3,.4,0,.9),vento=(.2,-.7,.05),vf=.8);n.mk();n.ma.set(n.c,.25)
        cb.set(n.z.anteD@V((0,.066,-.33)),n.c.p['maoD'].matrix_world.translation,clamp((t-TT_+.28)/.28)*(1-smooth(t,TP+.05,TP+.3)));al=V((lerp(.6,.25,h),-1.,lerp(6.4,1.35,smooth(t,TT_,TP))));cam=camera((lerp(-.05,.35,k),lerp(-8.4,-8.0,k),lerp(.55,1.0,k)),al,lerp(24,29,smooth(t,TT_,TP)),treme=.05+.26*math.exp(-6*abs(t-TP)),t=t*2.);fg.ini();fg.tiro(p+V((0,0,1.6)),t-TT_,30,4.,300);fg.fim();n.po.ini(cam)
        for i in range(44):x=i*2.4;n.po.puff((.55,-1.9,FL),t-TP-(i%6)*.02,1.7,1.0,.5,(2.4*math.cos(x),2.4*math.sin(x),.8))
        n.po.fim()
    return q
# ================================================= EPILOGO
DIA=dict(sol_az=.72,sol_el=.16,forca=4.6,cor=(1.,.70,.46),hor=(.98,.55,.36),topo=(.07,.20,.32))
@plano('D1',9.6)
def _(D):   # uma lente sem dono
    ceu(planeta=(pi/2+.42,.34,3000,520),**DIA);Terreno(poco,0,0);te=Templo();te.cor(AMB,0);c,z,lh,lb,mk,u=elenco(False);po=Po(20);pinta(lh,DOU,0);pinta(lb,CIA,2.6);gl=luz('POINT',(0,0,0),(0,0,1),0,DOU,.05);luz('AREA',(.3,-7.0,2.0),(0,-4.,1.1),70,(1.,.80,.62),1.6);TL_=3.55;pc=pedaco();ll=Lente([pc],'luz_verm');pinta(ll,DOU,.6)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')):o.hide_render=True
    def q(t):
        k=smooth(t,0,D);a=smooth(t,.5,1.7);b=smooth(t,1.9,2.7);s=smooth(t,4.1,4.9);on=smooth(t,TL_,TL_+.15)*(.25 if TL_+.22<t<TL_+.32 else 1);ajoelha(c,t,(.42,-4.0),pi/2+.55,1.,cabeca=(-.12+.08*on+.03*math.sin(t*2.6)*smooth(t,5.2,5.6),-.22,.02),coluna=(.16,0,0),bracoD=(.3,.2,0,.7),bracoE=(.4,.2,0,.8),vento=(-.3,.3,.05),vf=.45);L=c.C@V((.034,.155,.142))
        kw=dict(cabeca=(-.10,.02,-.02+.04*math.sin(t*2.2)*smooth(t,6.4,6.8)),coluna=(.18-.04*s,0,0),bracoE=(.4,.2,0,.8),vento=(.3,.3,.05),vf=.45);ajoelha(z,t,(-.42,-4.22),-pi/2+.12,1.,**kw);m=z.Tq@V((.28,.20,.05));m=m.lerp(z.Tq@V((.10,.40,.24)),a);m=m.lerp(L+V((-.085,-.02,-.045)),b);m=m.lerp(z.Tq@V((.24,.22,.02)),s);kw2=dict(kw);ajoelha(z,t,(-.42,-4.22),-pi/2+.12,1.,maoD=m,poloD=(.8,-.4,-.5),maorD=(1.0*a*(1-s),0,0),**kw2);mk();pc.hide_render=t>TL_ or a<.05;pc.matrix_world=(T(*(z.p['maoD'].matrix_world@V((0,.05,-.115))))@Rz(-pi/2)@Rx(-pi/2)) if t<TL_ else Matrix()
        pinta(lh,DOU,4.5*on);gl.location=c.C@V((.03,.24,.14));gl.data.energy=.9*on;cam=camera((lerp(-.25,.18,k),lerp(-6.35,-5.85,k),lerp(1.02,1.10,k)),(lerp(.02,.10,k),-4.0,lerp(1.02,1.10,k)),lerp(32,38,k),treme=.012,t=t,foco=(0.1,-4.05,1.1),fstop=3.6);po.ini(cam);vento_chao(po,t,16,5.,.10);po.fim()
    return q
@plano('D2',7.6)
def _(D):   # cada um para um lado
    ceu(planeta=(pi/2-.30,.36,3000,560),**DIA);Terreno(poco,0,0);z=Z(poco);te=Templo();te.cor(AMB,0);c,zr,lh,lb,mk,u=elenco(True);po=Po(60);pinta(lh,DOU,4.5);pinta(lb,CIA,2.6);u.luz(.7);tr=tropa5(80,CIA,5.);r=tr.r;alt=lambda x,y:max(z(x,y),FL if math.hypot(x,y)<9.2 else -9)
    Ruina(62,250,58,2.45,.25,-.5,-6);Ruina(-27,120,14.5,1.8,-.4,-.7,-4);luz('AREA',(.4,-10.,4.),(0,-4.7,1.),260,(1.,.80,.62),3.)
    for o in bpy.data.objects:
        if o.name.startswith(('selo','tx')) and o not in(u.s.a,u.s.t):o.hide_render=True
    W=[(pi/2+((j*.618)%1.-.5)*2.6,2.2+9.*((j*.379)%1.)) for j in range(80)]
    def q(t):
        k=smooth(t,0,D);v=1.2;tr.corre(t,v*t,0.)
        for j,(a,R) in enumerate(W):x,y=(R+v*t)*math.cos(a),(R+v*t)*math.sin(a)-1.;tr.por(j,T(x,y,alt(x,y))@Rz(a-pi/2+.1*r[j][0]))
        e=smooth(t,.7,1.2)*(1-smooth(t,5.6,6.2));c.pose(t,(.05,-4.8,FL),0,h=.94,cabeca=(.02+.04*math.sin(t*2)*0,.55*smooth(t,2.4,2.9)*(1-smooth(t,5.0,5.6)),0),coluna=(-.02,0,0),pes=[(.17,-.10,.092),(-.17,.10,.092)],bracoD=(.1,.2,0,.4),bracoE=(.1,.2,0,.4),vento=(.6,-.4,.05),vf=.6);zr.pose(t,(-.85,-4.7,FL),-.05,h=.93,cabeca=(.02,-.75*e,0),coluna=(-.02,0,0),pes=[(.15,.10,.092),(-.15,-.10,.092)],bracoD=(.15,.2,0,.4),bracoE=(.1,.2,0,.4),vento=(.6,-.4,.05),vf=.6);u.pose(t,(.95,-4.6,FL),.05,h=.94,cabeca=(.0,.35*smooth(t,5.4,6.),0),coluna=(-.02,0,0),pes=[(.15,-.08,.092),(-.15,.10,.092)],bracoD=(.1,.2,0,.4),bracoE=(.1,.2,0,.4),vento=(.6,-.4,.05),vf=.6);mk()
        cam=camera((lerp(-.7,.25,k),lerp(-8.4,-9.6,k),lerp(1.55,2.3,k)),(0,2,lerp(1.95,2.2,k)),lerp(29,27,k),treme=.02,t=t);po.ini(cam)
        for i in range(50):a=(t*.5+i*.171)%1.;x=(i%11-5)*2.2;y=4+(i%7)*2.4;po.puff((x,y,alt(x,y)+.2),a*2.4,2.4,1.8,.22,(1.,.2,.4))
        po.fim()
    return q
@plano('D3',11.0)
def _(D):   # a crista do primeiro episodio, agora com tres
    ceu(sol_az=.55,sol_el=.24,forca=4.5,planeta=(pi/2+.10,.30,3000,820));Terreno(crista,0,0);z=Z(crista);c,zr,lh,lb,mk,u=elenco(True);pinta(lh,DOU,4.5);po=Po(48);Ruina(58,320,74,2.5,.22,-.5,-6);Ruina(-29,150,17.2,1.85,-.35,-.7,-5)
    def q(t):
        k=smooth(t,0,D);cam=camera((lerp(-2.8,3.6,k),lerp(-13.5,-17.5,k),z(0,-12)+lerp(1.2,2.9,k)),(lerp(-1.2,3.8,k),0,z(0,0)+lerp(2.6,3.6,k)),36);po.ini(cam)
        for ch,x0,f,kw in((c,-1.6,0.,{}),(zr,-3.4,.55,dict(cabeca=(-.05,.35*smooth(t,3.,3.6)*(1-smooth(t,5.,5.6)),0))),(u.c,-5.2,.2,{})):
            x=x0+1.05*t;p=V((x,.6*math.sin(x*.12),0));andar(ch,t,p,-pi/2,x+10+f,z,vento=(-.75,-.3,.05),vf=1.1,**kw);po.passos(x+10+f,1.05,1.35,V((-10-f,0,0)),-pi/2,z,5,.4,.5,(-.6,0,.1))
        mk();u.s.set(u.c);po.fim()
    return q
ORDEM=['A1','A2','A3','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6','C7','D1','D2','D3']
if __name__=='__main__':e1.rodar(P,sys.argv[1:])

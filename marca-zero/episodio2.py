"""MARCA ZERO - Episodio 2: CENTO E UM. Uso: python episodio2.py SAIDA PLANO[:ini:fim:passo] ..."""
import episodio1 as e1
from episodio1 import *
P={}
def plano(nome,dur):
    def f(g):P[nome]=(dur,g);return g
    return f
INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'
def texto(s,tam,mat='laranja',m4=None):
    cu=bpy.data.curves.new('tx','FONT');cu.body=s;cu.size=tam;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.0015
    if os.path.exists(INTER):cu.font=bpy.data.fonts.load(INTER,check_existing=True)
    cu.materials.append(M(mat));o=bpy.data.objects.new('tx',cu);bpy.context.scene.collection.objects.link(o)
    if m4:o.matrix_world=m4
    return o
VIRA=Rz(pi)@Rx(pi/2)          # texto de frente para +Y
class Lente:
    """material de luz so deste personagem (lente, cinto, pulso)"""
    def __init__(s,partes,nome,cor=None):
        s.m=M(nome).copy();b=M(nome)
        for me in {o.data for o in partes}:
            for i,m in enumerate(me.materials):
                if m==b:me.materials[i]=s.m
        s.e=s.m.node_tree.nodes['Emission'];s.c0=tuple(s.e.inputs[0].default_value);s.f0=s.e.inputs[1].default_value
        if cor:s.c0=cor
    def set(s,verm=0.,f=1.):
        s.e.inputs[0].default_value=[lerp(a,b,verm) for a,b in zip(s.c0,(1.,.03,.015,1))];s.e.inputs[1].default_value=s.f0*f
class Selo:
    """chapa raspada com o numero, sobre a marca do peito"""
    def __init__(s,num):
        b=B();b.box((.098,.016,.068),Matrix(),'metal',.003);s.a=b.ob('selo');s.t=texto(num,.056 if len(num)>1 else .066);s.on(False)
    def on(s,v):s.a.hide_render=s.t.hide_render=not bool(v)
    def set(s,c):m=c.Tq@T(-.072,.166,.335)@Rz(.22)@Rx(.08);s.a.matrix_world=m;s.t.matrix_world=m@T(0,.009,0)@VIRA
class Fagulhas:
    def __init__(s,n=90):
        b=B().sph(.016,Matrix(),'luz_ambar',6,4).ob('fg');b.hide_render=True;s.o=[inst(b,Matrix()) for _ in range(n)];s.k=np.random.RandomState(8).uniform(-1,1,(n,5));s.l=luz('POINT',(0,0,0),(0,0,1),0,(1,.5,.15),.12);s.i=0;s.e=0;s.p=None
        for o in s.o:o.visible_shadow=False
    def ini(s):s.i=0;s.e=0
    def tiro(s,p,t,n=40,v=4.5,luzf=900):
        if t<0 or t>1.3:return
        for o,k in zip(s.o[s.i:s.i+n],s.k[s.i:s.i+n]):
            d=V((k[0],k[1],k[2]+.35));q=V(p)+d*v*(1-math.exp(-1.6*t))/1.6*1.3+V((0,0,-3.6*t*t));o.hide_render=bool(q.z<.08 or t>.5+.8*abs(k[3]))
            vel=d*v*math.exp(-1.6*t)+V((0,0,-7.2*t));o.matrix_world=T(*q)@vel.to_track_quat('Z','Y').to_matrix().to_4x4()@S(1-.6*t/1.3,1-.6*t/1.3,1+vel.length*.9)
        s.i+=n;e=luzf*math.exp(-9*t)
        if e>s.e:s.e=e;s.p=p
    def fim(s):
        for o in s.o[s.i:]:o.hide_render=True
        s.l.data.energy=s.e
        if s.p is not None:s.l.location=V(s.p)+V((0,0,.1))
def cai(p,v,t,gir=(3.,2.,4.),chao=.36):
    """queda com quique curto ate parar; devolve matriz"""
    p=V(p);v=V(v);g=9.8;h=p.z-chao;tc=(v.z+math.sqrt(max(0,v.z*v.z+2*g*h)))/g;u=min(t,tc);q=p+v*u;q.z=p.z+v.z*u-g*u*u/2;r=u
    if t>tc:
        w=t-tc;vz=1.5;tb=2*vz/g;q=q+V((v.x,v.y,0))*.35*(1-math.exp(-3*w))/3
        q.z=chao+(vz*w-g*w*w/2 if w<tb else 0);r=tc+.12*(1-math.exp(-5*w))
    return T(*q)@Rz(gir[2]*r)@Rx(gir[0]*r)@Ry(gir[1]*r)
class Frota:
    def __init__(s,n,luzes=4,en=260):
        s.d=[drone()];s.d+=[inst(s.d[0],Matrix()) for _ in range(n-1)];s.sp=[luz('SPOT',(0,0,0),(0,1,0),en,(1,.08,.04),.06,.42) for _ in range(min(n,luzes))];s.en=en
    def set(s,i,m,vivo=1.):
        s.d[i].matrix_world=m
        if i<len(s.sp):s.sp[i].matrix_world=m@T(0,.36,0)@Rx(pi/2);s.sp[i].data.energy=s.en*vivo
def olha(p,a,inc=0.):
    p,a=V(p),V(a);d=a-p;return T(*p)@Rz(math.atan2(-d.x,d.y))@Rx(math.atan2(d.z,math.hypot(d.x,d.y))+inc)
def num(i):return 88+i
class Nave(Int):
    """camara com placas numeradas; o 101 fica aberto e vazio"""
    def __init__(s,**k):
        super().__init__(True);s.f.hide_render=True;s.G=[T((1 if i%2 else -1)*2.95,YP-3.6-(i//2)*2.3,.05)@Rz(pi/2 if i%2 else -pi/2) for i in range(14)];s.partes=[[] for _ in range(14)];s.vidro=[None]*14
        esc=[o for o in bpy.data.objects if o.name.startswith('i') and o.type=='MESH'];tam=s.tampas[0].data;pecas=set()
        for o in esc:
            loc=o.matrix_world.translation
            for i,G in enumerate(s.G):
                if (loc.xy-G.translation.xy).length>1.:continue
                if o.data==tam:s.vidro[i]=o
                elif o.data!=s.casu.data:s.partes[i].append((o,o.matrix_world.copy()));pecas.add(o)
        s.D=[Matrix()]*14;s.lc=Lente(pecas,'luz_ambar');s.lc.set(0,0)
        bb=B();bb.box((.60,.035,.30),Matrix(),'metal',.012);bb.box((.55,.02,.25),T(0,.012,0),'escuro',.006);bb.cyl(.018,.018,1.35,T(0,-.03,-.72),'metal',10);ch=bb.ob('placa');s.tx=[]
        for i,G in enumerate(s.G):
            m=G@T(.98,.30,1.45);(inst(ch,m) if i else setattr(ch,'matrix_world',m));s.tx.append(texto(str(num(i)),.21,'luz_ambar' if i<13 else 'laranja',m@T(0,.024,0)@VIRA))
        for o,_ in s.partes[13]:o.hide_render=True
        s.vidro[13].hide_render=True;s.tampa(1,.8);s.l101=luz('POINT',(2.75,2.6,2.15),(0,0,0),0,(.45,.9,1),.12)
    def calma(s,t,f=1.,al=0.):
        s.alarme(t,al)
        for l in s.lz:l.data.energy=lerp(120*f,l.data.energy,al)
        for a,b,i in s.cop:a.data.energy=15;b.data.energy=20
    def cem(s,t,passo=.42,avanco=1.0):
        """abre todos os casulos; devolve nada"""
        for i in range(13):
            u=smooth(t,.1+i//2*passo*.25,.9+i//2*passo*.25);G=s.G[i];s.vidro[i].matrix_world=G@T(0,0,1.95*u);k=smooth(t,.7+i//2*passo*.25,1.9+i//2*passo*.25)
            g=(1 if i%2 else -1)*1.35*smooth(t,1.5+i//2*passo*.25,2.6+i//2*passo*.25);D=G@T(0,(avanco+.45*(i//2%2))*k,-.14*k)@Rz(g)@Rx(-.05*math.sin(pi*k))@G.inverted();s.D[i]=D
            for o,m in s.partes[i]:o.matrix_world=D@m
    def tropa(s):
        """mais copias no meio do corredor, no escuro"""
        s.tr=[];r=random.Random(4)
        for j in range(6):
            for i in range(4):
                g=T((i-1.5)*.78+r.uniform(-.12,.12)+(.35 if j%2 else 0)-.17,9.6+j*1.25+r.uniform(-.2,.2),-.09)@Rz(pi+r.uniform(-.1,.1))
                for o,m in s.partes[0]:q=inst(o,g@s.G[0].inverted()@m);q.hide_render=True;s.tr.append(q)
def dupla():
    c=Cacador();z=Cacador(True);lv=Lente(c.p.values(),'luz_ciano');sz=Selo('0');sv=Selo('101');sz.on(True);return c,z,lv,sv,sz
YL=13.
# ================================================= ATO 1
@plano('A1',4.)
def _(D):   # o arpao atravessa o drone
    I=Int(True);c=Cacador();z=Cacador(True);F=Frota(4);fg=Fagulhas(110);cb=Cabo();luz('AREA',(1.6,15.6,2.6),(.2,13,1.3),110,(1,.75,.55),1.2);A=V((.1,8.9,2.25))
    def q(t):
        I.tampa(1,.8);I.alarme(t+2);k=smooth(t,0,D);cam=camera((lerp(-.16,-.02,k),lerp(15.1,14.8,k),lerp(1.78,1.88,k)),(lerp(.0,-.05,k),9.5,lerp(1.95,1.45,smooth(t,.5,1.8))),27,treme=.04+.16*math.exp(-4*abs(t-.4)),t=t*2);I.po.ini(cam);fg.ini()
        rec=.14*math.exp(-8*(t-.12)) if t>.12 else 0;baixa=smooth(t,1.9,2.6)
        parado(c,t,(.30,YL),pi+.05,chao0,maoD=V((.16,YL-.60+rec,lerp(1.46,1.20,baixa))),poloD=(.8,-.2,-.6),coluna=(.05,.15,0),h=.92,vento=(0,.6,0),vf=.3)
        parado(z,t+1,(-.50,YL+.1),pi-.15,chao0,maoD=V((-.55,YL-.46,1.42)),poloD=(.8,-.2,-.6),h=.92,vento=(0,.6,0),vf=.3,cabeca=(0,-.5*smooth(t,1.6,2.),0))
        th=.38;p=c.anteD@V((0,.066,-.33));m=olha(A,(0,YL,1.4)) if t<th else cai(A,(-.5,-2.2,1.6),t-th,(5.,2.5,3.));F.set(0,m,1. if t<th else 0)
        cb.set(p,m.translation,clamp((t-.10)/(th-.10)) if t<th else 1-smooth(t,1.0,1.35));fg.tiro(A,t-th,70,5.5,1600)
        if t>th+.75:fg.tiro(m.translation,t-th-.75,40,3.,300)
        for i in range(12):I.po.puff(m.translation,t-th-i*.09,1.5,1.0,.55,(.3*math.sin(i*2.),.3*math.cos(i*3.),.9))
        for j,(x,y,zz) in enumerate(((-1.55,7.2,2.7),(1.6,6.6,2.5),(-.5,4.6,3.2))):
            r=.5*math.exp(-3*max(0,t-th)) if t>th else 0;pp=V((x+.1*math.sin(t*1.4+j)+(-.4 if x<0 else .4)*smooth(t,th,th+.4),y-r,zz+.08*math.sin(t*3+j*2)));F.set(j+1,olha(pp,(0,YL,1.4))@Ry(.5*r*(-1)**j))
        I.po.fim();fg.fim()
    return q
@plano('A2',6.)
def _(D):   # o mesmo gesto, ao mesmo tempo
    I=Int(True);c=Cacador();z=Cacador(True);F=Frota(4);fg=Fagulhas(140);c1,c2=Cabo(),Cabo();Y=YL;luz('AREA',(0,Y-3.4,2.6),(0,Y,1.3),130,(1,.75,.55),1.2);X=[V((2.6,Y-1.7,2.35)),V((-2.6,Y-1.7,2.35))]
    def q(t):
        I.tampa(1,.8);I.alarme(t);k=t/D;a=-1.95+.75*smooth(k);r=lerp(3.6,2.7,k);cam=camera((r*math.cos(a),Y+r*math.sin(a),lerp(1.05,1.45,k)),(0,Y,lerp(1.50,1.46,k)),lerp(27,33,k),treme=.03+.12*math.exp(-5*abs(t-1.05)),t=t*1.6);I.po.ini(cam);fg.ini()
        u=smooth(t,.35,.7);b=smooth(t,1.8,2.4);tf=.82;rec=.12*math.exp(-8*(t-tf)) if t>tf else 0;h1=lerp(1.05,1.55,u)-.40*b;vi=smooth(t,2.0,2.5)
        jeito=.16*math.sin(max(0,t-3.)*5)*smooth(t,3.,3.3)
        kw=dict(poloD=(.6,-.4,-.7),bracoE=(.5,.3,0,1.1),h=.90,pes=[(.17,.2,.092),(-.17,-.16,.092)],vento=(0,.5,0),vf=.25)
        parado(c,t,(.23,Y),-pi/2-.5,chao0,maoD=V((.66-rec,Y-.45+rec*.5,h1)),cabeca=(jeito,-1.25*vi,0),coluna=(-.02,-.25*vi,0),**kw)
        parado(z,t,(-.23,Y),pi/2+.5,chao0,maoD=V((-.70+rec,Y-.30+rec*.5,h1)),cabeca=(jeito,1.25*vi,0),coluna=(-.02,.25*vi,0),**kw)
        for i,(p,ch,cb) in enumerate(zip(X,(c,z),(c1,c2))):
            th=1.05;m=olha(p,(0,Y,1.4)) if t<th else cai(p,(.5*(1-2*i),-1.2,1.4),t-th,(4.,3.*(1-2*i),3.));F.set(i,m,1. if t<th else 0)
            cb.set(ch.anteD@V((0,.066,-.33)),m.translation,clamp((t-tf)/(th-tf)) if t<th else 1-smooth(t,1.35,1.65));fg.tiro(p,t-th,55,5.,1200)
            for j in range(9):I.po.puff(m.translation,t-th-j*.1,1.4,.9,.5,(0,0,.8))
            pp=V(((-1.9+3.8*i),Y+3.9,2.9+.08*math.sin(t*3+i)));F.set(2+i,olha(pp,(0,Y,1.4)))
        I.po.fim();fg.fim()
    return q
@plano('A3',7.)
def _(D):   # mais drones tapam a luz da porta
    I=Int(True);c=Cacador();z=Cacador(True);F=Frota(9,5,360);luz('AREA',(-1.2,16.2,2.9),(.2,13.4,1.2),130,(1,.72,.5),1.2)
    def q(t):
        I.tampa(1,.8);I.alarme(t);k=smooth(t,0,D);cam=camera((lerp(-.12,.08,k),lerp(16.1,16.7,k),lerp(1.05,1.30,k)),(0,5,lerp(2.0,2.15,k)),lerp(26,29,k),treme=.04,t=t*1.5)
        for i in range(9):
            tt=t-.2-i*.30;u=1-(1-clamp(tt/2.8))**2.2;an=i*2.4;x=(1.55 if i else 0)*math.sin(an)*(.7+.1*i/2);zz=2.15+.75*(i%3)*.8+.2*math.cos(an);p=V((x*smooth(u,.25,.7),lerp(-7-i*.4,10.4-.62*i,u),lerp(1.9,zz,smooth(u,.3,.8))+.07*math.sin(t*3+i*2)));F.set(i,T(*p)@Rz(.25*math.sin(t*1.6+i*1.9))@Rx(-.22+.10*math.sin(t*2+i)+.25*(1-u)))
        g=smooth(t,.8,1.5)
        parado(c,t,(.80,13.6),pi,chao0,h=lerp(.93,.88,g),bracoD=(.5+.9*g,.15,0,.4),bracoE=(.3*g,.3,0,.6),pes=[(.15,.10+.1*g,.092),(-.15,-.10-.12*g,.092)],vento=(0,.7,0),vf=.25)
        parado(z,t,(-.80,13.7),pi,chao0,h=lerp(.93,.88,g),bracoD=(.5+.9*g,.15,0,.4),bracoE=(.3*g,.3,0,.6),pes=[(.15,.10+.1*g,.092),(-.15,-.10-.12*g,.092)],vento=(0,.7,0),vf=.25)
    return q
@plano('A4',6.5)
def _(D):   # gira um drone no cabo e varre os outros
    I=Int(True);c=Cacador();z=Cacador(True);F=Frota(7,4,220);fg=Fagulhas(200);cb=Cabo();Y=11.;R=2.25;H=2.95;luz('AREA',(.6,Y-4,2.4),(0,Y,1.3),150,(1,.75,.55),1.2);t0=1.5
    ang=lambda t:-1.4+2.2*max(0,t-t0)**1.55
    al=[(-1.4+2*pi*f) for f in(.42,.68,.95,1.35,1.7,2.1)];tc=[t0+((a+1.4)/2.2)**(1/1.55) for a in al]
    def q(t):
        I.tampa(1,.8);I.alarme(t);k=smooth(t,0,D);tr=sum(math.exp(-6*abs(t-x)) for x in tc);cam=camera((lerp(1.0,-.7,k),lerp(6.3,6.9,k),lerp(.70,.95,k)),(0,Y,lerp(1.75,1.95,k)),23,treme=.04+.10*min(1,tr),t=t*1.8);I.po.ini(cam);fg.ini()
        a=ang(t);u=smooth(t,.35,.9);fim=t0+4.1;solta=smooth(t,fim,fim+.4);dr=V((R*math.cos(a),Y+R*math.sin(a),H+.12*math.sin(a*2)));mao=V((.10+.16*math.cos(a)*(t>t0),Y-.05+.16*math.sin(a)*(t>t0),lerp(1.2,1.98,u)-.75*solta))
        parado(c,t,(0,Y),pi+.5*math.sin(a)*smooth(t,t0,t0+.5),chao0,maoD=mao,poloD=(.8,-.2,-.3),coluna=(-.04,.2*math.sin(a),.08*math.cos(a)),h=.90,pes=[(.19,.14,.092),(-.19,-.14,.092)],bracoE=(-.2,.7,0,.6),vento=(.5*math.cos(a+1.5),.5*math.sin(a+1.5),.1),vf=.7,cabeca=(.30,0,0))
        g=smooth(t,t0-.6,t0-.1)*(1-smooth(t,fim,fim+.6))
        z.pose(t,(-.95,Y-.55,.06),pi-.35,h=lerp(.92,.60,g),coluna=(.10+.45*g,0,0),cabeca=(.25*g,.3*math.sin(t*3),0),bracoD=(1.1*g+.2,.3,0,1.2),bracoE=(1.0*g+.2,.35,0,1.3),pes=[(.16,.20,.092),(-.16,-.22,.092)],vento=(0,.5,0),vf=.4)
        p=c.anteD@V((0,.066,-.33))
        if t<fim:m=olha(dr,(0,Y,2))@Ry(.8*smooth(t,t0,t0+.6))@Rx(t*3*smooth(t,t0,t0+1));cb.set(p,dr,smooth(t,.75,.95))
        else:m=cai(dr,(-3.*math.sin(a),2.5*math.cos(a),1.),t-fim);cb.set(p,dr,1-smooth(t,fim,fim+.2))
        F.set(0,m,1. if t<.95 else 0);fg.tiro(dr if t<1.6 else V((R*math.cos(-1.4),Y+R*math.sin(-1.4),H)),t-.95,24,3.5,500)
        for i,(b,x) in enumerate(zip(al,tc)):
            q0=V((R*math.cos(b),Y+R*math.sin(b),H+.05*math.sin(t*3+i)));F.set(i+1,olha(q0,(0,Y,1.4)) if t<x else cai(q0,(-2.4*math.sin(b)+.5*math.cos(b),2.0*math.cos(b),1.2),t-x,(4+i,3.,5-i)),1. if t<x else 0);fg.tiro(q0,t-x,38,5.,1100)
            for j in range(3):I.po.puff(q0,t-x-j*.12,1.3,1.,.5,(0,0,.5))
        I.po.fim();fg.fim()
    return q
def ofegante(c,t,pos,yaw,e,fase=0.,**k):
    """e: 1 = maos nos joelhos, 0 = de pe"""
    r=math.sin(t*5.2+fase);G=T(pos[0],pos[1],.06)@Rz(yaw)
    a=dict(h=lerp(.945,.86,e)+.006*r,quad=(.30*e,0,0),coluna=(.04+.50*e+.035*r,0,0),cabeca=(-.35*e,0,0),pes=[(.17,.02,.092),(-.17,.02,.092)],vento=(0,.2+1.5*e,0),vf=.12)
    if e>.02:
        for sd,n in((1,'D'),(-1,'E')):
            a['mao'+n]=(G@V((sd*.24,.16,.90))).lerp(G@V((sd*.17,.30,.60+.01*r)),e);a['polo'+n]=(sd*.9,-.5,.1)
    a.update(k);c.pose(t,(pos[0],pos[1],.06),yaw,**a)
@plano('A5',8.)
def _(D):   # silencio
    I=Nave();c,z,lv,sv,sz=dupla();sz.on(False);F=Frota(4,1);fg=Fagulhas(60);Y=11.;I.key.data.energy=0;luz('AREA',(.4,Y-3.2,2.5),(0,Y,1.2),120,(1,.80,.62),1.2)
    for i,(x,y,r) in enumerate(((-1.75,Y-1.2,.4),(1.6,Y-.7,2.),(1.9,Y+2.4,4.),(-1.2,Y+3.,1.))):F.set(i,T(x,y,.36)@Rz(r)@Rx(1.2+i)@Ry(.6*i),0)
    def q(t):
        I.calma(t,.9,1-smooth(t,.6,2.4));k=smooth(t,0,D);cam=camera((lerp(.35,-.1,k),lerp(Y-4.1,Y-2.75,k),lerp(1.05,1.40,k)),(0,Y,lerp(1.05,1.42,k)),lerp(29,33,k),treme=.018,t=t,foco=(0,Y,1.3),fstop=3.);I.po.ini(cam);fg.ini()
        e=1-smooth(t,1.6,2.3);v=smooth(t,1.0,1.4);kv=dict(cabeca=(lerp(0,-.35,e),.75*v,0));kz=dict(cabeca=(lerp(0,-.35,e),-.75*v,0))
        ofegante(c,t,(.46,Y),pi,e,**dict(kv,cabeca=(kv['cabeca'][0],-1.*v,0)));ofegante(z,t,(-.46,Y),pi,e,**dict(kz,cabeca=(kz['cabeca'][0]+.06*math.sin(t*2.2)*(t>3.5),1.*v*(1-.7*smooth(t,5.2,5.8)),0)))
        for i in range(16):I.po.puff((1.8*math.sin(i*2.4),Y-.6+1.5*math.cos(i*1.7),.4),(t*.45+i/16)%1*3.2,3.2,1.5,.32,(.1,.1,.45))
        fg.tiro((-1.75,Y-1.2,.6),t-.5,20,2.,120);fg.tiro((1.6,Y-.7,.6),t-2.6,20,2.,120);I.po.fim();fg.fim()
    return q
# ================================================= ATO 2
@plano('B1',7.)
def _(D):   # entre os casulos numerados
    I=Nave();c,z,lv,sv,sz=dupla();I.key.data.energy=0;l=luz('AREA',(-1.6,8,2.7),(.4,8,1.3),75,(1,.82,.65),1.)
    def q(t):
        I.calma(t);v=1.0;y=11.6-v*t;l.location.y=y-1.;k=smooth(t,0,D);cam=camera((-1.95,y-1.35-.3*k,1.50),(.9,y-.35,1.38),25,treme=.03,t=t)
        andar(c,t,V((.30,y+.25,0)),pi,v*t+10,chao0,L=1.22,vento=(0,.4,0),vf=.25,cabeca=(-.02,.35+.2*math.sin(t*.9),0));andar(z,t,V((1.30,y-.75,0)),pi,v*t+10.5,chao0,L=1.22,vento=(0,.4,0),vf=.25,cabeca=(.05,-.55*smooth(t,.4,.9)+.05*math.sin(t*3),0))
    return q
@plano('B2',4.)
def _(D):   # mandava... a mim
    I=Nave();c,z,lv,sv,sz=dupla();sz.on(False);I.key.data.energy=0;Y=4.9;luz('AREA',(-.9,Y-1.8,2.2),(0,Y,1.6),38,(1,.82,.65),.8)
    def q(t):
        I.calma(t);k=smooth(t,0,D);camera((lerp(-.42,-.25,k),Y-lerp(1.55,1.20,k),1.62),(.12,Y,1.60),40,treme=.012,t=t,foco=(.2,Y-.12,1.62),fstop=1.8)
        parado(c,t,(.22,Y),pi,chao0,cabeca=(lerp(.02,-.22,smooth(t,.5,1.4))+.20*smooth(t,2.2,2.7),.12*math.sin(t*1.1),.05),vento=(0,.2,0),vf=.1);z.pose(t,(-.55,Y+1.25,.06),pi-.2,h=.94,cabeca=(0,-.25,.05),vento=(0,.2,0),vf=.1)
    return q
@plano('B3',7.)
def _(D):   # o casulo 101
    I=Nave();c,z,lv,sv,sz=dupla();I.key.data.energy=0;tx=I.tx[13];tx.hide_render=True;PY=2.6+.98;gl=luz('POINT',(2.05,PY,1.75),(0,0,0),0,(1,.85,.7),.15)
    def q(t):
        I.calma(t,.8);on=smooth(t,.7,.76)*(.3 if .85<t<.95 else 1);I.l101.data.energy=85*on;gl.data.energy=16;k=smooth(t,1.4,D);u=smooth(t,1.5,2.2);w=max(0,t-2.2)*smooth(t,2.2,2.5)*(1-smooth(t,3.7,4.));tx.hide_render=t<2.75
        cam=camera((lerp(-.55,1.15,k),lerp(5.7,PY+1.25,k),lerp(1.45,1.72,k)),(lerp(2.3,2.6,k),lerp(3.0,PY-.12,k),lerp(1.28,1.45,k)),lerp(26,36,k),treme=.018,t=t,foco=(lerp(2.2,2.63,k),PY-.1,1.45),fstop=3.2);I.po.ini(cam)
        b=smooth(t,3.9,4.6);m=V((2.52,PY+.10*math.sin(w*6),1.47+.04*math.cos(w*6)))
        parado(c,t,(1.86,PY-.12),-pi/2,chao0,maoD=V((1.98,PY-.35,.95)).lerp(m,u*(1-b)) if u*(1-b)>.01 else None,poloD=(.7,-.4,-.7),maorD=(.4*u*(1-b),0,0),cabeca=(-.06,-.10+.5*smooth(t,5.,5.6),0),coluna=(.08*u,0,0),vento=(0,.2,0),vf=.1)
        parado(z,t,(.75,PY+.75),-pi/2-.3,chao0,cabeca=(-.08*smooth(t,4.6,5.2),0,.05),vento=(0,.2,0),vf=.1)
        for i in range(10):I.po.puff((2.5,PY+.1*math.sin(i*2),1.40),t-2.25-i*.14,1.5,.30,.6,(-.12,.06*math.cos(i*3),-.22))
        I.po.fim()
    return q
@plano('B4',6.)
def _(D):   # VIRADA: embaixo da marca, o mesmo numero
    I=Nave();c,z,lv,sv,sz=dupla();sz.on(False);z.esconder();I.key.data.energy=0;I.l101.data.energy=70;X,Y=1.55,3.1;yaw=pi/2;luz('AREA',(-.2,Y-1.2,2.3),(X,Y,1.45),42,(1,.84,.7),.7)
    def q(t):
        I.calma(t,.5);sv.on(t>1.45);d=smooth(t,.35,.9);s=smooth(t,2.4,3.3);k=smooth(t,0,D)
        parado(c,t,(X,Y),yaw,chao0,cabeca=(lerp(-.05,-.42,d)+.40*smooth(t,3.2,3.7),.10*math.sin(t*9)*.25*(t>3.2),0),coluna=(.03+.02*math.sin(t*6)*(t>2.6),0,0),vento=(0,.15,0),vf=.08)
        w=max(0,t-.95)*(1-smooth(t,1.9,2.2));u=smooth(t,.4,.95)*(1-smooth(t,1.95,2.4));alvo=c.Tq@V((-.05+.045*math.sin(w*9),.235,.325+.02*math.cos(w*9)));re=c.Tq@V((.27,.14,.06))
        if u>.01:parado(c,t,(X,Y),yaw,chao0,cabeca=(lerp(-.05,-.42,d)+.40*smooth(t,3.2,3.7),0,0),coluna=(.03,0,0),maoD=re.lerp(alvo,u),poloD=(.9,-.3,-.5),maorD=(.3,0,0),vento=(0,.15,0),vf=.08)
        sv.set(c);p=c.Tq@V((-.04,.16,.36));cz=c.C@V((0,.1,.13));al=p.lerp(cz,smooth(t,3.0,4.0)*.62);camera((X-lerp(1.25,.78,smooth(t,.2,2.6))-.10*s,Y+lerp(-.35,-.10,k),lerp(1.52,1.44,smooth(t,0,2.))+.08*s),al,42,treme=.012+.02*(t>3.),t=t*1.5,foco=al,fstop=4.)
    return q
@plano('B5',7.)
def _(D):   # Zero mostra o zero
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(True);I.key.data.energy=0;I.l101.data.energy=60;X,Y=.35,3.25;luz('AREA',(1.5,Y+1.5,2.4),(X,Y,1.45),40,(1,.84,.7),.7)
    def q(t):
        I.calma(t,.6);k=smooth(t,0,D);u=smooth(t,.2,.9)*(1-smooth(t,2.6,3.3));G=T(X,Y,.06)@Rz(-pi/2)
        kw=dict(cabeca=(-.10+.12*smooth(t,1.,1.6),.06*math.sin(t*1.3),.08),vento=(0,.15,0),vf=.08)
        z.pose(t,(X,Y,.06),-pi/2,h=.94,**kw);al=z.Tq@V((-.02,.30,.30))
        if u>.01:z.pose(t,(X,Y,.06),-pi/2,h=.94,maoE=(G@V((-.26,.14,.85))).lerp(z.Tq@V((-.17,.24,.25)),u),poloE=(-.9,-.3,-.5),maorE=(.3,0,0),**kw)
        sz.set(z);parado(c,t,(1.75,Y-.35),pi/2-.1,chao0,cabeca=(-.2,0,.05),vento=(0,.15,0),vf=.08);sv.set(c)
        camera((lerp(1.95,1.45,k),Y+lerp(.42,.28,k),lerp(1.55,1.52,k)),(X,Y,lerp(1.42,1.50,k)),lerp(36,42,k),treme=.012,t=t,foco=(X+.15,Y,1.5),fstop=2.4)
    return q
# ================================================= ATO 3
def ajoelha(k):
    """k=1 de joelhos, 0 de pe"""
    return dict(h=lerp(.94,.505,k),pes=[(.13,lerp(.02,-.40,k),lerp(.092,.13,k)),(-.13,lerp(-.02,-.36,k),lerp(.092,.13,k))],pes_rot=(-1.25*k,-1.25*k))
@plano('C1',6.)
def _(D):   # de joelhos
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(True);I.key.data.energy=0;I.l101.data.energy=110;X,Y=.9,2.75
    luz('AREA',(-1.4,Y+1.2,2.6),(X,Y,.9),45,(1,.8,.62),1.)
    def q(t):
        I.calma(t,.5);k=smooth(t,.2,1.25);cam=camera((lerp(-1.7,-2.0,t/D),lerp(3.9,4.6,t/D),lerp(1.1,2.1,smooth(t,.3,D))),(lerp(X,1.3,t/D),Y+.1,lerp(1.05,.95,t/D)),28,treme=.015+.05*math.exp(-6*abs(t-1.2)),t=t)
        c.pose(t,(X,Y,.06),pi/2+.25,coluna=(.05+.28*smooth(t,.9,1.9),0,0),cabeca=(-.10-.35*smooth(t,1.2,2.2),0,.05),bracoD=(.12,.10,0,.15),bracoE=(.12,.10,0,.15),vento=(0,.05,0),vf=lerp(.4,.03,k),**ajoelha(k));sv.set(c)
        parado(z,t,(-.35,Y+1.5),-pi/2-.75,chao0,cabeca=(-.15,0,.05),vento=(0,.1,0),vf=.06);sz.set(z)
    return q
@plano('C2',7.)
def _(D):   # a mao estendida
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(True);I.key.data.energy=0;I.l101.data.energy=60;Y=3.2;luz('AREA',(-.2,Y+2.6,2.4),(.2,Y,1.1),70,(1,.8,.62),1.)
    xv,xz=.75,-.32
    def q(t):
        I.calma(t,.7);k=smooth(t,0,D);u=smooth(t,.3,1.1);g=smooth(t,2.3,2.9);s=smooth(t,3.1,4.1);cam=camera((lerp(.55,.25,k),Y+lerp(3.0,2.65,k),lerp(1.05,1.40,s)),(.20,Y,lerp(1.0,1.32,s)),lerp(30,33,k),treme=.015,t=t,foco=(.2,Y,1.2),fstop=3.)
        me=V((.17,Y+.02,lerp(.95,1.16,s)));mz=V((xz+.20,Y-.20,.88)).lerp(me+V((-.05,0,.0)),u)
        z.pose(t,(xz,Y,.06),-pi/2,h=.93,quad=(.10*u*(1-s),0,0),coluna=(.05+.30*u*(1-s),0,0),cabeca=(-.05*(1-s)+.05,0,.05),maoD=mz,poloD=(.7,-.6,-.4),maorD=(0,1.2*u,0),pes=[(.14,.16,.092),(-.14,-.16,.092)],vento=(0,.1,0),vf=.08)
        kw=ajoelha(1-s);mv=V((xv-.15,Y+.25,.62)).lerp(me+V((.05,0,.01)),g)
        c.pose(t,(xv,Y,.06),pi/2,coluna=(.33*(1-s)+.04,0,0),cabeca=(lerp(-.40,.18,smooth(t,.9,1.6))*(1-s),0,.04),maoD=mv,poloD=(.7,-.6,-.4),maorD=(0,1.2*g,0),bracoE=(.1,.1,0,.2),vento=(0,.1,0),vf=.08,**kw);sv.set(c);sz.set(z)
    return q
@plano('C3',6.5)
def _(D):   # o corretor, enorme
    I=Nave();c,z,lv,sv,sz=dupla();I.key.data.energy=0;H=Holo(4.3);H.c.hide_render=True;az=luz('POINT',(0,8.6,1.8),(0,0,0),0,(.1,.7,1),.5);Y=4.4
    def q(t):
        on=smooth(t,.55,1.0);I.calma(t,lerp(.6,.22,on));k=smooth(t,0,D);cam=camera((lerp(.25,-.05,k),lerp(1.1,1.75,k),lerp(1.15,1.0,k)),(0,8,lerp(1.75,2.05,k)),lerp(26,27,k),treme=.02+.05*on,t=t*1.4)
        H.set((0,8.8,.75),cam,on*(1 if not .62<t<.70 else .3),t*.6,1.);H.c.hide_render=True;H.l.data.energy=0;az.data.energy=170*on*(.9+.1*math.sin(t*37));g=smooth(t,.7,1.2)
        parado(c,t,(.48,Y),0,chao0,bracoE=(.9*(1-g)*smooth(t,.1,.4)+.05,.2,0,.8*(1-g)+.3),cabeca=(.10*g,.05*math.sin(t*40)*(t>4.3),0),coluna=(-.05*g+.01*math.sin(t*38)*(t>4.3),0,0),vento=(0,-.36-.24*g,0),vf=.1+.25*g);parado(z,t+1,(-.48,Y+.1),0,chao0,bracoD=(.2+.6*g,.25,0,.8*g+.3),cabeca=(.10*g,0,0),coluna=(-.05*g,0,0),vento=(0,-.36-.24*g,0),vf=.1+.25*g)
        sv.on(False);sz.on(False)
    return q
@plano('C4',5.5)
def _(D):   # a lente fica vermelha
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(True);I.key.data.energy=0;Y=4.6;gl=luz('POINT',(0,0,0),(0,0,0),0,(1,.05,.02),.05);luz('AREA',(-1.4,Y-1.2,2.3),(.2,Y,1.5),38,(.75,.9,1),.8);xv,xz=.36,-.42
    def q(t):
        r=0 if t<1.0 else (1 if (t>1.75 or 1.12<t<1.2 or 1.35<t<1.5) else 0);f=.08 if 1.0<t<1.10 or 1.55<t<1.7 else 1;lv.set(r,f*(1.25 if r else 1));I.calma(t,.55,.35*smooth(t,1.75,2.2));rig=smooth(t,1.7,1.85);k=smooth(t,0,D)
        ap=smooth(t,1.9,2.15);pu=.05*math.sin(t*13)*smooth(t,3.,3.3)*(1-smooth(t,4.8,5.2));me=V((-.06,Y-.36,1.16))
        c.pose(t,(xv,Y,.06),pi/2+.55,h=.945,cabeca=(lerp(-.30,.03,rig),lerp(.25,0,rig),lerp(.15,0,rig)),coluna=(lerp(.10,-.02,rig),0,0),maoE=V((xv-.05,Y-.36,.95)).lerp(me,ap),poloE=(-.8,-.4,-.5),bracoD=(.05,.12,0,.2),vento=(0,.1,0),vf=.06);sv.set(c)
        z.pose(t,(xz+pu*.6,Y+.02,.06),-pi/2-.55,h=.93,cabeca=(.02,.10*math.sin(t*7)*(t>3.),-.05),coluna=(.05-.12*smooth(t,2.4,3.),0,pu),maoD=V((xz+.20,Y-.32,.95)).lerp(me+V((-.03,0,.02)),ap),poloD=(.7,-.5,-.6),bracoE=(.2,.35,0,.7),vento=(0,.1,0),vf=.1);sz.set(z)
        L=c.C@V((.03,.22,.14));gl.location=L;gl.data.energy=1.6*r*f;a=smooth(t,2.0,3.0);p=L.lerp(V((0,Y-.1,1.50)),a);camera((lerp(-.30,-.05,a),Y-lerp(.95,2.0,a),lerp(1.66,1.50,a)),p,lerp(42,34,a),treme=.012+.03*(1.<t<1.9),t=t*2,foco=p.lerp(V((.1,Y-.1,1.5)),a),fstop=3.2)
    return q
@plano('C5',4.5)
def _(D):   # o arpao sobe contra a vontade
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(True);sz.on(False);I.key.data.energy=0;Y=4.6;gl=luz('POINT',(0,0,0),(0,0,0),0,(1,.05,.02),.05);luz('AREA',(-.9,Y+1.9,2.4),(.1,Y,1.5),40,(1,.8,.7),.8);xv,xz=.52,-.42;lv.set(1,1.25)
    def q(t):
        I.calma(t,.45,.55);k=smooth(t,0,D);tr=.012*math.sin(t*31)+.008*math.sin(t*47);u=clamp(.55*smooth(t,.2,1.5)+.10*math.sin(t*5)*(t<2.6)*smooth(t,.5,1.)+.45*smooth(t,2.4,3.4))
        z.pose(t,(xz,Y,.06),-pi/2,h=.93,cabeca=(.10*u,.05*math.sin(t*5),0),coluna=(.03-.08*u,0,0),maoD=V((.0,Y-.24,1.12)),poloD=(.7,-.5,-.6),bracoE=(.3,.4,0,.9),vento=(0,.1,0),vf=.1)
        mao=V((.38,Y+.33,.98)).lerp(V((.08,Y+.10,1.55)),u)+V((tr,tr*.6,tr))
        c.pose(t,(xv,Y,.06),pi/2,h=.94,cabeca=(.02+tr,.22*math.sin(t*4)*(1-smooth(t,2.4,3.)),.10*math.sin(t*3.3)*(1-smooth(t,2.4,3.))),coluna=(.02+tr,0,0),maoE=V((.04,Y-.22,1.13)),poloE=(-.8,-.4,-.5),maoD=mao,poloD=(.8,-.3,-.6),vento=(0,.1,0),vf=.08);sv.set(c)
        gl.location=c.C@V((.03,.22,.14));gl.data.energy=1.6;camera((lerp(-.25,.02,k),Y+lerp(2.25,1.95,k),lerp(1.45,1.60,k)),(.05,Y,lerp(1.40,1.54,k)),lerp(29,30,k),treme=.02,t=t*2,foco=(.2,Y+.1,1.6),fstop=3.4)
    return q
@plano('C6',5.5)
def _(D):   # cem lentes se acendem
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(False);sz.on(False);I.key.data.energy=0;Y=3.6;lv.set(1,1.25);xv,xz=.52,-.42;luz('AREA',(0,Y-2.4,2.3),(0,Y,1.3),36,(1,.78,.66),1.)
    I.tropa();lt=[luz('POINT',(x,y,1.75),(0,0,0),0,(1,.05,.02),.05) for x in(-.9,.9) for y in(8.9,11.4)]
    ol=[luz('POINT',G@V((0,.75,1.80)),(0,0,0),0,(1,.05,.02),.05) for G in I.G[:13]]
    def q(t):
        I.calma(t,.5,.5*(1-smooth(t,.2,1.)));I.cem(t);k=smooth(t,.3,D);ap=smooth(t,1.9,2.0)
        for l in I.lz:l.data.energy*=lerp(1,.16,smooth(t,1.2,2.))
        I.lc.set(1,3.2*ap)
        for a,b,i in I.cop:a.data.energy=lerp(15,3,ap);b.data.energy=lerp(20,2,ap)
        for l,G,Dm in zip(ol,I.G,I.D):l.data.energy=22*ap;l.location=Dm@G@V((0,.65,1.75))
        for l in lt:l.data.energy=26*ap
        for o in I.tr:o.hide_render=t<1.95
        v=smooth(t,2.7,D);cam=camera((lerp(.15,0,k),lerp(lerp(Y-1.9,Y-2.7,k),Y+.9,v),lerp(lerp(1.55,2.35,k),lerp(2.35,1.72,smooth(v,.55,1)),v)),(0,lerp(Y+3.,Y+7.5,v),lerp(lerp(1.45,1.30,k),1.50,v)),lerp(lerp(30,25,k),30,v),treme=.02+.03*ap,t=t*1.5);I.po.ini(cam);tr=.008*math.sin(t*31);g=smooth(t,1.2,1.7)
        c.pose(t,(xv,Y,.06),pi/2,h=.94,cabeca=(.02,0,0),coluna=(.02,0,0),maoE=V((.04,Y-.22,1.13)),poloE=(-.8,-.4,-.5),maoD=V((.08+tr,Y+.10,1.55+tr)),poloD=(.8,-.3,-.6),vento=(0,.1,0),vf=.08)
        z.pose(t,(xz,Y,.06),-pi/2,h=.93,cabeca=(.05,1.05*g,0),coluna=(-.10,.15*g,0),maoD=V((.0,Y-.24,1.12)),poloD=(.7,-.5,-.6),bracoE=(.3,.4,0,.9),vento=(0,.1,0),vf=.1)
        for i in range(26):
            G=I.G[i%13];I.po.puff(G@V((.3*math.sin(i*2.),.55,.35+.9*(i//13))),t-.15-(i%13)//2*.1,2.6,1.1,.45,(-.3 if i%2 else .3,-.2,-.05))
        I.po.fim()
    return q
ORDEM=['A1','A2','A3','A4','A5','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6']
if __name__=='__main__':e1.rodar(P,sys.argv[1:])

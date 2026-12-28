"""MARCA ZERO - Episodio 3: CEM CONTRA UM. Uso: python episodio3.py SAIDA PLANO[:ini:fim:passo] ..."""
import episodio2 as e2
from episodio2 import *
P={}
def plano(nome,dur):
    def f(g):P[nome]=(dur,g);return g
    return f
SOLB=dict(sol_az=2.55,sol_el=.27,planeta=(1.95,.36,3000,600))   # sol da clareira (atos 2 e 3)
class Tropa:
    """n copias de lente vermelha: K poses-base, o resto e instancia"""
    def __init__(s,n,K=5):
        s.m=[Cacador(True,False) for _ in range(K)];s.l=[Lente(m.p.values(),'luz_ambar') for m in s.m];s.brilho(1.);s.o=[[(inst(o,Matrix()),o) for o in s.m[j%K].p.values()] for j in range(n)];s.n=n;s.K=K
        for m in s.m:m.esconder()
        r=random.Random(12);s.r=[(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)) for _ in range(n)]
    def brilho(s,f):
        for l in s.l:l.set(1,2.6*f)
    def corre(s,t,d,v=1.):
        for i,m in enumerate(s.m):andar(m,t,V((0,0,0)),0,d+i*.61+3,lambda x,y:0.,v,cabeca=(-.12,0,0))
    def guarda(s,t,k=1.):
        """parados, arpao erguido"""
        for i,m in enumerate(s.m):
            m.pose(t,(0,0,0),h=.90+.01*math.sin(t*2+i),pes=[(.16,-.14,.092),(-.16,.20,.092)],coluna=(.10,.12,0),cabeca=(-.02,.03*(i-2),0),maoD=(.16+.03*i,.30+.24*k,lerp(.95,1.36+.03*(i%3),k)),poloD=(.8,-.3,-.6),bracoE=(.45,.3,0,1.1+.1*i))
    def por(s,j,m4,vis=True):
        for q,o in s.o[j]:
            q.hide_render=not vis
            if vis:q.matrix_world=m4@o.matrix_world
def anel():
    """100 lugares em 5 aneis ao redor de (0,0)"""
    r=random.Random(5);q=[]
    for i,n in enumerate((13,17,20,23,27)):
        for j in range(n):a=2*pi*(j+.5*(i%2))/n+r.uniform(-.06,.06);R=4.5+1.65*i+r.uniform(-.35,.35);q.append((R*math.cos(a),R*math.sin(a),a+pi/2+r.uniform(-.12,.12)))
    return q
def cerco(tr,z,A,f=1.,ex=None,vis=None):
    for j,(x,y,w) in enumerate(A):tr.por(j,T(x*f,y*f,z(x*f,y*f)+(ex(x*f,y*f) if ex else 0))@Rz(w),True if vis is None else vis(j,x,y))
def marcas(c,z,sv,sz):
    sv.on(True);sz.on(True)
    def f():sv.set(c);sz.set(z)
    return f
class Projeto:
    """miniatura de luz do Vask, girando"""
    def __init__(s,n=1):
        m=Cacador(False,False);m.pose(0,(0,0,0),h=.945,bracoD=(0,.32,0,.1),bracoE=(0,.32,0,.1));h=M('holo');b=M('luz_ciano')
        for o in m.p.values():
            for i,q in enumerate(o.data.materials):
                if q!=b:o.data.materials[i]=h
        s.o=[[(inst(o,Matrix()),o.matrix_world.copy()) for o in m.p.values()] for _ in range(n)];m.esconder()
        for l in s.o:
            for q,_ in l:q.visible_shadow=False
    def set(s,i,m4,on):
        for q,o in s.o[i]:q.hide_render=on<.03;q.matrix_world=m4@S(max(on,.01),max(on,.01),.25+.75*on)@o
def sentado(c,t,pos,yaw,g,rec=0.,**k):
    a=dict(raiz=(pos[0],pos[1],g+.02),yaw=yaw,h=.21,quad=(-.30-.25*rec,0,0),coluna=(-.12-.15*rec,0,0),cabeca=(.30+.2*rec,0,0),pes=[(.17,.62,.10),(-.17,.76,.10)],pes_rot=(.15,.25),vento=(.5,-.3,.05),vf=.5);a.update(k);c.pose(t,**a)
# ================================================= ATO 1
@plano('A1',4.2)
def _(D):   # desvia o tiro no ultimo instante
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(True);sz.on(False);I.key.data.energy=0;Y=4.6;gl=luz('POINT',(0,0,0),(0,0,0),0,(1,.05,.02),.05);luz('AREA',(-.9,Y+1.9,2.4),(.1,Y,1.5),42,(1,.8,.7),.8);xv,xz=.52,-.42;lv.set(1,1.25);cb=Cabo();fg=Fagulhas(80);tf=2.95;ALV=V((-1.9,Y+1.55,2.75))
    def q(t):
        I.calma(t,.45,.55);k=smooth(t,0,D);luta=(1-smooth(t,2.4,2.8));tr=(.014*math.sin(t*31)+.010*math.sin(t*47))*(.4+luta);des=smooth(t,2.55,2.9);ab=smooth(t,3.0,3.5);rec=.12*math.exp(-8*(t-tf)) if t>tf else 0
        z.pose(t,(xz-.45*ab,Y+.25*ab,.06),-pi/2+.5*ab,h=lerp(.93,.80,smooth(t,2.7,3.05)),cabeca=(.12-.25*ab,.05*math.sin(t*5)*luta,-.10*smooth(t,2.7,2.95)),coluna=(-.06+.35*smooth(t,2.7,3.05),0,-.25*smooth(t,2.7,3.0)),maoD=V((.0,Y-.24,1.12)).lerp(V((xz-.1,Y-.25,.85)),ab),poloD=(.7,-.5,-.6),bracoE=(.3,.4,0,.9),vento=(0,.1,0),vf=.1+.4*ab)
        mao=V((.08,Y+.10,1.55)).lerp(V((.12,Y+.42,1.86)),des)+V((tr,tr*.6,tr))+V((rec,-rec*.6,-rec*.3))
        c.pose(t,(xv,Y,.06),pi/2,h=.94,cabeca=(.02+tr*3,.35*math.sin(t*6)*luta*smooth(t,.2,.8)-.35*des,.16*math.sin(t*4.3)*luta),coluna=(.02+tr*2,-.2*des,.10*math.sin(t*5)*luta),maoE=V((.04,Y-.22,1.13)).lerp(V((.20,Y-.40,1.0)),ab),poloE=(-.8,-.4,-.5),maoD=mao,poloD=(.8,-.3,-.6),vento=(0,.1,0),vf=.1);sv.set(c)
        gl.location=c.C@V((.03,.22,.14));gl.data.energy=1.6;cam=camera((lerp(-.05,.10,k),Y+lerp(2.05,2.55,k),lerp(1.58,1.50,k)),(.03,Y,lerp(1.54,1.52,k)),lerp(28,26,k),treme=.02+.16*math.exp(-5*abs(t-tf)),t=t*2,foco=(.2,Y+.1,1.6),fstop=3.4)
        cb.set(c.anteD@V((0,.066,-.33)),ALV,clamp((t-tf)*9) if t>tf else 0);fg.ini();fg.tiro(ALV,t-tf-.1,60,4.5,500);fg.fim()
    return q
@plano('A2',3.2)
def _(D):   # corredor: Zero foge, o exercito atras
    I=Nave();c,z,lv,sv,sz=dupla();sv.on(False);sz.on(False);I.key.data.energy=0;lv.set(1,2.);tr=Tropa(44);v=5.0;rl=[luz('POINT',(0,0,0),(0,0,0),0,(1,.06,.03),.2) for _ in range(3)];fl=luz('AREA',(0,0,2.6),(0,3,1.2),0,(1,.72,.5),1.2)
    for l in I.partes:
        for o,_ in l:o.hide_render=True
    for o in I.vidro:o.hide_render=True
    def q(t):
        I.calma(t,.5,.55);y=14.2-v*t;cam=camera((.35*math.sin(t*1.7),y-3.3+.35*t,lerp(.85,1.15,t/D)),(.05,y+1.6,1.32),26,treme=.12,t=t*2.4)
        andar(z,t,V((-.12,y,0)),pi,v*t+10,chao0,1.,vento=(.1,1,.12),vf=1.1,cabeca=(-.25,.95*smooth(t,.9,1.2)*(1-smooth(t,2.0,2.35)),0));w=y+3.0-.25*t;andar(c,t+.3,V((.42,w,0)),pi,v*t+11.2,chao0,1.,vento=(0,1,.12),vf=1.1,maoD=V((.28,w-.62,1.42)),poloD=(.8,-.2,-.6),cabeca=(-.1,0,0))
        tr.corre(t,v*t)
        for j in range(44):a,b,_=tr.r[j];r=j//4;yy=w+1.5+r*1.15+.3*b;tr.por(j,T(((j%4)-1.5)*.82+.16*a,yy,.06)@Rz(pi),yy<25)
        for i,l in enumerate(rl):l.location=(0,w+.6+3.2*i,2.5);l.data.energy=70
        fl.matrix_world=T(.6,y-3.2,2.4)@(V((0,y,1.2))-V((.6,y-3.2,2.4))).to_track_quat('-Z','Y').to_matrix().to_4x4();fl.data.energy=130
    return q
def duna3(x,y):return vale(x,y)+3.6*np.exp(-((y+17)/7.5)**2)
@plano('A3',6.4)
def _(D):   # a caçada, ao sol
    ceu(sol_az=2.45,sol_el=.26,forca=4.6,planeta=(-1.95,.36,3000,600));Terreno(duna3,0,10);z=Z(duna3);c,zr,lv,sv,sz=dupla();sv.on(False);sz.on(False);lv.set(1,2.2);tr=Tropa(100);pedras(z,24,4,9,26,-10,60,.8);po=Po(110);n=nave();n.matrix_world=T(-15,-62,5.5)@Rz(.5)@Rx(.12)@Ry(-.16);v=5.6
    pos=[((j%10-4.5)*1.55+.5*tr.r[j][0],-(j//10)*1.9-.7*tr.r[j][1]) for j in range(100)]
    def q(t):
        y=-3.+v*t;k=smooth(t,0,D);cam=camera((lerp(.9,-.7,k),y+lerp(3.3,4.6,k),z(0,y+4)+lerp(.7,1.5,k)),(-.05,y-3.,z(0,y)+lerp(1.55,1.35,k)),lerp(30,27,k),treme=.12,t=t*2.2)
        andar(zr,t,V((0,y,0)),0,y+30,z,1.,vento=(.25,-1,.12),vf=1.25,cabeca=(-.25,1.*smooth(t,1.,1.3)*(1-smooth(t,2.,2.3))-.9*smooth(t,4.2,4.5)*(1-smooth(t,5.2,5.5)),0))
        yv=y-lerp(7.0,2.9,k);andar(c,t+.2,V((1.75,yv,0)),0,yv+31,z,1.,vento=(.2,-1,.12),vf=1.25,cabeca=(-.12,0,0));tr.corre(t,v*t)
        for j,(a,b) in enumerate(pos):yy=yv-2.2+b;yy-=1.4*k;tr.por(j,T(a,yy,z(a,yy))@Rz(.02*tr.r[j][2]))
        po.ini(cam);po.passos(yv+31,v,2.7,V((1.75,-31,0)),0,z,4,.5,.7,(0,-.5,.5));po.passos(y+30,v,2.7,V((0,-30,0)),0,z,5,.55,.8,(0,-.5,.5))
        for i in range(90):
            a=(t*1.1+i*.137)%1.;x=(i%13-6)*1.15;yy=yv-2.5-(i%7)*2.3-a*4;po.puff((x,yy,z(x,yy)+.3),a*1.3,1.3,1.5,.42,(.3,-.6,1.))
        po.fim()
    return q
@plano('A4',5.4)
def _(D):   # lado a lado com a corrida
    ceu(sol_az=2.75,sol_el=.27,forca=4.6,planeta=(-2.65,.34,3000,620));Terreno(vale,0,14);z=Z(vale);c,zr,lv,sv,sz=dupla();sv.on(False);sz.on(False);lv.set(1,2.2);tr=Tropa(60);pedras(z,20,7,14,34,-20,70,.9);costelas(z,[-24,-6,12,30],10,13);po=Po(90);v=5.8
    pos=[((j%6-3.6)*1.35+.4*tr.r[j][0],-(j//6)*1.75-.6*tr.r[j][1]) for j in range(60)]
    def q(t):
        y=v*t-4;k=smooth(t,0,D);yv=y-lerp(3.3,2.1,k);cam=camera((lerp(3.4,2.6,k),y+lerp(2.6,3.1,k),z(3,y)+lerp(1.0,1.45,k)),(-.2,y-lerp(1.7,1.2,k),z(0,y)+1.25),lerp(26,29,k),treme=.10,t=t*2)
        ol=smooth(t,.3,.6)*(1-smooth(t,2.0,2.3))+smooth(t,3.6,3.9);andar(zr,t,V((0,y,0)),0,y+30,z,1.,vento=(-.15,-1,.12),vf=1.25,cabeca=(-.2,-.95*ol,0))
        s=.30*smooth(t,2.4,2.8);andar(c,t+.2,V((.35,yv,0)),0,yv+30.9,z,1.,vento=(-.15,-1,.12),vf=1.25,cabeca=(-.15+.05*math.sin(t*19)*(s>.1),-s+.10*math.sin(t*13)*(s>.1),.12*math.sin(t*9)*(s>.1)));tr.corre(t,v*t)
        for j,(a,b) in enumerate(pos):yy=yv-1.7+b;tr.por(j,T(a,yy,z(a,yy))@Rz(.02*tr.r[j][2]))
        po.ini(cam);po.passos(y+30,v,2.7,V((0,-30,0)),0,z,4,.5,.7,(0,-.5,.5));po.passos(yv+30.9,v,2.7,V((.35,-30.9,0)),0,z,4,.5,.7,(0,-.5,.5))
        for i in range(64):
            a=(t*1.1+i*.137)%1.;x=(i%9-6)*1.1;yy=yv-2.-(i%7)*2.-a*4;po.puff((x,yy,z(x,yy)+.3),a*1.3,1.3,1.4,.42,(-.3,-.6,1.))
        po.fim()
    return q
@plano('A5',3.0)
def _(D):   # o cabo laca a perna
    ceu(sol_az=2.45,sol_el=.26,forca=4.6,planeta=(-1.95,.36,3000,600));Terreno(vale,0,2);z=Z(vale);c,zr,lv,sv,sz=dupla();sv.on(False);sz.on(False);lv.set(1,2.2);tr=Tropa(50);po=Po(90);gr=Graos(160,.06);cb=Cabo();v=5.6;tl=.62;te=.80
    pos=[((j%8-3.5)*1.5+.4*tr.r[j][0],-(j//8)*1.8-.6*tr.r[j][1]) for j in range(50)]
    def q(t):
        w=t if t<te else te+(t-te)*.72;yi=-6+v*te;a=max(0,w-te);qd=smooth(a,.02,.52);y=-6+v*min(w,te)+(3.0*(1-math.exp(-2.6*a)));g=z(0,y);k=smooth(t,0,D)
        cam=camera((lerp(2.7,1.9,k),lerp(-6+v*t+2.9,yi+5.2,smooth(t,.3,1.1)),g+lerp(.75,.42,k)),(lerp(-.25,-.1,k),lerp(y-1.1,y+.15,smooth(t,.3,1.6)),g+lerp(1.15,.62,qd)),lerp(27,30,k),treme=.10+.15*math.exp(-6*abs(a-.5)),t=t*2.)
        if w<te:andar(zr,t,V((0,y,0)),0,y+30,z,1.,vento=(.2,-1,.12),vf=1.25,cabeca=(-.2,0,0))
        else:
            hop=.42*math.sin(clamp(a/.52)*pi)*(1-.5*qd);m=T(0,y-.75*qd,g+lerp(.0,.20,qd)+hop)@Rz(.10*qd)@Rx(-1.50*qd)
            zr.pose(t,(0,0,0),m4=m,h=.93,coluna=(-.18*qd,.1,0),cabeca=(.45*qd,.15,0),pes=[(.12,lerp(-.35,-.05,qd),lerp(.35,.12,qd)),(-.12,lerp(.25,-.02,qd),lerp(.25,.10,qd))],pes_rot=(-.9*qd,-.9*qd),maoD=(.30,lerp(.45,.22,qd),lerp(1.3,1.86,qd)),maoE=(-.30,lerp(.45,.22,qd),lerp(1.3,1.80,qd)),poloD=(.9,-.2,.1),poloE=(-.9,-.2,.1),vento=(.1,-.5,.35),vf=.8)
        yv=min(-6+v*t-3.6,yi-2.2);par=smooth(t,1.25,1.5);
        if t<1.35:andar(c,t+.2,V((-.55,-6+v*t*.92-3.4,0)),0,-6+v*t*.92+30,z,1.,vento=(.2,-1,.12),vf=1.2,maoD=V((-.42,-6+v*t*.92-3.4+.64,z(0,0)+1.30)),poloD=(.8,-.2,-.6))
        else:parado(c,t,(-.55,-6+v*1.35*.92-3.4),0,z,h=.88,pes=[(.18,-.25,.092),(-.18,.30,.092)],maoD=V((-.42,-6+v*1.35*.92-3.4+.45,z(0,0)+1.25)),poloD=(.8,-.2,-.6),coluna=(-.12,0,0),vento=(.2,-.7,.1),vf=.8)
        al=zr.p['canelaD'].matrix_world@V((0,-.03,-.30));cb.set(c.anteD@V((0,.066,-.33)),al,clamp((t-tl)/(te-tl)));cb.o.matrix_world=cb.o.matrix_world@S(2,2,1);tr.corre(min(t,1.5),v*min(t,1.5))
        yb=-6+v*min(t,1.5)*.92-6.0
        for j,(x,b) in enumerate(pos):tr.por(j,T(x,yb+b,z(x,yb+b)))
        po.ini(cam)
        for i in range(44):po.puff((.5*math.sin(i*2.4),yi+.9+(i%11)*.17,z(0,yi)+.1),a-.36-(i%11)*.05,1.3,.95,.45,(1.1*math.sin(i*2.4),1.6,1.1))
        for i in range(30):
            u=(t*1.1+i*.137)%1.;x=(i%9-4)*1.1;yy=yb-(i%5)*2-u*3;po.puff((x,yy,z(x,yy)+.3),u*1.3,1.3,1.4,.4,(.3,-.6,1.))
        po.fim();gr.jato(0,160,(0,yi+1.3,z(0,yi)),a-.42,(0,2.6,2.6),1.8,.7)
    return q
# ================================================= ATO 2
def clareira(n=100,**k):
    a=dict(SOLB);a.update(k);ceu(forca=4.4,**a);t=Terreno(vale,0,0);z=Z(vale);c,zr,lv,sv,sz=dupla();return t,z,c,zr,lv,sv,sz,Tropa(n),anel()
@plano('B1',5.0)
def _(D):   # KADUM: todos congelam
    ter,z,c,zr,lv,sv,sz,tr,A=clareira();sv.on(True);sz.on(False);po=Po(90);g=z(0,0);tf=1.95
    def q(t):
        w=t if t<tf else tf+.05*(1-math.exp(-(t-tf)*14));fz=smooth(t,tf,tf+.12);br=1-.72*fz;tr.brilho(br);lv.set(1,2.2*br);k=smooth(t,0,D)
        cam=camera((lerp(.62,.38,k),lerp(1.75,1.45,k),g+lerp(.95,1.02,k)),(-.02,-2.2,g+lerp(.95,1.05,k)),lerp(25,28,k),treme=.10*(1-fz)+.012+.15*math.exp(-7*abs(t-tf-.05)),t=t*2)
        u=smooth(t,1.2,1.75);sentado(zr,t,(-.12,.35),pi,g,1-u*.6,maoE=V((-.12+.30,-.02,g+.42)).lerp(V((.10,-.32,g+1.02)),u),poloE=(-.8,-.3,-.6),maorE=(1.35*u,0,0),bracoD=(-.7,.35,0,.35),cabeca=(.25,.05*math.sin(t*9)*(1-fz),0))
        yv=-1.55-5.2*(tf+.05-w);d=5.2*w
        if yv<-3.2:andar(c,w,V((.10,yv,0)),0,d+20,z,1.,vento=(.3,-1,.1),vf=1.2,maoD=V((.14,yv+.6,g+1.35)),poloD=(.8,-.2,-.6))
        else:
            s=smooth(yv,-3.2,-1.55);c.pose(t if t<tf else tf+(t-tf)*.8,(.10,yv,g),0,h=lerp(.90,.78,s),coluna=(.30,.1,0),cabeca=(-.05,0,0),pes=[(.17,lerp(.25,-.42,s),.092),(-.17,lerp(-.45,.36,s),.092+.18*math.sin(s*pi))],pes_rot=(-.45*s,0),maoD=V((.16,yv+lerp(.60,.66,s),g+lerp(1.35,1.13,s))),poloD=(.8,-.2,-.6),bracoE=(-.5,.4,0,1.),vento=(.3,-1+.75*fz,.1),vf=lerp(1.2,.45,fz))
        sv.set(c);tr.corre(w,d)
        for j,(x,y,a) in enumerate(A):
            f=1+(tf+.05-w)*5.4/math.hypot(x,y);X,Y=x*f,y*f;tr.por(j,T(X,Y,z(X,Y))@Rz(a),not(y>1.2 and abs(x)<3.2))
        po.ini(cam)
        for i in range(50):
            a=(i%10)*.05;an=i*2.399;R=4+(i%5)*1.6;po.puff((R*math.cos(an),R*math.sin(an)-1,g+.15),t-tf-a+.35,2.3,1.6,.5,(-1.4*math.cos(an),-1.4*math.sin(an),.5))
        for i in range(36):
            a=(w*1.2+i*.137)%1.;an=-pi/2+(i%9-4)*.28;R=6+(tf+.05-w)*5.4+(i%4)*1.5;po.puff((R*math.cos(an),R*math.sin(an),g+.3),a*1.2,1.2,1.4,.42*(1-fz),(.2,-.5,.9))
        po.fim()
    return q
@plano('B2',6.0)
def _(D):   # o anel imovel, visto do alto
    ter,z,c,zr,lv,sv,sz,tr,A=clareira();g=z(0,0);tr.brilho(.28);lv.set(1,.62);tr.corre(1.95,5.2*1.95);cerco(tr,z,A);po=Po(24)
    def q(t):
        k=smooth(t,0,D);a=lerp(-.95,-.10,k);R=lerp(10.5,5.2,k);cam=camera((R*math.cos(a),R*math.sin(a)-.4,g+lerp(8.5,2.5,k)),(0,-.6,g+lerp(.2,.95,k)),lerp(24,29,k),treme=.02,t=t)
        s=smooth(t,.9,2.6);u=1-s
        c.pose(t,(.10,-1.55,g),0,h=.78,coluna=(.30,.1,0),cabeca=(-.05+.06*math.sin(t*1.7)*(t>1.),.25*smooth(t,1.2,1.8)*math.sin(t*1.1),.06),pes=[(.17,-.42,.092),(-.17,.36,.092)],pes_rot=(-.45,0),maoD=V((.16,-.89,g+1.13)),poloD=(.8,-.2,-.6),bracoE=(-.5,.4,0,1.),vento=(.5,-.45,.05),vf=.45)
        if u>.6:sentado(zr,t,(-.12,.35),pi,g,.4,maoE=V((.10,-.32,g+1.02)),poloE=(-.8,-.3,-.6),maorE=(1.35,0,0),bracoD=(-.7,.35,0,.35))
        else:
            e=smooth(u,0,.6);zr.pose(t,(-.12,.45,g),pi,h=lerp(.94,.48,e),coluna=(.05+.55*e,0,0),cabeca=(-.05-.3*e,0,0),pes=[(.15,.10+.25*e,.092),(-.15,-.10-.25*e,.092+.05*e)],pes_rot=(0,-.9*e),bracoD=(.1+.5*e,.15,0,.3),bracoE=(.15+.6*e,.2,0,.4),vento=(.5,.2,.05),vf=.5)
        po.ini(cam)
        for i in range(24):
            a2=(t*.22+i*.171)%1.;an=i*2.4;po.puff((6*math.cos(an)-3+6*a2,5*math.sin(an),g+.25),a2*4.5,4.5,2.4,.16,(.5,.1,.1))
        po.fim()
    return q
@plano('B3',8.4)
def _(D):   # VIRADA: Zero desenhou as copias
    ter,z,c,zr,lv,sv,sz,tr,A=clareira();g=z(0,0);tr.brilho(.28);lv.set(1,.62);tr.corre(1.95,5.2*1.95);cerco(tr,z,A);mk=marcas(c,zr,sv,sz);sv.on(False);J=Projeto(7);hl=luz('POINT',(0,0,0),(0,0,0),0,(.15,.75,1),.12)
    def q(t):
        k=smooth(t,1.5,D);u=smooth(t,1.6,2.4);on=smooth(t,2.4,2.8)*(.4 if 2.52<t<2.6 else 1);cam=camera((lerp(-.62,-.20,k),lerp(-2.05,-1.30,k),g+lerp(1.60,1.55,k)),(lerp(.06,.03,k),.35,g+lerp(1.42,1.43,k)),lerp(30,36,k),treme=.014,t=t,foco=(-.05,.1,g+1.5),fstop=2.6)
        zr.pose(t,(-.12,.45,g),pi,h=.94+.004*math.sin(t*1.7),coluna=(.06,-.08*u,0),cabeca=(lerp(-.02,-.26,u*(1-smooth(t,5.6,6.2))),lerp(0,.18,u),.05),pes=[(.15,.10,.092),(-.15,-.10,.092)],maoE=V((.14,.36,g+.85)).lerp(V((.10,.02,g+1.13)),u) if u>.01 else None,poloE=(-.9,-.3,-.7),bracoD=(.05,.18,0,.35),vento=(.5,.25,.05),vf=.5)
        c.pose(t,(.66,-.85,g),.42,h=.93,coluna=(.10,.1,0),cabeca=(.0+.05*math.sin(t*1.6)*(t<2),-.05,.04),pes=[(.17,-.15,.092),(-.17,.12,.092)],bracoD=(.35,.2,0,.8),vento=(.4,-.45,.05),vf=.45);mk();sv.on(False)
        p=zr.anteE@V((0,.085,-.145));e=.235;gi=t*.9;J.set(0,T(p.x,p.y,p.z+.02)@Rz(gi+pi)@S(e),on);hl.location=p+V((0,-.1,.25));hl.data.energy=5.*on*(.9+.1*math.sin(t*37))
        for i in range(6):
            o=smooth(t,5.0+i*.28,5.18+i*.28);sd=1 if i%2 else -1;n=i//2+1;J.set(i+1,T(p.x+sd*.165*n,p.y+.10*n,p.z+.06*n)@Rz(gi+pi)@S(e*.86),o)
    return q
@plano('B4',7.4)
def _(D):   # perfil contra o sol: a escolha
    ter,z,c,zr,lv,sv,sz,tr,A=clareira(sol_az=2.95,sol_el=.13,planeta=(pi+.45,.30,3000,620));g=z(0,0);tr.brilho(.28);lv.set(1,.62);tr.corre(1.95,5.2*1.95);cerco(tr,z,A,1.12,None,lambda j,x,y:x<3.);mk=marcas(c,zr,sv,sz);luz('AREA',(2.2,-.4,g+2.3),(0,-.4,g+1.4),34,(.75,.85,1),1.2)
    def q(t):
        k=smooth(t,0,D);u=smooth(t,3.0,3.8);cam=camera((lerp(2.7,2.0,k),lerp(-.62,-.60,k),g+lerp(1.42,1.52,k)),(0,lerp(-.42,-.58,k),g+lerp(1.30,1.42,k)),lerp(30,31,k),treme=.014,t=t,foco=(.05,-.45,g+1.5),fstop=3.)
        v=smooth(t,.4,.8)*(1-smooth(t,2.4,3.));c.pose(t,(.0,-.92,g),0,h=.93,coluna=(.08+.06*v,0,0),cabeca=(-.02-.08*v+.05*math.sin(t*15)*v*.4,-.10,.04),pes=[(.17,-.15,.092),(-.17,.12,.092)],maoD=V((.24,-.72,g+.86)),poloD=(.8,-.4,-.6),bracoE=(.05,.14,0,.3),vento=(.2,-.55,.05),vf=.5)
        al=c.Tq@V((-.03,.22,.33));zr.pose(t,(.0,lerp(.12,-.24,u),g),pi,h=.94,coluna=(.05+.05*u,-.15*u,0),cabeca=(-.06-.06*u,.10,.05),pes=[(.15,.10,.092),(-.15,-.10,.092)],maoE=V((.24,-.05,g+.88)).lerp(al,u),poloE=(-.8,-.4,-.6),maorE=(.5*u,0,0),bracoD=(.05,.15,0,.3),vento=(.2,.35,.05),vf=.5);mk()
    return q
# ================================================= ATO 3
class Gigante:
    """Orrun no ceu"""
    def __init__(s,e=26.):
        s.H=Holo(e);s.H.l.data.energy=0;s.e=e;s.l=luz('POINT',(0,0,0),(0,0,0),0,(.15,.7,1),2.)
    def set(s,p,cam,on,t,fala=1.):s.H.set(p,cam,on,t*.6,fala);s.H.c.hide_render=True;s.H.l.data.energy=0;s.l.location=V((0,18,9.));s.l.data.energy=2600*on*(.9+.1*math.sin(t*33))
@plano('C1',6.4)
def _(D):   # Orrun no ceu
    ter,z,c,zr,lv,sv,sz,tr,A=clareira(planeta=(-2.4,.3,3000,520));g=z(0,0);G=Gigante(82.);sol=[o for o in bpy.data.objects if o.name.startswith('sol')][0]
    def q(t):
        on=smooth(t,.35,.9)*(.35 if .55<t<.62 else 1);k=smooth(t,0,D);cam=camera((lerp(.5,-.25,k),lerp(-5.6,-4.6,k),g+lerp(.75,.62,k)),(0,12,g+lerp(2.6,4.6,smooth(t,.2,2.2))),lerp(25,24,k),treme=.02+.10*on*math.exp(-1.2*max(0,t-.5)),t=t*1.5);sol.data.energy=lerp(4.4,1.7,on)
        G.set((0,74,-5.),cam,on,t,1. if t>1.2 else 0);r=smooth(t,5.35,5.45);tr.brilho(.28+.9*r);lv.set(1,.62+1.6*r)
        gi=smooth(t,.4,1.1);tr.guarda(t,.25+.75*smooth(t,5.35,5.85));cerco(tr,z,A,1.,None,lambda j,x,y:not(y<-1. and abs(x)<2.6))
        kw=dict(vento=(.4,-.7,.05),vf=.7);c.pose(t,(.55,-1.2,g),lerp(.2,0,gi),h=.93,cabeca=(.32*gi,.0,.04),coluna=(-.05*gi+.012*math.sin(t*38)*r,0,0),pes=[(.17,-.15,.092),(-.17,.12,.092)],bracoD=(.1,.2,0,.4),**kw);zr.pose(t,(-.55,-1.,g),lerp(-.5,0,gi),h=.93,cabeca=(.32*gi,0,0),coluna=(-.06*gi,0,0),pes=[(.15,-.12,.092),(-.15,.12,.092)],bracoD=(.2,.2,0,.5),**kw);sv.on(False);sz.on(False)
    return q
@plano('C2',8.0)
def _(D):   # a lente decide
    ter,z,c,zr,lv,sv,sz,tr,A=clareira(sol_az=2.2,planeta=(-1.35,.34,3000,560));g=z(0,0);tr.brilho(1.);mk=marcas(c,zr,sv,sz);cerco_vis=lambda j,x,y:not(y>1.5 and x<1.);gl=luz('POINT',(0,0,0),(0,0,0),0,(1,.05,.02),.05);TA=5.3
    def q(t):
        w=t-TA;az=t>TA or 3.3<t<3.38 or 3.9<t<4.02 or 4.4<t<4.55 or 4.85<t<4.95;f=.1 if (3.38<t<3.44 or 4.02<t<4.08 or TA-.12<t<TA) else 1.;f*=1+1.8*math.exp(-3.*w) if w>0 else 1;lv.set(0 if az else 1,.75*f if az else .95*f)
        tr.guarda(t,1.);cerco(tr,z,A,1.,None,cerco_vis);k=smooth(t,1.2,TA);l=smooth(t,2.9,3.4)*(1-smooth(t,TA,TA+.25));sol=smooth(t,TA+.05,TA+.6);tre=.016*(math.sin(t*33)+.7*math.sin(t*49))*l
        ap=smooth(t,.1,.7);md=V((.20,-.55,g+1.0)).lerp(V((.08,-.42,g+1.32)),ap)+V((tre,tre*.6,tre));md=md.lerp(V((.42,-.70,g+.92)),sol)
        c.pose(t,(.0,-1.02,g),0,h=.93,coluna=(.08+tre*2-.10*sol,.10*math.sin(t*6)*l*.5,0),cabeca=(-.02+tre*3-.18*l+.26*sol,.30*math.sin(t*5.3)*l,.14*math.sin(t*4.1)*l),pes=[(.17,-.15,.092),(-.17,.12,.092)],maoD=md,poloD=(.8,-.3,-.6),bracoE=(.05+.5*l,.16+.2*l,0,.3+1.*l),vento=(.4,-.6,.05),vf=.6+.5*sol)
        zr.pose(t,(-.02,.22,g),pi,h=.94,coluna=(.0,0,0),cabeca=(-.02,.04*math.sin(t*1.5),.04),pes=[(.15,.08,.092),(-.15,-.08,.092)],bracoD=(.15,.75*ap*(1-sol)+.15,0,.35),bracoE=(.15,.75*ap*(1-sol)+.15,0,.35),vento=(.4,.4,.05),vf=.5);mk()
        L=c.C@V((.03,.22,.14));gl.location=L;gl.data.color=(.1,.6,1.) if az else (1,.05,.02);gl.data.energy=1.1*f;cp=V((lerp(.72,.40,k),lerp(.62,-.05,k),g+lerp(1.62,1.70,k)));cam=camera(cp,V((.0,lerp(-.75,-.98,k),g+lerp(1.42,1.60,k))),lerp(30,40,k),treme=.012+.03*l+.10*math.exp(-5*abs(w)),t=t*2,foco=L,fstop=3.2)
    return q
@plano('C3',4.6)
def _(D):   # cem contra dois
    ter,z,c,zr,lv,sv,sz,tr,A=clareira();g=z(0,0);tr.brilho(1.);lv.set(0,1.4);mk=marcas(c,zr,sv,sz);po=Po(30)
    def q(t):
        k=smooth(t,0,D);a=lerp(-2.25,-1.05,k);R=lerp(2.7,3.1,k);cam=camera((R*math.cos(a),R*math.sin(a),g+lerp(.62,1.0,k)),(0,0,g+lerp(1.35,1.28,k)),lerp(30,27,k),treme=.02,t=t*1.4)
        u=smooth(t,.5,1.);kw=dict(h=.89,bracoE=(.5,.3,0,1.1),pes=[(.17,.2,.092),(-.17,-.16,.092)],vento=(.5,-.5,.05),vf=.7,poloD=(.6,-.4,-.7))
        v=smooth(t,1.4,1.8);c.pose(t,(.21,0,g),-pi/2-.45,maoD=V((.70,-.40,g+lerp(1.0,1.42,u))),cabeca=(.02,-.75*smooth(t,2.0,2.4)*(1-smooth(t,3.6,4.)),0),coluna=(-.02,-.1,0),**kw);zr.pose(t,(-.21,0,g),pi/2+.45,maoD=V((-.72,-.30,g+lerp(1.0,1.40,u))),cabeca=(.02,.7*smooth(t,.3,.7)*(1-smooth(t,1.6,2.)),0),coluna=(.0,.1,0),**kw);mk()
        tr.guarda(t,1.);cam2=V((cam.x,cam.y,0));cerco(tr,z,A,lerp(1.10,.94,k),None,lambda j,x,y:(V((x,y,0))-cam2).length>2.4 or x*cam.x+y*cam.y<0);po.ini(cam)
        for i in range(30):a2=(t*.4+i*.171)%1.;an=i*2.4;po.puff((4.6*math.cos(an),4.6*math.sin(an),g+.15),a2*2.4,2.4,1.3,.28,(.4,.1,.2))
        po.fim()
    return q
def onda(y0,x0=0.,h=1.5):return lambda x,y:h*np.exp(-((x-x0)**2/7.+(y-y0)**2/6.))
@plano('C4',5.0)
def _(D):   # o arpao na areia chama alguem
    ter,z,c,zr,lv,sv,sz,tr,A=clareira();g=z(0,0);tr.brilho(1.);lv.set(0,1.4);mk=marcas(c,zr,sv,sz);po=Po(90);gr=Graos(120,.05);cb=Cabo();tf=1.15;ALV=V((.30,-1.75,g-.4))
    def q(t):
        yb=lerp(46,8.5,smooth(t,1.9,D+.4));on=smooth(t,2.0,2.4);ex=onda(yb,0.,2.9*on);ter.up(ex);trm=.012+.22*math.exp(-6*abs(t-tf-.05))+.10*smooth(t,2.4,D);k=smooth(t,1.6,3.0);cam=camera((lerp(1.15,.75,k),lerp(-3.7,-4.3,k),g+lerp(.85,1.25,k)),(.05,lerp(0,3,k),g+lerp(1.10,1.55,k)),lerp(29,27,k),treme=trm,t=t*2.2)
        u=smooth(t,.15,.6)*(1-smooth(t,.85,1.1));b=smooth(t,.85,1.1);md=V((.42,-.35,g+1.0)).lerp(V((.45,-.25,g+1.95)),u).lerp(V((.36,-.62,g+.72)),b)
        c.pose(t,(.32,0,g),pi,h=lerp(.93,.66,b),coluna=(.05+.42*b,0,0),cabeca=(-.05-.10*b+.05*math.sin(t*2),.15*smooth(t,2.6,3.)*0,0),pes=[(.17,.28*b+.05,.092),(-.17,-.30*b-.05,.092+.05*b)],pes_rot=(0,-.8*b),maoD=md,poloD=(.8,-.2,-.3),bracoE=(.6*b+.1,.35,0,.9),vento=(.4,.35+.6*b,.05),vf=.6)
        vi=smooth(t,2.7,3.2);zr.pose(t,(-.55,.25,g),pi-.3,h=.92,coluna=(.02,.55*vi,0),cabeca=(0,-.9*(1-vi)*smooth(t,1.3,1.7)+1.15*vi,0),pes=[(.16,.12,.092),(-.16,-.14,.092)],bracoD=(.5,.3,0,.9),bracoE=(.4,.35,0,.9),vento=(.4,.4,.05),vf=.6);mk()
        cb.set(c.anteD@V((0,.066,-.33)),ALV,clamp((t-tf)*14) if t>tf else 0);tr.guarda(t,1.);
        for j,(x,y,a) in enumerate(A):
            e=float(ex(np.float64(x),np.float64(y)));tr.por(j,T(x,y,z(x,y)+e)@Rz(a)@Rx(.25*e*tr.r[j][0])@Ry(.25*e*tr.r[j][1]),not(y<-1. and abs(x)<3.4))
        po.ini(cam)
        for i in range(34):an=i*2.4;po.puff((.30,-1.72,g+.05),t-tf-.05-(i%6)*.03,1.1,.55,.42,(1.7*math.cos(an),1.7*math.sin(an),.5))
        for i in range(56):
            a2=(t*1.5+i*.137)%1.;an=i*2.4;po.puff((2.2*math.cos(an),yb+1.8*math.sin(an),z(0,yb)+1.2*on),a2*1.2,1.2,2.2,.75*on,(1.6*math.cos(an),1.4*math.sin(an),2.4))
        po.fim();gr.jato(0,120,(.30,-1.75,g),t-tf-.04,(0,0,4.),2.6,.6)
    return q
@plano('C5',3.8)
def _(D):   # a fera explode da areia
    ter,z,c,zr,lv,sv,sz,tr,A=clareira(planeta=(pi/2+.1,.42,3000,640));g=z(0,0);tr.brilho(1.);lv.set(0,1.4);f=Fera(1.1);po=Po(130);gr=Graos(320,.09);YB=8.2;v=8.6;ti=.45
    cur=lambda s:np.array([s,YB+.5*math.sin(s*.2),g+7.0*math.cos(s*2*pi/25.)-2.6]);s1=25/(2*pi)*math.acos(2.6/7.0);XE,XS=-s1,s1;te=ti;ts=ti+(2*s1+1.5)/v
    alvo=[]
    for x,y,a in A:
        d1=math.hypot(x-XE,y-YB);d2=math.hypot(x-XS,y-YB);alvo.append((te+d1*.05,XE) if d1<4.6 else ((ts+d2*.05,XS) if d2<4.4 else ((te+.35+abs(x)*.02,0.) if y>4.4 and abs(x)<5 else None)))
    def q(t):
        s0=XE-1.5+v*(t-ti)+1.;cam=camera((lerp(.5,-.4,t/D),-5.6,g+lerp(1.0,.8,t/D)),(0,6,g+lerp(2.0,3.3,smooth(t,.3,1.4))),23,treme=.06+.28*math.exp(-2.5*max(0,t-ti))*(t>ti-.2)+.16*math.exp(-3*abs(t-ts)),t=t*2.4)
        f.set(cur,s0,14.5,.35+.45*math.sin(clamp((t-ti)/1.7)*pi),t);ter.up(lambda x,y:1.9*np.exp(-((x-XE)**2+(y-YB)**2)/6.)*(1-smooth(t,1.2,2.2))+1.2*np.exp(-((x-XS)**2+(y-YB)**2)/6.)*smooth(t,ts,ts+.3))
        tr.guarda(t,1.)
        for j,((x,y,a),al) in enumerate(zip(A,alvo)):
            vis=not(y<-.6 and abs(x)<3.8);m=T(x,y,z(x,y))@Rz(a)
            if al and t>al[0]:
                r=tr.r[j];d=V((x-al[1],y-YB,0));d=d.normalized() if d.length>.2 else V((0,-1,0));w=t-al[0];m=cai((x,y,z(x,y)+.9),(d.x*4+r[0]*2.,min(d.y*3,1.2)+r[1],7.+2.6*r[2]),w,(4*r[0]+2,3*r[1],4*r[2]),z(x,y)+.25)@Rz(a)@T(0,0,-.9)
            tr.por(j,m,vis)
        rec=smooth(t,ti,ti+.35);kw=dict(vento=(.25,-.75,.0),vf=.4+.25*rec);c.pose(t,(.55,-1.,g),-.10,h=lerp(.92,.80,rec),coluna=(-.05+.22*rec,0,0),cabeca=(.15+.10*rec,-.2*smooth(t,1.,2.),0),pes=[(.18,.22,.092),(-.18,-.24,.092)],maoE=(-.1,.42,1.05+.5*rec),poloE=(-.9,-.2,-.4),bracoD=(.3,.35,0,.6),**kw);zr.pose(t,(-.55,-.8,g),.10,h=lerp(.92,.76,rec),coluna=(-.05+.28*rec,0,0),cabeca=(.15+.12*rec,-.2*smooth(t,1.,2.),0),pes=[(.18,.24,.092),(-.18,-.22,.092)],maoE=(-.1,.44,1.05+.42*rec),poloE=(-.9,-.2,-.4),bracoD=(.2,.4,0,.7),**kw);sv.on(False);sz.on(False)
        po.ini(cam)
        for i in range(66):an=i*2.4;po.puff((XE+1.6*math.cos(an),YB+1.4*math.sin(an),g+.4),t-ti+.12-(i%22)*.05,2.3,3.1,1.,(3.*math.cos(an)+.8,2.2*math.sin(an),5.))
        for i in range(64):an=i*2.4;po.puff((XS+1.6*math.cos(an),YB+1.4*math.sin(an),g+.4),t-ts-(i%21)*.05,2.,3.1,1.,(2.6*math.cos(an),2.2*math.sin(an),4.6))
        po.fim();gr.jato(0,190,(XE,YB,g),t-ti+.05,(1.5,-1,9.5),5.);gr.jato(190,320,(XS,YB,g),t-ts,(1,-1,8.),4.5)
    return q
# ---- montados na fera
def quadro_curva(cur,s,d=.05):
    p=V(cur(s));f=(V(cur(s+d))-V(cur(s-d))).normalized();x=f.cross(V((0,0,1))).normalized();u=x.cross(f);return p,f,u,x
class Montaria:
    def __init__(s,z,e=1.15,v=9.,s0=0.):
        s.f=Fera(e);s.e=e;s.v=v;s.z=z;s.s0=s0;s.cb=Cabo();s.cb2=Cabo()
        s.cur=lambda q:np.array([.7*math.sin(q*.13),q,z(0,q)*.6+.95+.55*math.sin(q*.27)])
    def lugar(s,d,comp=17.):
        """matriz (x lado, y frente, z cima) sobre o dorso, d metros atras da cabeca"""
        p,f,u,x=quadro_curva(s.cur,s.s-d);r=float(np.interp(d/comp,[0,.06,.2,.45,.75,1],[1.12,1.38,1.6,1.32,.7,.08]))*s.e;m=Matrix((x,f,u)).transposed().to_4x4();m.translation=p+u*(r*.60);return m
    def set(s,t,boca=.18):s.s=s.s0+s.v*t;s.f.set(s.cur,s.s,17.,boca+.10*math.sin(t*2.3),t)
    def bojo(s,x,y):yb=s.s-2.;return .9*np.exp(-(x-.7*np.sin(y*.13))**2/6.)*np.where(y<yb,np.exp(-((y-yb)/16)**2),np.exp(-((y-yb)/2.5)**2))
    def montar(s,c,zr,t,kv={},kz={}):
        b=.03*math.sin(t*5.2);mv=s.lugar(2.1);mz=s.lugar(3.45);nu=s.f.H@V((0,.3,.95*s.e))
        a=dict(h=.70+b,quad=(.12,0,0),coluna=(.20+.04*math.sin(t*5.2+1),0,.05*math.sin(t*2.1)),cabeca=(-.14,0,0),pes=[(.34,.16,.02),(-.34,-.20,.02)],maoD=(.17,.46,1.02+b),maoE=(-.15,.48,1.0+b),poloD=(.9,-.3,-.4),poloE=(-.9,-.3,-.4),vento=(0,-1.1,.12),vf=1.2);a.update(kv);c.pose(t,(0,0,0),m4=mv,**a)
        b2=.03*math.sin(t*5.2-.9);a=dict(h=.60+b2,quad=(.15,0,0),coluna=(.34+.05*math.sin(t*5.2),0,.09*math.sin(t*2.6)),cabeca=(-.24,.1*math.sin(t*3),0),pes=[(.36,.10,.02),(-.36,-.16,.02)],maoD=(.26,.62,.92+b2),maoE=(-.24,.62,.90+b2),poloD=(.9,-.3,-.3),poloE=(-.9,-.3,-.3),vento=(0,-1.1,.12),vf=1.2);a.update(kz);zr.pose(t+.4,(0,0,0),m4=mz,**a)
        s.cb.set(c.anteD@V((0,0,-A2-.05)),nu+V((.35,0,0)));s.cb2.set(c.anteE@V((0,0,-A2-.05)),nu+V((-.35,0,0)))
    def poeira(s,po,t,n):
        for i in range(n):
            a=(t*1.5+i*.137)%1.;sd=1 if i%2 else -1;y=s.s-1.-(i%9)*1.4-a*5;x=.7*math.sin(y*.13)+sd*1.5;po.puff((x,y,s.z(x,y)+.5),a*1.2,1.2,2.0,.7,(sd*2.6,.5,2.0))
@plano('C6',5.6)
def _(D):   # voce e louco
    ceu(sol_az=2.45,sol_el=.24,forca=4.6,planeta=(-2.05,.36,3000,600));ter=Terreno(vale,0,18);z=Z(vale);c,zr,lv,sv,sz=dupla();lv.set(0,1.5);mk=marcas(c,zr,sv,sz);X=Montaria(z);po=Po(100);gr=Graos(150,.07);costelas(z,[-26,-8,10,28,46],10,14);pedras(z,20,3,13,34,-20,80,.9)
    def q(t):
        X.set(t);ter.up(X.bojo);k=smooth(t,0,D);p=X.lugar(2.4).translation;X.montar(c,zr,t,dict(cabeca=(-.12,-.9*smooth(t,2.4,2.8)*(1-smooth(t,4.4,4.8)),0)));mk()
        cam=camera((p.x+lerp(2.6,1.7,k),p.y+lerp(5.6,3.9,k),p.z+lerp(.15,.75,k)),(p.x-.05,p.y-lerp(.4,.6,k),p.z+lerp(.55,.95,k)),lerp(26,31,k),treme=.12,t=t*2.);po.ini(cam);X.poeira(po,t,100);po.fim()
        for i in range(5):a=(t*1.5+i/5)%1.;gr.jato(i*30,i*30+30,(p.x,X.s-1.2-a*3,z(0,X.s)+.9),a*.9,(0,3,4.),3.4)
    return q
@plano('C7',6.6)
def _(D):   # rumo ao poente
    ceu(sol_az=pi/2-.20,sol_el=.095,forca=4.8,cor=(1.,.58,.32),hor=(1.,.42,.20),topo=(.05,.11,.20),planeta=(pi/2+.16,.27,3000,760));ter=Terreno(vale,0,26);z=Z(vale);c,zr,lv,sv,sz=dupla();sv.on(False);sz.on(False);lv.set(0,1.5);X=Montaria(z,v=8.);po=Po(90);costelas(z,[14,30,46,62,80],10.5,14.5);pedras(z,24,3,13,34,0,110,.9)
    def q(t):
        X.set(t);ter.up(X.bojo);k=smooth(t,0,D);p=X.lugar(2.6).translation;X.montar(c,zr,t);cam=camera((p.x+lerp(.9,.1,k),p.y-lerp(3.6,9.5,k),p.z+lerp(1.15,3.0,k)),(p.x*.6,p.y+8,p.z+lerp(1.25,2.3,k)),lerp(29,25,k),treme=.07,t=t*1.6);po.ini(cam);X.poeira(po,t,90);po.fim()
    return q
@plano('C8',5.4)
def _(D):   # a lente azul pisca vermelha
    ceu(sol_az=2.2,sol_el=.14,forca=4.4,cor=(1.,.62,.36),planeta=(-1.45,.30,3000,560));ter=Terreno(vale,0,20);z=Z(vale);c,zr,lv,sv,sz=dupla();mk=marcas(c,zr,sv,sz);X=Montaria(z,v=8.);costelas(z,[-26,-10,6,22,38,54],10,14);gl=luz('POINT',(0,0,0),(0,0,0),0,(1,.05,.02),.05)
    def q(t):
        r=3.55<t<3.62 or 3.95<t<4.08 or t>4.45;ap=3.50<t<3.55 or 3.62<t<3.68 or 4.36<t<4.45;lv.set(1 if r else 0,(.08 if ap else 1.)*(1.05+1.8*math.exp(-4*(t-4.45)) if t>4.45 else .8));X.set(t);ter.up(X.bojo);k=smooth(t,0,4.3);rig=smooth(t,4.45,4.55)
        X.montar(c,zr,t,dict(cabeca=(lerp(-.12,.0,rig),.25*math.sin(t*.9)*(1-smooth(t,3.2,3.6)),.04*(1-rig)),coluna=(lerp(.16,.08,rig),0,.03*math.sin(t*2.1))),dict(cabeca=(-.2,.45,0)));mk()
        L=c.C@V((.03,.17,.14));gl.location=c.C@V((.03,.24,.14));gl.data.energy=1.4 if (r and not ap) else 0;m=X.lugar(2.1);e=(m.to_3x3()@V((lerp(.52,.17,k),lerp(1.55,.72,k),lerp(.02,.03,k))));camera(L+e,L-V((.02,0,lerp(.10,.03,k))),lerp(34,42,k),treme=.012+.05*(t>4.45)*math.exp(-4*(t-4.45)),t=t*1.5,foco=L,fstop=3.)
    return q
ORDEM=['A1','A2','A3','A4','A5','B1','B2','B3','B4','C1','C2','C3','C4','C5','C6','C7','C8']
if __name__=='__main__':e1.rodar(P,sys.argv[1:])

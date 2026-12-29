from eng import *
H=lambda a,z=.09:a.W['Bip01 Head']+V((0,0,z))
def dusk(az=8,el=13,e=4.6,**k):
    world((.03,.13,.21),(.42,.27,.2),(1.7,.66,.2),.8,az); return sun(az,el,e,(1,.56,.26),**k)
KD=dict(fog=(.62,.31,.18),fogmax=.3,mist=(9,60),expo=.35)
def night(warm=900,at=(1.2,7,4.6),to=(0,0,.4),spot=75,moon=.35):
    world((.012,.03,.06),(.03,.055,.08),(.05,.08,.11),1.0,0)
    if moon: sun(-25,35,moon,(.45,.65,1))
    if warm: lamp('SPOT',warm*4,(1,.66,.34),loc=at,to=to,spot=spot,size=.05)
KN=dict(fog=(.016,.04,.058),fogmax=.85,mist=(5,38),expo=.75,glare=.8)
TEAL=(.45,.75,1); WARM=(1,.7,.45)
UP=dict(cima=.7,tenso=.45)
def people(names,rows,shadow='sim',clip=None,walk=None,seed=1,ex=UP,up=12):
    R=random.Random(seed); out=[]
    for n,p in zip(names,rows):
        a=Actor(n,shadow); f='Female' in n
        if walk: a.walk(R.choice(['f_walk_neutral','f_walk_neutral_01','f_walk_slow_01'] if f else ['m_walk_neutral','m_walk_neutral_02','m_walk_slow_01']),p[0],p[1],p[2] if len(p)>2 else 0,off=R.random())
        else: a.clip(clip or (R.choice(['f_idle_neutral_01','f_idle_neutral_02','f_idle_neutral_03'] if f else ['m_idle_neutral_01','m_idle_neutral_02','m_idle_neutral_03'])),off=R.random()*6).at(p[0],p[1],p[2] if len(p)>2 else 0)
        a.expr=lambda t,e=face(**ex):e; a.ov=lambda t,u=up+R.uniform(-3,3):head(up=u); out.append(a)
    return out
F=['Female_Adult_05','Female_Adult_15','Business_Female_02','Female_Adult_07','Female_Adult_01','Female_Adult_14','Female_Adult_03','Medical_Female_02','Female_Adult_09']
Mm=['Male_Adult_02','Business_Male_02','Male_Adult_13','Male_Adult_10','Male_Adult_04','Business_Male_04','Male_Adult_12','Male_Adult_20','Male_Adult_18','Male_Adult_03']
def black(a):
    m=mat('negro',(.004,.004,.005),.9)
    for i in range(len(a.mesh.data.materials)): a.mesh.data.materials[i]=m
# 1 -- gancho: o homem segue, a sombra fica e acena
def s01():
    city(); d=dusk(4,29,5); fill(90,TEAL,(-1.5,-5,2.5),(0,0,1.2),2)
    m=Actor('Male_Adult_12','nao').walk('m_walk_neutral_01',-.95,0,90); m.expr=lambda t:face(**UP); m.ov=lambda t:head(up=14)
    g=Actor('Male_Adult_12','so'); T=.95; p0=m.path(T)
    g.seq=[(0,'m_walk_neutral_01',0,1),(T,'m_idle_neutral_01',0,1),(T+.45,'m_wave_01',.45,1.1)]
    g.path=lambda t: m.path(t) if t<T else (p0[0]+.12*ss(T,T+.4,t),0,90-90*ss(T,T+.55,t)); g.ov=lambda t:head(up=14*(1-ss(T,T+.4,t)))
    c=Cam(34,4)
    def u(t): m.pose(t); g.pose(t); k=ss(0,3.6,t); c.set((.12,-5.9+k*.35,3.3-.1*k),(.12,-.75,.28),focus=(0,-.6,0),t=t)
    return 3.66,u,KD
def port(name,clipn,lens,dist,az,ex,up,x=0,y=0,side=.35,low=.25,dur=1.2,extra=(),speed=1,turn=0):
    city(); dusk(az,16,5); a=Actor(name).walk(clipn,x,y,0,off=.3); a.expr=lambda t:face(**ex); a.ov=lambda t:head(up=up,turn=turn)
    ps=people(*extra) if extra else []; fill(26,TEAL,(x-1.3,y-2.6,1.9),(x,y-.8,1.4),1)
    c=Cam(lens,2)
    def u(t):
        a.pose(t); [p.pose(t) for p in ps]; h=H(a); q=V((h.x,y-a.v*t,h.z)); c.set(q+V((side,-dist-.1+.12*t,-low)),q+V((0,0,-.03)),focus=h,t=t)
    return dur,u,KD
BG=lambda s=2:(F[s:s+3]+Mm[s:s+3],[(-1.4,4),(1.3,5.5),(-2.4,8),(1.9,3.2),(-.7,7.5),(2.6,9)],'sim',None,True,s)
s02=lambda:port('Male_Adult_03','m_walk_slow_01',70,1.35,55,dict(cima=.9,tenso=.8),13,dur=1.08,extra=BG(1))
def s03():
    city(); dusk(-55,16,5); a=Actor('Female_Child_01').walk('f_walk_neutral_01',-.2,0,0); b=Actor('Male_Child_01').walk('m_walk_neutral_01',.2,.1,0,off=.5); ps=people(*BG(4)); fill(26,TEAL,(1.3,-2.8,1.7),(0,-.8,1.2),1)
    for q in(a,b): q.expr=lambda t:face(cima=.9,medo=.35); q.ov=lambda t:head(up=16)
    c=Cam(48,2.4)
    def u(t):
        [q.pose(t) for q in [a,b]+ps]; z=(H(a).z+H(b).z)/2; y=-a.v*t; c.set((-.15,y-2.0+.12*t,z-.25),(0,y,z-.04),focus=H(a),t=t)
    return 1.26,u,KD
s04=lambda:port('Police_Male_03','m_walk_neutral',66,1.4,60,dict(cima=.8,tenso=.9),11,side=-.3,dur=1.22,extra=BG(3))
# 5 -- a cidade: todos de cabeça erguida
def s05():
    city(); dusk(5,14,4.8); fill(260,TEAL,(-3,-12,6),(0,4,1),5)
    pos=[(-2.6,3),(-.6,1),(1.5,4),(3,1.5),(-3.2,8),(.4,7.5),(2.3,10),(-1.4,12),(-5.3,5),(5.3,7),(.9,14),(-2.6,17),(2.9,17),(-.2,20)]
    n=[F[0],Mm[1],F[2],Mm[3],Mm[4],F[4],Mm[2],F[5],Mm[0],F[7],Mm[5],F[1],Mm[6],Mm[7]]; ps=people(n,pos,walk=True,up=15); c=Cam(30,5)
    def u(t): [p.pose(t) for p in ps]; k=t/3.44; c.set((-.3+.3*k,-7.6+1.2*k,4.4-1.5*k),(0,4,1.35+.1*k),focus=(0,1,1),t=t)
    return 3.44,u,KD
# 6 -- rente ao chão: passos e sombras
def s06():
    city(); dusk(3,15,5); fill(80,TEAL,(1,-6,1.5),(0,0,.8),2)
    ps=people([F[1],Mm[0],F[5],Mm[4],F[3],Mm[1]],[(-.62,2.3),(.55,1.5),(1.35,4.2),(-1.5,4.8),(.1,6.5),(2.2,7.5)],walk=True,seed=5); c=Cam(28,4)
    def u(t): [p.pose(t) for p in ps]; k=ss(0,4.1,t); c.set((0,-3.7,.2+.13*k),(0,0,.62+.5*k),focus=(0,.6-1.0*t,.6),t=t)
    return 4.09,u,KD
# 7 -- a sombra só imita (parede)
def s07():
    city(); world((.07,.15,.22),(.36,.26,.22),(1.5,.62,.22),.8,-70); me=Mesh(); me.box((-3,1.5,0),(3,1.8,4),mat('pB')); me.obj('muro'); [col('_B_rec').objects.link(o) for o in col('CIDADE').objects if o.name.startswith('muro')]
    sun(203,16,4.6,(1,.58,.28)); a=Actor('Female_Adult_15').clip('f_wave_01',.9,.95).at(-.38,.35,-28); a.expr=lambda t:face(cima=.45,tenso=.35,sorriso=.05); a.ov=lambda t:head(up=9); c=Cam(38,4)
    def u(t): a.pose(t); k=t/3; c.set((-.05-.05*k,-4.3+.35*k,1.35),(-.02,1,1.2),focus=(-.35,.3,1.4),t=t)
    return 3.03,u,dict(KD,fogmax=.2)
# 8 -- "mas se você olhar..."
def s08():
    city(); dusk(48,20,5); a=Actor('Male_Adult_13').clip('m_idle_neutral_02',1).at(0,0,0); ps=people(*BG(5)); fill(24,TEAL,(-1.3,-2.4,1.5),(0,0,1.6),1)
    k=lambda t:ss(.15,1.25,t); a.expr=lambda t:face(cima=.6*(1-k(t)),baixo=k(t),medo=.35+.45*k(t)); a.ov=lambda t:head(up=10-42*k(t)); a.blink=False; c=Cam(75,2)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; c.set((-.42,-1.42+.12*t,1.52),(0,0,1.62-.05*k(t)),focus=H(a),t=t)
    return 1.62,u,KD
# 9 -- "...ela olha de volta"
def s09():
    city(); d=dusk(3,31,5); a=Actor('Male_Adult_13').clip('m_idle_neutral_02',1).at(0,0,0); a.ov=lambda t:head(up=-20); o=Olhos(a,sund=d); c=Cam(45,4)
    def u(t):
        a.pose(t); g=o.set(ss(.28,.5,t)*(1-.95*max(0,1-abs(t-.95)/.07))); k=ss(0,1.5,t); c.set((g.x,g.y-.9+.25*k,2.1-.65*k),(g.x,g.y+.22-.12*k,0),focus=(g.x,g.y,0),t=t,shake=.008)
    return 1.47,u,KD
# 10 -- a troca: ela sobe, você desce
def s10():
    city(); dusk(6,17,4.6); fill(60,TEAL,(-1.5,-4,2),(0,0,1.2),1.5); a=Actor('Male_Adult_13').clip('m_idle_nervous_01',2).at(-.42,0,12); b=Actor('Male_Adult_13').clip('m_idle_neutral_01',2).at(.45,-.15,-8); black(b)
    eyes=[]
    for i in range(2): m=Mesh(); m.cyl((0,0,0),.011,.004,mat('olho2',(1,.95,.85),.5,emit=14),n=14,axis='x'); eyes.append(m.obj('ob','ATORES'))
    for x,y in((-.42,0),(.45,-.15)): p=Mesh(); p.cyl((x,y,.0),.6,.004,mat('poca',(0,0,0),1),.6,n=48); mat('poca').node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; p.obj('poca')
    a.dz=lambda t:-1.95*ss(1.0,3.75,t); b.dz=lambda t:-1.95*(1-ss(.7,3.1,t)); a.expr=lambda t:face(medo=1,baixo=.8*(1-ss(1.5,2.2,t)),cima=.6*ss(1.8,2.6,t)); a.ov=lambda t:head(up=-22+42*ss(1.4,2.6,t)); a.blink=b.blink=False
    R=lambda t:ss(1.2,2.6,t); a.aim=lambda t:{'Bip01 L UpperArm':('Bip01 L Forearm',(.6,-.35,.55),R(t)),'Bip01 R UpperArm':('Bip01 R Forearm',(-.6,-.35,.6),R(t)),'Bip01 L Forearm':('Bip01 L Hand',(.2,-.4,.9),R(t)),'Bip01 R Forearm':('Bip01 R Hand',(-.15,-.4,.9),R(t))}
    c=Cam(38,3.2)
    def u(t):
        a.pose(t); b.pose(t); h=b.W['Bip01 Head']
        for i,e in enumerate(eyes): e.location=h+V((-.032+.064*i-.012,-.105,.075)); e.rotation_euler=(0,0,-math.pi/2)
        k=t/3.9; c.set((.05,-3.3+.35*k,1.15),(0,0,.95),focus=(0,-.05,1),t=t,shake=.007)
    return 3.88,u,KD
SM=dict(sorriso=1)
# 11 -- os trocados
def s11():
    city(); dusk(-10,20,5); fill(200,TEAL,(3,-9,5),(0,2,1),4)
    ps=people([F[0],Mm[1],F[7],Mm[3],Mm[5],F[4],Mm[0],F[2]],[(-.62,1.0,14),(.72,1.45,-12),(-.1,4.2,4),(2.4,5,-15),(-2.8,5.2,20),(1.3,7.6,0),(-1.6,8.8,8),(3.2,10,-10)],'nao',ex=SM,up=0,seed=3); w=people([Mm[2],F[6]],[(-3.3,12),(.2,14)],'nao',walk=True,ex=SM,up=0); c=Cam(32,4)
    def u(t): [p.pose(t) for p in ps+w]; k=t/4.15; c.set((-1.0+1.5*k,-2.3+.45*k,1.85-.1*k),(-.02,2.0,.98),focus=(-.5+k,1.5,1.4),t=t)
    return 4.15,u,KD
# 12 -- "dão bom dia"
def s12():
    city(); dusk(40,20,4.6); a=Actor('Female_Adult_01','nao').clip('f_wave_01',.95,.9).at(0,0,0); fill(34,(1,.85,.75),(-1.4,-2.8,2),(0,0,1.4),1); ps=people([Mm[1],F[7],Mm[4]],[(-.95,1.7,15),(.9,2.1,-14),(.1,4.6,0)],'nao',ex=SM,up=0)
    a.expr=lambda t:face(sorriso=.75+.25*ss(.5,1.8,t)); a.blink=False; c=Cam(50,2.4)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; c.set((.12,-2.75+.24*t,1.5),(-.07,0,1.45),focus=H(a),t=t)
    return 2.48,u,KD
# 13 -- nenhuma faz sombra
def s13():
    city(lampx=2.0); dusk(-14,24,5); a=Actor('Medical_Female_02','nao').clip('f_idle_neutral_02',2).at(-.42,.6,5); b=Actor('Male_Adult_02','nao').clip('m_idle_neutral_02',4).at(.5,.9,-6); fill(50,TEAL,(1.4,-4,2.3),(0,0,1.2),1.5)
    q=Mesh(); red=mat('hidr'); q.cyl((.05,-.35,0),.12,.5,red,.11); q.cyl((.05,-.35,.5),.13,.15,red,.03); q.cyl((-.12,-.35,.35),.045,.34,red,axis='x'); o=q.obj('props_h'); col('_A_bloq').objects.link(o); col('_B_bloq').objects.link(o); col('_B_rec').objects.link(o)
    for z in(a,b): z.expr=lambda t:face(sorriso=.8); z.blink=False
    c=Cam(38,3.5)
    def u(t): a.pose(t); b.pose(t); k=ss(.5,2.5,t); c.set((.1,-3.0-.35*k,1.62+.75*k),(.03,.3-.65*k,1.5-1.25*k),focus=(0,.6-.7*k,1.3-1.2*k),t=t)
    return 3.57,u,KD
# 14 -- Davi
DV='Male_Adult_06'; LI='Female_Adult_08'
def s14():
    city(); dusk(62,15,5); a=Actor(DV).walk('m_walk_slow_01',0,0,0); a.expr=lambda t:face(tenso=.7,cima=.35,triste=.3); a.ov=lambda t:head(up=7,turn=8*math.sin(t*.9)); ps=people(*BG(0)); fill(28,TEAL,(-1.3,-3,1.9),(0,-1,1.5),1); c=Cam(68,1.8)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; h=H(a); y=-a.v*t; c.set((-.25,y-1.55-.1*t,1.6),(0,y,h.z-.04),focus=h,t=t)
    return 2.59,u,KD
def coin():
    m=Mesh(); m.cyl((0,0,0),.04,.008,mat('ouro',(1,.62,.18),.22,metal=1),n=28); return m.obj('moeda','ATORES')
# 15 -- a moeda
def s15():
    city(); dusk(10,18,5); a=Actor(LI).walk('f_walk_neutral_01',.1,2.6,0); a.expr=lambda t:face(cima=.4) if t<1.9 else face(medo=.35); a.ov=lambda t:head(up=9); m=coin(); fill(60,TEAL,(-1.4,-3,2),(0,1,1.2),1.5); c=Cam(36,2.8); T=1.28
    def u(t):
        a.pose(t); q=t-T
        if q<0: p=a.W['Bip01 R Hand']+V((-.0,-.05,-.06)); m.location=p; m.rotation_euler=(0,0,0); m.hide_render=t<T-.05
        else:
            m.hide_render=False; T1=.36; z=max(.006,.8-4.9*q*q) if q<T1+.04 else max(.006,.14*math.sin(min(math.pi,(q-T1-.04)/.3*math.pi))+.006) if q<T1+.34 else .006
            m.location=(-.05-.12*min(q,1.1),.9-2.35*min(q,1.1)+.62*min(q,1.1)**2,z); m.rotation_euler=(max(0,1-q/1.1)*q*24,.35*max(0,1-q/1.15),q*5*max(0,1-q/1.2))
        c.set((-.1,-1.55,.17),(0,.9,.75-.5*ss(T,T+.5,t)),focus=(0,2.6-1.4*t,1) if t<T else (m.location.x,m.location.y,0),t=t)
    return 2.56,u,KD
# 16 -- ela se abaixa e olha
def s16():
    city(); dusk(14,20,5); a=Actor(LI).at(0,0,0); a.seq=[(0,'f_crouch_in',.75,1.35,False)]; m=coin(); m.location=(-.18,-.62,.006); k=lambda t:ss(1.1,1.75,t)
    a.expr=lambda t:face(baixo=.8,medo=k(t),tenso=.3*(1-k(t))); a.ov=lambda t:head(up=-14*(1-.4*k(t)),turn=-6); a.aim=lambda t:{'Bip01 R UpperArm':('Bip01 R Forearm',(-.25,-.6,-.75),ss(.3,1,t)),'Bip01 R Forearm':('Bip01 R Hand',(-.05,-.75,-.62),ss(.3,1,t))}
    a.blink=False; fill(34,TEAL,(-1.2,-2.2,.7),(0,0,.8),1); c=Cam(40,2.6)
    def u(t): a.pose(t); h=H(a); q=ss(.2,1.1,t); c.set((-.25,-1.75+.4*k(t),.24),(-.02,-.05,h.z*.8+.02),focus=h,t=t)
    return 2.18,u,KD
# 17 -- ela volta sorrindo, sem sombra
def s17():
    city(True); night(1500,(-.8,8.5,4.4),(0,1,.3),70); a=Actor(LI,'nao').walk('f_walk_slow_01',0,3.2,0); a.expr=lambda t:face(sorriso=.95); a.ov=lambda t:head(up=-7); a.blink=False; fill(40,(.8,.9,1),(.9,-3.2,1.2),(0,1.5,1.4),1); c=Cam(42,2.6)
    def u(t): a.pose(t); y=3.2-a.v*t; c.set((.1,-.75,1.05),(0,y,1.12),focus=H(a),t=t)
    return 2.72,u,KN
# 18 -- Davi percebe
def s18():
    city(True); night(700,(-2.8,3,3.6),(0,0,1.4),70); a=Actor(DV).clip('m_idle_neutral_01',1).at(0,0,0); b=Actor(LI,'nao').clip('f_idle_neutral_01',2).at(-.17,-1.05,180); fill(30,TEAL,(1.5,-2.2,1.9),(0,0,1.6),1); k=lambda t:ss(.4,2.0,t)
    a.expr=lambda t:face(neutro=1,tenso=.6*(1-k(t)),medo=.9*k(t),triste=.35*k(t)); a.ov=lambda t:head(up=-4+6*k(t),turn=-10+4*k(t)); a.blink=False; c=Cam(66,2)
    def u(t): a.pose(t); b.pose(t); c.set((.2,-2.15+.17*t,1.6),(.05,0,1.62),focus=H(a),t=t,shake=.006)
    return 3.25,u,KN
# 19 -- três da manhã
def s19():
    city(True); night(1800,(.8,10,4.6),(0,1,.2),70); a=Actor(DV).walk('m_walk_neutral_01',0,3.6,0); a.expr=lambda t:face(tenso=.8,cima=.3) if t<2 else face(medo=.5,dir=.6); a.ov=lambda t:head(up=7,turn=0); fill(40,TEAL,(-1.5,-3.5,1.6),(0,1,1.3),1.2); c=Cam(32,3)
    def u(t): a.pose(t); y=3.6-a.v*t; c.set((-.15,y-3.5+.15*t,.62),(0,y,1.02),focus=H(a),t=t)
    return 3.3,u,KN
# 20 -- ele parou; os passos não
def s20():
    city(True); night(1300,(1.8,7,4.4),(0,1,.8),80); a=Actor(DV).at(0,0,0); a.seq=[(0,'m_idle_neutral_01',1,1)]; b=Actor(LI,'nao').walk('f_walk_slow_01',-1.75,6.4,0); fill(70,WARM,(-2.6,2.4,2.2),(-1.75,5,1.2),1)
    b.path=(lambda pp:lambda t:pp(min(t,99)))(b.path); b.expr=lambda t:face(sorriso=1); k=lambda t:ss(.7,1.3,t); a.expr=lambda t:face(tenso=.6,medo=.65*k(t),dir=.95*k(t)); a.ov=lambda t:head(up=4,turn=-16*k(t)); a.blink=False; fill(26,TEAL,(1.4,-2.2,1.7),(0,0,1.6),1); c=Cam(58,3.2)
    def u(t): a.pose(t); b.pose(t); c.set((.26,-1.75+.1*t,1.58),(-.12,0,1.58),focus=H(a) if t<1.35 else tuple(H(a).lerp(H(b),.0)),t=t,shake=.006)
    return 2.55,u,KN
LA=(.25,5.0,4.3)
def chao(dur,shape,cam,ex=None,ov=None,aim=None,eyes=None,seq=None,post=None,who=DV):
    """plano do chão: Davi de costas p/ a luz, sombra caindo na direção da câmera"""
    city(True); night(1100,LA,(0,-1,0),85,moon=.12); fill(22,TEAL,(-1.4,-3,1.8),(0,0,1.2),1); a=Actor(DV,'nao').clip('m_idle_neutral_01',2).at(0,0,0); a.expr=ex or (lambda t:face(medo=.7,cima=.5)); a.ov=ov or (lambda t:head(up=10)); a.blink=False
    g=Actor(shape,'so').clip('f_idle_neutral_01' if 'Fem' in shape else 'm_idle_neutral_01',2).at(0,0,0); 
    if seq: g.seq=seq
    if post: post(g)
    o=Olhos(g,lampp=LA) if eyes else None
    def u(t):
        a.pose(t); g.pose(t); 
        if o: o.set(eyes(t))
        cam(t,a,g)
    return dur,u,dict(KN,expo=1.0)
# 21 -- a voz vem do chão
def s21():
    c=[]
    def cam(t,a,g):
        if not c: c.append(Cam(34,3.5))
        k=ss(0,2.9,t); c[0].set((-.05,-5.1+.45*k,2.7-.2*k),(-.05,-1.1-.45*k,.35-.35*k),focus=(0,-1.2,.1),t=t)
    return chao(2.9,DV,cam)
# 22 -- a sombra vira a Lia
def s22():
    c=[]
    def post(g):
        g.aim=lambda t:{'Bip01 R UpperArm':('Bip01 R Forearm',(-.75,0,.55),ss(1.6,2.9,t)),'Bip01 R Forearm':('Bip01 R Hand',(-.35,0,.94),ss(1.6,2.9,t))}; g.ov=lambda t:head(tilt=14*ss(.5,1.5,t))
    def cam(t,a,g):
        if not c: c.append(Cam(36,4))
        k=t/3.6; c[0].set((.0,-4.6+.35*k,3.1-.5*k),(0,-1.75-.1*k,0),focus=(0,-1.8,0),t=t)
    return chao(3.6,LI,cam,eyes=lambda t:.8*ss(.3,.8,t)*(1-.95*max(0,1-abs(t-2.1)/.08)),post=post)
def cuN(dur,ex,ov,lens,campos,look,energy=800,az=None,kw={},fillp=28):
    city(True); night(energy,(-2.4,2.6,3.7),(0,0,1.5),75); a=Actor(DV).clip('m_idle_nervous_01',5,.6).at(0,0,0); a.expr=ex; a.ov=ov; a.blink=False; fill(fillp,TEAL,(1.5,-2.2,1.6),(0,0,1.6),1); c=Cam(lens,2)
    def u(t): a.pose(t); h=H(a); c.set(campos(t,h),look(t,h),focus=h+V((0,-.09,.0)),t=t,shake=.006)
    return dur,u,dict(KN,**kw)
# 23 -- Davi escuta
s23=lambda:cuN(2.85,lambda t:face(medo=.55+.2*math.sin(t*9)*.3,triste=.8*ss(.4,1.8,t),cima=.5),lambda t:head(up=5,tilt=1.2*math.sin(t*7)),72,lambda t,h:V((.38,-1.5+.1*t,h.z-.03)),lambda t,h:h+V((0,0,-.02)))
# 24 -- a regra
s24=lambda:cuN(2.95,lambda t:face(tenso=.8,fecha=.95*ss(1.2,1.6,t)*(1-ss(2.5,2.75,t)),medo=.3+.4*ss(2.5,2.8,t),cima=.3),lambda t:head(up=6-3*ss(1.2,2,t),tilt=.8*math.sin(t*8)),110,lambda t,h:V((-.18+.05*t,-1.32+.06*t,h.z)),lambda t,h:h+V((0,0,.012)))
# 25 -- mas ele olhou
def s25():
    city(True); night(900,(-1.6,3.2,4),(0,0,1.4),80); a=Actor(DV).clip('m_idle_neutral_01',3).at(0,0,0); k=lambda t:ss(.12,.75,t); a.expr=lambda t:face(cima=.4*(1-k(t)),baixo=.95*k(t),medo=.5+.5*k(t)); a.ov=lambda t:head(up=8-46*k(t)); a.blink=False; fill(30,TEAL,(.8,-1.6,.3),(0,-.1,1.6),1); c=Cam(44,2.4)
    def u(t): a.pose(t); c.set((.12,-.98,.62),(0,-.06,1.52),focus=H(a),t=t,shake=.007)
    return 1.24,u,KN
# 26 -- a sombra encara
def s26():
    c=[]
    def cam(t,a,g):
        if not c: c.append(Cam(33,4))
        k=t/2.5; c[0].set((.35,-5.25+.3*k,3.3-.2*k),(-.08,-1.4,.05),focus=(0,-1.3,.2),t=t)
    return chao(2.5,DV,cam,ex=lambda t:face(baixo=1,medo=.9),ov=lambda t:head(up=-34),eyes=lambda t:ss(.35,.6,t),post=lambda g:setattr(g,'ov',lambda t:head(tilt=-20*ss(.9,1.9,t))))
# 27 -- ela aponta para trás dele
def s27():
    c=[]
    def post(g):
        k=lambda t:ss(.15,1.35,t); g.aim=lambda t:{'Bip01 L UpperArm':('Bip01 L Forearm',(.93,.1,.05+.3*k(t)),k(t)),'Bip01 L Forearm':('Bip01 L Hand',(.93,.1,.05-.35*ss(1.5,2,t)),k(t)),'Bip01 L Hand':('Bip01 L Finger2',(.93,.1,-.02-.3*ss(1.5,2,t)),k(t))}; g.ov=lambda t:head(tilt=-20+32*ss(.2,1.3,t))
    def cam(t,a,g):
        if not c: c.append(Cam(33,4))
        k=ss(1.7,3.3,t); c[0].set((.35,-4.95+.5*k,3.1-.9*k),(.02,-1.4+1.8*k,.05+1.3*k),focus=(0,-1.2+1.2*k,.2+1.2*k),t=t)
    return chao(3.45,DV,cam,ex=lambda t:face(baixo=1-ss(2,2.5,t),medo=1),ov=lambda t:head(up=-34+40*ss(1.9,2.6,t),turn=0),eyes=lambda t:1,post=post)
def ring(r0,n,seed=2,arc=None,ctr=(0,0)):
    R=random.Random(seed); out=[]
    for i in range(n):
        th=(arc[0]+(arc[1]-arc[0])*(i+.5)/n if arc else 360*i/n)+R.uniform(-4,4); r=r0+R.uniform(-.25,.35); x=ctr[0]+r*math.sin(rad(th)); y=ctr[1]+r*math.cos(rad(th)); out.append((x,y,-th))   # olha para o centro
    return out
ALL=[LI,Mm[1],F[7],'Police_Male_03',F[0],Mm[9],Mm[5],F[2],'Male_Child_01',Mm[0],F[4],Mm[3],F[1],Mm[2],'Female_Child_01',F[5],Mm[4],F[3],Mm[6],Mm[7],F[6],Mm[8]]
SN=dict(sorriso=1)
def crowd(names,pos,seed=2):
    ps=people(names,pos,'nao',ex=SN,up=-6,seed=seed)
    for p in ps: p.blink=False
    return ps
# 28 -- ele vira: a cidade inteira
def s28():
    city(True,lampx=3.4); world((.012,.03,.06),(.03,.055,.08),(.05,.08,.11),1,0); lamp('SPOT',5200,(1,.66,.34),loc=(0,11,6.5),to=(0,3,0),spot=95,size=.08); fill(130,(.75,.88,1),(0,1.2,3.6),(0,4.5,1.3),2.2); a=Actor(DV).at(.0,0,0)
    a.seq=[(0,'m_turn_left_180',.35,1.55,False)]; a.expr=lambda t:face(medo=1); a.blink=False
    pos=[(-.55,3.3,0),(.75,3.5,0),(-1.6,3.9,-6),(1.8,4.1,8),(.1,4.5,0),(-2.6,4.9,-8),(2.8,5,10),(-1,5.2,0),(1.2,5.4,0),(-3.6,6,-10),(3.7,6.2,10),(-.2,6.3,0),(-2,6.7,0),(2.1,6.8,0),(.8,7.4,0),(-1.1,7.8,0)]
    ps=crowd(ALL[:16],pos); c=Cam(30,4)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; k=ss(.2,2.4,t); c.set((.55-.15*k,-2.7+.25*k,1.75+.25*k),(.05,3.2,1.22),focus=(0,0,1.5) if t<.6 else tuple(V((0,0,1.5)).lerp(V((0,3.6,1.5)),ss(.6,1.2,t))),t=t)
    return 2.4,u,KN
# 29 -- sorrindo
def s29():
    city(True); night(900,(1.6,4.5,4),(0,1,1.2),80); a=Actor(LI,'nao').clip('f_idle_breathe_01',0).at(0,0,0); a.expr=lambda t:face(sorriso=1); a.ov=lambda t:head(up=-9,tilt=7*ss(0,.8,t)); a.blink=False; ps=crowd([Mm[1],F[7],Mm[9],F[0]],[(-.6,1.1,-4),(.62,1.3,5),(-1.3,2.5,0),(1.2,2.7,0)]); fill(22,(.75,.88,1),(-.6,-2,.9),(0,0,1.5),.8); c=Cam(70,2.6)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; h=H(a); c.set((.04,-1.65+.28*t,h.z-.1),(0,0,h.z-.04),focus=h+V((0,-.08,0)),t=t)
    return .92,u,KN
# 30 -- ninguém tinha sombra (pés na luz)
def s30():
    city(True,lampx=2.6); world((.012,.03,.06),(.03,.055,.08),(.05,.08,.11),1,0); lamp('SPOT',4200,(1,.68,.38),loc=(.3,10,5),to=(0,1.5,0),spot=80,size=.05); fill(60,(.75,.88,1),(0,-3,1.5),(0,1.5,.8),2)
    ps=crowd([LI,Mm[1],F[7],'Police_Male_03',F[0],Mm[9],'Male_Child_01',F[4]],[(-.35,.4,0),(.5,.6,0),(-1.2,1,0),(1.35,1.1,0),(.1,1.8,0),(-.8,2.6,0),(.85,2.2,0),(1.9,2.9,0)]); c=Cam(30,4.5)
    def u(t): [p.pose(t) for p in ps]; k=ss(0,1.9,t); c.set((.1,-3.0,.75+.35*k),(.05,.3,.45+.35*k),focus=(0,.6,.5),t=t)
    return 1.93,u,KN
# 31 -- o último (aérea)
def s31():
    city(True,lampx=5.2,fios=False); world((.012,.03,.06),(.03,.055,.08),(.05,.08,.11),1.2,0); lamp('SPOT',5200,(1,.7,.4),loc=(0,7.0,6.0),to=(0,-.4,0),spot=85,size=.05); fill(420,(.7,.85,1),(0,-6,8),(0,0,1),4)
    a=Actor(DV).clip('m_idle_nervous_01',9).at(0,0,0); a.expr=lambda t:face(medo=1); a.ov=lambda t:head(up=6,turn=35*math.sin(t*1.6)); n=ALL[:22]; ps=crowd(n[:9]+n[9:22],ring(2.15,9)+ring(3.3,13,5)); c=Cam(30,8)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; k=ss(0,2.6,t); c.set((0,-3.9+.3*k,6.4+1.9*k),(0,-.12,.3),focus=(0,0,1),t=t,roll=-5+8*k)
    return 2.55,u,dict(KN,fogmax=.25)
# 32 -- corre: a multidão dá um passo
def s32():
    city(True,lampx=3.6); world((.012,.03,.06),(.03,.055,.08),(.05,.08,.11),1,0); lamp('SPOT',4300,(1,.66,.34),loc=(0,10,6),to=(0,2,0),spot=95,size=.08); fill(80,(.7,.86,1),(.8,-3.2,2),(0,1,1.4),1.5)
    a=Actor(DV).clip('m_idle_neutral_01',2).at(-.05,-.2,0); a.expr=lambda t:face(medo=1,dir=.8*(1-ss(.5,.8,t))); a.ov=lambda t:head(up=2,turn=-18*(1-ss(.5,.9,t))); a.blink=False
    pos=[(-.62,2.1),(.7,2.2),(-1.5,2.8),(1.6,2.9),(.05,3.2),(-.9,4),(1.0,4.1),(-2.2,4.3),(2.3,4.5),(.2,5)]; ps=[]
    for i,(n,p) in enumerate(zip(ALL,pos)):
        q=Actor(n,'nao'); w='f_walk_slow_01' if 'Female' in n else 'm_walk_slow_01'; q.walk(w,p[0],p[1],0); v=q.v; T=.62
        q.seq=[(0,'f_idle_neutral_01' if 'Female' in n else 'm_idle_neutral_01',i*.7,1),(T,w,0,1.15,True,.3)]; q.path=lambda t,p=p,v=v:(p[0]*(1-.12*max(0,t-T)),p[1]-v*1.15*max(0,t-T-.12),0); q.expr=lambda t:face(sorriso=1); q.ov=lambda t:head(up=-10); q.blink=False; ps.append(q)
    c=Cam(40,4)
    def u(t): a.pose(t); [p.pose(t) for p in ps]; c.set((.22,-2.6+.25*t,1.55),(.02,0,1.5),focus=(0,.0+1.2*ss(.7,1.2,t),1.6),t=t,shake=.012)
    return 1.9,u,KN
SHOTS={f's{i:02d}':globals()[f's{i:02d}'] for i in range(1,33)}

"""Motor: atores Rocketbox + mocap + expressões, cidade procedural e luz com sombra independente."""
import bpy, math, random, os, numpy as np
from mathutils import Quaternion as Q, Vector as V, Matrix as M
LIB=os.environ.get('SOMBRA_LIB','/tmp/claude-0/s/593461652216/scratchpad/lib/')
rad=math.radians
def ss(a,b,t):
    if b==a: return float(t>=a)
    x=min(1,max(0,(t-a)/(b-a))); return x*x*(3-2*x)
def keys(t,ks):
    if t<=ks[0][0]: return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:
            k=ss(a,b,t)
            return tuple(p+(q-p)*k for p,q in zip(x,y)) if isinstance(x,(tuple,list)) else x+(y-x)*k
    return ks[-1][1]
COL={}
def col(n):
    if n not in COL:
        COL[n]=bpy.data.collections.new(n)
        if not n.startswith('_'): bpy.context.scene.collection.children.link(COL[n])
    return COL[n]
# ---------------------------------------------------------------- mocap
class Clip:
    C={}
    def __new__(c,n):
        if n in c.C: return c.C[n]
        s=super().__new__(c); z=np.load(LIB+n+'.npz'); s.Q=z['Q']; s.P=z['P']; s.names=[str(x) for x in z['names']]
        s.n=len(s.Q); s.walk='walk' in n and 'stop' not in n; s.dur=(s.n-1)/30
        s.stride=s.P[0,1]-s.P[-1,1] if s.walk else 0; s.speed=s.stride/s.dur; c.C[n]=s; return s
    def sample(s,t,loop=True):
        f=t*30
        if loop:
            m=s.n-1
            if s.walk: f%=m
            else:
                f%=2*m
                if f>m: f=2*m-f        # vai-e-volta: idle sem salto
        f=min(max(f,0),s.n-1); i=int(f); j=min(i+1,s.n-1); k=f-i
        q=s.Q[i]*(1-k)+s.Q[j]*k; q/=np.linalg.norm(q,axis=1,keepdims=True); p=s.P[i]*(1-k)+s.P[j]*k
        if s.walk: p=p+np.array([0,s.stride*f/(s.n-1),0])
        return q,p
EXPR={
 'neutro':{},
 'medo':{'EyeWideLeft':.9,'EyeWideRight':.9,'BrowInnerUp':1,'BrowOuterUpLeft':.35,'BrowOuterUpRight':.3,'MouthStretchLeft':.45,'MouthStretchRight':.4,'JawOpen':.16,'MouthFrownLeft':.3,'MouthFrownRight':.3},
 'tenso':{'BrowInnerUp':.65,'BrowDownLeft':.35,'BrowDownRight':.3,'MouthPressLeft':.5,'MouthPressRight':.5,'MouthFrownLeft':.35,'MouthFrownRight':.35,'EyeWideLeft':.2,'EyeWideRight':.2},
 'triste':{'BrowInnerUp':1,'MouthFrownLeft':.7,'MouthFrownRight':.7,'EyeSquintLeft':.4,'EyeSquintRight':.4,'MouthShrugLower':.4},
 'sorriso':{'MouthSmileLeft':1.6,'MouthSmileRight':1.6,'CheekSquintLeft':.5,'CheekSquintRight':.5,'EyeWideLeft':.55,'EyeWideRight':.55,'MouthUpperUpLeft':.45,'MouthUpperUpRight':.45,'MouthLowerDownLeft':.15,'MouthLowerDownRight':.15,'JawOpen':.03},
 'cima':{'EyeLookUpLeft':.75,'EyeLookUpRight':.75,'BrowInnerUp':.25,'BrowOuterUpLeft':.2,'BrowOuterUpRight':.2},
 'baixo':{'EyeLookDownLeft':1,'EyeLookDownRight':1},
 'fecha':{'EyeBlinkLeft':1,'EyeBlinkRight':1,'BrowDownLeft':.7,'BrowDownRight':.7,'EyeSquintLeft':.6,'EyeSquintRight':.6},
 'esq':{'EyeLookOutLeft':.9,'EyeLookInRight':.9}, 'dir':{'EyeLookInLeft':.9,'EyeLookOutRight':.9},
}
def face(**k):
    d={}
    for n,w in k.items():
        for s,v in EXPR[n].items(): d[s]=d.get(s,0)+v*w
    return d
class Actor:
    N=0
    def __init__(s,name,shadow='sim'):
        """shadow: 'sim' (normal) | 'nao' (sem sombra) | 'so' (só a sombra existe)"""
        with bpy.data.libraries.load(LIB+name+'.blend') as (a,b): b.collections=a.collections
        c=b.collections[0]; s.objs=list(c.objects); s.i=Actor.N; Actor.N+=1; s.rnd=random.Random(s.i*7+1)
        s.arm=[o for o in s.objs if o.type=='ARMATURE'][0]; s.mesh=[o for o in s.objs if o.type=='MESH'][0]
        for o in s.objs: col('ATORES').objects.link(o)
        s.arm.hide_render=False; s.shadow=shadow
        if shadow!='so': col('_A_bloq').objects.link(s.mesh); col('_A_rec').objects.link(s.mesh)
        if shadow!='nao': col('_B_bloq').objects.link(s.mesh)
        if shadow=='so':
            for a in('camera','glossy','diffuse','transmission'): setattr(s.mesh,'visible_'+a,False)
        s.pb=s.arm.pose.bones; s.names=[b.name for b in s.pb]
        s.par={}; s.rl={}; s.off={}
        for b in s.arm.data.bones:
            if b.parent: m=b.parent.matrix_local.inverted()@b.matrix_local; s.par[b.name]=b.parent.name
            else: m=b.matrix_local.copy(); s.root=b.name; s.rootm=m.copy()
            s.rl[b.name]=m.to_quaternion(); s.off[b.name]=m.translation.copy()
        for b in s.pb: b.rotation_mode='QUATERNION'
        s.arm.rotation_mode='XYZ'
        # altura do quadril em repouso (m): do quadril até a sola
        zs=[(s.arm.data.bones[b].head_local) for b in('Bip01 Pelvis','Bip01 L Foot')]
        s.hip=(zs[0]-zs[1]).length/100
        s.kb={k.name.split('_',2)[2]:k for k in s.mesh.data.shape_keys.key_blocks[1:]}
        for k in s.kb.values(): k.slider_max=2
        s.seq=[(0,'m_idle_neutral_01',0,1)]; s.path=lambda t:(0,0,0); s.ov=lambda t:{}; s.expr=lambda t:{}; s.dz=lambda t:0; s.aim=lambda t:{}; s.blink=True; s.t0=s.rnd.random()*3
        s.scale=1; s.W={}
    def clip(s,n,off=0,rate=1): s.seq=[(0,n,off,rate)]; return s
    def walk(s,n,x,y,head=0,off=0,rate=1,t0=0):
        s.clip(n,off,rate); c=Clip(n); hr=s.hip/.83; v=c.speed*rate*min(hr,1.05); h=rad(head); s.v=v
        s.path=lambda t:(x+math.sin(h)*v*(t-t0),y-math.cos(h)*v*(t-t0),head); return s
    def at(s,x,y,head=0): s.path=lambda t:(x,y,head); return s
    def pose(s,t):
        # clipe atual + transição suave
        k=max(i for i,q in enumerate(s.seq) if t>=q[0] or i==0)
        def smp(e):
            c=Clip(e[1]); q,p=c.sample((t-e[0])*e[3]+e[2],loop=len(e)<5 or e[4]); return c,q,p
        c,q,p=smp(s.seq[k]); L={n:Q(q[i]) for i,n in enumerate(c.names)}; p=V(p)
        if k>0:
            w=ss(0,s.seq[k][5] if len(s.seq[k])>5 else .4,t-s.seq[k][0])
            if w<1:
                c0,q0,p0=smp(s.seq[k-1]); p=V(p0).lerp(p,w)
                for i,n in enumerate(c0.names): L[n]=Q(q0[i]).slerp(L[n],w)
        ov=s.ov(t); aim=s.aim(t); W={}; pos={}
        hr=s.hip/.83
        for n in s.names:
            face_b = n not in L or s.pb[n].parent and s._isface(n)
            l=s.rl[n] if face_b else L[n]
            if n==s.root:
                w=l.copy(); pos[n]=V((p.x*hr,p.y*hr,p.z*hr))*100
            else:
                pr=s.par[n]; w=W[pr]@l; pos[n]=pos[pr]+W[pr]@s.off[n]
            for ax,deg in ov.get(n,()): w=Q({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[ax],rad(deg))@w
            if n in aim:
                ch,d,wt=aim[n]; cur=(w@s.off[ch]).normalized(); w=Q().slerp(cur.rotation_difference(V(d).normalized()),wt)@w
            W[n]=w
        for n in s.names:
            b=s.pb[n]
            if n==s.root:
                m=s.rootm.inverted()@(M.Translation(pos[n])@W[n].to_matrix().to_4x4()); b.location=m.translation; b.rotation_quaternion=m.to_quaternion()
            else: b.location=(0,0,0); b.rotation_quaternion=s.rl[n].inverted()@(W[s.par[n]].inverted()@W[n])
        x,y,h=s.path(t); s.arm.location=(x,y,s.dz(t)); s.arm.rotation_euler=(0,0,rad(h)); s.arm.scale=(.01*s.scale,)*3
        Mx=M.Translation((x,y,s.dz(t)))@M.Rotation(rad(h),4,'Z')@M.Scale(.01*s.scale,4)
        s.W={n:Mx@pos[n] for n in s.names}
        e=dict(s.expr(t))
        if s.blink:
            ph=(t+s.t0)%3.1; bl=max(0,1-abs(ph-2.9)/.09)
            for a in('EyeBlinkLeft','EyeBlinkRight'): e[a]=max(e.get(a,0),bl)
        for n,kb in s.kb.items(): kb.value=min(1.7,max(0,e.get(n,0)))
    FB=('Eye','Jaw','Lip','Tongue','Mouth','Mass','Canin','Cheek','brow','Nose')
    def _isface(s,n): return any(f in n for f in s.FB)
def head(up=0,turn=0,tilt=0):
    """rotação extra de pescoço+cabeça (graus) no referencial do personagem"""
    o={}
    for b,k in(('Bip01 Neck',.45),('Bip01 Head',.55)): o[b]=[('x',-up*k),('z',turn*k),('y',tilt*k)]
    return o
# ---------------------------------------------------------------- materiais
MAT={}
def mat(n,color=(.5,.5,.5),rough=.7,emit=0,metal=0,fn=None):
    if n in MAT: return MAT[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; MAT[n]=m
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*color,1); b.inputs['Emission Strength'].default_value=emit
    m.cycles.emission_sampling='NONE'
    if fn: fn(nt,b)
    return m
def _n(nt,t,**k):
    n=nt.nodes.new('ShaderNode'+t)
    for a,v in k.items():
        if hasattr(n,a): setattr(n,a,v)
        else: n.inputs[a.replace('_',' ')].default_value=v
    return n
def texfn(n,tile,wall):
    """textura por posição no mundo; relevo soma à normal geométrica"""
    def f(nt,b):
        L=nt.links.new; g=_n(nt,'NewGeometry'); sx=_n(nt,'SeparateXYZ'); L(g.outputs[0],sx.inputs[0]); cb=_n(nt,'CombineXYZ')
        if wall: ad=_n(nt,'Math'); L(sx.outputs[0],ad.inputs[0]); L(sx.outputs[1],ad.inputs[1]); L(ad.outputs[0],cb.inputs[0]); L(sx.outputs[2],cb.inputs[1])
        else: L(sx.outputs[0],cb.inputs[0]); L(sx.outputs[1],cb.inputs[1])
        mp=_n(nt,'VectorMath',operation='SCALE'); mp.inputs['Scale'].default_value=1/tile; L(cb.outputs[0],mp.inputs[0])
        c=_n(nt,'TexImage'); c.image=bpy.data.images.load(f'{LIB}tex/{n}_c.png'); L(mp.outputs[0],c.inputs[0]); L(c.outputs[0],b.inputs['Base Color'])
        r=_n(nt,'TexImage'); r.image=bpy.data.images.load(f'{LIB}tex/{n}_n.png'); r.image.colorspace_settings.name='Non-Color'; L(mp.outputs[0],r.inputs[0]); s2=_n(nt,'SeparateXYZ'); L(r.outputs[0],s2.inputs[0]); L(s2.outputs[2],b.inputs['Roughness'])
        off=_n(nt,'VectorMath',operation='MULTIPLY_ADD'); L(r.outputs[0],off.inputs[0]); off.inputs[1].default_value=(2,2,0); off.inputs[2].default_value=(-1.004,-1.004,0); src=off.outputs[0]
        if wall:
            s3=_n(nt,'SeparateXYZ'); L(src,s3.inputs[0]); c3=_n(nt,'CombineXYZ'); L(s3.outputs[0],c3.inputs[1]); L(s3.outputs[1],c3.inputs[2]); src=c3.outputs[0]
        ad=_n(nt,'VectorMath',operation='ADD'); L(src,ad.inputs[0]); L(g.outputs['Normal'],ad.inputs[1]); nn=_n(nt,'VectorMath',operation='NORMALIZE'); L(ad.outputs[0],nn.inputs[0]); L(nn.outputs[0],b.inputs['Normal'])
    return f
# ---------------------------------------------------------------- malha
class Mesh:
    def __init__(s): s.v=[]; s.f=[]; s.m=[]; s.mats=[]
    def mi(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def box(s,a,b,m):
        i=len(s.v); (x,y,z),(X,Y,Z)=a,b
        s.v+=[(x,y,z),(X,y,z),(X,Y,z),(x,Y,z),(x,y,Z),(X,y,Z),(X,Y,Z),(x,Y,Z)]; k=s.mi(m)
        for q in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): s.f.append(tuple(i+j for j in q)); s.m.append(k)
    def cyl(s,p,r,h,m,r2=None,n=12,axis='z'):
        i=len(s.v); r2=r if r2 is None else r2; k=s.mi(m)
        for zz,rr in((0,r),(h,r2)):
            for j in range(n):
                a=2*math.pi*j/n; c=(rr*math.cos(a),rr*math.sin(a),zz)
                if axis=='x': c=(c[2],c[0],c[1])
                s.v.append((p[0]+c[0],p[1]+c[1],p[2]+c[2]))
        for j in range(n): s.f.append((i+j,i+(j+1)%n,i+n+(j+1)%n,i+n+j)); s.m.append(k)
        s.f.append(tuple(i+n+j for j in range(n))); s.m.append(k)
    def obj(s,n,c='CIDADE',smooth=False):
        me=bpy.data.meshes.new(n); me.from_pydata(s.v,[],s.f); 
        for m in s.mats: me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m); 
        if smooth: me.polygons.foreach_set('use_smooth',[True]*len(s.f))
        me.update(); o=bpy.data.objects.new(n,me); col(c).objects.link(o); return o
# ---------------------------------------------------------------- cidade
def city(noite=False,seed=4,wet=.5,y0=-24,y1=64,aberta=True,lampx=4.45,fios=True):
    R=random.Random(seed); col('CIDADE')
    walls=[mat(n,fn=texfn(n,6.0,True)) for n in('pA','pB','pC','tj','tk','pD')]
    fr=mat('caix',(.5,.47,.42),.6); dk=mat('caixd',(.05,.06,.06),.5); st=mat('pedra',(.33,.31,.29),.85); iron=mat('ferro',(.02,.02,.022),.4,metal=.6)
    gl=[mat('vd',(.02,.025,.03),.08),mat('vl',(1,.55,.2),.4,emit=2.2 if noite else 1.0),mat('vm',(.9,.38,.12),.4,emit=.7 if noite else .35)]
    sh=[mat('ven1',(.05,.13,.11),.7),mat('ven2',(.16,.07,.05),.7),mat('ven3',(.1,.12,.17),.7)]
    door=mat('porta',(.09,.045,.025),.5); aw=[mat('to1',(.35,.05,.04),.9),mat('to2',(.05,.16,.14),.9)]
    for side in(-1,1):
        y=y0; k=0
        while y<y1:
            w=R.uniform(6.5,10.5); fl=R.choice([3,4,4,5]); H=3.6+fl*3.1; me=Mesh(); wm=R.choice(walls); fx=6.6+R.uniform(0,.35); D=6
            X=lambda a,b:(min(side*(fx-a),side*(fx-b)),max(side*(fx-a),side*(fx-b)))   # a,b = quanto sai da fachada
            def bx(a,b,ya,yb,za,zb,m):
                p,q=X(a,b); me.box((p,ya,za),(q,yb,zb),m)
            bx(-D,0,y,y+w,0,H,wm); bx(0,.09,y,y+w,0,.55,st); bx(0,.14,y,y+w,3.45,3.65,st); bx(0,.32,y,y+w,H-.12,H+.12,st); bx(0,.2,y,y+w,H-.35,H-.12,st)
            nw=max(2,int(w/2.2)); sp=w/nw; sm=R.choice(sh); hasb=R.random()<.6
            for f in range(fl):
                z=3.65+f*3.1+.75
                for j in range(nw):
                    c=y+sp*(j+.5); g=gl[0] if R.random()<(.62 if noite else .72) else gl[R.choice([1,2])]
                    bx(0,.015,c-.5,c+.5,z,z+1.65,g)
                    for a,b,zc,zd in((c-.58,c-.5,z-.05,z+1.73),(c+.5,c+.58,z-.05,z+1.73),(c-.58,c+.58,z+1.65,z+1.75),(c-.03,c+.03,z,z+1.65),(c-.5,c+.5,z+1.05,z+1.1)): bx(0,.07,a,b,zc,zd,fr)
                    bx(0,.2,c-.68,c+.68,z-.14,z-.05,st)
                    if R.random()<.7:
                        bx(.0,.06,c-1.08,c-.6,z,z+1.65,sm); bx(.0,.06,c+.6,c+1.08,z,z+1.65,sm)
                    if hasb and R.random()<.35:
                        bx(0,.75,c-.95,c+.95,z-.3,z-.18,st); bx(.7,.74,c-.95,c+.95,z+.6,z+.65,iron)
                        for q in range(12): yy=c-.93+q*.169; bx(.71,.73,yy,yy+.018,z-.2,z+.6,iron)
                    elif R.random()<.16: bx(.0,.38,c-.35,c+.35,z-.75,z-.25,mat('ac',(.45,.45,.43),.5))
            # térreo
            nd=max(2,int(w/2.8)); sp=w/nd
            for j in range(nd):
                c=y+sp*(j+.5)
                if R.random()<.45:
                    bx(0,.05,c-.62,c+.62,0,2.6,fr); bx(.0,.07,c-.5,c+.5,0,2.1,door); bx(0,.07,c-.5,c+.5,2.17,2.5,R.choice(gl)); bx(0,.35,c-.75,c+.75,0,.13,st)
                else:
                    bx(0,.06,c-1.05,c+1.05,.6,2.75,dk); bx(.0,.07,c-.97,c-.02,.7,2.65,R.choice(gl)); bx(.0,.07,c+.02,c+.97,.7,2.65,R.choice(gl))
                    if R.random()<.6:
                        i=len(me.v); a,b=side*(fx-.02),side*(fx-1.1); me.v+=[(a,c-1.2,3.2),(a,c+1.2,3.2),(b,c+1.2,2.55),(b,c-1.2,2.55),(b,c+1.2,2.38),(b,c-1.2,2.38)]; q=me.mi(R.choice(aw)); me.f+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4,i+5)]; me.m+=[q,q]
            me.obj(f'pred{side}{k}'); y+=w; k+=1
    # chão
    g=Mesh(); rua=mat('rua',fn=texfn('rua',6.24,False)); cal=mat('calc',fn=texfn('calc',6.0,False))
    g.box((-4,y0-30,-.3),(4,y1+60,0),rua)
    for s_ in(-1,1): a,b=sorted((s_*4.0,s_*12)); g.box((a,y0-30,-.3),(b,y1+60,.0),cal); a,b=sorted((s_*3.95,s_*4.12)); g.box((a,y0-30,-.3),(b,y1+60,.015),st)
    g.obj('chao')
    p=Mesh(); lg=mat('luzp',(1,.62,.28),.5,emit=14 if noite else 3)
    pts=[]
    for i,yy in enumerate(np.arange(y0+4,y1,11.0)):
        for s_ in(-1,1):
            x=s_*lampx; yy2=yy+(5.5 if s_>0 else 0)
            p.cyl((x,yy2,0),.11,.5,iron,.08); p.cyl((x,yy2,.5),.05,3.6,iron,.04); p.box((min(x,x-s_*.7),yy2-.025,4.05),(max(x,x-s_*.7),yy2+.025,4.1),iron)
            p.cyl((x-s_*.7,yy2,3.72),.09,.3,lg,.15); p.cyl((x-s_*.7,yy2,4.02),.19,.13,iron,.03); pts.append((x-s_*.7,yy2,3.7))
    for i in range(9 if fios else 0):   # fios
        yy=y0+i*9+R.random()*4; z=R.uniform(7,11); n=14
        for j in range(n):
            a=-6.6+13.2*j/n; b=-6.6+13.2*(j+1)/n; za=z-1.1*(1-(a/6.6)**2); zb=z-1.1*(1-(b/6.6)**2); k=len(p.v); r=.012
            p.v+=[(a,yy,za-r),(b,yy,zb-r),(b,yy,zb+r),(a,yy,za+r),(a,yy-r,za),(b,yy-r,zb),(b,yy+r,zb),(a,yy+r,za)]; q=p.mi(iron); p.f+=[(k,k+1,k+2,k+3),(k+4,k+5,k+6,k+7)]; p.m+=[q,q]
    red=mat('hidr',(.45,.04,.025),.45)
    for yy in(-9,14,33): p.cyl((-4.6,yy,0),.13,.55,red,.12); p.cyl((-4.6,yy,.55),.14,.16,red,.03); p.cyl((-4.78,yy,.38),.05,.36,red,axis='x')
    wd=mat('mad',(.17,.085,.04),.65)
    for yy,s_ in((-3,1),(9,-1),(22,1),(37,-1)):
        x=s_*5.6
        for q in range(4): p.box((x-.25+q*.13,yy-.8,.43),(x-.15+q*.13,yy+.8,.47),wd)
        for q in(-.65,.6): p.box((x-.25,yy+q,0),(x+.25,yy+q+.05,.43),iron)
    p.obj('props',smooth=False)
    if not aberta:
        me=Mesh(); me.box((-14,y1+2,0),(14,y1+8,16),walls[4]); me.obj('fim')
    for o in col('CIDADE').objects:
        col('_B_rec').objects.link(o)
        if o.name.startswith('props'): col('_A_bloq').objects.link(o); col('_B_bloq').objects.link(o)
    return pts
class Olhos:
    """olhos que se abrem na sombra: discos projetados no chão ao longo da luz"""
    def __init__(s,a,sund=None,lampp=None):
        s.a=a; s.d=sund; s.l=lampp; s.o=[]
        for i in range(2):
            m=Mesh(); m.cyl((0,0,0),1,.05,mat('olho',(1,.93,.8),.5,emit=3.2),n=20); s.o.append(m.obj('olho','ATORES'))
    def set(s,open_):
        p=s.a.W['Bip01 Head']+V((0,0,.1)); d=s.d if s.d is not None else (V(s.l)-p).normalized()
        g=p-d*(p.z/d.z); u=V((d.x,d.y,0)).normalized(); side=V((-u.y,u.x,0)); st=1/math.tan(math.asin(d.z)); k=(p-g).length/ (p.length_squared**0 *3) if s.l else 1
        for i,o in enumerate(s.o):
            o.location=g+side*(.045*(1 if i else -1))*max(1,k)+V((0,0,.012)); o.rotation_euler=(0,0,math.atan2(u.y,u.x)+(.32 if i else -.32)); o.scale=(max(.001,.0085*st*open_)*max(1,k),.031*max(1,k),.04); o.hide_render=open_<.02
        s.g=g; return g
# ---------------------------------------------------------------- luz e câmera
def lamp(kind,energy,color,loc=(0,0,0),rot=None,to=None,size=.1,spot=None,blend=.6,mode='dupla'):
    """dupla: A ilumina pessoas; B ilumina cidade e só projeta sombra de quem tem sombra."""
    out=[]
    for ab in(('A','B') if mode=='dupla' else ('S',)):
        l=bpy.data.lights.new(kind+ab,kind); l.energy=energy; l.color=color
        if kind=='SUN': l.angle=size
        elif kind=='AREA': l.size=size
        else: l.shadow_soft_size=size
        if kind=='SPOT': l.spot_size=rad(spot or 60); l.spot_blend=blend
        o=bpy.data.objects.new(kind+ab,l); bpy.context.scene.collection.objects.link(o); o.location=loc
        if to is not None: o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler()
        elif rot: o.rotation_euler=rot
        if ab=='S': o.light_linking.blocker_collection=col('_S_bloq')
        else: o.light_linking.receiver_collection=col(f'_{ab}_rec'); o.light_linking.blocker_collection=col(f'_{ab}_bloq')
        out.append(o)
    return out
def fill(energy,color,loc,to,size=1.2):
    """rebatedor: só pessoas, sem projetar sombra"""
    l=bpy.data.lights.new('fill','AREA'); l.energy=energy; l.color=color; l.size=size; l.use_shadow=False; o=bpy.data.objects.new('fill',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.light_linking.receiver_collection=col('_A_rec'); return o
def sun(az,el,energy,color,size=.012):
    """az: de onde vem a luz (0=+Y, 90=+X)"""
    d=V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el)))); o=lamp('SUN',energy,color,rot=(-d).to_track_quat('-Z','Y').to_euler(),size=size); return d
def world(top,hor,glow,strength=1,az=0):
    S=bpy.context.scene; w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; L=nt.links.new; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    g=_n(nt,'TexCoord'); sx=_n(nt,'SeparateXYZ'); L(g.outputs[0],sx.inputs[0]); r=_n(nt,'ValToRGB'); L(sx.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*hor,1); e[0].position=.0; e[1].color=(*top,1); e[1].position=.55
    dt=_n(nt,'VectorMath',operation='DOT_PRODUCT'); L(g.outputs[0],dt.inputs[0]); dt.inputs[1].default_value=(math.sin(rad(az)),math.cos(rad(az)),.12); pw=_n(nt,'Math',operation='POWER'); mxm=_n(nt,'Math',operation='MAXIMUM'); L(dt.outputs['Value'],mxm.inputs[0]); mxm.inputs[1].default_value=0; L(mxm.outputs[0],pw.inputs[0]); pw.inputs[1].default_value=9
    mx=_n(nt,'Mix',data_type='RGBA'); L(pw.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*glow,1); L(mx.outputs[2],bg.inputs[0]); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
class Cam:
    def __init__(s,lens=35,f=2.8):
        c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=36; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.aperture_fstop=f; s.o=bpy.data.objects.new('cam',c); s.c=c; bpy.context.scene.collection.objects.link(s.o); bpy.context.scene.camera=s.o; c.clip_start=.03
    def set(s,p,to,focus=None,roll=0,t=0,shake=.004):
        n=lambda k:math.sin(t*1.7+k)*.6+math.sin(t*2.9+k*2.1)*.4
        p=V(p)+V((n(1),n(2),n(3)))*shake; to=V(to)+V((n(4),n(5),n(6)))*shake*1.5
        s.o.location=p; q=(to-p).to_track_quat('-Z','Y'); s.o.rotation_euler=(q@Q((0,0,1),rad(roll))).to_euler(); s.c.dof.focus_distance=focus if isinstance(focus,(int,float)) else ((V(focus) if focus is not None else to)-p).length
def setup(samples=20,threads=0,fog=(.5,.5,.5),fogmax=.75,mist=(6,60),expo=0,glare=.6):
    S=bpy.context.scene; S.render.engine='CYCLES'; c=S.cycles; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'
    c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=1; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.blur_glossy=.5; c.use_light_tree=False; c.seed=7
    S.render.use_persistent_data=True
    if threads: S.render.threads_mode='FIXED'; S.render.threads=threads
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=expo
    vl=S.view_layers[0]; vl.use_pass_mist=True; S.world.mist_settings.start=mist[0]; S.world.mist_settings.depth=mist[1]; S.world.mist_settings.falloff='LINEAR'
    S.use_nodes=True; nt=S.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    rl=N('CompositorNodeRLayers'); mx=N('CompositorNodeMixRGB'); mu=N('CompositorNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=fogmax; L(rl.outputs['Mist'],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0]); L(rl.outputs['Image'],mx.inputs[1]); mx.inputs[2].default_value=(*fog,1)
    g=N('CompositorNodeGlare'); g.glare_type='BLOOM'
    g.inputs['Threshold'].default_value=1.0; g.inputs['Strength'].default_value=glare; g.inputs['Size'].default_value=.6; L(mx.outputs[0],g.inputs[0]); co=N('CompositorNodeComposite'); L(g.outputs[0],co.inputs[0])

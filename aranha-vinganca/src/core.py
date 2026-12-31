import bpy, math, random
from mathutils import Matrix as M, Vector as V, Euler
from math import sin,cos,pi,radians as rad
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.context
import subprocess as _s; FONTE=_s.run(['fc-match','-f','%{file}','Inter:style=Black'],capture_output=True,text=True).stdout
G={}      # grupo -> objetos
def T(x=0,y=0,z=0): return M.Translation((x,y,z))
def R(a,ax): return M.Rotation(a,4,ax)
def Sc(x,y=None,z=None):
    y=x if y is None else y; z=x if z is None else z
    return M.Diagonal((x or 1e-4,y or 1e-4,z or 1e-4,1))
def reg(o,g,m=None):
    if m and o.data and hasattr(o.data,'materials'):
        o.data.materials.clear(); o.data.materials.append(m)
    G.setdefault(g,[]).append(o); return o
def put(o,m): o.matrix_world=m
def smooth(o):
    if o.type=='MESH': o.data.shade_smooth()
    return o
def bevel(o,w,n=4):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=n; b.limit_method='NONE' if False else 'ANGLE'; smooth(o); return o
def box(g,m,x,y,z,loc=(0,0,0),bv=.05,n=4,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1); o=C.object; o.data.transform(Sc(x,y,z)); 
    if bv: bevel(o,bv,n)
    o.location=loc; o.rotation_euler=rot; return reg(o,g,m)
def sph(g,m,r=1,loc=(0,0,0),seg=32,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r); o=C.object; o.data.transform(Sc(*sc)); o.location=loc; return reg(smooth(o),g,m)
def cyl(g,m,r,h,loc=(0,0,0),bv=.04,v=48,rot=(0,0,0),r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=h)
    o=C.object
    if bv: bevel(o,bv,3)
    else: smooth(o)
    o.location=loc; o.rotation_euler=rot; return reg(o,g,m)
def torus(g,m,R_,r,loc=(0,0,0),rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,major_segments=64,minor_segments=16); o=C.object
    o.location=loc; o.rotation_euler=rot; return reg(smooth(o),g,m)
def plane(g,m,x,y,loc,rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1); o=C.object; o.data.transform(Sc(x,y,1)); o.location=loc; o.rotation_euler=rot; return reg(o,g,m)
def curve(g,m,polys,r,cyclic=False,typ='POLY'):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2
    for p in polys:
        s=c.splines.new(typ); s.points.add(len(p)-1)
        for q,a in zip(s.points,p): q.co=(*a,1)
        s.use_cyclic_u=cyclic
        if typ=='NURBS': s.order_u=4; s.use_endpoint_u=True
    o=bpy.data.objects.new('c',c); S.collection.objects.link(o); return reg(o,g,m)
def text(g,m,s,size,loc=(0,0,0),rot=(pi/2,0,0),ext=.02,font=None):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x='CENTER'; c.align_y='CENTER'
    if font: c.font=font
    o=bpy.data.objects.new('t',c); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return reg(o,g,m)

# ---------- materiais ----------
class Mat:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name)
        try: s.m.use_nodes=True
        except Exception: pass
        s.t=s.m.node_tree; s.n=s.t.nodes
        s.b=next((n for n in s.n if n.type=='BSDF_PRINCIPLED'),None) or s.n.new('ShaderNodeBsdfPrincipled')
        s.o=next((n for n in s.n if n.type=='OUTPUT_MATERIAL'),None) or s.n.new('ShaderNodeOutputMaterial')
        s.t.links.new(s.b.outputs[0],s.o.inputs[0])
    def L(s,a,b): s.t.links.new(a,b)
    def N(s,t,**k):
        n=s.n.new('ShaderNode'+t)
        for a,v in k.items():
            if a.startswith('_'): setattr(n,a[1:],v)
            else: n.inputs[a.replace('__',' ')].default_value=v
        return n
    def co(s,which='Object',scale=(1,1,1)):
        c=s.N('TexCoord'); mp=s.N('Mapping'); mp.inputs['Scale'].default_value=scale; s.L(c.outputs[which],mp.inputs[0]); return mp.outputs[0]
    def ramp(s,f,stops):
        r=s.N('ValToRGB'); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1)
        s.L(f,r.inputs[0]); return r.outputs[0]
    def bump(s,h,st,dist=.05,prev=None):
        b=s.N('Bump',Strength=st,Distance=dist); s.L(h,b.inputs['Height'])
        if prev: s.L(prev,b.inputs['Normal'])
        s.L(b.outputs[0],s.b.inputs['Normal']); return b.outputs[0]
    def set(s,**k):
        for a,v in k.items():
            a=a.replace('_',' ')
            s.b.inputs[a].default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and s.b.inputs[a].type=='RGBA' else v
        return s
    def noise(s,co,scale,det=4,rough=.55,dist=0):
        n=s.N('TexNoise',Scale=scale,Detail=det,Roughness=rough,Distortion=dist); s.L(co,n.inputs['Vector']); return n.outputs[0]
def simple(name,col,rough=.5,bump=0,bs=20,var=.15,**k):
    a=Mat(name); c=a.co(); n=a.noise(c,bs)
    lo=tuple(x*(1-var) for x in col); hi=tuple(min(1,x*(1+var)) for x in col)
    a.L(a.ramp(n,[(.3,lo),(.7,hi)]),a.b.inputs['Base Color']); a.set(Roughness=rough,**k)
    if bump: a.bump(a.noise(c,bs*3),bump,.03)
    return a.m
def fur(name,c1,c2):
    a=Mat(name); a.L(a.ramp(a.noise(a.co(),5,3),[(.35,c1),(.65,c2)]),a.b.inputs['Base Color']); a.set(Roughness=.65,Sheen_Weight=.3); return a.m
def emis(name,col,st):
    a=Mat(name); a.set(Base_Color=(0,0,0),Emission_Color=col,Emission_Strength=st,Roughness=.4); return a.m
def wood(name,c1,c2,planks=True,sc=1):
    a=Mat(name); c=a.co('Object',(1*sc,.12*sc,1*sc)); 
    n=a.noise(c,2.2,6,.6,1.2); f=a.noise(a.co('Object',(9*sc,.35*sc,9*sc)),3,5)
    mx=a.N('Mix',_data_type='FLOAT'); mx.inputs[0].default_value=.4; a.L(n,mx.inputs[2]); a.L(f,mx.inputs[3])
    col=a.ramp(mx.outputs[0],[(.32,c1),(.5,tuple((x+y)/2 for x,y in zip(c1,c2))),(.68,c2)])
    if planks:
        r=a.N('Mapping'); r.inputs['Rotation'].default_value=(0,0,pi/2); tc=a.N('TexCoord'); a.L(tc.outputs['Object'],r.inputs[0])
        b=a.N('TexBrick',Scale=.5,Mortar__Size=.012) if False else a.N('TexBrick'); 
        b.inputs['Scale'].default_value=.42; b.inputs['Mortar Size'].default_value=.008; b.inputs['Brick Width'].default_value=5; b.inputs['Row Height'].default_value=1
        b.inputs['Color1'].default_value=(.62,.62,.62,1); b.inputs['Color2'].default_value=(1.05,1.05,1.05,1); b.inputs['Mortar'].default_value=(.08,.06,.05,1)
        a.L(r.outputs[0],b.inputs[0]); mm=a.N('Mix',_data_type='RGBA',_blend_type='MULTIPLY'); mm.inputs[0].default_value=1
        a.L(col,mm.inputs[6]); a.L(b.outputs[0],mm.inputs[7]); col=mm.outputs[2]
        p=a.bump(b.outputs[1],-.6,.04); a.bump(f,.15,.02,p)
    else: a.bump(f,.25,.03)
    a.L(col,a.b.inputs['Base Color']); a.L(a.ramp(f,[(.3,(.28,)*3),(.7,(.5,)*3)]),a.b.inputs['Roughness']); return a.m
def fabric(name,c1,c2,sc=14):
    a=Mat(name); w=[]
    for d in ('X','Z','Y'):
        x=a.N('TexWave',_bands_direction=d,Scale=sc,Distortion=.6); a.L(a.co(),x.inputs[0]); w.append(x.outputs[1])
    m1=a.N('Math',_operation='MULTIPLY'); a.L(w[0],m1.inputs[0]); a.L(w[1],m1.inputs[1])
    m2=a.N('Math',_operation='ADD'); a.L(m1.outputs[0],m2.inputs[0]); a.L(w[2],m2.inputs[1])
    a.L(a.ramp(a.noise(a.co(),6,6),[(.3,c1),(.7,c2)]),a.b.inputs['Base Color']); a.bump(m2.outputs[0],.5,.04); a.set(Roughness=.95,Sheen_Weight=.4); return a.m
def plastic(name,c,rough=.22,grime=.5):
    a=Mat(name); co=a.co(); n=a.noise(co,3,8,.65); s=a.noise(a.co('Object',(1,14,14)),5,3)
    dk=tuple(x*(1-grime)+.05*grime for x in c); a.L(a.ramp(n,[(.28,dk),(.5,c)]),a.b.inputs['Base Color'])
    a.L(a.ramp(s,[(.35,(rough+.3,)*3),(.55,(rough,)*3)]),a.b.inputs['Roughness']); a.bump(n,.05,.03); a.set(Coat_Weight=.35,Coat_Roughness=.12); return a.m
def eye_mat(name,iris,p=.955,q=.80):
    a=Mat(name); c=a.N('TexCoord'); n=a.N('VectorMath',_operation='NORMALIZE'); a.L(c.outputs['Object'],n.inputs[0])
    d=a.N('VectorMath',_operation='DOT_PRODUCT'); d.inputs[1].default_value=(0,-1,0); a.L(n.outputs[0],d.inputs[0])
    a.L(a.ramp(d.outputs['Value'],[(q-.012,(.9,.88,.84)),(q,tuple(x*.25 for x in iris)),(q+.05,iris),(p-.012,tuple(min(1,x*1.5) for x in iris)),(p,(.005,)*3)]),a.b.inputs['Base Color'])
    a.set(Roughness=.08,Coat_Weight=1.,Coat_Roughness=.03); return a.m
def glass(name,col,fac):
    a=Mat(name); t=a.N('BsdfTransparent'); t.inputs[0].default_value=(*col,1); mx=a.N('MixShader'); mx.inputs[0].default_value=fac
    a.L(t.outputs[0],mx.inputs[1]); a.L(a.b.outputs[0],mx.inputs[2]); a.L(mx.outputs[0],a.o.inputs[0]); a.set(Base_Color=(.5,.45,.4),Roughness=.12); return a.m
def hair(o,n,l,mat,rad_=.012,brown=.03,seed=1,mask=None,kids=0):
    o.data.materials.append(mat) if mat.name not in [m.name for m in o.data.materials] else None
    md=o.modifiers.new('h','PARTICLE_SYSTEM'); ps=md.particle_system; p=ps.settings
    p.type='HAIR'; p.count=n; p.hair_length=l; p.brownian_factor=brown; p.hair_step=3; p.render_step=2; p.root_radius=rad_*100 if False else 1.; p.tip_radius=.15; p.radius_scale=rad_
    p.material=len(o.data.materials); ps.seed=seed
    if mask:
        vg=o.vertex_groups.new(name='d')
        for v in o.data.vertices: vg.add([v.index],0. if mask(v.co) else 1.,'REPLACE')
        ps.vertex_group_density='d'
    return ps

Mt={}
Mt['fur']=fur('fur',(.13,.045,.22),(.27,.10,.42)); Mt['leg']=fur('leg',(.10,.035,.17),(.2,.08,.32)); Mt['band']=fur('band',(.85,.28,.03),(1,.48,.08))
Mt['eye']=eye_mat('eye',(.95,.42,.03)); Mt['eyeF']=eye_mat('eyeF',(.12,.35,.6),.93,.72)
Mt['dark']=simple('dark',(.03,.004,.008),.5); Mt['fang']=simple('fang',(.95,.9,.78),.25); Mt['pink']=fabric('pink',(.85,.06,.2),(1,.14,.32),30)
Mt['band2']=fabric('band2',(.6,.01,.01),(.85,.03,.02),30); Mt['red']=plastic('red',(.62,.018,.015)); Mt['black']=plastic('black',(.025,.025,.03),.35); Mt['grey']=plastic('grey',(.33,.34,.36),.35); Mt['rub']=simple('rub',(.02,.02,.022),.8,.3,30)
Mt['wood']=wood('wood',(.17,.065,.025),(.48,.235,.10)); Mt['wood2']=wood('wood2',(.10,.035,.015),(.26,.11,.045),False)
Mt['sofa']=fabric('sofa',(.025,.16,.17),(.05,.27,.27)); Mt['sofad']=fabric('sofad',(.05,.045,.05),(.09,.075,.08),8); Mt['rug']=fabric('rug',(.55,.32,.14),(.8,.58,.32),9)
Mt['base']=simple('base',(.8,.76,.68),.45,.05,8,.06); Mt['silk']=simple('silk',(.9,.92,1),.3,Emission_Color=(.8,.88,1,1),Emission_Strength=.25)
Mt['dust']=fur('dust',(.2,.18,.165),(.42,.385,.35)); Mt['dustl']=fur('dustl',(.55,.52,.48),(.8,.77,.72))
Mt['bisc']=simple('bisc',(.62,.33,.11),.85,.6,9,.3); Mt['coin']=simple('coin',(.8,.5,.13),.3,.2,14,.2,Metallic=1.); Mt['lego']=plastic('lego',(.9,.55,.02),.25,.2)
Mt['paper']=simple('paper',(.82,.76,.62),.9,.2,5,.12); Mt['cork']=simple('cork',(.45,.25,.11),.95,.8,25,.35); Mt['string']=simple('string',(.8,.02,.02),.8)
Mt['bulb']=emis('bulb',(1,.55,.18),14); Mt['white']=emis('white',(1,1,1),3); Mt['glass']=glass('glass',(.8,.76,.7),.16); Mt['chin']=simple('chin',(.05,.16,.6),.7,.6,30,.1); Mt['chin2']=simple('chin2',(.92,.92,.88),.7,.5,30,.05)
Mt['led']=emis('led',(.1,.8,1),6); Mt['moon']=emis('moon',(.3,.45,1),1.5)
def wallpaper():
    a=Mat('wall'); c=a.co('Object'); v=a.N('TexVoronoi',Scale=.9,Randomness=.0); a.L(c,v.inputs[0])
    w=a.N('TexWave',_bands_direction='X',Scale=.32,Distortion=0.); a.L(c,w.inputs[0])
    r=a.ramp(v.outputs[0],[(.20,(.78,.50,.23)),(.24,(.20,.33,.29)),(.36,(.20,.33,.29)),(.38,(.42,.48,.36)),(.41,(.20,.33,.29))])
    mm=a.N('Mix',_data_type='RGBA',_blend_type='MULTIPLY'); mm.inputs[0].default_value=.55; a.L(r,mm.inputs[6]); a.L(a.ramp(w.outputs[1],[(.45,(.6,.6,.6)),(.55,(1,1,1))]),mm.inputs[7])
    a.L(mm.outputs[2],a.b.inputs['Base Color']); a.bump(a.noise(c,14,8),.25,.03); a.set(Roughness=.8); return a.m
Mt['wall']=wallpaper()
def sockmat():
    a=Mat('sock'); c=a.N('TexCoord'); w=a.N('TexWave',_bands_direction='X',Scale=2.2); a.L(c.outputs['UV'],w.inputs[0])
    a.L(a.ramp(w.outputs[1],[(.48,(.85,.82,.74)),(.52,(.75,.05,.06))]),a.b.inputs['Base Color']); k=a.N('TexWave',_bands_direction='Y',Scale=14.); a.L(c.outputs['UV'],k.inputs[0]); a.bump(k.outputs[1],.6,.04); a.set(Roughness=.95,Sheen_Weight=.4); return a.m
Mt['sock']=sockmat()

# ---------- segmento entre dois pontos ----------
def seg(o,a,b,r=1):
    a=V(a); b=V(b); d=b-a; L=max(d.length,1e-4); q=d.to_track_quat('Z','Y').to_matrix().to_4x4()
    o.matrix_world=T(*a)@q@Sc(r,r,L)
def ucyl(g,m,r1,r2,v=14):
    o=cyl(g,m,r1,1,bv=0,v=v,r2=r2); o.data.transform(T(0,0,.5)); return o

# ---------- fisica simples: molas com inercia ----------
FPS=30
def hum(t,k=0): return (sin(t*1.13+k*2.1)+.6*sin(t*1.97+k*4.7+1)+.35*sin(t*3.1+k*1.3+2))/1.95
class Mola:
    """segue um alvo com aceleracao e leve ultrapassagem, como um corpo com peso"""
    def __init__(s): s.x={};s.v={}
    def reset(s): s.x.clear(); s.v.clear()
    def __call__(s,k,alvo,w=14.,z=.8):
        if isinstance(alvo,(tuple,list,V)): return tuple(s((k,i),a,w,z) for i,a in enumerate(alvo))
        if k not in s.x or abs(alvo-s.x[k])>7: s.x[k]=float(alvo); s.v[k]=0.; return s.x[k]
        n=4; h=1/FPS/n
        for _ in range(n):
            s.v[k]+=h*(w*w*(alvo-s.x[k])-2*z*w*s.v[k]); s.x[k]+=h*s.v[k]
        return s.x[k]

# ---------- CLOTILDE ----------
class Spider:
    def __init__(s,g='aranha'):
        s.g=g; s.m=Mola(); s.ft={}; s.vw=.5
        def mk(p):
            e=any((V((sx*.27,-.50,.12))-p).length<.30 for sx in(-1,1)); return e or (abs(p.x)<.25 and -.50<p.z<-.08 and p.y<-.25)
        s.head=sph(g,Mt['fur'],.62,seg=40); hair(s.head,5200,.13,Mt['fur'],.011,.03,1,mk)
        s.abd=sph(g,Mt['fur'],.8,seg=40,sc=(1,1.12,.95)); hair(s.abd,6500,.16,Mt['fur'],.012,.035,2)
        s.spots=[sph(g,Mt['band'],.17,seg=16,sc=(1,1,.5)) for _ in range(3)]
        for i,o in enumerate(s.spots): hair(o,350,.13,Mt['band'],.011,.03,i)
        s.eyes=[sph(g,Mt['eye'],.3,seg=40) for _ in(0,1)]
        s.mini=[sph(g,Mt['dark'],.075,seg=16) for _ in range(4)]
        s.glint=[sph(g,Mt['white'],.036,seg=12) for _ in(0,1)]
        s.lids=[];s.low=[]
        for k in(0,1):
            for up,l in((1,s.lids),(-1,s.low)):
                o=sph(g,Mt['fur'],.32,seg=32); import bmesh
                bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z*up<-.001],context='VERTS'); bm.to_mesh(o.data); bm.free(); l.append(o)
        s.brows=[]
        for k in(0,1):
            o=sph(g,Mt['band'],.05,seg=16,sc=(3.4,1,1)); hair(o,320,.07,Mt['band'],.010,.02,k); s.brows.append(o)
        s.mouth=sph(g,Mt['dark'],1,seg=24); s.tong=sph(g,Mt['pink'],1,seg=16)
        s.fangs=[cyl(g,Mt['fang'],.055,.17,bv=0,v=16,r2=.008) for _ in(0,1)]
        s.legs=[]
        for i in range(8):
            a=ucyl(g,Mt['leg'],.085,.075); b=ucyl(g,Mt['leg'],.075,.045); k=sph(g,Mt['band'],.115,seg=16); f=sph(g,Mt['band'],.085,seg=16)
            hair(a,170,.09,Mt['leg'],.009,.02,i); hair(b,210,.08,Mt['leg'],.009,.02,i+9); hair(k,130,.07,Mt['band'],.009,.02,i); s.legs.append((a,b,k,f))
        s.bow=[]
        for k in(-1,1):
            o=cyl('laco',Mt['pink'],.2,.26,bv=.02,v=20,r2=.05); o.data.transform(Sc(1,.55,1)); o.data.transform(T(0,0,-.15)); o.data.transform(R(-k*pi/2,'Y')); s.bow.append(o)
        s.bow.append(sph('laco',Mt['pink'],.085,seg=16))
        s.ban=[torus('bandana',Mt['band2'],.60,.085)]
        s.ban[0].data.transform(Sc(1,1,1.5))
        for k in(0,1):
            o=box('bandana',Mt['band2'],.17,.03,.6,bv=.012); o.data.transform(T(0,0,-.3)); s.ban.append(o)
    def pose(s,p=(0,0,0),yaw=0,pitch=0,roll=0,h=.95,walk=None,look=(0,0),lid=0.,lidt=0.,low=0.,brow=0.,browt=0.,mouth=0.,smile=0,feet=None,sc=1.,squash=0.,headt=0.,t=0.,reach=1.45,root=None,flail=0.,bowroot=True,plant=True):
        q=s.m; p=q('p',p,20,.9); yaw=q('yaw',yaw,11,.78); pitch=q('pitch',pitch,12,.75); roll=q('roll',roll,14,.8); look=q('look',look,24,.85); lid=q('lid',lid,48,1); lidt=q('lidt',lidt,16,.8); low=q('low',low,18,.9)
        brow=q('brow',brow,15,.6); browt=q('browt',browt,15,.65); mouth=max(0,q('mouth',mouth,46,.9)); smile=q('smile',smile,12,.9); squash=q('squash',squash,17,.45); headt=q('headt',headt,10,.7); sc=q('sc',sc,40,1); flail=max(0,q('flail',flail,14,1))
        fala=q('fala',mouth,9,.8); lyaw=q('lyaw',yaw,8,.32); lp=q('lp',p,9,.35)
        root=root if root is not None else T(*p)@R(yaw,'Z')@R(pitch,'X')@R(roll,'Y')@Sc(sc)
        br=.022*sin(t*2.6); iv=(root.to_3x3().inverted()@(V(lp)-V(p))); iv=V([max(-.35,min(.35,c)) for c in iv]); idle=0. if flail>.3 else 1.
        B=root@T(.055*hum(t,1)*idle-iv.x*.25,.04*hum(t,2)*idle-iv.y*.2,h+br+.035*fala*sin(t*9)-.05*fala)@R(.035*hum(t,3)*idle-iv.y*.35,'X')@R(.04*hum(t,4)*idle+iv.x*.35,'Y')@Sc(1+squash*.5,1+squash*.5,1-squash)
        H=B@R(.07*hum(t*1.2,5)*idle+.10*fala*sin(t*4.1),'Z')@R(.05*fala*sin(t*6.3+1),'X')@R(headt+.05*fala*sin(t*3.3),'Y'); s.H=H; s.B=B
        put(s.head,H); dy=max(-.6,min(.6,lyaw-yaw)); A=B@R(dy*.7,'Z')@T(iv.x*.5,.98+iv.y*.3,.28+iv.z*.5+.02*sin(t*2.6-.9))@R(-.35+br+iv.z*.5,'X'); put(s.abd,A)
        for o,(y,z,w) in zip(s.spots,((-.25,.71,1.),(.16,.76,1.25),(.55,.62,.9))): put(o,A@T(0,y,z-.02)@R(-y*1.1,'X')@Sc(w))
        m0=min(1,mouth)
        for k,sx in enumerate((-1,1)):
            E=H@T(sx*.27,-.44,.12); put(s.eyes[k],E@R(look[0],'Z')@R(-look[1],'X')); put(s.glint[k],E@T(.10+look[0]*.05,-.275,.12)@Sc(1))
            a=-.92+lid*1.78; put(s.lids[k],E@R(-sx*lidt*1.25,'Y')@R(a,'X')); put(s.low[k],E@R(-(-.95+low*1.5),'X'))
            put(s.brows[k],H@T(sx*.28,-.62,.50+brow*.13)@R(-sx*browt,'Y'))
            put(s.fangs[k],H@T(sx*.10,-.665,-.285+m0*.06)@R(pi,'X')@Sc(.62))
        for k,(x,z) in enumerate(((-.42,.44),(.42,.44),(-.13,.53),(.13,.53))): put(s.mini[k],H@T(x*.75,-.33,z*.93+.02))
        m=min(1,mouth); put(s.mouth,H@T(0,-.585,-.275-m*.05)@R(.35,'X')@Sc((.165+.04*smile-.02*m)*(1+(s.vw-.5)*.55*min(1,m*3)),.075,.024+.15*m*(1.12-.35*s.vw))); put(s.tong,H@T(0,-.60,-.335-m*.10)@R(.35,'X')@Sc(.085,.065,.055*m))
        for i in range(8):
            sx=-1 if i<4 else 1; j=i%4; an=rad((42,74,110,148)[j]); ah=rad((78,96,118,150)[j])
            hip=B@V((sx*sin(ah)*.46,-cos(ah)*.42+.10,-.20)); r=reach*(1,.98,1.0,1.12)[j]; f=V((sx*sin(an)*r,-cos(an)*r+.2,.07))
            if walk is not None:
                ph=walk*2*pi+(pi if (j+(sx>0))%2 else 0); f.y+=-.32*cos(ph); f.z+=.35*max(0,sin(ph))
            if flail: ph=t*10+i*1.9; f+=V((.45*sin(ph),.45*cos(ph*1.1),.5+.5*sin(ph*.9)))*flail
            F=root@f
            if plant and walk is None and flail<.03: F=s.passo(i,F,p,sc,(j+(sx>0))%2)
            else: s.ft.pop(i,None)
            ov=feet.get(i) if feet else None; w=q(('w',i),1. if ov is not None else 0.,13,.85)
            if ov is not None: s.lo=getattr(s,'lo',{}); s.lo[i]=q(('o',i),ov,17,.7)
            if w>.002 and i in getattr(s,'lo',{}): F=F.lerp(V(s.lo[i]),min(1.05,w))
            d=F-hip; L=1.05*2*sc; ln=min(d.length,L*.98); up=(root.to_3x3()@V((sx*sin(an)*.35,-cos(an)*.35,1))).normalized()
            dn=d.normalized() if d.length>1e-3 else V((0,0,-1)); up=(up-dn*up.dot(dn)); up=up.normalized() if up.length>1e-3 else V((0,0,1))
            r3=root.to_3x3().normalized(); ul=V(q(('up',i),tuple(r3.inverted()@up),13,.95)); alt=q(('alt',i),math.sqrt(max(.01,(L/2)**2-(ln/2)**2)),20,.95); up=r3@ul; up=up.normalized() if up.length>1e-3 else V((0,0,1))
            K=hip+d*.45+up*alt
            a,b,k,ft=s.legs[i]; seg(a,hip,K,sc); seg(b,K,F,sc); put(k,T(*K)@Sc(sc)); put(ft,T(*F)@Sc(sc))
        X=H@T(.36,-.18,.60)@R(.45+iv.x*.9+dy*.4,'Y')@R(iv.z*.8+iv.y*.6,'X')
        if bowroot:
            for o in s.bow: put(o,X)
        put(s.ban[0],H@T(0,.0,.36)@R(-.42,'X')@Sc(1.0,1.02,1.15))
        for k in(0,1): put(s.ban[1+k],H@T((-.5,-.56)[k],.25,.34)@R(.6+.25*sin(t*5+k*2),'X')@R((-.35,.35)[k],'Y'))

# passo: a pata fica plantada no chao e so levanta quando o corpo se afasta dela
def _passo(s,i,alvo,p,sc,grupo):
    st=s.ft.get(i)
    if st is None or (st['p']-alvo).length>2.2*sc: s.ft[i]=dict(p=alvo.copy(),a=None,u=1.); return alvo
    dur=.17
    if st['u']<1:
        st['u']=min(1,st['u']+1/FPS/dur); u=st['u']; e=u*u*(3-2*u); st['p']=st['a'].lerp(alvo,e); r=st['p'].copy(); r.z+=.30*sc*sin(pi*u); return r
    d=(st['p']-alvo).length; outro=any(q['u']<1 and (((k%4)+(k>3))%2)!=grupo for k,q in s.ft.items())
    if (d>.20*sc and not outro) or d>.62*sc: st['a']=st['p'].copy(); st['u']=0.
    st['p'].z+=(alvo.z-st['p'].z)*.5
    return st['p'].copy()
Spider.passo=_passo
# ---------- TURBO 3000 ----------
class Vac:
    def __init__(s,g='turbo'):
        s.m=Mola(); s.p=[]; s.c=[]; f=bpy.data.fonts.load(FONTE)
        def H(o): s.p.append((o,o.matrix_basis.copy())); return o
        def K(o): s.c.append((o,o.matrix_basis.copy())); return o
        H(box(g,Mt['red'],4.2,2.5,1.0,(0,0,.85),.38,6)); H(box(g,Mt['black'],4.35,2.65,.35,(0,0,.38),.12,4)); H(box(g,Mt['black'],3.7,.5,.55,(0,-1.18,.42),.1)); H(box(g,Mt['dark'],3.4,.4,.42,(0,-1.27,.40),.05))
        H(box(g,Mt['grey'],1.5,1.1,.25,(0,.35,1.42),.1)); 
        for x in(-1.95,1.95): H(cyl(g,Mt['rub'],.5,.35,(x,.85,.5),rot=(0,pi/2,0),bv=.08))
        s.brush=cyl(g,Mt['rub'],.13,3.3,bv=0)
        import bmesh
        bm=bmesh.new(); bm.from_mesh(s.brush.data)
        for i in range(90):
            z=-1.6+3.2*i/90
            for k in range(3):
                a=i*.28+k*2.09; q=bmesh.ops.create_cone(bm,segments=5,radius1=.03,radius2=.012,depth=.2,cap_ends=True)['verts']; bmesh.ops.transform(bm,matrix=T(0,0,z)@R(a,'Z')@T(.2,0,0)@R(pi/2,'Y'),verts=q)
        bm.to_mesh(s.brush.data); bm.free()
        s.eyes=[box(g,Mt['led'],.95,.12,.36,bv=.1) for _ in(0,1)]; s.lid=[box(g,Mt['black'],1.25,.16,.34,bv=.05) for _ in(0,1)]
        s.sock=[box(g,Mt['black'],1.2,.12,.56,bv=.12) for _ in(0,1)]
        K(cyl(g,Mt['grey'],.42,1.0,(0,0,.3))); K(cyl(g,Mt['black'],1.0,.35,(0,0,.95))); s.cup=K(cyl(g,Mt['glass'],.95,2.5,(0,0,2.35),bv=0)); K(cyl(g,Mt['grey'],.2,2.4,(0,0,2.35)))
        s.dust=sph(g,Mt['dust'],.7,seg=20,sc=(1.05,1.05,.6)); hair(s.dust,1500,.25,Mt['dust'],.012,.12,3)
        K(cyl(g,Mt['red'],1.05,1.5,(0,0,4.35),bv=.2)); K(cyl(g,Mt['black'],1.08,.16,(0,0,3.68),bv=.04)); K(cyl(g,Mt['grey'],.8,.3,(0,0,5.2),bv=.1))
        K(cyl(g,Mt['grey'],.17,3.2,(0,.35,6.6))); K(torus(g,Mt['black'],.55,.17,(0,.35,8.5),(0,pi/2,0)))
        K(text(g,Mt['base'],'TURBO',.52,(0,-1.09,4.55),font=f)); K(text(g,Mt['base'],'3000',.36,(0,-1.09,4.12),font=f))
        pts=[(0.95*cos(a)*.0+.0,1.05+.12*0,.9+3.6*u) for u,a in((i/12,i) for i in range(13))]
        K(curve(g,Mt['rub'],[[(.35*sin(u*3.1),1.15+.25*sin(u*3.1),.6+3.6*u) for u in[i/14 for i in range(15)]]],.2,typ='NURBS'))
        s.bars=[box(g,Mt['led'],.09,.06,1,bv=.0) for _ in range(9)]
    def led(s,col,st):
        b=Mt['led'].node_tree.nodes; p=next(n for n in b if n.type=='BSDF_PRINCIPLED'); p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=st*(.17 if col[0]>.8 else .27)
    def pose(s,p=(0,0,0),yaw=0,lean=.28,on=0.,t=0.,ang=.3,open=1.,talk=0.,sc=1.,tilt=0.,dust=.6,fill=1.,look=0.):
        q=s.m; p=q('p',p,14,.85); yaw=q('yaw',yaw,16,.6); lean=q('lean',lean,9,.45); on=max(0,q('on',on,8,1)); ang=q('ang',ang,13,.6); open=max(0,q('open',open,20,.8)); talk=max(0,q('talk',talk,38,1)); tilt=q('tilt',tilt,14,.6); fill=max(0,q('fill',fill,6,.6)); look=q('look',look,14,.8); s.sp=getattr(s,'sp',0.)+on*17/FPS; lean+=.018*hum(t,2)
        j=.010*on; B=T(p[0]+j*sin(t*31),p[1],p[2]+j*abs(sin(t*27)))@R(yaw,'Z')@R(tilt,'X')@Sc(sc); s.B=B
        for o,m in s.p: put(o,B@m)
        put(s.brush,B@T(0,-1.28,.40)@R(pi/2,'Y')@R(-s.sp,'Z'))
        for k,sx in enumerate((-1,1)):
            E=B@T(sx*1.0,-1.24,1.0)@R(-.05,'X'); put(s.sock[k],E); put(s.eyes[k],E@T(look*.1,-.05,0)@Sc(1,1,max(.06,open))); put(s.lid[k],E@T(sx*.05,-.09,.27-.10*max(0,ang))@R(-sx*ang,'Y'))
        K=B@T(0,.4,1.35)@R(-lean,'X')@R(.007*on*sin(t*29)+.01*hum(t,1),'Y'); s.K=K
        for o,m in s.c: put(o,K@m)
        put(s.dust,K@T(0,0,1.45+.35*fill)@R(s.sp*.5,'Z')@Sc(1,1,.6+fill))
        for i,o in enumerate(s.bars): put(o,K@T((i-4)*.14,-1.085,3.95-.12)@Sc(1,1,.03+talk*.34*(.45+.55*abs(sin(t*21+i*1.7)))))

# ---------- FELPUDO ----------
class Fel:
    def __init__(s,g='felpudo'):
        mk=lambda p:any((V((sx*.17,-.45,.1))-p).length<.17 for sx in(-1,1)) or (abs(p.x)<.17 and p.y<-.2 and -.42<p.z<-.12)
        s.mo=Mola(); s.b=sph(g,Mt['dust'],.5,seg=32); hair(s.b,5200,.36,Mt['dust'],.011,.16,5,mk)
        s.e=[sph(g,Mt['eyeF'],.17,seg=28) for _ in(0,1)]; s.gl=[sph(g,Mt['white'],.022,seg=10) for _ in(0,1)]
        s.br=[sph(g,Mt['dustl'],.05,seg=12,sc=(2.4,1,1)) for _ in(0,1)]; s.mu=[sph(g,Mt['dustl'],.07,seg=12,sc=(2.2,.9,.8)) for _ in(0,1)]
        for i,o in enumerate(s.br+s.mu): hair(o,260,.15,Mt['dustl'],.010,.05,i)
        s.m=sph(g,Mt['dark'],1,seg=16); s.ln=sph(g,Mt['lego'],.06,seg=10,sc=(1,.5,1))
    def pose(s,p=(0,0,0),yaw=0,mouth=0.,look=(0,0),brow=0.,t=0.,sc=1.,roll=0.,pitch=0.,squash=0.):
        q=s.mo; p=q('p',p,20,.85); yaw=q('yaw',yaw,11,.7); mouth=max(0,q('mouth',mouth,42,.9)); look=q('look',look,22,.85); brow=q('brow',brow,13,.6); sc=q('sc',sc,40,1); roll=q('roll',roll,10,.6)+.03*hum(t,3); pitch=q('pitch',pitch,22,1)+.03*hum(t,4); lz=q('lz',p[2],13,.3); fa=q('fala',mouth,9,.7); squash=q('squash',squash,15,.4)+max(-.25,min(.25,(p[2]-lz)*-.5))+.05*fa*sin(t*8)
        B=T(*p)@R(yaw,'Z')@R(roll,'Y')@R(pitch,'X')@Sc(sc)@T(0,0,.55)@Sc(1+squash*.5,1+squash*.5,1-squash+.02*sin(t*4)); s.B=B; put(s.b,B)
        for k,sx in enumerate((-1,1)):
            E=B@T(sx*.17,-.46,.1); put(s.e[k],E@R(look[0],'Z')@R(-look[1],'X')); put(s.gl[k],E@T(.05,-.16,.07)); put(s.br[k],B@T(sx*.19,-.62,.33+brow*.08)@R(sx*(.12+brow*.25),'Y')); put(s.mu[k],B@T(sx*.14,-.62,-.07+mouth*.02)@R(sx*.35,'Y'))
        put(s.m,B@T(0,-.64,-.27-.03*mouth)@Sc(.13,.10,.022+.12*mouth)); put(s.ln,B@T(.36,-.1,-.5))

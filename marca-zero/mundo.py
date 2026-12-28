"""MARCA ZERO - biblioteca 3D procedural (Blender/bpy): materiais, personagem, criatura, cenarios."""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Matrix, Vector, noise
pi=math.pi; V=Vector
def Rx(a):return Matrix.Rotation(a,4,'X')
def Ry(a):return Matrix.Rotation(a,4,'Y')
def Rz(a):return Matrix.Rotation(a,4,'Z')
def T(x,y=0,z=0):return Matrix.Translation(V((x,y,z)) if not hasattr(x,'__len__') else V(x))
def S(x,y=None,z=None):return Matrix.Diagonal((x,x if y is None else y,x if z is None else z,1))
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def smooth(x,a=0.,b=1.):
    x=clamp((x-a)/(b-a));return x*x*(3-2*x)
def lerp(a,b,t):return a+(b-a)*t

# ---------------------------------------------------------------- materiais
FOG=dict(cor=(.80,.42,.24),dist=230.,on=True)
MATS={}
OIT=3
class N:
    """atalho para montar nos"""
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear();s.l=s.t.links
    def n(s,tp,**k):
        x=s.t.nodes.new('ShaderNode'+tp)
        for a,b in k.items():
            if a.startswith('_'):x.inputs[a[1:].replace('_',' ')].default_value=b
            else:setattr(x,a,b)
        return x
    def k(s,a,b):s.l.new(a,b)
    def math(s,op,a,b=None,c=False):
        x=s.n('Math',operation=op,use_clamp=c)
        for i,v in enumerate((a,b)):
            if v is None:continue
            if hasattr(v,'links'):s.k(v,x.inputs[i])
            else:x.inputs[i].default_value=v
        return x.outputs[0]
    def noise(s,scale,detail=4,co=None,rough=.55,dist=0):
        x=s.n('TexNoise',_Scale=scale,_Detail=min(detail,OIT),_Roughness=rough,_Distortion=dist)
        s.k(co or s.co(),x.inputs['Vector']);return x.outputs[0]
    def co(s,kind='Object'):
        if not hasattr(s,'_co'):s._co=s.n('TexCoord')
        return s._co.outputs[kind]
    def ramp(s,f,*stops):
        x=s.n('ValToRGB');e=x.color_ramp.elements
        while len(e)<len(stops):e.new(.5)
        for a,(p,c) in zip(e,stops):a.position=p;a.color=(*c,1) if len(c)==3 else c
        s.k(f,x.inputs[0]);return x.outputs[0]
    def bump(s,h,st=.3,d=.01,nrm=None):
        x=s.n('Bump',_Strength=st,_Distance=d);s.k(h,x.inputs['Height'])
        if nrm:s.k(nrm,x.inputs['Normal'])
        return x.outputs[0]
    def out(s,sh,fog=False):
        o=s.n('OutputMaterial')
        if fog and FOG['on']:
            cd=s.n('CameraData');lp=s.n('LightPath')
            f=s.math('SUBTRACT',1.,s.math('EXPONENT',s.math('MULTIPLY',cd.outputs['View Distance'],-1./FOG['dist'])))
            f=s.math('MULTIPLY',f,lp.outputs['Is Camera Ray'])
            e=s.n('Emission',_Color=(*FOG['cor'],1),_Strength=1.);mx=s.n('MixShader')
            s.k(f,mx.inputs[0]);s.k(sh,mx.inputs[1]);s.k(e.outputs[0],mx.inputs[2]);sh=mx.outputs[0]
        s.k(sh,o.inputs['Surface']);return s.m
def bsdf(n,cor,rough=.6,metal=0.,nrm=None,emis=None,es=0):
    b=n.n('BsdfPrincipled')
    for nome,v in (('Base Color',cor),('Roughness',rough),('Metallic',metal),('Normal',nrm)):
        if v is None:continue
        if hasattr(v,'links'):n.k(v,b.inputs[nome])
        else:b.inputs[nome].default_value=(*v,1) if hasattr(v,'__len__') else v
    if emis:b.inputs['Emission Color'].default_value=(*emis,1);b.inputs['Emission Strength'].default_value=es
    return b.outputs[0]

def M(nome):
    if nome in MATS:return MATS[nome]
    n=N(nome);f=False
    if nome in('tecido','tecido2','couro','lenco'):
        c1,c2={'tecido':((.018,.045,.055),(.05,.10,.11)),'tecido2':((.05,.045,.04),(.12,.10,.08)),
               'couro':((.05,.022,.010),(.16,.075,.035)),'lenco':((.42,.055,.012),(.78,.16,.035))}[nome]
        a=n.noise(7,5);c=n.ramp(a,(.3,c1),(.72,c2))
        w1=n.n('TexWave',_Scale=210,_Distortion=1.5);n.k(n.co(),w1.inputs[0])
        g=n.math('ADD',n.math('MULTIPLY',w1.outputs[1],.22 if nome!='couro' else .05),n.math('MULTIPLY',n.noise(26,5),1.))
        sh=bsdf(n,c,.88 if nome!='couro' else .5,0,n.bump(g,.55,.012))
    elif nome in('ceramica','laranja','ceramica2'):
        base={'ceramica':(.62,.55,.43),'laranja':(.62,.13,.025),'ceramica2':(.40,.47,.47)}[nome]
        a=n.noise(5,7,rough=.68);sc=n.noise(16,8,rough=.75,dist=.8)
        c=n.ramp(a,(.32,tuple(x*.38 for x in base)),(.55,base))
        desg=n.ramp(sc,(.60,(0,0,0)),(.635,(1,1,1)))
        mx=n.n('Mix',data_type='RGBA');n.k(desg,mx.inputs[0]);n.k(c,mx.inputs[6]);mx.inputs[7].default_value=(.10,.09,.085,1)
        sh=bsdf(n,mx.outputs[2],n.ramp(a,(.3,(.62,)*3),(.7,(.34,)*3)),n.math('MULTIPLY',desg,.8),n.bump(n.math('SUBTRACT',a,desg),.25,.006))
    elif nome in('metal','cobre','escuro'):
        base={'metal':(.30,.30,.31),'cobre':(.72,.32,.12),'escuro':(.045,.05,.055)}[nome]
        a=n.noise(9,7,rough=.7);c=n.ramp(a,(.3,tuple(x*.3 for x in base)),(.65,base))
        sh=bsdf(n,c,n.ramp(a,(.3,(.6,)*3),(.7,(.25,)*3)),.9,n.bump(a,.2,.004))
    elif nome.startswith('luz_'):
        cor,st={'luz_ciano':((.02,.50,.80),2.6),'luz_verm':((1.,.02,.008),6),'luz_quente':((1.,.55,.2),8),'luz_branca':((.8,.95,1.),6),
                'luz_ambar':((1.,.25,.015),3.2)}[nome]
        e=n.n('Emission',_Color=(*cor,1),_Strength=st);sh=e.outputs[0]
    elif nome=='areia':
        f=True;g=n.n('NewGeometry');co=g.outputs['Position']
        w=n.n('TexWave',_Scale=1.15,_Distortion=3.6,_Detail=3);w.inputs['Detail Scale'].default_value=1.3;w.bands_direction='Y';n.k(co,w.inputs[0])
        a=n.noise(.09,5,co);fi=n.noise(35,3,co);gr=n.noise(1.7,5,co)
        c=n.ramp(n.math('ADD',n.math('MULTIPLY',a,.7),n.math('MULTIPLY',gr,.3)),(.32,(.33,.115,.045)),(.52,(.56,.235,.10)),(.7,(.74,.40,.20)))
        b=n.bump(fi,.35,.012,n.bump(n.math('ADD',w.outputs[1],n.math('MULTIPLY',gr,.8)),.55,.05))
        sh=bsdf(n,c,.95,0,b)
    elif nome in('osso','rocha'):
        f=True;co=n.co()
        a=n.noise(.55 if nome=='osso' else .7,8,co,.65);d=n.noise(3.5,8,co,.7,.6)
        c=n.ramp(a,*(((.3,(.24,.15,.09)),(.5,(.60,.47,.33)),(.72,(.82,.72,.57))) if nome=='osso' else ((.3,(.09,.035,.022)),(.55,(.27,.105,.06)),(.75,(.42,.19,.11)))))
        sh=bsdf(n,c,.85,0,n.bump(n.math('ADD',a,n.math('MULTIPLY',d,.6)),.9,.22))
    elif nome in('casco','casco_int'):
        f=nome=='casco';co=n.co()
        br=n.n('TexBrick',_Scale=.55 if f else 1.1,offset=.37,squash=1.4);br.inputs['Mortar Size'].default_value=.012;br.inputs['Color1'].default_value=(.75,.75,.75,1);br.inputs['Color2'].default_value=(.35,.35,.35,1);br.inputs['Mortar'].default_value=(0,0,0,1)
        n.k(co,br.inputs[0]);a=n.noise(.8,8,co,.7);d=n.noise(5,6,co,.7)
        c=n.ramp(a,*(((.35,(.13,.045,.02)),(.5,(.22,.17,.14)),(.68,(.42,.40,.36))) if f else ((.35,(.035,.03,.028)),(.55,(.09,.105,.11)),(.7,(.17,.19,.19)))))
        mx=n.n('Mix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=.65;n.k(c,mx.inputs[6]);n.k(br.outputs[0],mx.inputs[7])
        sh=bsdf(n,mx.outputs[2],n.ramp(d,(.3,(.75,)*3),(.7,(.35,)*3)),.55,n.bump(n.math('ADD',br.outputs[0],n.math('MULTIPLY',d,.3)),.6,.03))
    elif nome in('couraca','carne'):
        f=True;co=n.co();vo=n.n('TexVoronoi',_Scale=1.6 if nome=='couraca' else 3.);n.k(co,vo.inputs[0]);a=n.noise(1.1,6,co)
        c=n.ramp(a,*(((.3,(.018,.03,.045)),(.55,(.06,.10,.13)),(.75,(.30,.22,.15))) if nome=='couraca' else ((.3,(.25,.02,.03)),(.7,(.55,.08,.07)))))
        sh=bsdf(n,c,.42 if nome=='couraca' else .3,0,n.bump(n.math('ADD',vo.outputs[0],n.math('MULTIPLY',n.noise(6,6,co),.5)),.8,.14))
    elif nome=='garganta':sh=bsdf(n,(.05,.006,.008),.5)
    elif nome=='dente':sh=bsdf(n,(.75,.66,.5),.35)
    elif nome=='vidro':
        a=n.noise(3.2,7);fr=n.n('LayerWeight',_Blend=.35)
        tr=n.n('BsdfTransparent',_Color=(.75,.95,1.,1));gl=n.n('BsdfGlossy',_Color=(.75,.95,1.,1),_Roughness=.12);mx=n.n('MixShader')
        n.k(n.math('ADD',n.math('MULTIPLY',fr.outputs[1],.5),.05,True),mx.inputs[0]);n.k(tr.outputs[0],mx.inputs[1]);n.k(gl.outputs[0],mx.inputs[2]);sh=mx.outputs[0]
    elif nome=='gelo':
        # geada que some conforme o atributo "limpo" do objeto
        a=n.noise(3.0,8,rough=.7);oi=n.n('Attribute',attribute_type='OBJECT',attribute_name='limpo')
        f1=n.math('SUBTRACT',n.math('ADD',.95,n.math('MULTIPLY',a,.8)),n.math('MULTIPLY',oi.outputs['Fac'],2.),True)
        tr=n.n('BsdfTransparent');d=n.n('BsdfDiffuse',_Color=(.62,.82,.9,1));mx=n.n('MixShader')
        n.k(f1,mx.inputs[0]);n.k(tr.outputs[0],mx.inputs[1]);n.k(d.outputs[0],mx.inputs[2]);sh=mx.outputs[0]
    elif nome in('poeira','faisca_p','vapor'):
        cor={'poeira':(.80,.42,.22),'vapor':(.75,.92,1.),'faisca_p':(1,.6,.2)}[nome]
        co=n.co();gr=n.n('TexGradient',gradient_type='SPHERICAL');n.k(co,gr.inputs[0])
        oi=n.n('ObjectInfo');no=n.noise(1.6,4,n.co())
        al=n.math('MULTIPLY',n.math('MULTIPLY',n.math('POWER',gr.outputs[1],1.5),no),n.math('MULTIPLY',oi.outputs['Alpha'],1.5),True)
        tr=n.n('BsdfTransparent');d=n.n('BsdfDiffuse',_Color=(*cor,1));tl=n.n('BsdfTranslucent',_Color=(*cor,1));ad=n.n('MixShader');mx=n.n('MixShader')
        n.k(d.outputs[0],ad.inputs[1]);n.k(tl.outputs[0],ad.inputs[2]);n.k(al,mx.inputs[0]);n.k(tr.outputs[0],mx.inputs[1]);n.k(ad.outputs[0],mx.inputs[2]);sh=mx.outputs[0]
    elif nome.startswith('feixe'):
        cor={'feixe':(1.,.62,.32),'feixe_v':(1.,.05,.02),'feixe_c':(.15,.75,1.)}[nome]
        tr=n.n('BsdfTransparent');e=n.n('Emission',_Color=(*cor,1),_Strength=1.);ad=n.n('AddShader')
        sep=n.n('SeparateXYZ');n.k(n.co('Generated'),sep.inputs[0]);lw=n.n('LayerWeight',_Blend=.5)
        k=n.math('MULTIPLY',n.math('POWER',sep.outputs[2],1.4),n.math('POWER',n.math('SUBTRACT',1.,lw.outputs[1]),2.))
        oi=n.n('ObjectInfo');n.k(n.math('MULTIPLY',k,oi.outputs['Alpha']),e.inputs[1])
        n.k(tr.outputs[0],ad.inputs[0]);n.k(e.outputs[0],ad.inputs[1]);sh=ad.outputs[0]
    elif nome=='holo':
        co=n.n('NewGeometry');sep=n.n('SeparateXYZ');n.k(co.outputs['Position'],sep.inputs[0])
        li=n.math('ADD',.45,n.math('MULTIPLY',n.math('SINE',n.math('MULTIPLY',sep.outputs[2],620.)),.35))
        lw=n.n('LayerWeight',_Blend=.45);tr=n.n('BsdfTransparent',_Color=(.75,.75,.75,1));e=n.n('Emission',_Color=(.08,.7,1.,1));ad=n.n('AddShader')
        n.k(n.math('MULTIPLY',n.math('ADD',n.math('MULTIPLY',lw.outputs[1],2.6),.12),li),e.inputs[1]);n.k(tr.outputs[0],ad.inputs[0]);n.k(e.outputs[0],ad.inputs[1]);sh=ad.outputs[0]
    else:raise KeyError(nome)
    m=n.out(sh,f);MATS[nome]=m;return m

# ---------------------------------------------------------------- malhas
class B:
    """acumula primitivas com materiais numa malha so"""
    def __init__(s):s.bm=bmesh.new();s.mats=[]
    def mi(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def _fin(s,faces,m):
        i=s.mi(m)
        for f in faces:f.material_index=i;f.smooth=True
    def loft(s,rings,mat,M4=None,seg=32,sub=5,fold=0,ffreq=60,arc=None,p=2.,seed=0):
        """rings: (z,rx,ry,ox,oy)"""
        r=np.array([tuple(q)+(0,)*(5-len(q)) for q in rings],float);n=len(r);k=np.linspace(0,n-1,(n-1)*sub+1)
        out=np.empty((len(k),5))
        for j,u in enumerate(k):
            i=min(int(u),n-2);t=u-i;p0,p1,p2,p3=r[max(i-1,0)],r[i],r[i+1],r[min(i+2,n-1)]
            out[j]=.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)
        out[:,1:3]=np.maximum(out[:,1:3],.0005);M4=M4 or Matrix();rows=[];cl=arc is None
        a0,a1=(0,2*pi) if cl else arc;m=seg if cl else seg+1
        for z,rx,ry,ox,oy in out:
            row=[]
            for j in range(m):
                a=a0+(a1-a0)*j/seg;c,sn=math.cos(a),math.sin(a);f=1.
                if fold:f+=fold*math.sin(z*ffreq+2.2*math.sin(a*2+seed)+seed)*(.6+.4*math.sin(a+seed*2))
                e=2/p;x=math.copysign(abs(c)**e,c)*rx*f+ox;y=math.copysign(abs(sn)**e,sn)*ry*f+oy
                row.append(s.bm.verts.new(M4@V((x,y,z))))
            rows.append(row)
        fs=[]
        for a,b in zip(rows,rows[1:]):
            for j in range(m if cl else m-1):
                q=(j+1)%m;fs.append(s.bm.faces.new((a[j],a[q],b[q],b[j])))
        if cl:fs+=[s.bm.faces.new(rows[0][::-1]),s.bm.faces.new(rows[-1])]
        s._fin(fs,mat);return s
    def _op(s,vs,mat,M4,bev=0,seg=2):
        if bev:
            es=list({e for v in vs for e in v.link_edges})
            r=bmesh.ops.bevel(s.bm,geom=es,offset=bev,segments=seg,affect='EDGES',profile=.6,clamp_overlap=True);
            st=list(r['verts']);seen=set(st)
            while st:
                v=st.pop()
                for e in v.link_edges:
                    o=e.other_vert(v)
                    if o not in seen:seen.add(o);st.append(o)
            vs=list(seen)
        s._fin({f for v in vs for f in v.link_faces},mat);bmesh.ops.transform(s.bm,matrix=M4,verts=vs)
    def box(s,sz,M4,mat,bev=.01):
        r=bmesh.ops.create_cube(s.bm,size=1,matrix=S(*sz));s._op(r['verts'],mat,M4,min(bev,min(sz)*.45));return s
    def cyl(s,r1,r2,h,M4,mat,seg=24,bev=0):
        r=bmesh.ops.create_cone(s.bm,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=h);s._op(r['verts'],mat,M4,0);return s
    def sph(s,r,M4,mat,u=24,v=14):
        q=bmesh.ops.create_uvsphere(s.bm,u_segments=u,v_segments=v,radius=r);s._op(q['verts'],mat,M4);return s
    def torus(s,R,r,M4,mat,u=40,v=10,arc=2*pi):
        cl=arc>6.28;m=u if cl else u+1
        g=[[s.bm.verts.new(M4@V(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b)))) for b in [2*pi*j/v for j in range(v)]] for a in [arc*i/u for i in range(m)]]
        fs=[]
        for i in range(u):
            A,C=g[i],g[(i+1)%m]
            for j in range(v):q=(j+1)%v;fs.append(s.bm.faces.new((A[j],C[j],C[q],A[q])))
        s._fin(fs,mat);return s
    def tube(s,pts,rad,mat,seg=10):
        pts=[V(p) for p in pts];rows=[];up=V((0,0,1.))
        for i,p in enumerate(pts):
            d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
            a=d.cross(up if abs(d.z)<.95 else V((1,0,0))).normalized();b=d.cross(a);r=rad(i/(len(pts)-1)) if callable(rad) else rad
            rows.append([s.bm.verts.new(p+(a*math.cos(2*pi*j/seg)+b*math.sin(2*pi*j/seg))*r) for j in range(seg)])
        fs=[s.bm.faces.new((A[j],A[(j+1)%seg],C[(j+1)%seg],C[j])) for A,C in zip(rows,rows[1:]) for j in range(seg)]
        fs+=[s.bm.faces.new(rows[0][::-1]),s.bm.faces.new(rows[-1])];s._fin(fs,mat);return s
    def ob(s,nome,sharp=38):
        me=bpy.data.meshes.new(nome);bmesh.ops.recalc_face_normals(s.bm,faces=s.bm.faces);s.bm.to_mesh(me);s.bm.free()
        for m in s.mats:me.materials.append(M(m))
        me.set_sharp_from_angle(angle=math.radians(sharp));o=bpy.data.objects.new(nome,me);bpy.context.scene.collection.objects.link(o);return o
def inst(o,m4,nome='i'):
    q=bpy.data.objects.new(nome,o.data);bpy.context.scene.collection.objects.link(q);q.matrix_world=m4;return q

class Pano:
    """grade deformada a cada quadro (lenco, casaco, terreno)"""
    def __init__(s,nome,nu,nv,mat,esp=.007):
        s.nu,s.nv=nu,nv;me=bpy.data.meshes.new(nome)
        i=np.arange(nu*nv).reshape(nu,nv);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
        me.from_pydata([(0,0,0)]*(nu*nv),[],f.tolist());me.materials.append(M(mat));me.polygons.foreach_set('use_smooth',[True]*len(f))
        s.o=bpy.data.objects.new(nome,me);bpy.context.scene.collection.objects.link(s.o)
        if esp:
            q=s.o.modifiers.new('s','SOLIDIFY');q.thickness=esp
    def set(s,P):
        s.o.data.vertices.foreach_set('co',np.asarray(P,np.float32).reshape(-1));s.o.data.update()

# ---------------------------------------------------------------- personagem
L1,L2,A1,A2=.45,.44,.29,.27
def osso_m(p,d,frente):
    """matriz com -Z ao longo de d e +Y ~ frente"""
    z=-d.normalized();x=frente.cross(z).normalized();y=z.cross(x);m=Matrix((x,y,z)).transposed().to_4x4();m.translation=p;return m
def ik(p,alvo,l1,l2,polo):
    d=alvo-p;D=min(d.length,(l1+l2)*.9995);u=d.normalized();a=(l1*l1-l2*l2+D*D)/(2*D);h=math.sqrt(max(l1*l1-a*a,1e-8))
    q=(polo-u*polo.dot(u)).normalized();k=p+u*a+q*h;f=p+u*D
    fr=q
    return osso_m(p,k-p,fr),osso_m(k,f-k,fr),f

class Cacador:
    def __init__(s,zero=False,pano=True):
        s.z=zero;s.p={};cer='ceramica2' if zero else 'ceramica';lz='luz_ambar' if zero else 'luz_ciano';s.lz=lz
        P=s.p
        # quadril
        b=B();b.loft([(-.13,.10,.085),(-.06,.158,.118),(.04,.165,.12),(.12,.150,.112)],'tecido',fold=.02,seed=1)
        b.loft([(.055,.172,.128),(.075,.178,.134),(.105,.176,.132),(.12,.168,.126)],'couro',sub=3)
        b.box((.075,.03,.062),T(0,.135,.088),'cobre',.012);b.torus(.018,.005,T(0,.153,.088)@Rx(pi/2),lz)
        for x,y,a in((.165,.04,-1.3),(-.165,.04,1.3),(.14,-.09,-2.3),(-.14,-.09,2.3),(-.09,.115,.5)):
            b.box((.075,.045,.085),T(x,y,.06)@Rz(a),'couro',.014);b.box((.077,.05,.03),T(x,y,.093)@Rz(a),'couro',.012)
        P['quadril']=b.ob('quadril')
        # tronco (origem na cintura)
        b=B();b.loft([(-.02,.145,.108),(.08,.148,.112),(.2,.172,.128),(.32,.188,.134),(.42,.170,.118),(.475,.095,.085),(.51,.06,.062)],'tecido',fold=.018,ffreq=45)
        b.loft([(.17,.150,.128,0,.012),(.22,.172,.146,0,.012),(.33,.182,.152,0,.010),(.40,.165,.136,0,.008),(.43,.12,.115,0,.005)],cer,arc=(.14*pi,.86*pi),seg=28,p=2.5)
        b.loft([(.06,.148,.124,0,.008),(.10,.152,.128,0,.008),(.155,.158,.133,0,.008)],'escuro',arc=(.2*pi,.8*pi),seg=20,p=2.4)
        # marca: um anel cortado
        b.torus(.030,.0055,T(-.072,.158,.335)@Rz(.22)@Rx(pi/2+.08)@Rz(1.1),'laranja',40,10,5.1);b.sph(.009,T(-.072,.160,.335),'laranja',12,8)
        b.box((.035,.02,.05),T(.08,.152,.33)@Rz(-.25),'escuro',.006);b.box((.022,.006,.008),T(.082,.163,.342)@Rz(-.25),lz,.001);b.box((.022,.006,.008),T(.082,.163,.324)@Rz(-.25),'luz_ambar',.001)
        # tira cruzada
        b.tube([(-.13*math.cos(t)*1.35,.165*math.sin(t)+.005 if t<pi else 0,.40-.36*t/pi) for t in np.linspace(.35,pi-.35,18)],.012,'couro')
        # mochila
        b.box((.25,.12,.29),T(0,-.185,.27),'couro',.03);b.box((.20,.05,.13),T(0,-.255,.22),'tecido2',.02)
        b.cyl(.055,.055,.33,T(0,-.19,.45)@Ry(pi/2),'tecido2');
        for x in(-.10,.10):b.torus(.057,.007,T(x,-.19,.45)@Ry(pi/2),'couro')
        b.cyl(.036,.036,.24,T(.155,-.19,.25),'cobre');b.sph(.036,T(.155,-.19,.37),'cobre');b.cyl(.012,.012,.05,T(.155,-.19,.41),'metal')
        b.cyl(.005,.003,.42,T(-.115,-.22,.62),'metal',8);b.sph(.010,T(-.115,-.22,.83),'luz_verm',10,8)
        b.torus(.085,.032,T(0,0,.475)@S(1,.92,1),'lenco');b.torus(.10,.027,T(0,.006,.445)@Rx(.12)@S(1,.95,1),'lenco')
        P['tronco']=b.ob('tronco')
        # capacete ovalado, uma lente redonda fora do centro
        b=B();b.loft([(-.015,.055,.06),(.0,.085,.095,0,.008),(.05,.105,.122,0,.012),(.12,.118,.138,0,.006),(.19,.112,.134,0,-.004),(.245,.083,.102,0,-.014),(.275,.040,.052,0,-.02),(.283,.004,.005,0,-.021)],cer,seg=40)
        b.torus(1,.055,T(0,.004,.066)@S(.110,.128,.11),'escuro',48,8)
        b.box((.022,.27,.035),T(.0,-.03,.262)@Rx(-.10),'laranja',.010)
        lx=.034;ly=.139
        F=T(lx,ly-.008,.142)@Rz(-.22)@Rx(-pi/2)
        b.cyl(.047,.041,.034,F,'cobre',36);b.torus(.041,.007,F@T(0,0,.017),'escuro');b.sph(.034,F@T(0,0,.008)@S(1,1,.45),lz)
        for i,(x,z) in enumerate(((-.052,.158),(-.072,.132))):b.sph(.0095,T(x,ly-.018-.012*i,z),lz,12,8)
        for i in range(4):b.box((.013,.02,.044),T((i-1.5)*.021,.128-.003*abs(i-1.5),.026)@Rx(.12),'escuro',.004)
        for q in(-1,1):b.cyl(.042,.036,.028,T(q*.119,-.005,.11)@Ry(q*pi/2),'metal',28);b.torus(.026,.005,T(q*.134,-.005,.11)@Ry(pi/2),'laranja')
        b.cyl(.006,.004,.15,T(-.135,-.03,.19)@Rx(.25),'metal',8)
        P['cabeca']=b.ob('cabeca')
        for sd,n in((1,'D'),(-1,'E')):
            b=B();b.sph(.078,T(0,0,0)@S(.95,1,1),'tecido')
            b.loft([(.02,.058,.062),(-.06,.066,.068),(-.18,.055,.058),(-A1,.046,.050)],'tecido',fold=.05,ffreq=75,seed=sd)
            if sd<0:
                for i in range(3):
                    b.loft([(.085-i*.055,.03,.04,-.0,0),(.07-i*.055,.076,.088,-.012,0),(.0-i*.055,.098-i*.006,.104-i*.006,-.012,0),(-.012-i*.055,.099-i*.006,.105-i*.006,-.012,0)],'laranja' if i==1 else cer,arc=(.62*pi,1.38*pi),seg=20,sub=4)
            else:b.loft([(.075,.02,.03),(.055,.066,.078),(-.03,.084,.092),(-.06,.078,.088)],cer,arc=(-.42*pi,.42*pi),seg=20)
            b.torus(.055,.008,T(0,0,-.19),'couro');P['braco'+n]=b.ob('braco'+n)
            b=B();b.sph(.050,Matrix(),'tecido');b.loft([(.01,.044,.046),(-.07,.05,.052),(-.18,.040,.042),(-A2,.033,.035)],'tecido',fold=.04,ffreq=85,seed=3)
            b.loft([(.03,.02,.024,0,-.02),(.01,.045,.045,0,-.018),(-.03,.05,.05,0,-.014)],'escuro',arc=(pi*1.1,pi*1.9),seg=14)
            if sd>0: # arpao
                b.loft([(-.055,.052,.054),(-.075,.060,.062),(-.20,.054,.056),(-.225,.046,.048)],'metal',p=3.)
                C=T(.0,.066,-.13);b.cyl(.026,.026,.20,C,'escuro',20)
                for i in range(6):b.torus(.028,.0055,C@T(0,0,-.07+i*.021),'cobre',24,8)
                b.cyl(.018,.021,.05,C@T(0,0,-.12),'metal',16);b.cyl(.0,.017,.075,C@T(0,0,-.175),'metal',8)
                for a in(0,2.09,4.19):b.box((.004,.034,.032),C@Rz(a)@T(0,.014,-.152)@Rx(.5),'cobre',.001)
                b.box((.012,.008,.05),T(.055,.025,-.14),lz,.002)
            else: # projetor de pulso
                b.loft([(-.09,.048,.050),(-.10,.056,.058),(-.19,.050,.052),(-.20,.042,.044)],cer,p=3.)
                b.box((.055,.022,.075),T(0,.058,-.145),'escuro',.008);b.cyl(.016,.016,.012,T(0,.072,-.145)@Rx(pi/2),lz,20)
            P['ante'+n]=b.ob('ante'+n)
            b=B();b.loft([(.01,.032,.028),(-.03,.040,.026),(-.075,.044,.024),(-.09,.040,.02)],'couro',p=2.6)
            b.box((.07,.018,.05),T(0,.024,-.05),'escuro',.007)
            for i in range(4):
                x=(i-1.5)*.021;c=[(x,.002,-.082),(x,.006,-.112),(x,.022,-.138),(x*.9,.044,-.147)];b.tube(c,.0108,'couro',8);b.sph(.0108,T(*c[-1]),'couro',8,6)
            b.tube([(-sd*.034,.008,-.03),(-sd*.056,.024,-.06),(-sd*.050,.044,-.09)],.0125,'couro',8);P['mao'+n]=b.ob('mao'+n)
            b=B();b.sph(.088,Matrix(),'tecido');b.loft([(.03,.082,.090),(-.10,.088,.094),(-.27,.070,.075),(-L1,.054,.060)],'tecido',fold=.035,ffreq=55,seed=5+sd)
            b.loft([(-.09,.094,.100,sd*.004,.004),(-.13,.100,.106,sd*.004,.004),(-.25,.088,.092,sd*.004,.004),(-.29,.080,.085,sd*.004,.004)],cer,arc=((-.32*pi,.45*pi) if sd>0 else (.55*pi,1.32*pi)),seg=20)
            if sd>0:b.torus(.087,.009,T(0,0,-.20)@S(1.02,1.07,1),'couro')
            P['coxa'+n]=b.ob('coxa'+n)
            b=B();b.sph(.060,Matrix(),'tecido');b.loft([(.02,.054,.058),(-.08,.062,.070,0,-.008),(-.20,.052,.058,0,-.006)],'tecido',fold=.04,ffreq=70,seed=8)
            b.loft([(-.13,.066,.072,0,-.004),(-.15,.071,.077,0,-.004),(-.28,.058,.064),(-L2-.01,.054,.062)],'couro',fold=.012)
            b.loft([(.055,.02,.02,0,.03),(.045,.050,.042,0,.03),(-.02,.062,.052,0,.028),(-.07,.045,.045,0,.026)],cer,arc=(.12*pi,.88*pi),seg=20)
            b.loft([(-.12,.05,.052,0,.024),(-.15,.062,.062,0,.024),(-.33,.050,.055,0,.018),(-.36,.044,.050,0,.016)],cer,arc=(.16*pi,.84*pi),seg=20)
            for z in(-.19,-.30):b.torus(.069-.02*(z<-.25),.008,T(0,0,z)@S(1,1.08,1),'escuro')
            P['canela'+n]=b.ob('canela'+n)
            b=B();FT=T(0,.055,-.045)@Rx(-pi/2)  # pe: loft ao longo de +Y
            b.loft([(-.125,.030,.028,0,.0),(-.115,.046,.045,0,-.004),(-.03,.050,.060,0,-.016),(.05,.054,.045,0,.0),(.12,.054,.034,0,.010),(.165,.040,.024,0,.018),(.178,.012,.010,0,.02)],'couro',FT,p=2.6)
            b.box((.108,.30,.026),T(0,.080,-.080),'escuro',.010)
            for i in range(5):b.box((.112,.022,.014),T(0,-.04+i*.055,-.090),'escuro',.004)
            b.loft([(.09,.058,.038,0,.008),(.14,.054,.034,0,.014),(.175,.03,.018,0,.02)],'metal',FT,p=2.6);b.torus(.056,.010,T(0,.01,.0)@S(1,1.12,1),'escuro');P['pe'+n]=b.ob('pe'+n)
        s.lenco=[Pano('lenco%d'%i,40,9,'lenco',.006) for i in range(2)] if pano else []
        s.saia=Pano('casaco',44,16,'tecido2',.009) if pano else None
    def esconder(s,v=True):
        for o in list(s.p.values())+[x.o for x in s.lenco]+([s.saia.o] if s.saia else []):o.hide_render=v
    def pose(s,t,raiz,yaw=0,h=.93,quad=(0,0,0),coluna=(0,0,0),cabeca=(0,0,0),pes=None,pes_rot=(0,0),bracoD=(0,.12,0,.25),bracoE=(0,.12,0,.25),
             maoD=None,maoE=None,poloD=None,poloE=None,maorD=(0,0,0),maorE=(0,0,0),vento=(0,-1,0),vf=1.,m4=None):
        """raiz: chao; pes: posicoes locais (tornozelo) ou mundo se len4; coluna (inclina frente, giro, lateral)"""
        G=(m4 or (T(*raiz)@Rz(yaw)));P=s.p;frente=(G.to_3x3()@V((0,1,0)))
        Q=G@T(0,0,h)@Rz(quad[1])@Rx(-quad[0])@Ry(quad[2]);P['quadril'].matrix_world=Q
        Tq=Q@T(0,0,.10)@Rz(coluna[1])@Rx(-coluna[0])@Ry(coluna[2]);P['tronco'].matrix_world=Tq
        C=Tq@T(0,.008,.515)@Rz(cabeca[1])@Rx(-cabeca[0])@Ry(cabeca[2]);P['cabeca'].matrix_world=C;s.C=C;s.Tq=Tq
        s.coxas={}
        for i,(sd,n) in enumerate(((1,'D'),(-1,'E'))):
            hp=Q@V((sd*.095,0,-.03));a=pes[i] if pes else (G@V((sd*.12,0,.095)))
            if pes and not isinstance(a,Vector):a=G@V(a)
            fr=(G.to_3x3()@V((sd*.18,1,0))).normalized()
            m1,m2,f=ik(hp,a,L1,L2,fr);P['coxa'+n].matrix_world=m1;P['canela'+n].matrix_world=m2
            pr=pes_rot[i];pr=pr if hasattr(pr,'__len__') else (pr,0)
            mf=G.to_3x3().to_4x4()@Rz(-sd*.14+pr[1])@Rx(pr[0]);mf.translation=f;P['pe'+n].matrix_world=mf;s.coxas[sd]=(m1,m2)
            sh=Tq@V((sd*.205,0,.405));mt,bb,pl,mr=(maoD,bracoD,poloD,maorD) if sd>0 else (maoE,bracoE,poloE,maorE)
            if mt is not None:
                mt=mt if isinstance(mt,Vector) else G@V(mt);pl=pl if pl is not None else (sd*.5,-.6,-.6);m1,m2,w=ik(sh,mt,A1,A2,(G.to_3x3()@V(pl)).normalized())
                # antebraco: dorso (+Y) voltado para fora do cotovelo
                e=m2.translation;fy=-(G.to_3x3()@V(pl)).normalized();m1=osso_m(sh,e-sh,fy);m2=osso_m(e,w-e,fy)
            else:
                m1=Tq@T(sd*.205,0,.405)@Rx(bb[0])@Ry(-sd*bb[1])@Rz(bb[2]*sd);m2=m1@T(0,0,-A1)@Rx(bb[3])
            P['braco'+n].matrix_world=m1;P['ante'+n].matrix_world=m2;P['mao'+n].matrix_world=m2@T(0,0,-A2)@Rz(mr[1])@Rx(mr[0])@Ry(mr[2])
            setattr(s,'ante'+n,m2)
        if s.saia:s._panos(t,G,Q,Tq,V(vento),vf)
    def _panos(s,t,G,Q,Tq,w,vf):
        R=G.to_3x3();Ri=R.transposed();wl=Ri@w  # vento local
        nu,nv=s.saia.nu,s.saia.nv;a=np.linspace(-.30*pi,1.30*pi,nu)[:,None]+pi;k=np.linspace(0,1,nv)[None]
        # a: angulo; aberto na frente (+Y)
        ang=np.linspace(pi/2+.98,pi/2+2*pi-.98,nu)[:,None];cx,cy=np.cos(ang),np.sin(ang)
        r=.196+.085*k+.012*np.sin(ang*7+1.)*k;x=cx*r;y=cy*r*.80;z=.07-.60*k+0*x
        for sd in(1,-1):
            m1,m2=s.coxas[sd];Qi=Q.inverted();j=Qi@m2.translation;hx=Qi@m1.translation;d=(j-hx)/max(.2,-(j-hx).z+.001)
            wgt=np.clip(.5+sd*x*4,0,1)
            dep=np.clip(-(z-hx.z),0,.45);oy=d.y*dep
            y=y+wgt*np.where(cy<-.1,np.minimum(oy*1.05,0),np.where(np.abs(cy)<=.1,np.clip(oy,-.35,.05),np.clip(oy,-.3,.07)))
        ond=np.sin(t*7.5*(.6+.4*vf)-k*4+ang*3)*.030*k*vf+np.sin(t*4.1-k*3+ang*5.3)*.018*k*vf
        fl=k**1.6*vf;tras=np.clip(-cy+.25,0,1)
        x=x+cx*ond+wl.x*.13*fl;y=y+cy*ond+wl.y*.17*fl*tras;z=z+.07*fl*tras*abs(wl.y)
        P=np.stack([x+0*k,y+0*k,z],-1).reshape(-1,3);q=np.array(Q);s.saia.set(P@q[:3,:3].T+q[:3,3])
        for i,pn in enumerate(s.lenco):
            nu,nv=pn.nu,pn.nv;L=1.25-.3*i;k=np.linspace(0,1,nu);b=np.array(Tq@V((-.05+.09*i,-.095,.475)));d=np.array(w)*(.35+.65*vf)
            g=np.array([0,0,-1.])*(1.05-.80*min(vf,1.25));u=d+g;u/=np.linalg.norm(u);lat=np.cross(u,[0,0,1.]);lat/=max(np.linalg.norm(lat),1e-4);up=np.cross(lat,u)
            fase=k*7.5-t*8.5*(.5+.5*vf)+i*1.7;amp=.13*(k**.8)*(.35+.65*vf)
            c=b+np.outer(k*L,u)+np.outer(amp*np.sin(fase),lat)+np.outer(.07*k*np.sin(fase*.63+2)-.10*k*k*(1-.5*vf),up)
            # sai por tras, contornando a mochila
            tr=np.array(Tq.to_3x3()@V((0,-1,.25)));c+=np.outer(np.sin(np.clip(k*3.2,0,1)*pi/2)*.27*np.exp(-k*0),tr)
            tw=.55*np.sin(k*4-t*3.+i)+.5;wd=(np.cos(tw)[:,None]*up+np.sin(tw)[:,None]*lat);W=.11+.05*k;v=np.linspace(-1,1,nv)
            dob=.018*np.sin(v[None]*7+k[:,None]*9-t*4);nrm=np.cross(np.broadcast_to(u,wd.shape),wd)
            pn.set(c[:,None]+wd[:,None]*(v[None,:,None]*W[:,None,None])*np.clip(.3+k*4,0,1)[:,None,None]+nrm[:,None]*dob[...,None])

def passada(d,L,sf,alt,off):
    """pe com contato travado no chao: (dist mundo, altura, pitch)"""
    u=d/L+off;n=math.floor(u);f=u-n;p=(n-off)*L+sf*L/2
    if f<sf:
        q=f/sf;return p,0.05*smooth(q,.72,1)*1.2,(.28*(1-smooth(q,0,.16))-.62*smooth(q,.66,1)),q
    q=(f-sf)/(1-sf);return p+L*(q*q*(3-2*q)*.75+q*.25),alt*math.sin(pi*min(1,q**.8))+.06*(1-smooth(q,0,.4)),lerp(-.62-.25*math.sin(pi*q),.28,smooth(q,.1,.9)),-1
def andar(ch,t,pos,yaw,d,chao,run=0.,L=None,extra=None,**k):
    """d = distancia ja percorrida; pos = V posicao do quadril no chao; chao(x,y)->z"""
    L=L or lerp(1.35,2.7,run);sf=lerp(.62,.36,run);alt=lerp(.11,.34,run);dirv=V((-math.sin(yaw),math.cos(yaw),0));lado=V((math.cos(yaw),math.sin(yaw),0));pes=[];rot=[]
    for sd,off in((1,0.),(-1,.5)):
        p,h,r,_=passada(d,L,sf,alt,off);w=pos+dirv*(p-d)+lado*sd*lerp(.085,.06,run);z=chao(w.x,w.y);w.z=z+.092+h+.05*abs(math.sin(min(r,0)));pes.append(w);rot.append(r)
    ph=2*pi*d/L;z=chao(pos.x,pos.y)
    bob=(-.022*math.cos(2*ph-2*pi*sf) if run<.5 else .050*math.cos(2*ph-2*pi*sf+pi))
    sw=math.sin(ph+pi/2);aD=lerp(.42,.95,run)*-sw;
    a=dict(raiz=(pos.x,pos.y,z),yaw=yaw,h=lerp(.922,.875,run)+bob,quad=(lerp(.03,.16,run),-.10*sw*-1,.035*math.sin(ph)),
      coluna=(lerp(.07,.24,run)+.015*math.cos(2*ph),lerp(.16,.34,run)*-sw,-.03*math.sin(ph)),cabeca=(lerp(-.05,-.28,run),lerp(.08,.2,run)*sw,0),
      pes=pes,pes_rot=rot,bracoD=(aD+.05,.16,0,lerp(.32,1.55,run)+.2*max(0,-sw)),bracoE=(-aD+.05,.16,0,lerp(.32,1.55,run)+.2*max(0,sw)))
    a.update(k);
    if extra:extra(a)
    ch.pose(t,**a)

# ---------------------------------------------------------------- terreno / ceu
_rng=np.random.RandomState(7)
_W=[(_rng.uniform(0,6.28),_rng.uniform(-.5,.5)) for _ in range(9)]
def dunas(x,y):
    """altura das dunas (numpy ou float)"""
    f=np.sin;h=0*x
    u=y*.055+.9*f(x*.021+1.)+.35*f(x*.06+y*.012);h=h+3.2*(1-np.abs(f(u)))**1.6
    h=h+.55*f(x*.11+y*.07+2.)*f(y*.13-x*.05)+.12*f(x*.37+1.3*f(y*.21))*f(y*.41+.5)
    return h
class Terreno:
    def __init__(s,hf,cx,cy,raio=260,n=420,nome='areia'):
        """grade mais densa perto de (cx,cy)"""
        u=np.linspace(-1,1,n);g=np.sign(u)*(np.abs(u)*.10+np.abs(u)**3.2*.90)*raio;s.X,s.Y=np.meshgrid(cx+g,cy+g,indexing='ij');s.hf=hf
        s.p=Pano('terreno',n,n,nome,0);s.up()
    def up(s,extra=None):
        Z=s.hf(s.X,s.Y)
        if extra:Z=Z+extra(s.X,s.Y)
        s.p.set(np.stack([s.X,s.Y,Z],-1))
def ceu(sol_az=2.3,sol_el=.30,forca=4.2,topo=(.055,.17,.25),hor=(.95,.47,.25),amb=.8,cor=(1.,.72,.46),planeta=None):
    sc=bpy.context.scene;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();n=t.nodes.new;l=t.links.new
    d=V((math.cos(sol_az)*math.cos(sol_el),math.sin(sol_az)*math.cos(sol_el),math.sin(sol_el)))
    tc=n('ShaderNodeTexCoord');sp=n('ShaderNodeSeparateXYZ');l(tc.outputs['Generated'],sp.inputs[0]);r=n('ShaderNodeValToRGB');e=r.color_ramp.elements
    for _ in range(2):e.new(.5)
    md=tuple((a*.45+b*.55) for a,b in zip(topo,hor))
    for a,(p,c) in zip(e,((.0,hor),(.10,tuple(x*.9 for x in hor)),(.30,md),(.75,topo))):a.position=p;a.color=(*c,1)
    l(sp.outputs[2],r.inputs[0])
    # brilho ao redor do sol + nuvens finas
    dt=n('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';l(tc.outputs['Generated'],dt.inputs[0]);dt.inputs[1].default_value=d
    pw=n('ShaderNodeMath');pw.operation='POWER';pw.use_clamp=True;l(dt.outputs['Value'],pw.inputs[0]);pw.inputs[1].default_value=24
    mp=n('ShaderNodeMapping');l(tc.outputs['Generated'],mp.inputs[0]);mp.inputs['Scale'].default_value=(1.2,1.2,9);ns=n('ShaderNodeTexNoise');l(mp.outputs[0],ns.inputs[0]);ns.inputs['Scale'].default_value=2.2;ns.inputs['Detail'].default_value=5
    cr=n('ShaderNodeMapRange');l(ns.outputs[0],cr.inputs[0]);cr.inputs[1].default_value=.5;cr.inputs[2].default_value=.8;cr.inputs[4].default_value=.45
    m1=n('ShaderNodeMix');m1.data_type='RGBA';l(cr.outputs[0],m1.inputs[0]);l(r.outputs[0],m1.inputs[6]);m1.inputs[7].default_value=(1.,.66,.46,1)
    m2=n('ShaderNodeMix');m2.data_type='RGBA';m2.blend_type='ADD';l(pw.outputs[0],m2.inputs[0]);l(m1.outputs[2],m2.inputs[6]);m2.inputs[7].default_value=(1.6,.9,.45,1)
    bg=n('ShaderNodeBackground');l(m2.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=amb;o=n('ShaderNodeOutputWorld');b2=n('ShaderNodeBackground');l(r.outputs[0],b2.inputs[0]);b2.inputs[1].default_value=amb*1.15;lp=n('ShaderNodeLightPath');ms=n('ShaderNodeMixShader');l(lp.outputs['Is Camera Ray'],ms.inputs[0]);l(b2.outputs[0],ms.inputs[1]);l(bg.outputs[0],ms.inputs[2]);l(ms.outputs[0],o.inputs[0]);w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=128
    L=bpy.data.lights.new('sol','SUN');L.energy=forca;L.angle=.012;L.color=cor;q=bpy.data.objects.new('sol',L);sc.collection.objects.link(q);q.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    if planeta:_planeta(d,*planeta)
    return d
def _planeta(sol,az,el,dist,R):
    c=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))*dist
    for anel in(0,1):
        n=N('planeta%d'%anel);g=n.n('NewGeometry');co=n.co()
        dt=n.n('VectorMath',operation='DOT_PRODUCT');n.k(g.outputs['Normal'],dt.inputs[0]);dt.inputs[1].default_value=sol
        tr=n.n('BsdfTransparent');em=n.n('Emission');ad=n.n('MixShader')
        if not anel:
            sp=n.n('SeparateXYZ');n.k(co,sp.inputs[0]);wv=n.math('ADD',n.math('MULTIPLY',sp.outputs[2],1/R),n.math('MULTIPLY',n.noise(1.6/R,6),.35))
            n.k(n.ramp(n.math('FRACT',n.math('MULTIPLY',wv,1.9)),(.0,(.60,.34,.27)),(.3,(.86,.60,.42)),(.5,(.36,.36,.40)),(.72,(.80,.48,.33)),(1.,(.60,.34,.27))),em.inputs[0])
            li=n.math('ADD',.0,n.math('MULTIPLY',n.math('ADD',dt.outputs['Value'],.12,True),1.1));n.k(li,em.inputs[1])
            n.k(n.math('ADD',.25,n.math('MULTIPLY',li,.8),True),ad.inputs[0])
        else:
            ln=n.n('VectorMath',operation='LENGTH');n.k(co,ln.inputs[0]);q=n.math('MULTIPLY',ln.outputs['Value'],1/R)
            cx=n.n('CombineXYZ');n.k(n.math('MULTIPLY',q,9.),cx.inputs[0]);em.inputs[0].default_value=(1.,.76,.55,1);em.inputs[1].default_value=.75
            n.k(n.math('MULTIPLY',n.ramp(n.noise(1.6,5,cx.outputs[0],.7),(.40,(0,0,0)),(.62,(.9,)*3)),.8),ad.inputs[0])
        n.k(tr.outputs[0],ad.inputs[1]);n.k(em.outputs[0],ad.inputs[2]);MATS['planeta%d'%anel]=n.out(ad.outputs[0])
    o=B().sph(R,Matrix(),'planeta0',96,48).ob('planeta',180);m=T(*c)@Rx(.42)@Ry(.32);o.matrix_world=m
    b=B();b.loft([(0,R*1.35,R*1.35),(.01,R*2.25,R*2.25)],'planeta1',seg=128,sub=1);
    for f in [f for f in b.bm.faces if len(f.verts)>4]:b.bm.faces.remove(f)
    a=b.ob('anel',180);a.matrix_world=m
    for q in(o,a):q.visible_shadow=q.visible_diffuse=q.visible_glossy=False
def rocha(seed,sub=4,mat='rocha',alt=.45):
    b=B();r=bmesh.ops.create_icosphere(b.bm,subdivisions=sub,radius=1)
    for v in r['verts']:
        p=v.co+V((seed*7.3,seed*3.1,0));k=1+alt*noise.noise(p*1.1)+.22*noise.noise(p*2.6)+.08*noise.noise(p*6);c=v.co*k;c.z*=.75;v.co=c
    b._fin(b.bm.faces,mat);return b.ob('rocha',55)
def costela(h=11,abre=6.,seed=0):
    b=B();pts=[]
    for u in np.linspace(0,1,34):
        a=u*2.35;pts.append((abre*(1.08-math.cos(a-.35)*1.0)*-.0+abre*math.cos(a*.72)*1.0,.5*math.sin(u*3+seed),-2.+(h+2)*math.sin(a*.70)))
    b.tube(pts,lambda u:.62*(1-u)**.55*(1+.12*math.sin(u*19+seed))+.05,'osso',18);return b.ob('costela',60)
def poeira_cards(n,mat='poeira'):
    b=B();v=[b.bm.verts.new(p) for p in((-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0))];f=b.bm.faces.new(v);b._fin([f],mat);o=b.ob('card');o.hide_render=True
    return [inst(o,S(0.001)) for _ in range(n)]
def card(o,p,tam,alfa,cam,giro=0.):
    d=(cam-V(p));o.matrix_world=T(*p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Rz(giro)@S(tam);o.color=(1,1,1,alfa);o.visible_shadow=False;o.hide_render=alfa<.01

# ---------------------------------------------------------------- criatura: RASGA-DUNAS
class Fera:
    def __init__(s,esc=1.):
        s.e=esc;s.n=90;s.m=36;s.corpo=Pano('fera',s.n,s.m+1,'couraca',0);s.barb=[Pano('nad%d'%i,s.n,5,'couraca',.05) for i in range(3)]
        def mand(q):
            b=B();R=T(0,0,0)@Rx(-pi/2)  # ao longo de +Y
            b.loft([(-.8,1.15,.70,0,-q*.35),(.4,1.25,.72,0,-q*.40),(1.6,1.0,.50,0,-q*.32),(2.7,.55,.26,0,-q*.10),(3.2,.10,.06,0,q*.12)],'couraca',R,seg=32)
            b.loft([(-.6,1.0,.18,0,q*.30),(.6,1.05,.16,0,q*.26),(1.8,.8,.12,0,q*.18),(2.8,.35,.06,0,q*.14)],'carne',R,seg=24)
            for sd in(-1,1):
                for i in range(15):
                    y=.0+i*.20;x=sd*(1.14-.052*i);l=.40+.30*abs(math.sin(i*1.9));b.cyl(.075,.0,l,T(x*.86,y,-q*(.26+l/2-.25))@Rx(pi if q>0 else 0)@Ry(sd*.18),'dente',8)
                if q>0:
                    for i in range(3):b.sph(.15-.03*i,T(sd*(1.05-.05*i),.35+i*.42,.52-.05*i),'luz_ambar',14,10)
            for i in range(7):b.tube([(math.cos(a)*(.95-.06*i),.1+i*.36,-q*(.10+.16*abs(math.sin(a)))*1.0) for a in np.linspace(.25,pi-.25,14)],.045,'carne',8)
            if q<0:b.loft([(-.6,.34,.12,0,-.32),(.6,.36,.13,0,-.42),(1.5,.24,.09,0,-.52),(2.1,.05,.03,0,-.62)],'carne',R)
            return b.ob('mandibula')
        s.up,s.dn=mand(1),mand(-1);s.no=[]
        g=B();g.loft([(-2.2,.5,.4),(-1.2,1.0,.62),(-.55,1.22,.80)],'garganta',Rx(-pi/2));
        for f in [f for f in g.bm.faces if len(f.verts)>4 and f.calc_center_median().y>-1]:g.bm.faces.remove(f)
        s.g=g.ob('garganta');nb=B().sph(.16,S(1,1.6,.6),'luz_ambar',10,8).ob('no');nb.hide_render=True;s.no=[inst(nb,Matrix()) for _ in range(24)]
        s.L=lambda k:np.interp(k,[0,.06,.2,.45,.75,1],[1.12,1.38,1.6,1.32,.7,.08])
    def set(s,curva,s0,comp,boca=.5,t=0):
        """curva(arc)->pos (np) ; cabeca em s0, corpo para tras"""
        k=np.linspace(0,1,s.n);P=np.array([curva(s0-q*comp) for q in k]);e=s.e
        F=np.gradient(P,axis=0);F/=np.linalg.norm(F,axis=1)[:,None];F=-F
        U=np.cross(np.cross(F,[0,0,1.]),F);U/=np.maximum(np.linalg.norm(U,axis=1)[:,None],1e-4);X=np.cross(F,U)
        r=s.L(k)*e;pl=1+.13*np.abs(((k*26)%1)-.0)**2;a=np.linspace(0,2*pi,s.m+1)
        rr=(r*pl)[:,None];q=P[:,None]+X[:,None]*(rr*np.cos(a))[...,None]*1.05+U[:,None]*(rr*np.sin(a)*(.62+.0*a))[...,None];s.corpo.set(q)
        v=np.linspace(0,1,5)
        cr=np.clip(np.sin(k*pi)**.6*(.75+.35*np.abs(np.sin(k*40))),0,2)*1.15*e
        s.barb[0].set(P[:,None]+U[:,None]*(r[:,None]*.55+cr[:,None]*v)[...,None]+F[:,None]*(-.6*e*v[None]*np.sin(k*pi)[:,None])[...,None])
        for i,sd in((1,1),(2,-1)):
            al=np.exp(-((k-.17)/.09)**2)*3.0*e+np.exp(-((k-.55)/.12)**2)*1.2*e;fl=.35*np.sin(t*5+k*6)
            s.barb[i].set(P[:,None]+X[:,None]*(sd*(r[:,None]*.95+al[:,None]*v))[...,None]+U[:,None]*(al[:,None]*v*fl[:,None]-.1*al[:,None]*v)[...,None]-F[:,None]*(al[:,None]*v*v*.55)[...,None])
        H=Matrix((X[0],F[0],U[0])).transposed().to_4x4();H.translation=P[0];s.H=H
        s.up.matrix_world=H@S(e)@T(0,-.1,.12)@Rx(boca*.62);s.dn.matrix_world=H@S(e)@T(0,-.1,-.12)@Rx(-boca*.75)
        s.g.matrix_world=H@S(e)
        for i,o in enumerate(s.no):
            j=int((.05+.9*(i//2)/12)*s.n);sd=1 if i%2 else -1;an=.45;p=P[j]+X[j]*sd*r[j]*1.08*math.cos(an)+U[j]*r[j]*.68*math.sin(an);m=Matrix((X[j],F[j],U[j])).transposed().to_4x4();m.translation=p;o.matrix_world=m@S(e*(.9 if i<16 else .5))

# ---------------------------------------------------------------- alienigena (holograma) e drone
def corretor():
    """Orrun, o corretor: cabeca em leque, quatro olhos"""
    b=B();h='holo'
    b.loft([(-.34,.27,.13),(-.22,.29,.14),(-.12,.20,.11),(-.05,.07,.065),(.0,.055,.055),(.05,.06,.062)],h)
    b.loft([(.02,.03,.04,0,.02),(.07,.062,.075,0,.015),(.14,.078,.085),(.22,.13,.062,0,-.02),(.32,.19,.035,0,-.05),(.39,.17,.016,0,-.075),(.42,.06,.006,0,-.085)],h,seg=40)
    for x,z,r in((.030,.150,.016),(-.030,.150,.016),(.052,.190,.011),(-.052,.190,.011)):b.sph(r,T(x,.078-.4*abs(x),z),'luz_branca',14,10)
    for i in range(5):
        x=(i-2)*.018;b.tube([(x,.085,.075),(x*1.3,.108,.03),(x*1.7,.10,-.03),(x*1.5,.115,-.08+.02*abs(i-2))],lambda u:.009*(1-u*.7),h,8)
    b.torus(.16,.018,T(0,.01,-.10)@S(1.2,.8,1),h);return b.ob('orrun',60)
def drone():
    b=B();b.sph(.34,S(1,1,.82),'escuro',36,20);b.torus(.345,.045,Matrix(),'metal',48,10);b.cyl(.17,.14,.12,T(0,.30,-.02)@Rx(-pi/2),'metal',32);b.sph(.115,T(0,.35,-.02)@S(1,.5,1),'luz_verm')
    for a in(.5,2.09+.5,4.19+.5):
        R=Rz(a);b.box((.07,.62,.05),R@T(0,-.58,.05)@Rx(.15),'laranja',.015);b.cyl(.13,.10,.16,R@T(0,-.90,.10),'escuro',24);b.torus(.13,.02,R@T(0,-.90,.18),'metal');b.cyl(.085,.085,.01,R@T(0,-.90,.015),'luz_ambar',20)
    for x in(-.12,.12):b.cyl(.018,.018,.34,T(x,.38,-.17)@Rx(pi/2),'metal',12)
    return b.ob('drone')
def feixe(r,h,mat='feixe'):
    b=B();b.loft([(-h,r,r),(0,r*.12,r*.12)],mat,seg=40,sub=1)
    for f in [f for f in b.bm.faces if len(f.verts)>4]:b.bm.faces.remove(f)
    o=b.ob('feixe',180);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;return o

# ---------------------------------------------------------------- nave caida / camara
def nave():
    """casco externo ao longo de +Y, proa em -Y; porta lateral em -Y+..."""
    rnd=random.Random(4);b=B();R=Rx(-pi/2)
    prof=[(-17,1.2,.8),(-14,3.0,2.0),(-8,4.6,3.1),(0,5.4,3.7),(9,5.2,3.6),(14,4.6,3.2),(17,4.9,3.4),(18,4.7,3.2)]
    b.loft(prof,'casco',R,seg=64,p=2.7);rr=lambda y:(np.interp(y,[p[0] for p in prof],[p[1] for p in prof]),np.interp(y,[p[0] for p in prof],[p[2] for p in prof]))
    for i in range(170):
        y=rnd.uniform(-13,16);a=rnd.uniform(-.2,pi+.2);rx,rz=rr(y);e=2/2.7;c,sn=math.cos(a),math.sin(a);p=(math.copysign(abs(c)**e,c)*rx,y,math.copysign(abs(sn)**e,sn)*rz)
        b.box((rnd.uniform(.3,1.6),rnd.uniform(.4,2.6),rnd.uniform(.12,.45)),T(*p)@Ry(-(a-pi/2)),rnd.choice(['casco','casco','casco','escuro','cobre']),.05)
    for y in(-10,-4,2,8,13):
        rx,rz=rr(y);b.torus(1,.05,T(0,y,0)@S(rx*1.0,1,rz*1.0)@Rx(pi/2),'escuro',64,8)
    for x,z in((-2.6,.9),(2.6,.9),(0,-1.2)):
        b.cyl(1.5,1.75,3.,T(x,18.8,z)@Rx(-pi/2),'escuro',40);b.torus(1.72,.16,T(x,20.3,z)@Rx(pi/2),'cobre',48,10);b.cyl(1.35,1.35,.1,T(x,20.28,z)@Rx(-pi/2),'casco',40)
    b.box((.5,5,6.5),T(0,11,5.6)@Rx(-.35),'casco',.12);b.box((7,3.2,.35),T(7.6,9,1.)@Ry(-.18)@Rz(-.35),'casco',.1);b.box((3,3.,.35),T(-6.2,9,1.)@Ry(.5)@Rz(.35),'casco',.1)
    for i in range(6):b.tube([(rnd.uniform(-2,2),-13+i*.6,2.3),(rnd.uniform(-3,3),-15-i*.4,3.8+rnd.uniform(0,2)),(rnd.uniform(-4,4),-16.5-i*.3,3.+rnd.uniform(0,3))],.07,'escuro')
    return b.ob('nave')
def casulo(mats=('metal','cobre')):
    """casulo de criogenia, de pe, abre para +Y"""
    b=B();b.cyl(.66,.60,.22,T(0,0,.11),'escuro',40);b.torus(.62,.035,T(0,0,.21),mats[1]);b.cyl(.60,.66,.30,T(0,0,2.42),'escuro',40);b.torus(.60,.03,T(0,0,2.26),mats[1])
    b.loft([(.2,.56,.56),(1.2,.58,.58),(2.28,.56,.56)],'casco_int',arc=(1.06*pi,1.94*pi),seg=28);b.loft([(.2,.50,.50),(2.28,.50,.50)],'escuro',arc=(1.06*pi,1.94*pi),seg=28)
    for x in(-1,1):b.box((.09,.13,2.1),T(x*.565,.0,1.24),mats[0],.02);b.box((.02,.03,1.7),T(x*.52,.055,1.24),'luz_ciano',.004)
    for i in range(5):b.tube([(.35*math.cos(3.4+i*.75),.45*math.sin(3.4+i*.75)-.05,2.5),(.5*math.cos(3.4+i*.75),.62*math.sin(3.4+i*.75)-.1,3.0),(.3*(i-2),-1.0,3.7)],.035,'escuro',8)
    return b.ob('casulo')
def tampa(limpo=0.):
    q=[]
    for m,r in(('vidro',.565),('gelo',.572)):
        b=B();b.loft([(.24,r,r),(1.2,r+.01,r+.01),(2.24,r,r)],m,arc=(.04*pi,.96*pi),seg=36);o=b.ob('tampa_'+m,180);o['limpo']=limpo;q.append(o)
    q[1].visible_shadow=False;q[0].visible_shadow=False;return q
def camara(comp=26.,larg=4.2):
    """corredor-camara ao longo de Y, porta em y=0"""
    rnd=random.Random(9);b=B();h=4.6
    b.box((larg*2,comp,.2),T(0,comp/2,-.1),'casco_int',.01);b.box((larg*2,comp,.2),T(0,comp/2,h+.1),'casco_int',.01);b.box((larg*2,.3,h),T(0,comp+.1,h/2),'casco_int',.01)
    for x in(-1,1):
        b.box((.3,comp,h),T(x*(larg+.15),comp/2,h/2),'casco_int',.01);b.box((larg-1.3,.3,h),T(x*(larg/2+.65),-.1,h/2),'casco_int',.01)
        for i in range(4):b.tube([(x*(larg-.25),y,h-.3-i*.2+.04*math.sin(y*1.3+i)) for y in np.linspace(0,comp,40)],.045+.02*(i%2),['escuro','cobre'][i%2],8)
    b.box((2.7,.3,1.7),T(0,-.1,h-.85),'casco_int',.01)
    for y in np.arange(1.3,comp,2.6):
        for x in(-1,1):b.box((.28,.34,h),T(x*(larg-.12),y,h/2),'metal',.04);b.box((.9,.30,.3),T(x*(larg-.5),y,h-.35)@Ry(x*.75),'metal',.04)
        b.box((larg*2,.34,.26),T(0,y,h-.12),'metal',.04);b.box((.7,.10,.05),T(0,y,h-.27),'luz_ciano',.01)
    for i in range(int(comp/1.3)):
        b.box((1.7,1.22,.05),T(0,.65+i*1.3,.02),'escuro',.015)
        for j in range(5):b.box((1.5,.05,.03),T(0,.25+i*1.3+j*.2,.05),'metal',.006)
    for i in range(40):b.box((rnd.uniform(.1,.6),rnd.uniform(.1,.8),rnd.uniform(.05,.5)),T(rnd.choice([-1,1])*rnd.uniform(2.6,3.9),rnd.uniform(.5,comp-1),.1)@Rz(rnd.uniform(0,3)),rnd.choice(['casco_int','escuro','cobre','metal']),.02)
    return b.ob('camara')

# ---------------------------------------------------------------- cena
def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles
    c.samples=12;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.transparent_max_bounces=48;c.transmission_bounces=1
    c.sample_clamp_indirect=4;c.sample_clamp_direct=12;c.caustics_reflective=c.caustics_refractive=False;c.use_light_tree=True
    r=sc.render;r.resolution_x,r.resolution_y=720,1280;r.use_persistent_data=True;r.image_settings.file_format='PNG';r.image_settings.compression=30
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.clip_end=6000;return sc
def camera(p,alvo,lente=35,roll=0,foco=None,fstop=2.8,treme=0,t=0):
    co=bpy.context.scene.camera;p=V(p);alvo=V(alvo)
    if treme:
        f=lambda a,b:noise.noise(V((t*a,b,0)));p=p+V((f(1.1,3),f(1.3,9),f(1.2,14)))*treme;alvo=alvo+V((f(1.7,23),f(1.9,29),f(2.1,34)))*treme*1.6
    co.matrix_world=T(*p)@(alvo-p).to_track_quat('-Z','Y').to_matrix().to_4x4()@Rz(roll);d=co.data;d.lens=lente;d.dof.use_dof=foco is not None
    if foco is not None:d.dof.focus_distance=max(.1,(V(foco)-p).length);d.dof.aperture_fstop=fstop
    return p
def luz(tp,p,alvo,en,cor=(1,1,1),tam=1.,ang=1.):
    L=bpy.data.lights.new('l',tp);L.energy=en;L.color=cor;o=bpy.data.objects.new('l',L);bpy.context.scene.collection.objects.link(o)
    if tp=='AREA':L.size=tam
    elif tp=='SPOT':L.spot_size=ang;L.shadow_soft_size=tam;L.spot_blend=.5
    else:L.shadow_soft_size=tam
    o.matrix_world=T(*p)@(V(alvo)-V(p)).to_track_quat('-Z','Y').to_matrix().to_4x4();return o

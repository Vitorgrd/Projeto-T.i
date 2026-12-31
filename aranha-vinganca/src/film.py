import sys,json,os
from core import *
SP=Spider(); TB=Vac(); FL=Fel()
W=7.2
# ---------- cenarios ----------
plane('sala',Mt['wood'],60,60,(0,8,0)); plane('sala',Mt['wall'],60,26,(0,15,13),(pi/2,0,0)); box('sala',Mt['base'],60,.35,1.6,(0,14.8,.8),.1)
def sofa(g,x,y):
    box(g,Mt['sofa'],11,5,2.4,(x,y,3.4),.5,6); box(g,Mt['sofa'],2.2,5.6,4.6,(x-5.6,y,4.3),.8,8); box(g,Mt['sofa'],11,2,6,(x,y+2.2,6),.8,8)
    for dx in(-5.6,4): cyl(g,Mt['wood2'],.28,2.2,(x+dx,y-2,1.1),r2=.42)
sofa('sala',10.4,10); _w=plane('sala',Mt['wall'],60,26,(-24,0,13),(pi/2,0,pi/2)); _w.visible_shadow=False; cyl('sala',Mt['rug'],6.2,.14,(0,3.5,.05),bv=.06,v=96)
for i in range(120):
    a=i*2*pi/120; o=cyl('sala',Mt['base'],.022,.55,(6.4*cos(a),3.5+6.4*sin(a),.05),bv=0,v=6,rot=(0,pi/2,a+random.uniform(-.2,.2)))
box('sala',Mt['wood2'],4,2.6,.35,(-9,12,7),.1); [cyl('sala',Mt['wood2'],.22,7,(-9+dx,12+dy,3.5),r2=.3) for dx in(-1.7,1.7) for dy in(-1,1)]
# canto da teia
WC=V((0,1.9,3.4))
cyl('canto',Mt['wood2'],.42,9,(-3.3,2.0,4.5),r2=.5); box('canto',Mt['sofa'],2.4,5,9,(4.4,3.4,5.2),.8,8)
random.seed(8); sp=[2.95+random.uniform(-.15,.35) for _ in range(16)]
def wp(i,r): a=i*2*pi/16+.1; return (r*cos(a),.04*sin(i*3+r*2),r*sin(a)*1.02)
pol=[[(0,0,0),wp(i,sp[i])] for i in range(16)]
sl=[]
for k in range(16*11):
    r=.28+k*.0148; rr=r*(1-.0)
    sl.append(wp(k%16,rr)); 
    if k%16!=99:
        a=V(wp(k%16,rr)); b=V(wp((k+1)%16,rr+.0148)); sl.append(tuple((a+b)/2*.965))
web=curve('teia',Mt['silk'],pol+[sl],.014)
bigweb=curve('teiona',Mt['silk'],pol+[sl],.012)
# tubo
def tubo():
    n=64; vs=[];fs=[]; m=150
    for j in range(m):
        y=-6+j*.4; r=2.6+.22*sin(j*pi/2)
        for i in range(n): a=2*pi*i/n; vs.append((r*cos(a),y,r*sin(a)))
    for j in range(m-1):
        for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('t'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('t',me); S.collection.objects.link(o); smooth(o); return reg(o,'tubo',Mt['tubo'])
Mt['tubo']=plastic('tubo',(.30,.27,.25),.38,.75); tub=tubo(); luzf=sph('tubo',emis('fimt',(1,.75,.45),6),2.2,(0,50,0),sc=(1,.1,1))
# copo (dentro do aspirador)
Mt['copo']=plastic('copo',(.34,.29,.24),.45,.8)
o=cyl('copo',Mt['copo'],9.5,30,(0,2,15),bv=0,v=96); import bmesh
bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if abs(f.normal.z)>.9 or f.calc_center_median().y<-4.5],context='FACES_ONLY'); bm.to_mesh(o.data); bm.free()
for z in(5,10,15,20):
    o=torus('copo',Mt['copo'],9.45,.22,(0,2,z)); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-4.5],context='VERTS'); bm.to_mesh(o.data); bm.free()
fl=plane('copo',Mt['dust'],20,20,(0,2,-.12)); bm=bmesh.new(); bm.from_mesh(fl.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=60,use_grid_fill=True)
for v in bm.verts: v.co.z=.16*sin(v.co.x*1.3)*cos(v.co.y*1.1)+.05*sin(v.co.x*4+v.co.y*3)
bm.to_mesh(fl.data); bm.free(); smooth(fl); hair(fl,11000,.42,Mt['dust'],.013,.2,3)
def lump(g,x,y,z,r,s):
    o=sph(g,Mt['dust'],r,(x,y,z),20,(1.2,1,.75)); hair(o,1100,r*.6,Mt['dust'],.013,.2,s)
for i,(x,y,r) in enumerate(((-5,6,1.4),(4.6,7,1.7),(1,8.4,1.3),(-6,2,1.),(6.2,3,.9),(-2.6,7.6,.9))): lump('copo',x,y,r*.4,r,i)
def sockobj(g):
    pts=[(0,0,3.0),(0,0,2.2),(0,0,1.4),(0,-.1,.85),(0,-.55,.5),(0,-1.2,.45),(0,-1.75,.45)]
    c=bpy.data.curves.new('s','CURVE'); c.dimensions='3D'; c.bevel_depth=.5; c.bevel_resolution=8; c.resolution_u=10; c.use_fill_caps=True
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4
    for q,a,rr in zip(s.points,pts,(1.12,1.0,.95,1.05,1.05,.95,.6)): q.co=(*a,1); q.radius=rr
    o=bpy.data.objects.new('s',c); S.collection.objects.link(o); C.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.convert(target='MESH'); o=C.object
    return [reg(smooth(o),g,Mt['sock']),reg(smooth(sph(g,Mt['sock'],.47,seg=24)),g),reg(torus(g,Mt['pink'],.56,.12),g)]
SK=sockobj('meia')
def sock(m,sq=1): put(SK[0],m@Sc(sq,1,1)); put(SK[1],m@Sc(sq,1,1)@T(0,-1.72,.45)@Sc(1,.75,.95)); put(SK[2],m@Sc(sq,1,1)@T(0,0,2.95))
BI=[cyl('bisc',Mt['bisc'],.95,.26,bv=.09,v=48)]+[cyl('bisc',Mt['dark'],.07,.02,bv=0,v=10) for _ in range(9)]
def bisc(m):
    put(BI[0],m)
    for i,o in enumerate(BI[1:]): put(o,m@T((i%3-1)*.42,(i//3-1)*.42,.132))
LG=[box('lego',Mt['lego'],1.5,.8,.55,bv=.03)]+[cyl('lego',Mt['lego'],.14,.14,bv=.02) for _ in range(8)]
def lego(m):
    put(LG[0],m)
    for i,o in enumerate(LG[1:]): put(o,m@T((i%4-1.5)*.37,(i//4-.5)*.4,.33))
CO=cyl('coin',Mt['coin'],.6,.1,bv=.03); CO2=torus('coin',Mt['coin'],.5,.03)
def coin(m): put(CO,m); put(CO2,m@T(0,0,.05))
# QG embaixo do sofa
plane('qg',Mt['wood'],40,40,(0,5,0)); plane('qg',Mt['wall'],40,12,(0,7.5,5),(pi/2,0,0)); box('qg',Mt['base'],40,.3,1.4,(0,7.3,.7),.1)
box('qg',Mt['sofad'],30,14,.6,(0,3,6.9),.2); [cyl('qg',Mt['wood2'],.42,6.7,(x,5.5,3.35),r2=.6) for x in(-5.2,5.2)]
for i in range(9): lump('qg',(-4.2,4.3,-3,3.2,5,-6,2,-1.6,6)[i],(4,5,6.4,6.6,3,5,6.8,6.9,5)[i],.12,(.45,.5,.35,.4,.3,.6,.25,.3,.5)[i],i)
xm=[(-7+i*.7,4.6+.25*sin(i),6.35-.55*abs(sin(i*.55))) for i in range(21)]; curve('qg',Mt['rub'],[xm],.03)
BL=[sph('qg',Mt['bulb'],.13,(x,y,z-.16),14,(1,1,1.4)) for x,y,z in xm[1::2]]
BD=[]
def bd(o): BD.append((o,o.matrix_basis.copy())); return o
bd(box('mural',Mt['cork'],5,.12,3.4,(0,0,0),.03)); 
for x,z,w,h in((-5/2,0,.18,3.6),(5/2,0,.18,3.6)): bd(box('mural',Mt['wood2'],w,.2,h,(x,0,z),.04))
for z in(-1.7,1.7): bd(box('mural',Mt['wood2'],5.2,.2,.18,(0,0,z),.04))
fo=bpy.data.fonts.load(FONTE); pins=[]
def paper(x,z,w,h,r): bd(box('mural',Mt['paper'],w,.02,h,(x,-.09,z),0,rot=(0,r,0))); pins.append((x,-.16,z+h/2-.1)); bd(sph('mural',Mt['string'],.06,pins[-1],12))
paper(-1.5,.6,1.4,1.5,.06); paper(1.4,.7,1.7,1.2,-.05); paper(-.05,-.7,1.6,1.3,.03); paper(1.7,-.8,1.,1.1,.1); paper(-1.75,-.95,1.,.9,-.08)
def ink(o): o.location.y=-.115; return bd(o)
# desenhos: aspirador, teia, meia
ink(box('mural',Mt['red'],.8,.02,.22,(-1.5,0,.25),0)); ink(box('mural',Mt['red'],.26,.02,.75,(-1.4,0,.72),0,rot=(0,.15,0)))
bd(curve('mural',Mt['string'],[[(-2.0,-.14,.05),(-1.0,-.14,1.15)],[(-1.0,-.14,.05),(-2.0,-.14,1.15)]],.035))
ink(text('mural',Mt['dark'],'PLANO',.32,(1.4,0,.85),ext=.004,font=fo)); ink(text('mural',Mt['string'],'1  2  3',.34,(1.4,0,.45),ext=.004,font=fo))
ink(text('mural',Mt['dark'],'MEIA?',.34,(-.05,0,-.85),ext=.004,font=fo)); ink(text('mural',Mt['string'],'?!',.6,(1.7,0,-.85),ext=.004,font=fo)); ink(text('mural',Mt['dark'],'R$0,10',.2,(-1.75,0,-.95),ext=.004,font=fo))
bd(curve('mural',Mt['string'],[[pins[0],pins[2],pins[1],pins[3]],[pins[0],pins[4],pins[2]]],.018))
def mural(m):
    for o,k in BD: put(o,m@k)
DK=[box('dock',Mt['black'],3,1.2,.4,bv=.12),box('dock',Mt['black'],1.2,.5,6,bv=.15),sph('dock',Mt['white'],.1,seg=12)]
CH=[box('chinelo',Mt['chin'],1,1,.12,bv=0),box('chinelo',Mt['chin2'],1,1,.06,bv=0)]
def chin():
    vs=[]; n=64
    for i in range(n):
        a=2*pi*i/n; y=sin(a); w=(.36+.09*y-.05*cos(2*a)); vs.append((w*cos(a)*2.6,y*2.7))
    for o,h,z in((CH[0],.42,0),(CH[1],.2,.3)):
        me=bpy.data.meshes.new('ch'); v=[(x,y,z-h/2) for x,y in vs]+[(x,y,z+h/2) for x,y in vs]
        me.from_pydata(v,[],[list(range(n))[::-1],list(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); mt=o.data.materials[0]; o.data=me; me.materials.append(mt); bevel(o,.09,4)
    CH.append(curve('chinelo',Mt['chin'],[[(0,1.5,.35),(-.35,.9,.95),(-.72,-.2,.85),(-.74,-.8,.1)],[(0,1.5,.35),(.35,.9,.95),(.72,-.2,.85),(.74,-.8,.1)]],.13,typ='NURBS'))
chin()
TR=[cyl('fio',Mt['silk'],.02,1,bv=0,v=8) for _ in range(4)]
for o in TR: o.data.transform(T(0,0,.5))
def fio(i,a,b,r=1): seg(TR[i],a,b,r)
random.seed(3); PT=[sph('part',Mt['dustl' if i%3 else 'dust'],.028+.034*random.random(),seg=8,sc=(1,2.6,.6)) for i in range(60)]
PR=[[random.random() for _ in range(6)] for _ in PT]
def wind(dst,src,spread,t,sp=1.4,n=60):
    dst=V(dst); src=V(src)
    for i,(o,r) in enumerate(zip(PT,PR)):
        u=(r[0]+t*sp*(.7+.6*r[1]))%1; a=src+V(((r[2]-.5)*spread,(r[3]-.5)*spread,(r[4]-.3)*spread*.8)); p=a.lerp(dst,u**1.6); n2=0 if (p-CAM.matrix_world.translation).length<4.2 else n
        d=(dst-a); put(o,T(*p)@d.to_track_quat('Y','Z').to_matrix().to_4x4()@Sc(1.2 if i<n2 else 0))
def burst(c,t,pw=9,g=9,floor=.06):
    for o,r in zip(PT,PR):
        a=r[0]*2*pi; v=V((cos(a)*(.3+r[1]),sin(a)*(.3+r[1])-.3,.6+1.1*r[2]))*pw*(.4+r[3]*.6); k=(1-math.exp(-1.6*t))/1.6
        p=V(c)+v*k; p.z=max(floor,p.z-.5*g*t*t*.55); put(o,T(*p)@Euler((r[4]*6+t*5,r[5]*6,t*4)).to_matrix().to_4x4()@Sc(2.0))
def motes(t,c=(0,0,3),sp=8):
    for o,r in zip(PT,PR): put(o,T(c[0]+(r[0]-.5)*sp+.3*sin(t*.6+r[1]*9),c[1]+(r[2]-.5)*sp,c[2]+((r[3]+t*.03*(1+r[4]))%1-.5)*sp)@Sc(.45))
def nopart():
    for o in PT: put(o,T(0,0,-90)@Sc(.01))

# ---------- luz ----------
LT={}
def ml(n,t,**k):
    d=bpy.data.lights.new(n,t); o=bpy.data.objects.new(n,d); S.collection.objects.link(o); LT[n]=o
    for a,v in k.items(): setattr(d,a,v)
ml('key','AREA',size=3.5); ml('fill','AREA',size=8); ml('rim','AREA',size=2.5); ml('sun','SUN',angle=.02); ml('ex','AREA',size=1.5)
# janela: moldura que recorta o sol
for x in(-4.2,-1.4,1.4,4.2): box('janela',Mt['black'],.35,.1,9,(-17+x*.0,-6+x,0),0)
wd=bpy.data.worlds.new('w'); S.world=wd
try: wd.use_nodes=True
except Exception: pass
BG=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND')
def aim(o,p,q): o.matrix_world=T(*p)@(V(q)-V(p)).to_track_quat('-Z','Y').to_matrix().to_4x4()
def li(n,p,q,e,c): 
    o=LT[n]; aim(o,p,q); o.data.energy=e; o.data.color=c
def lt(kind,f=(0,0,1.5),k=1.,dim=1.):
    f=V(f); P=lambda x,y,z:f+V((x,y,z))
    w=(1,.86,.68);b=(.55,.7,1.);r=(1,.12,.05)
    if kind=='dia':   li('key',P(-5,-5,5),f,620,w);li('fill',P(6,-7,2),f,190,b);li('rim',P(4,5.5,5),f,480,(1,.8,.55));li('sun',(-14,-6,12),(2,6,0),2.6,(1,.8,.55));bg=((.5,.6,.75),.35)
    if kind=='ameaca':li('key',P(-5,-4,6),f,380,(1,.75,.6));li('fill',P(6,-6,1),f,110,(.4,.5,1));li('rim',P(3,6,5),f,750,r);li('sun',(-14,-6,12),(2,6,0),.7,(1,.6,.4));bg=((.25,.25,.4),.22)
    if kind=='noite': li('key',P(-5,-3,6),f,420,(.42,.58,1));li('fill',P(6,-7,2),f,70,(.7,.5,.9));li('rim',P(4,5,5),f,560,(.5,.7,1));li('sun',(-14,-6,14),(2,8,0),.9,(.4,.55,1));bg=((.12,.18,.4),.3)
    if kind=='duelo': li('key',P(-6,-4,2.6),f,680,(1,.62,.3));li('fill',P(6,-7,3),f,170,(.6,.55,.9));li('rim',P(5,6,4),f,900,(1,.5,.2));li('sun',(-18,-2,7),(2,6,0),3.2,(1,.55,.25));bg=((.6,.4,.35),.28)
    if kind=='copo':  li('key',P(-2.5,-1,9),f,900,(1,.80,.52));li('fill',P(6,-6,2),f,95,(.5,.6,.95));li('rim',P(3.5,5,4.5),f,430,(.55,.75,1));li('sun',(0,0,9),(0,0,0),0,w);bg=((.3,.26,.24),.2)
    if kind=='qg':    li('key',P(-3.5,-4.5,2.6),f,330,(1,.66,.34));li('fill',P(5,-6,1),f,110,(.42,.55,1));li('rim',P(3.6,3.6,2.8),f,260,(1,.55,.25));li('sun',(0,0,9),(0,0,0),0,w);bg=((.2,.2,.35),.25)
    if kind=='tubo':  li('key',P(0,7,1),f,700,(1,.7,.4));li('fill',P(0,-5,1.4),f,520,(.6,.7,1));li('rim',P(2,-2,2),f,60,r);li('sun',(0,0,9),(0,0,0),0,w);bg=((.2,.2,.3),.2)
    li('ex',(0,0,-50),(0,0,-60),0,w)
    for n in('key','fill','rim','sun'): LT[n].data.energy*=k*dim
    BG.inputs[0].default_value=(*bg[0],1); BG.inputs[1].default_value=bg[1]*dim
cd=bpy.data.cameras.new('cam'); CAM=bpy.data.objects.new('cam',cd); S.collection.objects.link(CAM); S.camera=CAM; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_end=200
def cam(p,q,lens=50,fst=2.2,foc=None,sh=0.,t=0.,roll=0.):
    g=sh*.75+.012; p=V(p)+V((hum(t*2.6,1),0,hum(t*3.1,2)))*g; q=V(q)+V((hum(t*2.9,3),0,hum(t*2.4,4)))*g*1.2
    CAM.matrix_world=T(*p)@(q-p).to_track_quat('-Z','Y').to_matrix().to_4x4()@R(roll,'Z'); cd.lens=lens; cd.dof.use_dof=True; cd.dof.focus_distance=((V(foc) if foc else q)-p).length; cd.dof.aperture_fstop=fst*.09
def corte(): SP.m.reset(); SP.ft.clear(); SP.lo={}; TB.m.reset(); FL.mo.reset()
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def mix(a,b,u): return a+(b-a)*u
def blink(t,o=0):
    x=((t+o)%2.9)/.24; return sin(pi*x)**.7 if 0<x<1 else 0.
def webfeet(c=WC,r=1.55,j=0.):
    out={}
    for i in range(8):
        sx=-1 if i<4 else 1; a=rad((-62,-18,24,62)[i%4]); out[i]=(c.x+sx*cos(a)*r+j*sin(i*7),c.y-.05,c.z-.25+sin(a)*r+j*cos(i*5))
    return out
RED=(1,.012,.004); CY=(.1,.75,1.)
def webput(m=None): put(web,m if m is not None else T(*WC))
BIG=['sala','janela']
# cada plano: grupos visiveis, funcao(t,d,e)  e=dict de amplitudes de voz
SH={}
def shot(ep,n,*g):
    def d(f): SH[(ep,n)]=(g,f); return f
    return d
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'planos.py')).read())

# ---------- render ----------
def main():
    ep=int(sys.argv[1]); tm=json.load(open(f'../audio/ep{ep}.json')); out=sys.argv[2]; fr=sys.argv[3]; pct=int(os.environ.get('PCT',100)); os.makedirs(out,exist_ok=True)
    N=tm['frames']
    if fr=='all': fs=list(range(N))
    elif fr=='tri': fs=[s['f0']+int(u*(s['f1']-s['f0'])) for s in tm['shots'] for u in(.12,.5,.93)]
    elif fr=='mid': fs=[s['f0']+int(float(os.environ.get('U',.55))*(s['f1']-s['f0'])) for s in tm['shots']]
    else: a=[int(x) for x in fr.split(':')]; fs=list(range(*a))
    only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
    S.render.engine='CYCLES'; c=S.cycles; c.samples=int(os.environ.get('SPP',3)); c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    try: c.denoising_quality='FAST'; c.denoising_prefilter='FAST'
    except Exception as x: print(x)
    c.max_bounces=4; c.use_fast_gi=True; c.use_light_tree=False; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=12
    S.render.use_persistent_data=True; S.render.resolution_x=720; S.render.resolution_y=1280; S.render.resolution_percentage=pct
    S.view_settings.view_transform='AgX'; 
    try: S.view_settings.look='AgX - Medium High Contrast'
    except Exception as x: print(x)
    S.view_settings.exposure=.32; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
    import time; cur=None; last=None
    for f in fs:
        sh=next(s for s in tm['shots'] if s['f0']<=f<s['f1']); 
        if only and sh['id'] not in only: continue
        p=f'{out}/{f:05d}.jpg'
        if os.path.exists(p) and not os.environ.get('FORCE'): continue
        t0=time.time(); g,fn=SH[(ep,sh['id'])]
        if cur!=sh['id']:
            cur=sh['id']
            for n,os_ in G.items():
                for o in os_: o.hide_render=n not in g; o.hide_viewport=n not in g
            nopart()
        d=(sh['f1']-sh['f0'])/FPS; S.frame_set(1); ini=last+1 if last is not None and sh['f0']<=last<f else sh['f0']
        if ini==sh['f0']: corte()
        for h in range(ini,f+1): ev={k:v[h] for k,v in tm['env'].items()}; SP.vw=ev['Cw']; fn((h-sh['f0'])/FPS,d,ev)
        last=f
        c.samples=int(os.environ.get('SPP',3))*(2 if sh['id']=='thumb' else 1); c.seed=f; S.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True); print('FR',sh['id'],f,round(time.time()-t0,1),flush=True)
if __name__=='__main__': main()

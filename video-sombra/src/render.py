import bpy,sys,os,time,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser(); ap.add_argument('shot'); ap.add_argument('--t',help='tempos p/ stills'); ap.add_argument('--res',type=float,default=1); ap.add_argument('--spp',type=int,default=20); ap.add_argument('--out',required=True); ap.add_argument('--threads',type=int,default=0); ap.add_argument('--part',default='0/1'); ap.add_argument('--step',type=int,default=1); a=ap.parse_args()
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles')
import eng,shots
S=bpy.context.scene; t0=time.time(); eng.col('_S_bloq'); dur,upd,kw=shots.SHOTS[a.shot](); 
for o in eng.col('CIDADE').objects: eng.col('_S_bloq').objects.link(o)
eng.setup(samples=a.spp,threads=a.threads,**kw); S.render.resolution_x=int(720*a.res); S.render.resolution_y=int(1280*a.res); S.render.image_settings.file_format='PNG'
os.makedirs(a.out,exist_ok=True); FPS=24
if a.t: L=[(f'{a.shot}_{x}',float(x)) for x in a.t.split(',')]
else:
    n=round(dur*FPS); p,q=map(int,a.part.split('/')); L=[(f'{i:04d}',i/FPS) for i in range(n) if i*q//n==p and i%a.step==0]
print('SETUP',a.shot,round(time.time()-t0,1),flush=True)
for n,t in L:
    f=os.path.join(a.out,n+'.png')
    if not a.t and os.path.exists(f): continue
    t1=time.time(); upd(t); S.render.filepath=f+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(f+'.tmp.png',f); print('FR',a.shot,n,round(time.time()-t1,2),flush=True)

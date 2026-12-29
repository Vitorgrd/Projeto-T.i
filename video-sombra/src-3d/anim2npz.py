import bpy,sys,os,numpy as np
OUT='/tmp/claude-0/s/593461652216/scratchpad/lib/'
for f in sys.argv[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if 'io_scene_fbx' not in bpy.context.preferences.addons: bpy.ops.preferences.addon_enable(module='io_scene_fbx')
    bpy.ops.import_scene.fbx(filepath=f); S=bpy.context.scene
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; n=int(arm.animation_data.action.frame_range[1])
    bs=[b for b in arm.pose.bones]; Q=np.zeros((n,len(bs),4)); P=np.zeros((n,3))
    for i in range(n):
        S.frame_set(i+1); w=arm.matrix_world
        for j,b in enumerate(bs):
            if b.parent: m=b.parent.matrix.inverted()@b.matrix
            else: m=w@b.matrix; P[i]=m.translation
            q=m.to_quaternion(); 
            if i and np.dot(Q[i-1,j],q)<0: q=-q
            Q[i,j]=q
    np.savez(OUT+os.path.basename(f).split('.')[0]+'.npz',Q=Q,P=P,names=[b.name for b in bs]); print('OK',f[-30:],n)

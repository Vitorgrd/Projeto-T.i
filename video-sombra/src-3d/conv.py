# converte cada avatar p/ .blend com materiais; e cada animação p/ npz-like .blend de actions
import bpy,sys,os,glob
R='/home/user/microsoft/microsoft-rocketbox/Assets/'
OUT='/tmp/claude-0/s/593461652216/scratchpad/lib/'; os.makedirs(OUT,exist_ok=True)
SHAPES=None
def mat(m,tex,kind):
    nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    o=N('ShaderNodeOutputMaterial'); b=N('ShaderNodeBsdfPrincipled'); L(b.outputs[0],o.inputs[0])
    def img(s,cs):
        f=glob.glob(f'{tex}/*_{kind}_{s}.tga')
        if not f: return None
        n=N('ShaderNodeTexImage'); n.image=bpy.data.images.load(f[0],check_existing=True); n.image.colorspace_settings.name=cs; return n
    c=img('color','sRGB'); 
    if c: L(c.outputs[0],b.inputs['Base Color'])
    n=img('normal','Non-Color')
    if n:
        nm=N('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=1.0; L(n.outputs[0],nm.inputs['Color']); L(nm.outputs[0],b.inputs['Normal'])
    s=img('specular','Non-Color'); b.inputs['Specular IOR Level'].default_value=.4
    if s:
        r=N('ShaderNodeMapRange'); L(s.outputs[0],r.inputs[0]); r.inputs[1].default_value=0; r.inputs[2].default_value=.6
        r.inputs[3].default_value=.72 if kind!='body' else .85; r.inputs[4].default_value=.38 if kind!='body' else .5; L(r.outputs[0],b.inputs['Roughness'])
    if kind=='head':
        b.inputs['Subsurface Weight'].default_value=.12; b.inputs['Subsurface Radius'].default_value=(.012,.004,.002); b.inputs['Subsurface Scale'].default_value=1
    if kind=='opacity' and c:
        L(c.outputs[1],b.inputs['Alpha'])
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if 'io_scene_fbx' not in bpy.context.preferences.addons: bpy.ops.preferences.addon_enable(module='io_scene_fbx')
for f in sys.argv[1:]:
    reset(); bpy.ops.import_scene.fbx(filepath=f)
    if '/Avatars/' in f:
        name=f.split('/')[-3]; tex=os.path.dirname(os.path.dirname(f))+'/Textures'
        arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; ms=[o for o in bpy.data.objects if o.type=='MESH']
        for m in bpy.data.materials: mat(m,tex,m.name.lower().split('_')[1].split('.')[0].replace('equpiment','equipment'))
        col=bpy.data.collections.new(name)
        for o in [arm]+ms:
            col.objects.link(o); o.animation_data_clear()
            if o.type=='MESH' and o.data.shape_keys:
                o.data.shape_keys.animation_data_clear()
                for k in list(o.data.shape_keys.key_blocks)[1:]:
                    if not k.name.startswith('AK_'): o.shape_key_remove(k)
                    else: k.value=0
        arm.name=name+'_arm'
        for a in list(bpy.data.actions): bpy.data.actions.remove(a)
        for i in bpy.data.images:
            if i.size[0]>2048: i.scale(2048,2048)
        bpy.data.libraries.write(OUT+name+'.blend',{col},path_remap='ABSOLUTE',compress=False)
        print('AV',name,[(o.name,len(o.data.vertices),[m.name for m in o.data.materials]) for o in ms])
    else:
        name=os.path.basename(f).split('.')[0]
        arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
        a=arm.animation_data.action; a.name='A_'+name; a.use_fake_user=True
        bpy.context.scene.frame_set(1); bpy.context.view_layer.update(); p=arm.matrix_world@arm.pose.bones['Bip01 Pelvis'].head
        bpy.context.scene.frame_set(int(a.frame_range[1])); q=arm.matrix_world@arm.pose.bones['Bip01 Pelvis'].head
        mv=[o for o in bpy.data.objects if 'MotionExtr' in o.name][0]
        print('AN',name,int(a.frame_range[1]),[round(x,2) for x in p],[round(x,2) for x in q],'arm',[round(x,2) for x in arm.location],[round(x,2) for x in arm.rotation_euler],'mx',[round(x,2) for x in mv.matrix_world.translation], a.fcurves[0].data_path)
        bpy.data.libraries.write(OUT+'anim_'+name+'.blend',{a})

"""Run from project root with blender -b --python design/studio.py -- preview|stills|film"""
import bpy as b,sys,os,json,math
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path('design').resolve()))
from motion import *
args=sys.argv[sys.argv.index('--')+1:]
mode=args[0]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
pref=b.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX'
pref.get_devices()
for d in pref.devices: d.use=d.type=='OPTIX'
s.cycles.device='GPU'
s.cycles.use_denoising=True
s.cycles.max_bounces=5
s.cycles.sample_clamp_indirect=3
s.render.resolution_percentage=100
s.render.fps=30
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Studio')
s.world.color=(.095,.095,.1)
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=.1
U=.01
def v(p):return Vector(p)*U
def rgb(hex):
    return tuple((c/255)**2.2 for c in bytes.fromhex(hex))+(1.,)
def new(name,color,rough=.45,metal=0):
    global n,links,bs
    m=b.data.materials.new(name)
    m.use_nodes=True
    n=m.node_tree.nodes
    links=m.node_tree.links
    bs=n.get('Principled BSDF')
    m.diffuse_color=rgb(color)
    bs.inputs['Base Color'].default_value=rgb(color)
    bs.inputs['Roughness'].default_value=rough
    bs.inputs['Metallic'].default_value=metal
    return m
def node(k,*inputs):
    a=n.new('ShaderNode'+k)
    for idx,i in enumerate(inputs):
        if i is None:continue
        if hasattr(i,'node'):links.new(i,a.inputs[idx])
        else:a.inputs[idx].default_value=i
    return a
def inp(socket,value):links.new(value,bs.inputs[socket])
def vec(a,b,op='MULTIPLY'):
    o=node('VectorMath',a,b);o.operation=op
    return o.outputs[0]
def noise(coord,scale,detail=3,dist=.1):
    a=node('TexNoise',coord)
    a.inputs['Scale'].default_value=scale
    a.inputs['Detail'].default_value=detail
    a.inputs['Distortion'].default_value=dist
    return a.outputs
def ramp(val,colors):
    a=node('ValToRGB',val)
    r=a.color_ramp
    for i,(x,c) in enumerate(colors):
        e=r.elements[i] if i<2 else r.elements.new(x)
        e.position=x;e.color=rgb(c)
    return a.outputs[0]
def mix(a,b,f=.5,op='MIX'):
    o=node('MixRGB',f,a,b);o.blend_type=op
    return o.outputs[0]
def bump(val,strength,depth):
    o=node('Bump');o.inputs['Strength'].default_value=strength;o.inputs['Distance'].default_value=depth
    links.new(val,o.inputs['Height']);inp('Normal',o.outputs[0])
mats={}
for key,color,rough,metal in [('black','302f2b',.38,.07),('steel','667179',.28,.75),('al','b8bcb9',.32,.65),('bronze','c79960',.29,.65),('gold','e1ac64',.23,.82),('pcb','44635a',.55,0),('board','eee9dd',.7,0),('diode','ffce72',.3,0)]:
    mats[key]=new(key,color,rough,metal)
for key in ['ash','cap']:
    mats[key]=new(key,'cb9961',.415)
    a=node('TexCoord').outputs['Object']
    coord=vec(a,(0,.12 if key=='cap' else 0,.05),'ADD')
    warp=noise(vec(coord,(.95,2.3,2.2)),2,3,.3)[1]
    q=vec(coord,vec(warp,(.12,.038,.04)),'ADD')
    band=noise(vec(q,(.6,16,23)),2.4,3,.25)[0]
    grain=noise(vec(q,(.85,22,28)),9,3,.3)[0]
    pore=noise(vec(q,(2,25,24)),17,2,.15)[0]
    palette=ramp(band,[(.23,'805234'),(.46,'ab7244'),(.58,'c08d59'),(.69,'9f673a'),(.77,'ba905c')])
    fine=ramp(grain,[(.27,'785336'),(.49,'e6c79f'),(.7,'fff8f2')])
    fiber=ramp(pore,[(.28,'54351c'),(.41,'ebdac9'),(.63,'fffefa')])
    inp('Base Color',mix(mix(palette,fine,.45,'MULTIPLY'),fiber,.50,'MULTIPLY'))
    bump(mix(grain,pore),.27,.00125)
floor=new('Limestone','938b7e',.81)
p=node('TexCoord').outputs['Object']
mottle=noise(p,1.4,6)[0]
fine=noise(p,145,3)[0]
inp('Base Color',mix(ramp(mottle,[(.17,'656059'),(.84,'8c8176')]),fine,.16,'MULTIPLY'))
bump(fine,.32,.002)
paper=new('Mulberry fibre','b39873',.79)
p=node('TexCoord').outputs['Generated']
threads=noise(vec(p,(1,1,1.5)),98,3,.6)[0]
grad=node('SeparateXYZ',p).outputs[2]
tint=ramp(grad,[(0,'fff5cb'),(.33,'ffcc81'),(.78,'d98e45'),(1,'d49254')])
inp('Emission Color',mix(tint,threads,.59,'MULTIPLY'))
bump(threads,.2,.0012)
glow=bs.inputs['Emission Strength']
def mesh(name,verts,faces,mat):
    data=b.data.meshes.new(name)
    data.from_pydata([v(p) for p in verts],[],faces)
    data.update()
    ob=b.data.objects.new(name,data)
    s.collection.objects.link(ob)
    ob.data.materials.append(mat)
    return ob
objects={}
for name,(mat,verts,faces) in json.load(open('build/parts100.json' if RISE_PERCENT==100 else 'build/parts.json')).items():
    if name=='fixedeye_spring_space':
        # Illustrative coil pitch only. The STEP specifies the swept envelope.
        verts=[];faces=[]
        for j in range(721):
            f=j/720
            ang=2*pi*24*f
            radial=min(1,24*f,24*(1-f))
            for i in range(10):
                a=2*pi*i/10
                radius=6*radial+.72*cos(a)
                verts.append((9+f*(actuator(0)[2]-18)+.72*sin(a),-9+radius*cos(ang),radius*sin(ang)))
                if j:
                    q=(j-1)*10
                    faces.append((q+i,q+10+i,q+10+(i+1)%10,q+(i+1)%10))
    o=objects[name]=mesh(name,verts,faces,mats[mat])
    if mat in ['al','bronze','steel','gold'] and 'case' not in name and name!='fixedeye_spring_space':
        mod=o.modifiers.new('Broken edge','BEVEL');mod.width=.00095;mod.segments=3;mod.harden_normals=True
    if name in ['case_ash','head_cap']:
        for poly in o.data.polygons:
            if len(poly.vertices)==3 and poly.area<.0006:poly.use_smooth=True
        mod=o.modifiers.new('Planar faces','WEIGHTED_NORMAL');mod.keep_sharp=True
mesh('Ground',[(-19000,-19000,-.05),(19000,-19000,-.05),(19000,19000,-.05),(-19000,19000,-.05)],[(0,1,2,3)],floor)
def sleeve(lift):
    return [(x*r,y*r,z) for r,z in ribs(lift) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
shade=mesh('Bellows',sleeve(0),[(k+j,k+(j+1)%4,k+(j+1)%4+4,k+j+4) for k in range(0,8*FOLDS,4) for j in range(4)],paper)
bevel=shade.modifiers.new('Creases','BEVEL');bevel.width=.0027;bevel.segments=3
shade.shape_key_add(name='Rest')
ext=shade.shape_key_add(name='Extension')
depth=shade.shape_key_add(name='Fold depth')
for i,p in enumerate(sleeve(OPEN)):
    ext.data[i].co.z=p[-1]*U
    depth.data[i].co.x=p[0]*U
    depth.data[i].co.y=p[1]*U
for k in (ext,depth):k.slider_min=-1
curve=b.data.curves.new('Woven lead','CURVE')
curve.dimensions='3D';curve.bevel_depth=.0185;curve.bevel_resolution=5;curve.resolution_u=24
path=curve.splines.new('BEZIER')
pts=[(-124,75,15),(-125,85,12),(-134,106,3.1),(-159,121,1.9),(-230,126,1.9),(-285,136,1.9),(-421,229,1.9),(-916,245,1.9)]
path.bezier_points.add(len(pts)-1)
for p,q in zip(path.bezier_points,pts):
    p.co=v(q);p.handle_left_type=p.handle_right_type='AUTO'
lead=b.data.objects.new('Cord',curve);s.collection.objects.link(lead);curve.materials.append(mats['black'])
def aim(o,pos,target):
    o.location=v(pos);o.rotation_euler=(v(target)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,pos,power,size,color,target=(0,0,0)):
    d=b.data.lights.new(name,'AREA')
    d.shape='DISK';d.energy=power;d.size=size*U;d.color=color
    o=b.data.objects.new(name,d);s.collection.objects.link(o)
    aim(o,pos,target);return d
key=light('Window',(-370,-220,510),650,205,(1,.88,.73))
rim=light('Skylight',(120,340,430),420,300,(.9,.94,1))
fill=light('Bounce',(370,-300,240),135,380,(1,.95,.9))
cam=b.data.objects.new('Camera',b.data.cameras.new('Perspective'))
s.collection.objects.link(cam);s.camera=cam
def frame(lift,f=0,level=1):
    for name,o in objects.items():
        x,z,a=pose(name,lift)
        o.location=v((x,0,z));o.rotation_euler.y=-a
        if name=='fixedeye_spring_space':
            k=(actuator(lift)[2]-18)/(actuator(0)[2]-18)
            o.scale.x=k
            o.location+=o.rotation_euler.to_matrix() @ v((9*(1-k),0,0))
            if f:o.keyframe_insert(data_path='scale',frame=f)
        if f and name.startswith(('arm','head','pin','cross','crank','moving','fixedeye')):
            for prop in ['location','rotation_euler']:o.keyframe_insert(data_path=prop,frame=f)
    ext.value=lift/OPEN
    depth.value=(ribs(0)[1][0]-ribs(lift)[1][0])/(ribs(0)[1][0]-ribs(OPEN)[1][0])
    glow.default_value=level*4.0
    if f:
        for k in (ext,depth): k.keyframe_insert(data_path='value',frame=f)
        glow.keyframe_insert(data_path='default_value',frame=f)
def studio(name):
    inside=name in ('mechanism','drive')
    for n,o in objects.items():o.hide_render=inside and n.startswith('case_') and n!='case_tray'
    lead.hide_render=shade.hide_render=inside
    if inside: objects['case_tray'].hide_render=False
    pos,target,lens={
    'front':((0,-1000,182),(0,0,182),74),
    'drive':((-99,-440,320),(-37,0,36),71),
    'open':((250,-970,486),(0,0,164),76),
    'closed':((336,-730,468),(0,0,32),71),
    'detail':((193,-338,290),(5,0,62),70),
    'mechanism':((294,-912,466),(0,0,168),74),
    'dusk':((-327,-894,405),(0,0,166),74),
    'film':((348,-895,505),(0,0,162),74)}[name]
    aim(cam,pos,target);cam.data.lens=lens
    key.energy,rim.energy,fill.energy=(108,62,22) if name=='dusk' else (520,260,83)
    s.world.color=(.022,.023,.037) if name=='dusk' else (.095,.095,.1)
    cam.data.type='ORTHO' if name=='front' else 'PERSP'
    if name=='front':
        cam.data.ortho_scale=4.24
        lead.hide_render=True
    if name=='drive':objects['base_ring'].hide_render=True
    b.data.objects['Ground'].hide_render=name=='front'
    if name=='front':s.world.color=(.16,.15,.13)
    frame(0 if name in ('closed','detail') else OPEN,level=0 if name in ('closed','detail','mechanism','drive') else 1)
def render(filename,w,samples):
    s.render.resolution_x=w;s.render.resolution_y=int(w*9/16 if name in ("closed","detail","drive") else w)
    s.cycles.samples=samples
    s.render.filepath=str(Path(filename).resolve())
    b.ops.render.render(write_still=True)
if mode=='table':
    exec(Path('design/room.py').read_text())
elif mode!='film':
    for name in (args[1:] or ['front','drive','open','closed','mechanism','dusk']):
        studio(name)
        if mode=='preview':render('build/'+name+'.png',960,12)
        else:render('watch/full-rise/'+name+'-C.png',1920,36)
if mode=='film':
    import numpy as np, shutil
    s.render.use_persistent_data=True
    s.render.fps=30;s.frame_start=1;s.frame_end=300
    s.render.resolution_x=1200;s.render.resolution_y=1200;s.cycles.samples=12
    s.cycles.denoiser='OPTIX'
    inside='internalC' in args
    studio('mechanism' if inside else 'film')
    if not inside:key.energy,rim.energy,fill.energy=360,170,57
    path=Path('build')/('internalC' if inside else 'frames')
    path.mkdir(exist_ok=True)
    t,x=zip(*opening())
    def ease(w):return .5-.5*cos(pi*max(0,min(1,w)))
    def motion(f):
        if f<28:return PRESS*ease((f-18)/9)
        if f<=213:return float(np.interp((f-28)/30,t,x))
        if f<=281:return OPEN+(PRESS-OPEN)*ease((f-213)/68)
        return PRESS*(1-ease((f-281)/6))
    name='mechanism' if inside else 'film'
    for f in range(1,301):
        z=motion(f)
        k=max(0,z)/OPEN
        high=(168 if inside else 162)
        aim(cam,((294 if inside else 348),(-912 if inside else -895),(466 if inside else 505)-(high-43)*(1-k)),(0,0,43+(high-43)*k))
        cam.keyframe_insert(data_path='location',frame=f)
        cam.keyframe_insert(data_path='rotation_euler',frame=f)
        frame(z,f,0 if inside else ease((z-4)/12))
    s.frame_set(185)
    for screen in b.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                a.spaces.active.region_3d.view_perspective='CAMERA'
                a.spaces.active.shading.color_type='MATERIAL'
    if not inside:b.ops.wm.save_as_mainfile(filepath=str(Path('comparisons/100/cad/Ori-motion.blend').resolve()),compress=True)
    still={}
    for f in range(1,301):
        out=path/f'{f:04d}.png'
        z=motion(f)
        if not out.exists():
            if z in still:shutil.copyfile(still[z],out)
            else:
                s.frame_set(f)
                render(str(out),1200,10)
        still[z]=out

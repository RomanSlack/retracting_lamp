"""Table setting for the proportional study. Run via studio.py with ORI_RISE_PERCENT=100."""
import random
from math import sin,cos,pi
random.seed(18)
b.data.objects['Ground'].hide_render=True
def cube(name,size,cen,m,r=0,rotation=0):
    b.ops.mesh.primitive_cube_add(size=1,location=v(cen))
    o=b.context.object;o.name=name;o.dimensions=v(size)
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(m)
    o.rotation_euler.z=rotation
    if r:
        mod=o.modifiers.new('Soft edges','BEVEL');mod.width=r*U;mod.segments=4;mod.harden_normals=True
    return o
def revolved(name,x,y,pts,m):
    verts=[];faces=[]
    for j,(r,z) in enumerate(pts):
        for i in range(96):
            a=i*2*pi/96
            verts.append((x+max(r,.001)*cos(a),y+max(r,.001)*sin(a),z))
            h=j*96+i;k=j*96+(i+1)%96
            if j:faces.append((h-96,k-96,k,h))
    ob=mesh(name,verts,faces,m)
    for a in ob.data.polygons:a.use_smooth=True
    return ob
def stroke(name,pts,w,m):
    d=b.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=w*U;d.bevel_resolution=4
    spline=d.splines.new('BEZIER');spline.bezier_points.add(len(pts)-1)
    for pt,co in zip(spline.bezier_points,pts):
        pt.co=v(co);pt.handle_left_type=pt.handle_right_type='AUTO'
    o=b.data.objects.new(name,d);s.collection.objects.link(o);d.materials.append(m)
def mottled(name,a,b1,scale,rough,amt):
    m=new(name,a,rough)
    p=node('TexCoord').outputs['Object']
    inp('Base Color',ramp(noise(p,scale,4)[0],[(.29,a),(.7,b1)]))
    bump(noise(p,175,2)[0],amt,.0018)
    return m
walnut=mats['cherry'].copy();walnut.name='Smoked oak'
for nd in walnut.node_tree.nodes:
    if nd.type=='VALTORGB' and len(nd.color_ramp.elements)>3:
        for e,c1 in zip(nd.color_ramp.elements,['43281c','704a36','87654d','6a4532','86624b']):e.color=rgb(c1)
cube('Table',(1570,820,42),(0,140,-21),walnut,9)
plaster=mottled('Limewash','998e78','aba18d',1.4,.91,.24)
cube('Wall',(4200,100,2400),(0,880,50),plaster)
cube('Floor',(5000,5000,70),(0,0,-755),walnut)
# Glazed tea cup and handle. Dimensions are real-world scale references.
ceramic=mottled('Celadon glaze','607770','899a8a',42,.18,.13)
tea=new('Tea','2b180d',.07)
x,y=-255,-66
revolved('Cup',x,y,[(0,1),(26,1),(27,0),(32,0),(33,3),(38,9),(41,24),(42,68),(41.8,77),(41,78),(39,78),(38,77),(37,27),(33,12),(0,11)],ceramic)
stroke('Handle',[(x-38,y,59),(x-64,y,58),(x-65,y,35),(x-36,y,18)],5.2,ceramic)
revolved('Tea',x,y,[(0,63),(37.5,63),(38,63.6)],tea)
# Linen-bound books, with a slight offset between the covers.
paperedge=mottled('Book paper','c4b79a','dfd5c4',25,.8,.06)
cloth1=mottled('Forest cloth','263c33','394736',46,.8,.18)
cloth2=mottled('Sand cloth','bcaa86','d9cbad',43,.85,.22)
ink=new('Copper foil','b88a59',.45,.34)
def book(cx,cy,z,l,w,h,rot,m,title):
    def local(a,b1,c):return (cx+a*cos(rot)-b1*sin(rot),cy+a*sin(rot)+b1*cos(rot),z+c)
    for t in (1.2,h-1.2):cube('Cover',(l,w,2.4),local(0,0,t),m,1,rot)
    cube('Pages',(l-6,w-5,h-4.8),local(0,-.5,h/2),paperedge,.8,rot)
    cube('Spine',(l,6,h-.4),local(0,-w/2+2,h/2),m,2,rot)
    typ=b.data.curves.new('Spine title','FONT');typ.body=title;typ.size=7.6*U;typ.align_x='CENTER';typ.align_y='CENTER'
    o=b.data.objects.new('Title',typ);s.collection.objects.link(o);typ.materials.append(ink)
    o.location=v(local(0,-w/2-1.12,h/2));o.rotation_euler=(pi/2,0,rot)
book(350,16,0,226,150,28,-.1,cloth1,'T H E   Q U I E T   G A R D E N')
book(340,20,28,194,135,21,-.22,cloth2,'')
# Bud vase and a branch at the far edge of the table.
stone=mottled('Iron glaze','272722','494034',35,.45,.24)
wood=new('Branch','514532',.76)
leaves=[new('Laurel',c,.83) for c in ('50592b','65713b','364126','6c7139')]
x,y=243,201
revolved('Vase',x,y,[(0,.3),(34,.3),(38,2),(43,8),(52,34),(57,64),(51,92),(34,116),(19,133),(16,145),(16,166),(17,169),(12,169),(11,153),(13,136),(2,88)],stone)
for j in range(5):
    dx=random.uniform(-115,135);dy=random.uniform(-80,65);dz=random.uniform(158,290)
    def branch(t):return Vector((x+dx*t**1.3,y+dy*t,145+t*dz))
    stroke('Stem',[branch(k/5) for k in range(6)],1.5 if j<2 else 1,wood)
    for i in range(10):
        f=.16+i*.086
        root=branch(f)
        ang=2.4*i+j
        length=random.uniform(36,76)
        direction=Vector((cos(ang),sin(ang),random.uniform(-.16,.96))).normalized()
        side=Vector((-sin(ang),cos(ang),random.uniform(-.8,.8)))
        verts=[];faces=[]
        for k in range(9):
            t=k/8
            mid=root+t*length*direction+Vector((0,0,7*sin(t*pi)))
            for offset in (-1,0,1):verts.append(tuple(mid+side*(offset*length*.16*sin(t*pi))+Vector((0,0,-2*abs(offset)*sin(t*pi)))))
            if k:
                for a in [k*3,k*3+1]:faces.append((a-3,a-2,a+1,a))
        mesh('Leaf',verts,faces,random.choice(leaves))
# Backrest at the far edge of the table and a framed print.
for x in (-443,-122):
    stroke('Spindle',[(x,644,-395),(x,664,124)],13,walnut)
stroke('Chair crest',[(-493,611,111),(-449,640,138),(-282,687,152),(-124,640,138),(-83,611,111)],22,walnut)
for x in range(-410,-130,36):
    stroke('Chair',[(x,629,-330),(x,677-((x+280)**2)/510,138)],7,walnut)
artpaper=new('Handmade paper','ddd5bd',.94)
cube('Frame',(504,24,670),(142,803,544),walnut,4)
cube('Print',(480,2,646),(142,790,544),artpaper)
cube('Pigment',(338,1,488),(142,788,544),cloth1)
linen=mottled('Washed curtains','baa98b','f1eadb',23,.94,.19)
verts=[];faces=[]
for i in range(401):
    x=-1280+i*2.2
    for z in [-712,1700]:verts.append((x,689+24*sin(i*.23)+8*sin(i*.36),z))
    if i:faces.append((2*i-2,2*i,2*i+1,2*i-1))
o=mesh('Linen',verts,faces,linen)
for poly in o.data.polygons:poly.use_smooth=True
for ob in b.data.objects:
    if ob.name.startswith(('Spindle','Chair')):ob.location.x-=1.52
key.energy=1170;key.size=4.4
aim(b.data.objects['Window'],(-720,-240,600),(0,0,130))
rim.energy=182;fill.energy=68
s.world.color=(.10,.104,.12)
aim(cam,(326,-1340,524),(0,0,133));cam.data.lens=58
cam.data.dof.use_dof=True;cam.data.dof.focus_distance=cam.location.length-.35;cam.data.dof.aperture_fstop=.52
s.render.use_persistent_data=True
s.cycles.denoiser='OPTIX'
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=91
s.render.image_settings.color_mode='RGB'
s.render.resolution_x=1440;s.render.resolution_y=1080
s.cycles.samples=32
if 'movie' in args:
    Path('build/animF').mkdir(exist_ok=True)
    import numpy as np,shutil
    duration,lifts=zip(*opening())
    s.render.image_settings.quality=96
    s.cycles.samples=14
    s.render.resolution_x=1280;s.render.resolution_y=960
    s.frame_end=240
    def ease(t):return .5-.5*cos(pi*max(0,min(t,1)))
    def position(f):
        if f<=23:return PRESS*ease((f-15)/8)
        if f<=160:return float(np.interp((f-23)/30,duration,lifts))
        if f<=220:return OPEN+(PRESS-OPEN)*ease((f-160)/60)
        return PRESS*(1-ease((f-220)/6))
    for f in range(1,241):
        k=position(f);frame(k,f,.94*ease((k-4)/12))
    s.frame_set(136)
    for screen in b.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                a.spaces.active.region_3d.view_perspective='CAMERA'
                a.spaces.active.shading.color_type='MATERIAL'
    b.ops.wm.save_as_mainfile(filepath=str(Path('cad/Ori-table.blend').resolve()),compress=True)
    still={}
    for f in range(1,241):
        path=Path('build/animF')/f'{f:04d}.jpg'
        k=position(f)
        if not path.exists():
            if k in still:shutil.copyfile(still[k],path)
            else:
                s.frame_set(f)
                s.render.filepath=str(path.resolve())
                b.ops.render.render(write_still=True)
        still[k]=path
else:
    for pct in ([0,*range(40,101)] if 'all' in args else [80,100]):
        path=Path('build/roomF')/f'{pct}.jpg'
        if 'all' in args and path.exists():continue
        frame(2.96*pct,level=.94 if pct else 0)
        s.render.filepath=str(path.resolve())
        b.ops.render.render(write_still=True)

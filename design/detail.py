"""Render an exploded view using the STEP mesh data from the working lamp."""
import bpy as b,math,json
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
p.get_devices()
for d in p.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU'
s.cycles.samples=48
s.cycles.use_denoising=True
s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.resolution_percentage=100
s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Studio')
s.world.color=(.21,.22,.23)
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=.01
def v(x):return Vector(x)*.1
def material(name,color,metal=.7):
    mat=b.data.materials.new(name)
    mat.use_nodes=True
    bs=mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*color,1.)
    bs.inputs['Metallic'].default_value=metal
    bs.inputs['Roughness'].default_value=.32
    return mat
mats=[material('Graphite',(.115,.142,.156)),material('Copper key',(.68,.312,.092)),material('Acetal',(.035,.041,.032),0),material('Aluminium',(.43,.48,.5))]
source=json.load(open('build/parts.json'))
for name,key,z,origin,offset,angle in [('cross_1_1',0,0,23.1,-1.8,0),('arm_0_0_1',1,35,22,-.84,-31),('cross_1_1_shim',2,0,23.1,0,0),('arm_1_0_1',3,35,22,.84,31),('cross_1_1_screw',0,0,23.1,1.67,0)]:
    _,vertices,faces=source[name]
    mesh=b.data.meshes.new(name)
    mesh.from_pydata([v((x-z,y-origin,t)) for x,y,t in vertices],[],faces)
    mesh.materials.append(mats[key])
    ob=b.data.objects.new(name,mesh);s.collection.objects.link(ob)
    ob.rotation_euler.y=math.radians(angle)
    ob.location=v((0,23*offset+{1:-1.1,3:1.1}.get(key,0),0))
    mod=ob.modifiers.new('Edge','BEVEL');mod.width=.006;mod.segments=3;mod.harden_normals=True
def aim(o,pos):
    o.location=v(pos);o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
cam=b.data.objects.new('Camera',b.data.cameras.new('Camera'))
s.collection.objects.link(cam);s.camera=cam
cam.data.type='ORTHO'
cam.data.ortho_scale=10.6
aim(cam,(165,-62,19))
for xy,power,size,col in [((-70,-70,100),4500,13,(1,.84,.68)),((80,40,50),2700,9,(.79,.89,1)),((-20,80,0),2500,6,(1,.98,.86))]:
    l=b.data.lights.new('Softbox','AREA')
    l.energy=power;l.shape='DISK';l.size=size;l.color=col
    o=b.data.objects.new('Softbox',l);s.collection.objects.link(o);aim(o,xy)
b.ops.mesh.primitive_plane_add(size=400,location=(0,0,-2.55))
b.context.object.data.materials.append(material('Ground',(.36,.353,.317),0))
s.render.filepath=str(Path('watch/prototype-F/pivot-F2.png').resolve())
b.ops.render.render(write_still=True)

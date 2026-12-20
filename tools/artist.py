from pathlib import Path
import sys
sys.path.insert(0,str(Path('archive/design').resolve()))
src=Path('archive/design/studio.py').read_text()
exec(src[:src.index("for name,(mat,verts")]+src[src.index("mesh('Ground'"):src.index("def sleeve(lift)")]+src[src.index('def aim('):src.index('def frame(')])
from math import pi,sqrt,cos,sin
mats['ivory']=new('Porcelain','e7dfcb',.53)
mats['sand']=new('Maple','d1c4ae',.43)
for name,(verts,faces) in json.load(open('tools/mesh.json')).items():
    k={'cap':'cap','brass':'gold','case':'cherry','tray':'al','latch-space':'black','strike-body':'black','reed':'pcb','magnet-space':'steel'}.get(name,'ivory')
    if name.startswith('pad'):k='black'
    if name.startswith('led'):k='diode'
    if name.startswith('guide') and int(name[-1])%2:k='sand'
    objects[name]=mesh(name,verts,faces,mats[k])
cam.data.lens=76
aim(cam,(280,-912,486),(0,0,161))
for o in [key,rim,fill]:o.energy*=.72
def place(lift):
    for n,o in objects.items():
        z=lift if n in ['top-seat','brass','magnet-space','cap','strike-body'] else 0
        if n.startswith('guide-'):z=max(0,lift+3.5-(7-int(n[-1]))*240.3/7)
        o.location.z=z*U
    verts=[];faces=[]
    for j in range(18*64+1):
        f=j/(18*64)
        ang=f*2*pi*18
        for i in range(12):
            a=i*pi/6
            r=36.5+.815*cos(a)
            verts.append((r*cos(ang),r*sin(ang),7.315+f*(50.37+lift)+.815*sin(a)))
            if j:
                q=(j-1)*12
                faces.append((q+i,q+12+i,q+12+(i+1)%12,q+(i+1)%12))
    wire=mesh('music wire',verts,faces,mats['steel'])
    for p in wire.data.polygons:p.use_smooth=True
    return wire
def hood(lift):
    dz=(55+lift)/60
    points=[];polys=[]
    for i in range(61):
        r=47.2+(i%2)*sqrt(7.45**2-dz**2)
        for j,(x,y) in enumerate([(-r,-r),(r,-r),(r,r),(-r,r)]):
            points.append((x,y,5+i*dz))
            if i:
                q=(i-1)*4
                polys.append((q+j,q+(j+1)%4,q+4+(j+1)%4,q+4+j))
    return mesh('washi',points,polys,paper)
coil=place(236.8)
cover=hood(236.8)
glow.default_value=3.7
s.render.resolution_x=s.render.resolution_y=1440
s.cycles.samples=32
for shot in ['lamp','guide','stowed']:
    if shot!='lamp':cover.hide_render=objects['case'].hide_render=True
    if shot=='stowed':
        b.data.objects.remove(coil,do_unlink=True)
        coil=place(0)
        aim(cam,(140,-326,284),(0,0,39));cam.data.lens=68
    s.render.filepath=str(Path('watch/prototype-G/'+shot+'-G.png').resolve())
    b.ops.render.render(write_still=True)

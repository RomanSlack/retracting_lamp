"""Generate the 80% guide study, in mm. Run from Ori-G with CadQuery 2.8."""
import cadquery as cq
import math, csv
from pathlib import Path
rise=236.8
pitch=(rise+3.5)/7
# Rounded profiles have concentric corners. Offsets are per face.
def path(d,z):
    w,h,r=65-2*d,56-2*d,22.4-d
    wire=cq.Workplane('XY',origin=(0,0,z)).rect(w,h).val()
    return wire.fillet2D(r,wire.Vertices())
def wall(profile):
    return cq.Solid.makeLoft([path(d,z) for d,z in profile],ruled=True)
def sleeve(i):
    a=i*2.9
    # Rising foot seats against the inward shoulder of its parent at 45 degrees.
    b=46.8+0.5-pitch
    outer=[(a-1.2,0),(a-1.2,b),(a,b+1.2)] if i else [(a,0)]
    outer.append((a,51.5 if i==7 else 50))
    inside=[(a+1.2,-1)]
    if i<7:inside.extend([(a+1.2,46.8),(a+2.4,48),(a+2.4,51)])
    else:inside.append((a+1.2,55))
    return wall(outer).cut(wall(inside)).clean()
def block(x,y,z,w,d,h,r=0):
    o=cq.Workplane('XY').box(w,d,h,centered=(True,True,False))
    if r:o=o.edges('|Z').fillet(r)
    return o.val().translate((x,y,z))
def disc(r,z,h,x=0,y=0):
    return cq.Solid.makeCylinder(r,h,(x,y,z))
def ring(R,r,z,h):
    return disc(R,z,h).cut(disc(r,z-1,h+2))
def store(name,o,printing=False):
    assert o.isValid() and len(o.Solids())==1,name
    cq.exporters.export(o,'parts/'+name+'.step')
    if printing:
        cq.exporters.export(o,'print/'+name+'.stl',tolerance=.03,angularTolerance=.09)
def tray(through=False):
    blank=block(0,0,2,338,114,3,6)
    for x in [-161,161]:
        blank=blank.cut(disc(1.75,1,5,x))
        if not through:blank=blank.cut(cq.Solid.makeCone(3.4,1.75,1.65,(x,0,2)))
    blank=blank.cut(disc(4.75,1,5,-37,35))
    if through:return blank
    # Sealed low voltage wire entry. Fit an insulating bushing to the actual conductors.
    blank=blank.cut(block(-49,-30,3.2,21,9,3,2))
    return blank
def carrier():
    p=block(0,0,0,16,12,47.6,1)
    p=p.cut(block(0,0,4,12.8,15,41.6)).cut(block(0,0,44,8,7,5))
    return p
def seat():
    return ring(38.9,34.6,0,1.5).fuse(ring(38.9,37.7,1.5,2.4)).intersect(block(0,0,-1,80,75,6)).clean()
def cap():
    a=cq.Workplane(obj=block(0,0,60,110,110,6,4.4)).edges('not |Z').fillet(1.15).val()
    for x in [-7,7]:a=a.cut(disc(.85,59,4.4,x))
    return a.cut(disc(3.05,64.9,2))
def shell(which):
    s=cq.importers.importStep("input/case_"+which+".step").val()
    for x in (-161,161):
        for y in (-34,34):s=s.fuse(disc(1.05,5,11,x,y))
    s=s.clean()
    return s.cut(cq.Solid.makeCylinder(6.4,14,(-124,52,18),(0,1,0)))
def setup():
    o={}
    for i in range(8):
        s=sleeve(i)
        store(f'guide-{i}',s,True)
        o[f'guide-{i}']=s.translate((0,0,5))
    for name,shape in [('spring-seat',seat()),('catch-tower',carrier()),('reed-pillar',block(0,0,0,15,6,45,1))]:
        store(name,shape,True)
    o['catch-tower']=carrier().translate((0,0,5))
    o['seat']=seat().translate((0,0,5))
    o['top-seat']=seat().rotate((0,0,0),(1,0,0),180).translate((0,0,60))
    o['cap']=cap()
    o['brass']=disc(3,64.9,1.1)
    o['strike-body']=block(0,0,58,21,7,2,1)
    o['latch-space']=block(0,0,40.6,7.9,6.9,12).fuse(block(0,0,52.6,10.9,7,3))
    o['reed-pillar']=block(36.7,-34,5,15,6,45,1)
    o['reed']=cq.Solid.makeCylinder(1.65,14.2,(29.6,-34,51.65),(1,0,0))
    o['magnet-space']=disc(3,58,2,40,-34)
    for y in [-42.1,42.1]:o[f'led{y}']=block(0,y,5,64,8,2)
    for x in [-145,145]:
        for y in [-45,45]:o[f'pad{x}_{y}']=disc(10,0,2,x,y)
    o['tray']=tray()
    store('tray',o['tray'])
    store('cap',o['cap'])
    cq.exporters.export(cq.Workplane('XY',origin=(0,0,3.45)).newObject([tray(True)]).section(),'quote/tray-through-mm.dxf')
    return o
def move(n,lift):
    if n in ['top-seat','cap','brass','strike-body','magnet-space']:return lift
    if n.startswith('guide-'):
        i=int(n[-1])
        # Gravity seats the outer tubes first. The core picks up each larger stage in turn.
        return max(0,3.5+lift-(7-i)*pitch)
    return 0
def assembled(o,lift):
    return {n:s.translate((0,0,move(n,lift))) for n,s in o.items()}
def spring(lift):
    length=52+lift
    wire=1.63
    lead=(length-wire)/18
    p=cq.Wire.makeHelix(lead,length-wire,36.5)
    plane=cq.Plane((36.5,0,0),xDir=(1,0,0),normal=(0,36.5,lead/(2*math.pi)))
    return cq.Workplane(plane).circle(wire/2).sweep(p,isFrenet=True).val().translate((0,0,6.5+wire/2))
def shade(lift):
    dz=(55+lift)/60
    r=math.sqrt(7.45**2-dz**2)
    def stack(offset):
        wires=[cq.Workplane('XY',origin=(0,0,5+i*dz)).rect(*[2*(47.2+offset+i%2*r)]*2).val() for i in range(61)]
        return cq.Solid.makeLoft(wires,ruled=True)
    return stack(0).cut(stack(-.09))
def export(o):
    for label,d in [('closed',0),('raised',rise)]:
        group=cq.Assembly(name='Ori-G-'+label)
        for name,s in assembled(o,d).items():
            mat='sienna' if name in ['case','cap'] else 'lightgray'
            group.add(s,name=name,color=cq.Color(mat))
        coil=spring(d)
        assert coil.isValid()
        group.add(coil,name='spring-reference',color=cq.Color(.58,.6,.61))
        group.export(label+'-inside.step')
        fabric=shade(d)
        assert fabric.isValid()
        group.add(fabric,name='shade-envelope',color=cq.Color(1,.92,.74,.7))
        group.export(label+'.step')
        solids=cq.importers.importStep(label+'.step').solids().vals()
        assert len(solids)==len(o)+2 and all(s.isValid() for s in solids)
        print(label,len(solids),'valid solids',flush=True)
if __name__=='__main__':
    o=setup()
    o['case']=shell('cherry')
    store('case-before-carving',shell('before_carving'))
    export(o)

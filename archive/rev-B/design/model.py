"""Regenerate the two STEP assemblies, trial-cut outlines and rendering geometry."""
from pathlib import Path
import json,math,csv,sys
import cadquery as cq
from motion import *
cad=Path('cad')
build=Path('build')
colors=dict(ash='b6804d',cap='ce9b63',black='343434',al='adb4b6',bronze='b18749',gold='cf964e',steel='777f85',paper='f7e5c1',diode='ffe393',board='f7f4e7',pcb='425750')
parts={}
def add(name,mat,s):
    if isinstance(s,cq.Workplane): s=s.val()
    assert s.isValid() and s.Volume()>0,name
    parts[name]=(mat,s)
    return s
def box(w,d,h,x,y,z,r=0):
    b=cq.Workplane('XY').box(w,d,h,centered=(True,True,False))
    if r:b=b.edges('|Z').fillet(r)
    return b.translate((x,y,z))
def tube(r,y1,y2,x=0,z=0):
    return cq.Solid.makeCylinder(r,y2-y1,(x,y1,z),(0,1,0))
def post(r,z1,z2,x,y):
    return cq.Solid.makeCylinder(r,z2-z1,(x,y,z1))
def contour(s,plane,path):
    w=cq.Workplane(plane).newObject([s]).section()
    cq.exporters.export(w,str(cad/'profiles'/f'{path}.dxf'))

def carvings():
    # Shallow chip cuts in staggered rows, tapered at each end of the rail.
    cutters=[]
    for j in range(-2,3):
        for i in range(-10,11):
            x=i*16+(j%2)*8
            if abs(x)>166:continue
            z=33+j*8.8+2.8*math.sin(.037*x+.5*j)
            size=(.8+.19*math.cos(x*.047-j*.81))*(1-abs(j)*.045)
            tilt=.96*math.cos(.037*x+.5*j)
            pts=[(x-7.55*size,-62.02,z-tilt),(x,-62.02,z+4.35*size),(x+7.55*size,-62.02,z+tilt),(x,-62.02,z-4.35*size)]
            rim=cq.Wire.makePolygon(pts,close=True)
            tip=cq.Vertex.makeVertex(x+1,-62+1.8*size,z+.5)
            cutters.append(cq.occ_impl.shapes.loft([rim,tip],cap=True,ruled=True))
    return cutters

def case():
    shell=box(360,124,64,0,0,2,6).edges('not |Z').fillet(2.1)
    shell=shell.cut(box(308,112.4,58,0,0,0,6)).cut(box(339,117,5,0,0,0,6))
    shell=shell.cut(box(112,112,16,0,0,54,5))
    shell=shell.cut(tube(3.1,54,66,-124,15))
    plate=box(338,116,3,0,0,2,6)
    for x in (-161,161):
        for y in (-34,34):
            plate=plate.cut(post(1.75,1,6,x,y)).cut(cq.Solid.makeCone(3.4,1.75,1.65,(x,y,2)))
            shell=shell.cut(post(1.05,4,16,x,y))
    print('carving',flush=True)
    if '--plain' not in sys.argv:
        chips=carvings()
        shell=cq.Workplane('XY').newObject([shell.val().cut(*chips)])
    add('case_ash','ash',shell)
    add('case_tray','steel',plate)
    contour(plate.val(),cq.Plane(origin=(0,0,4.5)),'tray_through_only')
    for x in (-145,145):
        for y in (-48,48):
            add(f'case_foot_{x}_{y}','black',post(7,0,2,x,y))
    add('case_gland','black',tube(3,54,64,-124,15).cut(tube(1.9,53,65,-124,15)))
    add('case_lead','black',tube(1.85,36,75,-124,15))
    add('case_control_space','pcb',box(54,30,12,-110,10,5,2))
    cap=box(110,110,6,0,0,60,4.4).edges('not |Z').fillet(1.15).cut(post(3.05,64.9,67,0,0))
    add('head_cap','cap',cap)
    add('head_dot','gold',post(3,64.9,66,0,0))
    contour(cap.val(),cq.Plane(origin=(0,0,63)),'cap_perimeter')

def gear():
    for side in (-1,1):
        def shaft(r,lo,hi,x=0,z=0):
            return tube(r,*sorted([lo*side,hi*side]),x,z)
        for tier in range(6):
            for down in (0,1):
                yc=(11.1+2.1*down)*side
                arm=cq.Workplane('XZ',origin=(35,yc,0)).slot2D(75.2,5.2).extrude(.9,both=True)
                drive=tier==0 and down==0
                if drive: arm=arm.union(tube(3.25,yc-.9,yc+.9))
                for x in (0,35,70):
                    arm=arm.cut(tube(2 if drive and not x else 1.55,yc-2,yc+2,x,0))
                add(f'arm_{tier}_{down}_{side}','bronze' if not down else 'steel',arm)
                if tier==0 and side==1:contour(arm.val(),cq.Plane(origin=(0,yc,0),xDir=(1,0,0),normal=(0,-1,0)),'link_drive' if drive else 'link_plain')
            add(f'cross_{tier}_{side}','al',shaft(1.5,9.95,14.25))
            if tier:
                for pos in range(2):
                    add(f'pin_{tier}_{pos}_{side}','gold',shaft(1.5,9.95,14.25))
        for top in (0,1):
            z=55 if top else 16
            thick=9 if top else 15
            yc=16*side
            rail=box(80,3,thick,0,yc,z-4 if top else 5)
            rail=rail.cut(tube(1.55 if top else 2.05,yc-3,yc+3,X,z))
            ends=[X+geometry(OPEN)[1]+.10,X+geometry(PRESS)[1]+.35]
            slot=cq.Workplane('XZ',origin=(sum(ends)/2,yc,z)).slot2D(ends[1]-ends[0]+3.2,3.2).extrude(3,both=True)
            rail=rail.cut(slot)
            add(('head' if top else 'base')+f'_rail_{side}','al',rail)
            if side==1:contour(rail.val(),cq.Plane(origin=(0,yc,0),xDir=(1,0,0),normal=(0,-1,0)),'rail_top' if top else 'rail_base')
        # Spring sweep volume only. Design the leg seats with the spring maker.
        add(f'base_led_{side}','board',box(56,8,1.2,9,31*side,5,1))
        for n in range(7):
            add(f'base_emitter_{side}_{n}','diode',box(3.5,2.8,.65,9+8*(n-3),31*side,6.2,.28))
        add(f'base_stop_{side}','black',post(2.5,5,58.2,42,24*side))
    for tier in (0,6):
        for pos in (0,1):
            add(f'pin_{tier}_{pos}_axle','steel',tube(2,-44,18) if tier==pos==0 else tube(1.5,-17.8,17.8))
    add('base_spring_space','gold',tube(10,-42,-18,X,Z).cut(tube(7,-43,-17,X,Z)))
    add('base_arbor','steel',tube(6.7,-42,-18,X,Z).cut(tube(2.05,-43,-17,X,Z)))
    add('base_damper_space','black',tube(9.5,18,44,X,Z))
    add('base_damper_bed','al',box(21,26,11,X,31,5).cut(tube(9.55,17,45,X,Z)))
    add('base_latch_pedestal','al',box(12,15,33,-3,0,5,1))
    add('base_latch_space','black',box(12,15,16.5,-3,0,38,1))
    add('head_strike_space','black',box(8,5,3.7,-3,0,56.3))
    add('base_sensor_space','pcb',box(7,2.5,14,35,-20.85,5,.45))
    add('pin_0_1_magnet','black',tube(2,-18.8,-17.8))

def skin(lift):
    # Nominal square shade envelope, radial wall offset. Corners require gussets.
    rr=ribs(lift)
    def face(points):
        return cq.Face.makeFromWires(cq.Wire.makePolygon(points,close=True))
    fs=[]
    def ring(r,z):
        return [(a*r,b*r,z) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    seq=rr+[(r-.23,z) for r,z in rr[::-1]]
    for a,b in zip(seq,seq[1:]+seq[:1]):
        ra,rb=ring(*a),ring(*b)
        for i in range(4):
            fs.append(face([ra[i-1],ra[i],rb[i],rb[i-1]]))
    return cq.Solid.makeSolid(cq.Shell.makeShell(fs))

def placed(lift):
    for name,(mat,s) in parts.items():
        x,z,a=pose(name,lift)
        yield name,mat,s.rotate((0,0,0),(0,1,0),-math.degrees(a)).translate((x,0,z)) if a or x or z else s
def save():
    for state,lift in [('open',OPEN),('closed',0)]:
        asm=cq.Assembly(name='ORI_'+state)
        for name,mat,s in [*placed(lift),('shade_envelope','paper',skin(lift))]:
            assert s.isValid(),name
            rgb=bytes.fromhex(colors[mat])
            asm.add(s,name=name,color=cq.Color(*(c/255 for c in rgb)))
        asm.export(str(cad/f'Ori-{state}.step'))
        print(state,len(asm.children),flush=True)
    meshes={}
    for name,(mat,s) in parts.items():
        v,f=s.tessellate(.03,.12)
        meshes[name]=[mat,[tuple(round(u,5) for u in p.toTuple()) for p in v],f]
    (build/'parts.json').write_text(json.dumps(meshes))
    with (cad/'parts.csv').open('w') as f:
        out=csv.writer(f)
        out.writerow(['STEP name','finish code','X extent mm (unposed)','Y mm','Z mm','volume mm3','status'])
        for name,(mat,s) in parts.items():
            b=s.BoundingBox()
            out.writerow([name,mat,*[round(n,3) for n in (b.xlen,b.ylen,b.zlen,s.Volume())],'envelope' if 'space' in name else 'nominal'])
        out.writerow(['shade_envelope','paper','','','','','flexible envelope'])
if __name__=='__main__':
    case()
    gear()
    save()

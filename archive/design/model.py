"""Regenerate the two STEP assemblies, trial-cut outlines and rendering geometry."""
from pathlib import Path
import json,math,csv,sys
import cadquery as cq
from motion import *
cad=Path('cad')
build=Path('build')
colors=dict(cherry='b6804d',cap='ce9b63',black='343434',al='adb4b6',bronze='b18749',gold='cf964e',steel='777f85',paper='f7e5c1',diode='ffe393',board='f7f4e7',pcb='425750')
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

def pattern_points():
    # Shallow chip cuts in staggered rows, tapered at each end of the rail.
    for j in range(-2,3):
        for i in range(-10,11):
            x=i*16+(j%2)*8
            if abs(x)>166:continue
            z=33+j*8.8+2.8*math.sin(.037*x+.5*j)
            size=.94*(.8+.19*math.cos(x*.047-j*.81))*(1-abs(j)*.045)
            tilt=.94*.96*math.cos(.037*x+.5*j)
            points=[(x-7.55*size,z-tilt),(x,z+4.35*size),(x+7.55*size,z+tilt),(x,z-4.35*size)]
            yield points,(x+.75,z+.4),1.36*size
def carvings():
    cutters=[]
    for points,(cx,cz),depth in pattern_points():
        # Project beyond the blank so the cut at the face matches the paper pattern.
        k=1+.02/depth
        rim=cq.Wire.makePolygon([(cx+k*(x-cx),-62.02,cz+k*(z-cz)) for x,z in points],close=True)
        tip=cq.Vertex.makeVertex(cx,-62+depth,cz)
        cutters.append(cq.occ_impl.shapes.loft([rim,tip],cap=True,ruled=True))
    return cutters
def shoulder():
    b=post(4,1.4,3.4,0,0).fuse(post(2.5,3.4,5,0,0))
    return b.cut(post(1.6,1,6,0,0)).cut(cq.Solid.makeCone(3.25,1.6,1.65,(0,0,1.4)))

def case():
    shell=box(360,124,64,0,0,2,6).edges('not |Z').fillet(2.1)
    shell=shell.cut(box(308,112.8,58,0,0,0,12)).cut(box(339,117,5,0,0,0,6))
    shell=shell.cut(box(112.6,112.6,16,0,0,54,5.3))
    shell=shell.cut(tube(3.1,54,66,-124,15))
    plate=box(338,114,3,0,0,2,6)
    for x in (-161,161):
        plate=plate.cut(post(1.75,1,6,x,0)).cut(cq.Solid.makeCone(3.4,1.75,1.65,(x,0,2)))
        for y in (-34,0,34):
            shell=shell.cut(post(1.05,4,16,x,y))
            if y:
                for length,width,z in [(7.6,5.6,6),(11,8.8,3.5)]:
                    plate=plate.cut(cq.Workplane('XY',origin=(x,y,1)).slot2D(length,width,90).extrude(z-1))
    cq.exporters.export(shell,str(cad/'parts'/'case_before_carving.step'))
    print('carving',flush=True)
    if '--plain' not in sys.argv:
        chips=carvings()
        shell=cq.Workplane('XY').newObject([shell.val().cut(*chips)])
    add('case_cherry','cherry',shell)
    for x,y,d in holes():
        plate=plate.cut(post(d/2,1,6,x,y)).cut(cq.Solid.makeCone(d-.1,d/2,d/2-.1,(x,y,2)))
    add('case_tray','steel',plate)
    contour(plate.val(),cq.Plane(origin=(0,0,4.9)),'tray_through_only')
    for x in (-145,145):
        for y in (-48,48):
            add(f'case_foot_{x}_{y}','black',post(7,0,2,x,y))
    add('case_gland','black',tube(3,54,64,-124,15).cut(tube(1.9,53,65,-124,15)))
    add('case_lead','black',tube(1.85,36,75,-124,15))
    # The split plane passes through the cable centre. Fit the saddle to a jacket sample.
    for name,base,h,r in [('lower',5,10,1.65),('upper',15,9,1.25)]:
        block=box(22,12,h,-124,44,base,1).cut(tube(1.85,37,51,-124,15))
        for x in [-131,-117]:block=block.cut(post(r,4,25,x,44))
        add('base_cord_'+name,'al',block)
    blank=box(110,110,6,0,0,60,4.4).edges('not |Z').fillet(1.15)
    cap=blank.intersect(box(112,112,5,0,0,60)).cut(post(3.05,64.9,67,0,0))
    for y in (-29,29):
        for x in (-23,39):
            cap=cap.cut(post(1.1,59,66,x,y)).cut(cq.Solid.makeCone(1.1,2.2,1.1,(x,y,63.9)))
    for y in (-7,7):cap=cap.cut(post(.85,59,63.6,-4,y))
    add('head_core','cap',cap)
    add('head_cap','cap',blank.intersect(box(112,112,1,0,0,65)).cut(post(3.05,64.9,67,0,0)))
    add('head_dot','gold',post(3,64.9,66,0,0))
    contour(cap.val(),cq.Plane(origin=(0,0,62)),'cap_core')
TALL=RISE_PERCENT>85
def holes():
    for side in [-1,1]:
        for x in (-23,0,23):yield x,29*side,2.2
        for x in (-48,48):yield x,40*side,3.3
        if not TALL:yield -4,14*side,3.3
        yield 41,19.5*side,3.3
        yield -41.5,35.5*side,3.3
        for x in (-132,-120):yield x,21*side,3.3
    for x in (41,49):yield x,7,2.2
    for x in (-131,-117):yield x,44,3.3
# Barrel lengths are measured between head bearing faces. Both ends are slotted.
grips={'knee':4.36,'rail':62.2,'pull':37.6,'drive':44.6}
def axle(kind):
    half=grips[kind]/2
    rad,height,depth=(2,.6,.25) if kind in ('drive','pull') else (2.35,.8,.35)
    def head(side):
        a,b=sorted([side*half,side*(half+height)])
        slot=box(6,depth+.1,.45,0,side*(half+height-depth/2+.05),-.225)
        return tube(rad,a,b).cut(slot.val())
    barrel=tube(1.5,-half,half).fuse(head(-1)).cut(tube(.625,half-3.5,half+.1))
    # Model the threaded overlap at minor diameter, as for the tray screws.
    screw=head(1).fuse(tube(.62,half-2.5,half))
    return barrel,screw
def joint(name,kind,x=0,y=0,z=0):
    for suffix,part in zip(['','_screw'],axle(kind)):
        add(name+suffix,'steel',part.translate((x,y,z)))
def tapped(x,y,z1,z2,d=2.5):
    return post(d/2,z1,z2,x,y)
def profile(s,y,name):
    contour(s.val(),cq.Plane(origin=(0,y,0),xDir=(1,0,0),normal=(0,-1,0)),name)
def gear():
    ring=box(108,108,2,0,0,46,4).cut(box(90,90,4,0,0,45,4))
    for side in (-1,1):
        for tier in range(5):
            for down in (0,1):
                yc=(22+2.2*down)*side
                drive=tier==0 and down==0
                width=6 if drive else 5.2
                arm=cq.Workplane('XZ',origin=(35,yc,0)).slot2D(70+width,width).extrude(1,both=True)
                for x in ((0,14,35,70) if drive else (0,35,70)):
                    arm=arm.cut(tube(1.52,yc-2,yc+2,x,0))
                if drive:
                    lo,hi=sorted([side*22.2,side*23.1])
                    arm=arm.cut(tube(2.1,lo,hi,14,0))
                add(f'arm_{tier}_{down}_{side}','bronze' if not down else 'steel',arm)
                if tier==0 and side==1:profile(arm,yc,'link_drive' if drive else 'link_plain')
            joint(f'cross_{tier}_{side}','knee',y=side*23.1)
            shim=tube(2.35,-.1,.1).cut(tube(1.55,-.2,.2)).translate((0,23.1*side,0))
            add(f'cross_{tier}_{side}_shim','black',shim)
            if tier:
                for pos in range(2):add(f'pin_{tier}_{pos}_{side}_shim','black',shim)
                for pos in range(2):joint(f'pin_{tier}_{pos}_{side}','knee',y=side*23.1)
        for top in (0,1):
            z=55 if top else 16
            yc=29*side
            rail=box(82,4,9 if top else 15,1,yc,z-4 if top else 5)
            rail=rail.cut(tube(1.525,yc-3,yc+3,X,z))
            ends=[X+geometry(OPEN)[1]+.125,X+geometry(PRESS)[1]+.40]
            slot=cq.Workplane('XZ',origin=(sum(ends)/2,yc,z)).slot2D(ends[1]-ends[0]+3.25,3.25).extrude(3,both=True)
            rail=rail.cut(slot)
            if side==1:profile(rail,yc,'rail_top' if top else 'rail_base')
            for x in ((-23,39) if top else (-23,0,23)):
                rail=rail.cut(tapped(x,yc,53.5 if top else 4,61 if top else 11.5,1.6))
            add(('head' if top else 'base')+f'_rail_{side}','al',rail)
        # Two pin attachment to each driven link. No torque fit is required.
        cy=18.6*side
        hx,hz=R*cos(ANGLE),R*sin(ANGLE)
        lever=cq.Workplane('XZ',origin=(0,cy,0)).polyline([(0,0),(14,0),(hx,hz)]).close().offset2D(3.6).extrude(1,both=True)
        for x,z in [(0,0),(14,0),(hx,hz)]:lever=lever.cut(tube(1.525,cy-2,cy+2,x,z))
        lo,hi=sorted([side*18.7,side*19.7])
        lever=lever.cut(tube(2.1,lo,hi,hx,hz))
        add(f'crank_plate_{side}','bronze',lever)
        if side==1:profile(lever,cy,'crank')
        bracket=box(20,6,39,-126,side*21,5).cut(tube(1.53,side*21-4,side*21+4,*ANCHOR))
        for x in (-132,-120):bracket=bracket.cut(tapped(x,21*side,4,16))
        add(f'base_anchor_{side}','al',bracket)
        if side==1:profile(bracket,23,'anchor')
        for x in (-48,48):
            y=40*side
            ring=ring.cut(post(1.65,45,49,x,y)).cut(cq.Solid.makeCone(1.65,3.1,1.45,(x,y,46.55)))
            add(f'base_spacer_{x}_{side}','al',post(3,5,46,x,y).cut(tapped(x,y,4,47)))
        add(f'base_stop_{side}','black',post(3,5,58.2,41,19.5*side).cut(tapped(41,19.5*side,4,16)))
        add(f'base_backstop_{side}','black',post(3,5,58.2,-41.5,35.5*side).cut(tapped(-41.5,35.5*side,4,16)))
        if TALL:
            y=14*side
            ring=ring.union(box(53,7,2,19.5,y,46)).union(post(3,48,50.6,-4,y))
            ring=ring.cut(tapped(-4,y,45,51)).cut(post(4,45,49,41,19.5*side))
        else:
            add(f'base_pillar_{side}','al',post(3,5,50.6,-4,14*side).cut(tapped(-4,14*side,4,51)))
        add(f'base_led_{side}','board',box(75,8,1.4,0,39*side,5,.5))
        add(f'base_emitter_{side}','diode',box(73,3,.6,0,39*side,6.4,.5))
    add('base_ring','al',ring)
    contour(ring.val(),cq.Plane(origin=(0,0,46.25)),'bellows_ring')
    for tier in (0,5):
        for pos in (0,1):
            joint(f'pin_{tier}_{pos}_axle','rail')
            for side in (-1,1):
                inner=23 if (tier==pos==0 or (pos and tier)) else 25.2
                lo,hi=sorted((side*(inner+.02),side*26.98))
                add(f'pin_{tier}_{pos}_bush_{side}','al',tube(2.3,lo,hi).cut(tube(1.55,lo-.1,hi+.1)))
            b=(17.58 if tier==pos==0 else (20.98 if inner==23 else 23.18))
            add(f'pin_{tier}_{pos}_inner','al',tube(2.5,-b,b).cut(tube(1.55,-b-1,b+1)))
    for side in (-1,1):
        lo,hi=sorted((19.62*side,20.98*side))
        for x in (0,14):
            add(f'crank_shim_{side}_{x}','al',tube(2.35,lo,hi,x).cut(tube(1.55,lo-.1,hi+.1,x)))
    add('crank_spacer','al',tube(2.45,-17.58,17.58,14).cut(tube(1.55,-18,18,14)))
    joint('crank_drivepin','drive',14)
    joint('crank_pullpin','pull',hx,0,hz)
    add('base_anchor_pin','steel',tube(1.5,-24.1,24.1,*ANCHOR).fuse(tube(.98,-28.6,28.6,*ANCHOR)))
    for side in (-1,1):
        a,b=sorted([side*24.1,side*27.2])
        add(f'base_locknut_{side}','steel',tube(2.4,a,b,*ANCHOR).cut(tube(1,a-1,b+1,*ANCHOR)))
    # The purchased units are shown as their mounting eyes and swept body limits.
    for end in ['fixedeye','moving']:
        for y,label in [(-9,'spring'),(9,'oil')]:
            add(end+'_'+label+'_eye','black',tube(4,y-3,y+3).cut(tube(1.55,y-4,y+4)))
        for i,(lo,hi) in enumerate([(-17.45,-12.1),(-5.9,5.9),(12.1,17.45)]):
            add(f'{end}_sleeve_{i}','al',tube(2.4,lo,hi).cut(tube(1.55,lo-1,hi+1)))
    def longitudinal(r,a,b,y):return cq.Solid.makeCylinder(r,b-a,(a,y,0),(1,0,0))
    add('fixedeye_oil_space','steel',longitudinal(7.5,7,65,9).cut(longitudinal(2.1,10,66,9)).fuse(longitudinal(2.6,4,7,9)))
    add('moving_oil_rod','al',longitudinal(1.75,-38,-4,9))
    # Spring body and shanks span between the eyes, updated at each pose.
    add('fixedeye_spring_space','gold',longitudinal(7,9,actuator(0)[2]-9,-9))
    add('fixedeye_spring_neck','steel',longitudinal(1.4,4,9,-9))
    add('moving_spring_neck','steel',longitudinal(1.4,-9,-4,-9))
    for side in (-1,1):
        lo,hi=sorted((17.45*side,17.95*side))
        add(f'base_anchor_shim_{side}','al',tube(2.4,lo,hi,*ANCHOR).cut(tube(1.55,lo-.1,hi+.1,*ANCHOR)))
    # Clip-in latch and striker. The compliant jaws and stud are excluded.
    deck=box(14,35,2,-4,0,50.6,1).cut(box(7,8,4,-4,0,50,.5))
    for y in (-14,14):deck=deck.cut(post(1.6,50,54,-4,y))
    add('base_latch_plate','al',deck)
    contour(deck.val(),cq.Plane(origin=(0,0,51)),'latch_plate')
    add('base_latch_space','black',box(6.9,7.9,12,-4,0,40.6,.5).union(box(7,10.9,3,-4,0,52.6)))
    strike=box(7,21,2,-4,0,58,1)
    for y in (-7,7):strike=strike.cut(post(1.3,57,61,-4,y))
    add('head_strike_space','black',strike)
    # Reversible switch bracket. Adjust horizontally with the slider latched.
    bracket=box(14,6,26,45,7,5)
    for x in (41,49):bracket=bracket.cut(tapped(x,7,4,11,1.6))
    sw=box(6.5,5.8,12.7,42,1.1,17.2)
    for z in (20.3,26.8):
        bracket=bracket.cut(cq.Workplane('XZ',origin=(43.75,7,z)).slot2D(6.2,2.2).extrude(4,both=True))
        sw=sw.cut(tube(1.1,-3,5,43.75,z))
    add('base_switch_mount','al',bracket)
    add('base_switch_space','black',sw)
    profile(bracket,9,'switch_mount')

def fixings():
    # Thread engagement is shown at tap-drill diameter, with head and tip envelopes.
    def flat(x,y,z,m,length,up=True):
        r=1.99 if m==2 else 2.98
        shank=.79 if m==2 else 1.24
        a=cq.Solid.makeCone(r,m/2,r-m/2,(0,0,0)).fuse(post(shank,r-m/2,length,0,0))
        if not up:a=a.rotate((0,0,0),(1,0,0),180)
        return a.translate((x,y,z))
    for j,(x,y,d) in enumerate(holes()):
        add(f'base_trayfix_{j}','steel',flat(x,y,2,2 if d<3 else 3,8 if d<3 else (20 if y==44 else 10)))
    for side in (-1,1):
        for x in (-23,39):
            add(f'head_capfix_{side}_{x}','steel',flat(x,29*side,65,2,10,False))
        for x in (-48,48):
            add(f'base_ringfix_{side}_{x}','steel',flat(x,40*side,48,3,8,False))
        y=14*side
        add(f'base_latchfix_{side}','steel',post(1.24,44.6,52.6,-4,y).fuse(post(2.75,52.6,54.25,-4,y)))
        add(f'head_strikefix_{side}','steel',post(.83,58,63.5,-4,7*side))
        for y in (-34,0,34):
            if y:add(f'case_shoulder_{side}_{y}','gold',shoulder().translate((161*side,y,0)))
            z=1.4 if y else 2
            add(f'case_woodfix_{side}_{y}','steel',cq.Solid.makeCone(3,1.03,1.97,(161*side,y,z)).fuse(post(1.03,z+1.97,z+12,161*side,y)))
    for z in (20.3,26.8):
        add(f'base_switchfix_{z}','steel',tube(.98,-1.8,14.2,43.75,z).fuse(tube(1.95,-3.4,-1.8,43.75,z),tube(2.3,10,12.8,43.75,z)))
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
        if name=="fixedeye_spring_space":s=cq.Solid.makeCylinder(7,actuator(lift)[2]-18,(9,-9,0),(1,0,0))
        yield name,mat,s.rotate((0,0,0),(0,1,0),-math.degrees(a)).translate((x,0,z)) if a or x or z else s
def status(name):
    if name.endswith('_space') or 'oil_' in name or 'spring_' in name or name.startswith(('base_emitter','base_led','case_lead','case_gland')):return 'interface envelope'
    if 'fix_' in name or 'locknut' in name:return 'simplified fastener'
    if name.endswith('_screw'):return 'custom M1.6 screw, thread simplified'
    if name.startswith(('pin','cross','crank_drivepin','crank_pullpin')) and not name.endswith(('shim','inner')) and 'bush' not in name:return 'M1.6 tapped barrel'
    return 'nominal'
def save():
    cq.exporters.export(shoulder(),str(cad/'parts'/'case_shoulder.step'))
    for name in ['case_cherry','case_tray','base_cord_lower','base_cord_upper','head_core','head_cap','base_rail_1','head_rail_1','arm_0_0_1','arm_1_0_1','crank_plate_1','crank_plate_-1','base_anchor_1','base_latch_plate','base_switch_mount','base_ring','base_stop_1','base_pillar_1','base_spacer_48_1']:
        if name in parts:cq.exporters.export(parts[name][1],str(cad/'parts'/f'{name}.step'))
    for name in ('cross_1_1_shim','base_anchor_pin','crank_spacer','crank_shim_1_0','pin_0_0_bush_1','pin_0_1_bush_1','pin_0_0_inner','pin_0_1_inner','pin_5_1_inner','fixedeye_sleeve_0','fixedeye_sleeve_1','base_anchor_shim_1'):
        cq.exporters.export(parts[name][1],str(cad/'parts'/f'{name}.step'))
    for kind in grips:
        pin,screw=axle(kind)
        cq.exporters.export(pin,str(cad/'parts'/f'{kind}_pin.step'))
        if kind in ('knee','drive'):
            cq.exporters.export(screw,str(cad/'parts'/('drive_screw.step' if kind=='drive' else 'pin_screw.step')))
    for state,lift in [('open',OPEN),('closed',0)]:
        asm=cq.Assembly(name='ORI_'+state)
        for name,mat,s in [*placed(lift),('shade_envelope','paper',skin(lift))]:
            assert s.isValid(),name
            rgb=bytes.fromhex(colors[mat])
            asm.add(s,name=name,color=cq.Color(*(c/255 for c in rgb)))
        asm.export(str(cad/f'Ori-{state}.step'))
        print(state,len(asm.children),flush=True)
    with (cad/'parts.csv').open('w') as f:
        out=csv.writer(f)
        out.writerow(['STEP name','finish code','X extent mm (unposed)','Y mm','Z mm','volume mm3','status'])
        for name,(mat,s) in parts.items():
            b=s.BoundingBox()
            out.writerow([name,mat,*[round(n,3) for n in (b.xlen,b.ylen,b.zlen,s.Volume())],status(name)])
        out.writerow(['shade_envelope','paper','','','','','flexible envelope'])
    meshes={}
    for name,(mat,s) in parts.items():
        v,f=s.tessellate(.03,.12)
        meshes[name]=[mat,[tuple(round(u,5) for u in p.toTuple()) for p in v],f]
    (build/'parts.json').write_text(json.dumps(meshes))
if __name__=='__main__':
    case()
    gear()
    fixings()
    save()

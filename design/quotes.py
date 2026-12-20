"""Create separate quote packages for one default-height prototype. No network use."""
from pathlib import Path
import subprocess,zipfile,csv,io
import ezdxf
from ezdxf import bbox
from math import tan,pi
from tempfile import TemporaryDirectory
from motion import RISE_PERCENT
assert RISE_PERCENT==80
out=Path('quotes')
out.mkdir(exist_ok=True)
cad=Path('cad')
d=ezdxf.new('R2013',units=4)
m=d.modelspace()
bulge=tan(pi/8)
m.add_lwpolyline([(-163,-57,0),(163,-57,bulge),(169,-51,0),(169,51,bulge),(163,57,0),(-163,57,bulge),(-169,51,0),(-169,-51,bulge)],format='xyb',close=True)
for name in ('tray-drill','tray-slots'):
    for row in list(csv.reader((cad/(name+'.csv')).open()))[1:]:
        m.add_circle((float(row[0]),float(row[1])),.8)
blank=out/'tray-blank-30-pilots-mm.dxf'
d.saveas(blank)
doc=ezdxf.readfile(blank)
assert doc.units==4 and not doc.audit().errors and len(m)==31
bb=bbox.extents(doc.modelspace())
assert abs(bb.size.x-338)<1e-6 and abs(bb.size.y-114)<1e-6
bom=list(csv.reader((cad/'BOM.csv').open()))
parts={int(row[0]):row for row in bom[1:] if (cad/'parts'/(row[-1]+'.step')).exists()}
sample=[1,2,7,9,10]
wood=[21,56,57]
metal=sorted(set(parts)-set(wood))
assert len(parts)==38
assert all(n in parts for n in sample)
def pack(stem,ids,pages,notes,files=()):
    data=io.StringIO()
    w=csv.writer(data)
    w.writerow(['BOM ID','Quote quantity','Item','Callouts mm','Model'])
    with zipfile.ZipFile(out/(stem+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
        for n in ids:
            _,_,q,item,spec,part=parts[n]
            filename=part+'.step'
            if stem.startswith('01'):q=1
            w.writerow([n,q,item,spec,filename])
            z.write(cad/'parts'/filename,filename)
        z.writestr('Read-first.txt','ORI F   /   80%   /   Quote request only   /   All dimensions in mm\n\n'+notes+'\n')
        if ids:z.writestr('Quote-quantities.csv',data.getvalue())
        for f in files:z.write(f,f.name)
        with TemporaryDirectory() as ws:
            target=Path(ws)/'Details.pdf'
            subprocess.run(['pdfseparate','-f',str(min(pages)),'-l',str(max(pages)),'watch/Ori-F-build.pdf',ws+'/%d.pdf'],check=True)
            subprocess.run(['pdfunite',*[ws+'/'+str(i)+'.pdf' for i in pages],str(target)],check=True)
            z.write(target,target.name)
    with zipfile.ZipFile(out/(stem+'.zip')) as z:
        assert z.testzip() is None
        assert sum(p.endswith('.step') for p in z.namelist())==len(ids)
        print(stem,len(z.namelist()),'files')
common="""Use Quote-quantities.csv for quantities. Drawing counts describe a complete lamp.
Please quote critical features separately and flag any tolerance you cannot inspect.
No change of material, thickness, thread or geometry without design review.
Use the 2D limits for fits and the STEP for nominal shape. All sizes after finishing.
Radial bearing faces and bores must be free of burrs. No coating in a precision fit without allowance.
Pilot-size thread geometry in STEP requires the actual threads specified on the drawings.
Please provide measured pitch, bore, shoulder diameter, thickness and grip for the first pieces.
"""
pack('01-Pivot-sample',sample,[9,10],"""Price one each of the five files. This is one unpowered X joint.
The drive link is wider than the plain link. Both parts use a 35 mm midpoint.
One Ø4.7 washer goes between the links. Assembly target is 0.08 to 0.24 free play.
No need to quote the other pins, cranks or quantities shown in the family drawings.
Please identify if the thin POM washer or miniature screws require specialist sourcing.
"""+common)
pack('02-PCBWay-or-JLCCNC',metal,[9,10,11,12],"""Quote one complete set, excluding wood, bought hardware and electrical parts.
The sample order is a subset of this list. We will deduct accepted samples before purchase.
Separate pricing for the finished tray is requested. If outsourced as a blank, price the second operations only.
The OD6 spacer and catch posts are aluminium 6061-T6 with M3 × 0.5 threads.
Through-bore at the specified pilot diameter or drill the two ends separately by agreement.
Provide at least 8 usable M3 from the underside, 7 from the top on double-ended posts.
Press posts tap from the bottom only. Anchor ears take M3 × 0.5, usable 8 minimum.
Switch mount M2 × 0.4, usable 5.5 from below. Confirm depth against actual fasteners.
Rear anchor pin and miniature screws require material and retention review. Quote hardened steel.
Flange and catch plate in 6061-T6. Top countersinks on flange, not on the underside.
Pilot, screw seat and cable groove sizes require review against actual sample hardware.
One sample is needed before releasing quantity. Please flag thin sections or cutter access problems.
"""+common,[cad/'tray-drill.csv',cad/'tray-slots.csv'])
pack('03-OSH-Cut-tray-blank',[ ],[12],"""Quote one laser blank only. Use tray-blank-30-pilots-mm.dxf as the only laser file.
A1008 cold rolled, nominal 0.120 inch. Confirm actual thickness and flatness before ordering.
338 × 114 outside with 6 corner radii. Thirty Ø1.60 pilot holes. No scaling or countersinks at this stage.
Finished plate 3.00 ±0.05 thick. Reject stock that cannot meet this after finishing and flattening.
For secondary machining, set up on plate centre. Jig-bore the round holes at the coordinates in
tray-drill.csv and mill the four remaining pilots into the slots in tray-slots.csv.
Check position independently of the laser pilots. Recess and countersink from below.
These are separate operations. Omit this blank if a complete CNC tray is ordered.
""",[blank,cad/'tray-drill.csv',cad/'tray-slots.csv'])
pack('04-Woodshop',wood,[7,13],"""Quote one uncarved shell only using case_before_carving.step and one cap set.
Confirm cherry grade, stock orientation, movement, final thickness and matching faces.
The customer will hand carve the front. Keep the face smooth and leave the pattern off.
The 5 mm backed core combines 4 mm birch plywood and one 1 mm cherry veneer.
The separate 1 mm face hides the recessed fasteners. Quote two oversize veneer pieces in total.
Match grain along the 360 direction. Trim face and backer to the cap after fitting.
Verify pilot sizes with wood screw samples, dry fit before decorative work. Hold finish-adjusted
cap and opening dimensions within 0.10, rebate within 0.15. Confirm rail plate alignment under the shell.
Keep the completed cap 6 thick including glue. Review the brass dot pocket through the face.
""")

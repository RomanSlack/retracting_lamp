"""Rev F shop lists, assembly datums and independent trial files."""
import csv,ezdxf,math
from model import *
from ezdxf import bbox
def table(name,heads,rows):
    with (cad/(name+'.csv')).open('w') as f:
        w=csv.writer(f);w.writerow(heads);w.writerows(rows)
def bom():
    rows=[]
    def line(stage,n,item,spec,ref=''):
        rows.append((len(rows)+1,stage,n,item,spec,ref))
    for n,item,spec,ref in [
        (18,'Plain arm','2 mm 6061-T6 aluminium. Finish three Ø3.04 holes','arm_1_0_1'),
        (2,'Drive arm','2 mm 6061-T6. 6 wide. Four Ø3.04 bores. At 14 add Ø4.20 counterbore 0.80 deep on outboard face. Flip one part','arm_0_0_1'),
        (1,'Crank plate +Y','2 mm 304 stainless. Ø3.05 bores. At pull eye counterbore Ø4.20 × 0.90 outboard','crank_plate_1'),
        (1,'Crank plate -Y','2 mm 304 stainless. Ø3.05 bores. At pull eye counterbore Ø4.20 × 0.90 outboard','crank_plate_-1'),
        (2,'Lower rail','4 × 15 × 82 aluminium. Three M2 taps from bottom','base_rail_1'),
        (2,'Cap rail','4 × 9 × 82 aluminium. Two M2 taps from top','head_rail_1'),
        (26,'Short pivot barrel','17-4 PH H900 Ø3 × grip 4.36, head Ø4.70 × 0.80, tap M1.6 × 0.35','knee_pin'),
        (4,'Rail pivot barrel','17-4 PH H900 Ø3 × grip 62.20, head Ø4.70 × 0.80, tap M1.6 × 0.35','rail_pin'),
        (30,'Pivot screw','M1.6 × 0.35, 2.50 under head, slotted head Ø4.70 × 0.80. Custom','pin_screw'),
        (26,'Joint washer','POM OD4.7 ID3.10 × 0.20 between links','cross_1_1_shim'),
        (1,'Drive barrel','17-4 PH H900 Ø3 × grip 44.60, head Ø4 × 0.60, tap M1.6 × 0.35','drive_pin'),
        (2,'Drive and pull screw','M1.6 × 0.35, 2.50 under head, slotted head Ø4 × 0.60. Custom','drive_screw'),
        (1,'Moving eye barrel','17-4 PH H900 Ø3 × grip 37.60, head Ø4 × 0.60, tap M1.6 × 0.35','pull_pin'),
        (1,'Cable saddle','6061-T6 with two Ø3.3 clearances. Fit to cord sample','base_cord_lower'),
        (1,'Cable cap','6061-T6 with two M3 × 0.5 through taps. Fit to cord sample','base_cord_upper'),
        (2,'Saddle screws','M3 × 20 flat head 90 degrees, max Ø6.0',''),
        (1,'Rear clevis shaft','Ø3 grip 48.2, two male M2 × 4.5 ends. Hardened steel','base_anchor_pin'),
        (2,'Anchor nut','M2 prevailing torque, max 4.8 swept diameter, 3.1 height',''),
        (2,'Clevis ear','6 × 20 × 39 aluminium. Pair bore to Ø3.06. Two M3 taps','base_anchor_1'),
        (1,'Tray','3 low carbon steel. Break edges, finish and insulate wiring','case_tray'),
        (1,'Cap substrate','4 birch ply. Buy 150 square. Bond back veneer from item 57 for 5 finished thickness','head_core'),
        (8,'Rail and switch screws','M2 × 8 flat head 90 degrees, max Ø4.0. Six base and two switch bracket',''),
        (4,'Top rail screws','M2 × 10 flat head 90 degrees, max Ø4.0',''),
        (4,'Shoulder bushings','Turn brass. Ø8 flange 2 high, Ø5 shoulder 1.60 high, bore Ø3.20 with 90° countersink to Ø6.50','case_shoulder'),
        (12+2,'Tray screws','M3 × 10 flat head 90 degrees, max Ø6.0. Four anchor, four ring, four press stops, two catch',''),
        (4,'Press posts','6061-T6 Ø6 × 53.2, M3 bottom, tune height on dry fit','base_stop_1'),
        (2,'Catch posts','Ø6 × 45.6 nominal, aluminium M3 both ends, adjust after latch trial','base_pillar_1'),
        (1,'Catch deck','2 aluminium, clip window 7 × 8 R0.5, two Ø3.2','base_latch_plate'),
        (2,'Catch deck screws','M3 × 8 low head, max Ø5.5 × 1.65 high',''),
        (1,'Shade flange','2 aluminium, top countersinks for M3','base_ring'),
        (4,'Flange pillars','Ø6 × 41 aluminium M3 both ends','base_spacer_48_1'),
        (4,'Flange screws','M3 × 8 flat head 90 degrees, max Ø6.0','')]:
        line('Mechanical',n,item,spec,ref)
    for n,od,length,ref in [(4,4.6,3.96,'pin_0_0_bush_1'),(4,4.6,1.76,'pin_0_1_bush_1'),(1,5,35.16,'pin_0_0_inner'),(2,5,46.36,'pin_0_1_inner'),(1,5,41.96,'pin_5_1_inner'),(4,4.7,1.36,'crank_shim_1_0'),(1,4.9,35.16,'crank_spacer'),(4,4.8,5.35,'fixedeye_sleeve_0'),(2,4.8,11.8,'fixedeye_sleeve_1'),(2,4.8,.5,'base_anchor_shim_1')]:
        line('Spacers',n,'Turned sleeve',('6061-T6' if length>30 else 'POM')+f' ID3.10 OD{od} × length {length}. Fit to actual stack',ref)
    for n,item,spec,ref in [
        (1,'Custom extension spring','Request by force at pin centres, Ø14 max, parallel eyes Ø3.1. Require spring shop cycle and hook review','spring-RFQ.txt'),
        (1,'Oil damper candidate','INJORA 100 mm version, 75 compressed. Remove external springs. Test body ends, eye widths and rate', 'https://www.injora.com/products/oil-adjustable-80-120mm-metal-shock-absorber-damper-for-1-10-rc-crawler'),
        (1,'Push latch','Sugatsune PR-4PK','https://www.sugatsune.com/non-magnetic-mini-push-latch/'),
        (1,'Wood striker','PR4PKB/STRIKE1. Verify engagement with actual hardware','https://www.sugatsune.com/pr4pkb-strike1-for-wood-pr4pkb-strike1/'),
        (2,'Striker screws','2.5 flat wood screws, 5.5 overall. Trim and deburr to avoid cap face',''),
        (1,'Switch','Omron D2F-L-D3 normally closed circuit. Verify actual click position','https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2f.pdf'),
        (1,'Switch bracket','6 × 14 × 26 aluminium, two M2 taps, pair of horizontal slots','base_switch_mount'),
        (2,'Switch screw sets','M2 × 16 pan, nut with locking feature and thin plain washer',''),
        (2,'COB segments','5 V constant voltage, 8 mm wide, 10 W/m, 2700 K, 75 mm per side at marked cut pads','https://www.tayire.com/en/8mm-cob-led-strip-light'),
        (1,'USB power supply','External certified regulated 5 V DC 1 A current limited USB-A supply, verify plug and cable rating',''),
        (1,'Inline fuse set','500 mA fast DC fuse with holder. Verify inrush and fault response',''),
        (1,'Internal wire','1 m each red and black 24 AWG flexible stranded copper for prototype routing',''),
        (1,'Shade trial','Lighting-rated translucent bellows. Verify compressed stack and force first','shade-RFQ.txt'),
        (1,'Machined body','12/4 quartered black cherry. Require 420 × 145 × 70 clear plus scraps. Finish 360 × 124 × 64','case_before_carving'),
        (2,'Cap veneers','Two 130 square oversize pieces. One matching 1 mm cherry veneer per side of ply','head_cap'),
        (1,'Dot','Ø6 × 1.1 brass',''),
        (4,'Feet','Ø14 × 2 self adhesive non-slip',''),
        (6,'Tray to shell','Ø3 × 12 countersunk wood screws. Confirm pilots on scrap',''),
        (1,'Screw locking sample','LOCTITE 222 or supplier alternative. Trial on M1.6 before use. Keep off plastics and moving interfaces','https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-222/BP000340/variation/231125.html'),
        (1,'Thermal cutoff','Independent NC device rated for DC and load. Set from measured hot spots and lowest material limit. Verify fault response',''),
        (1,'USB-A cable','5 V two-core flexible power lead. 24 AWG, trial Ø3.70 jacket. Fit relief and length to sample',''),
        (1,'Grommet','Insulating soft sleeve, size to jacket. Trial bore Ø6.20 through 5.60 wall. Fit before finishing rear face',''),
        (1,'Service connector','Polarized locking two-way pair with matching contacts in left bay. Rate for supply and lead gauge',''),
        (1,'Insulation and clips','Assortment of insulated boots, heat shrink and low-profile clips. Check swept clearance',''),
        (1,'Thermal tape','Electrical insulating thermal adhesive sized for two 75 × 8 LED strips. Verify bond and ratings',''),
        (1,'Wood finish','Test Osmo Polyx-Oil Original 3062 clear matt on matching heartwood. Small sample before buying a tin','https://osmocolorusa.com/wp-content/uploads/2021/05/PI-DIY_PolyxOilOriginal.pdf'),
        (1,'Veneer adhesive','Small container of veneer adhesive suitable for cherry over birch. Allow for glue film in final thickness',''),
        (1,'Joint lubricant sample','Test a compatible low-drag lubricant with all bearing and shade materials. Measure static friction and migration',''),
        (1,'Shade test film','One 92 × 397.4 strip for unpowered paper folding trial plus offcuts. Never energize a paper mock-up',''),
        (1,'Fixture and containment','Provide independent spring restraint, cap stop and protective enclosure. Engineer and qualify before preload',''),
        (1,'Mounting supplies','Sample-rated adhesive for brass insert and supplier-specified flexible shade bonds. Confirm cured stack height','')]:
        line('Fit and test',n,item,spec,ref)
    if TALL:
        rows=[list(r) for r in rows if r[3]!='Catch posts']
        for r in rows:
            if r[3]=='Tray screws':
                r[2]=12
                r[4]='M3 × 10 flat head 90 degrees, max Ø6.0. Four anchor, four ring, four press stops'
            if r[3]=='Shade flange':
                r[4]='Tall version only. CNC 6061 from solid. Two integral 7-wide arms and Ø6 bosses extending 2.60 above ring. Tap M3 through bosses. Assemble before top axles.'
    table('BOM',['ID','Group','Qty','Item','Spec in mm or purchasing notes','Part STEP stem or supplier'],rows)
    drilling=[(x,y,d,round(2*(d-.1),2),'M2' if d<3 else 'M3') for x,y,d in holes()]
    drilling.extend([(x,y,3.5,6.8,'wood') for x in (-161,161) for y in (0,)])
    table('tray-drill',['X from centre','Y from centre toward cord','through diameter','90 degree underside CSK major','mates to'],drilling)
    assert len(drilling)==(24 if TALL else 26)
    table('tray-slots',['X','Y','through width','through length Y','underside recess width','recess length Y','recess depth'],[(x,y,5.6,7.6,8.8,11,1.5) for x in (-161,161) for y in (-34,34)])
def pattern():
    d=ezdxf.new('R2013',units=4)
    for name,color in [('CUT',7),('VALLEY',4),('MOUNTAIN',1)]:d.layers.add(name,color=color)
    m=d.modelspace()
    h=52*FACET+10
    m.add_lwpolyline([(0,0),(92,0),(92,h),(0,h)],close=True,dxfattribs={'layer':'CUT'})
    for i in range(53):m.add_line((0,5+i*FACET),(92,5+i*FACET),dxfattribs={'layer':'MOUNTAIN' if i%2 else 'VALLEY'})
    d.saveas(cad/'profiles'/'shade_one_face_trial.dxf')
    rows=[]
    for p in sorted((cad/'profiles').glob('*.dxf')):
        d=ezdxf.readfile(p)
        bounds=bbox.extents(d.modelspace())
        assert not d.audit().errors and d.units==4
        rows.append([p.name,round(bounds.size.x,4),round(bounds.size.y,4),len(d.modelspace())])
    table('profile-audit',['DXF','Width mm','Height mm','entity count'],rows)
def validate():
    for p in sorted((cad/'parts').glob('*.step')):
        solids=cq.importers.importStep(str(p)).solids().vals()
        assert len(solids)==1 and solids[0].isValid(),p
    print('Re-imported',len(list((cad/'parts').glob('*.step'))),'individual part files')
    for state in ['open','closed']:
        solids=cq.importers.importStep(str(cad/f'Ori-{state}.step')).solids().vals()
        names=[r['STEP name'] for r in csv.DictReader((cad/'parts.csv').open())]
        assert len(solids)==len(names)
        shade=solids[-1]
        hits=[]
        for name,s in zip(names[:-1],solids[:-1]):
            bb=s.BoundingBox()
            if bb.zmax<=48.00001 or bb.zmin>=shade.BoundingBox().zmax-.00001:continue
            if max(abs(t) for t in (bb.xmin,bb.xmax,bb.ymin,bb.ymax))<46:continue
            if shade.intersect(s).Volume()>1e-5:hits.append(name)
        print(state,'shade endpoint intrusions',hits,flush=True)
        assert not hits
if __name__=='__main__':
    bom()
    import shutil
    for name in ["spring-RFQ.txt","shade-RFQ.txt"]:
        src=Path(__file__).resolve().parents[1]/"cad"/name
        if src.resolve()!=(cad/name).resolve():shutil.copyfile(src,cad/name)
    pattern()
    validate()

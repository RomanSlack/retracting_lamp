"""Supplementary plates in the build guide. Run through guide.py."""
from model import pattern_points
from reportlab.lib.pagesizes import letter,A3
from math import sin,cos,radians
from pathlib import Path
page(9,'RFQ   /   01     Links and cranks','Bore the links as a matched set')
tag(36,467,'FRONT VIEW    /    FINISHED DIMENSIONS    /    DO NOT SCALE')
for yy,wide,item,holes0 in [(394,5.2,'01    STANDARD    /    18 REQUIRED',[0,35,70]),(257,6,'02    DRIVE    /    2 REQUIRED',[0,14,35,70])]:
    sc=6
    x0=65
    text(36,yy+43,item,9,'heavy',mut)
    box(x0-wide*sc/2,yy-wide*sc/2,(70+wide)*sc,wide*sc,wide*sc/2,ink,sand if wide==6 else '#dbe8e5')
    for xt in holes0:
        xx=x0+xt*sc
        if xt==14:dot(xx,yy,sc*2.1,rust,white)
        dot(xx,yy,sc*1.52,ink,white)
        line(xx-12,yy,xx+12,yy,.45,mut);line(xx,yy-12,xx,yy+12,.45,mut)
        line(xx,yy-20,xx,yy-46,.4)
        text(xx,yy-60,str(xt),10,'b',ink,'center')
    dim(517,yy-wide*sc/2,517,yy+wide*sc/2,str(wide))
    dim(x0,yy-41,x0+70*sc,yy-41,'70 ±0.02')
group(36,154,242,'Material and edges','6061-T6 aluminium. Finish thickness 2.00 ±0.02. Width ±0.03. End radii half width, concentric with end bores. Break sharp edges lightly. No burrs or raised lips.',10.1)
group(304,154,228,'Critical bores','Ø3.040 to 3.055 through. Middle hole within ±0.010 of true midpoint along and across the centreline. At X14 hold ±0.015 to the left pivot. Measure after finishing.',10.1)
tag(560,467,'03 / 04    CRANK PAIR    /    304 STAINLESS')
# Scale drawing of axes on a triangular crank blank.
px,py,sc=608,315,5.85
tri=[(px,py),(px+14*sc,py),(px+R*cos(ANGLE)*sc,py+R*sin(ANGLE)*sc)]
c.setLineJoin(1)
poly=c.beginPath()
poly.moveTo(*tri[0]);poly.lineTo(*tri[1]);poly.lineTo(*tri[2]);poly.close()
c.setLineWidth(7.2*sc);c.setFillColor(HexColor('#dbe8e5'));c.setStrokeColor(HexColor('#dbe8e5'));c.drawPath(poly,fill=1,stroke=1)
for j,(x,y) in enumerate(tri):
    if j==2:dot(x,y,sc*2.1,rust,white)
    dot(x,y,sc*1.525,ink,white)
    text(x+16,y+3,['A','B','C'][j],9,'heavy')
dim(px,277,px+14*sc,277,'14 ±0.015')
line(tri[2][0]+13,tri[2][1],731,tri[2][1])
text(739,tri[2][1]+3,'R20.00',9,'b');text(739,tri[2][1]-10,'65°',9,'b')
group(560,245,240,'One of each hand','Thickness 2.00 ±0.02. A at origin. B on X. C at (8.452, 18.126) ±0.02. Three Ø3.050 to 3.065. Confirm hole pattern against the STEP. Keep each hole square to both faces.',10.1)
group(560,141,240,'Counterbores face outward','Ø4.20 ±0.03 on drive X14 and crank C. Depth 0.80 ±0.02 on drive and 0.90 ±0.02 on crank. Flat bottom. Check screw recess with both banks together.',10.1)
c.showPage()
page(10,'RFQ   /   02     Precision turning','Keep the pin shoulder proud of the stack')
tag(36,469,'TYPICAL SHORT PIVOT    /    ASSEMBLED SECTION    /    MEASURE GRIP BETWEEN BEARING FACES')
x,y,k=119,366,37
g=4.36*k
box(x,y-1.5*k,g,3*k,0,ink,'#c6d6d2')
box(x-.8*k,y-2.35*k,.8*k,4.7*k,0,ink,'#c6d6d2')
box(x+g-3.5*k,y-.625*k,3.5*k,1.25*k,0,ink,white)
box(x+g-2.5*k,y-.62*k,2.5*k,1.24*k,0,rust,sand)
box(x+g,y-2.35*k,.8*k,4.7*k,0,rust,sand)
for xx in [x-.8*k,x+g+.45*k]:box(xx,y-.225*k,.35*k,.45*k,0,ink,white)
line(71,y,330,y,.5,mut)
dim(x,248,x+g,248,'GRIP    4.36 ±0.02')
dim(60,y-1.5*k,60,y+1.5*k,'Ø3')
dim(342,y-2.35*k,342,y+2.35*k,'Ø4.70')
for j,row in enumerate([('BARREL','QTY','GRIP','HEAD Ø × H','SCREW'),('knee_pin','26','4.36','4.70 × 0.80','09'),('rail_pin','4','62.20','4.70 × 0.80','09'),('drive_pin','1','44.60','4.00 × 0.60','12'),('pull_pin','1','37.60','4.00 × 0.60','12')]):
    for u,v in zip([391,497,554,625,746],row):
        text(u,438-j*27,v,9.5 if not j else 11,'heavy' if not j else 'r',mut if not j else ink)
    line(391,429-j*27,801,429-j*27,.5)
group(391,282,404,'Pin and screw callout','Barrels in 17-4 PH stainless, quote H900 after machining and finish grind. Running Ø2.995 to 3.000. Grip ±0.02. Head height ±0.02 and diameter ±0.03. Slot both heads 0.45 wide, depth 0.35 on large and 0.25 on small. Agree on tool access and screw material with the machinist.',10.3)
group(36,169,245,'M1.6 × 0.35 threads','Female 6H. Ø1.25 pilot 3.50 deep and 2.8 full thread minimum. Male 6g, length 2.50 under head. STEP represents the thread approximately at the root. Quote the actual metric thread.',10.2)
group(303,169,239,'First sample','Fit two links and the Ø4.70 × 0.20 washer. Target 0.08 to 0.24 axial play on the short pivot. Seat the screw against the barrel. Reject pinching, head lift or loosening. Record measured sizes.',10.2)
group(561,169,239,'Turned spacers','POM short spacers and 6061 long sleeves. ID 3.10 ±0.03. Cut length to the measured stack. Aim for 0.10 to 0.25 total internal free play at each pair of rails. Check cap skew under load.',10.2)
c.showPage()
page(11,'RFQ   /   03     Rail pair and mounts','Set all four rails from a common datum')
tag(36,466,'6061-T6   /   2 LOWER AND 2 UPPER   /   DIMENSIONS FROM LEFT END   /   80% ONLY')
for top,bot in [(False,333),(True,185)]:
    sc=5.34;x0=49
    height=9 if top else 15
    py=bot+(4 if top else 11)*sc
    left=5+geometry(OPEN)[1]+.125
    right=5+geometry(PRESS)[1]+.4
    box(x0,bot,82*sc,height*sc,0,ink,'#e1e8e4')
    dot(x0+5*sc,py,1.525*sc,ink,white)
    box(x0+(left-1.625)*sc,py-1.625*sc,(right-left+3.25)*sc,3.25*sc,1.625*sc,ink,white)
    for axis in [5,left,right]:
        xx=x0+axis*sc
        line(xx,py-11,xx,py+11,.45,mut)
        line(xx-12,py,xx+12,py,.45,mut)
        line(xx,py+10,xx,bot+height*sc+19,.5)
        text(xx,bot+height*sc+23,'%0.3f'%axis,9,'b',ink,'center')
    dim(x0+82*sc+22,bot,x0+82*sc+22,bot+height*sc,str(height))
    dim(37,bot,37,py,'4' if top else '11')
    for tx in ([17,79] if top else [17,40,63]):
        xx=x0+sc*tx;zz=bot+(height*sc if top else 0)
        c.setDash(2,2)
        for m in [-1,1]:line(xx+m*.8*sc,zz,xx+m*.8*sc,zz+(-1 if top else 1)*sc*6.5,.65,rust)
        c.setDash()
        text(xx,bot-16,str(tx),9,'b',rust,'center')
    text(48,bot-36,'06   /   TAP FROM TOP' if top else '05   /   TAP FROM BOTTOM',9,'heavy',rust)
dim(49,113,49+82*5.34,113,'82.00')
para(36,81,463,'All four rails are 4.00 ±0.02 thick. Brown dimensions locate taps in the 2 mm midplane. Both lower and upper rails have the same end profile along X.',10.2,14)
group(546,458,255,'Fixed and sliding axes','Pivot Ø3.050 to 3.065. Slot 3.25 +0.02 / 0, end radius half width. Hold centre heights and pivot-to-stop distance to ±0.02. Finish together. Polish the slot and remove burrs.',10.4)
group(546,346,255,'Hole depth','M2 × 0.4, 5.5 usable depth minimum. Pilot 6.50. Fit M2 × 8 through the 3 mm tray and M2 × 10 through the 5 mm core. Confirm neither screw bottoms out.',10.4)
group(546,243,255,'Mounting','Set inner faces 54.00 ±0.03 apart, parallel within 0.03 along 82. Confirm both free sliders reach the stop together. Gauge endplay after fitting bushes. Reject side pinch.',10.4)
group(546,138,255,'Two-axis switch bracket','Bracket 14 × 6 × 26. M2 from bottom, X41 and 49 on tray. Twin side slots 6.2 × 2.2 at Z20.3 and 26.8 from table. Set the click with the actual switch.',10.4)
c.showPage()
page(12,'RFQ   /   04     Plate and cable support','Let the cherry move across the tray')
tag(36,462,'CASE MOUNT    /    SECTION THROUGH ONE OF FOUR OUTER SLOTS')
# Section through a shoulder on the Y axis.
cx=229;zz=289;k=25
box(cx-8*k,zz+3*k,16*k,3*k,0,rust,sand)
for sgn in [-1,1]:
    def seg(a,b,z,h,color):
        u,v=sorted([cx+sgn*a*k,cx+sgn*b*k])
        box(u,zz+z*k,v-u,h*k,0,ink,color)
    seg(5.5,8,0,1.5,'#c6d6d2')
    seg(3.8,8,1.5,1.5,'#c6d6d2')
    seg(1.6,2.5,1.4,1.6,'#ebbe75')
    seg(1.6,4,-.6,2,'#ebbe75')
box(cx-1.18*k,zz+.9*k,2.36*k,5.1*k,0,ink,'#d6dada')
p=c.beginPath();p.moveTo(cx-3*k,zz-.6*k);p.lineTo(cx+3*k,zz-.6*k);p.lineTo(cx+1.18*k,zz+1.22*k);p.lineTo(cx-1.18*k,zz+1.22*k);p.close()
c.setStrokeColor(HexColor(ink));c.setFillColor(HexColor('#d6dada'));c.drawPath(p,fill=1,stroke=1)
dim(cx-5.5*k,249,cx+5.5*k,249,'11.0 RECESS')
dim(cx-4*k,216,cx+4*k,216,'Ø8.0 FLANGE')
text(41,407,'CHERRY',9,'b',rust)
text(41,341,'STEEL',9,'b',mut)
group(36,178,390,'Shoulder seats against wood','Turn four brass bushes. Flange Ø8 × 2, boss Ø5 × 1.60 and bore Ø3.20 countersunk 90° to Ø6.50. Measure remaining plate thickness at the recess, then fit each boss for 0.05 to 0.15 axial relief. Leave the head below the plate and above the table. Verify on a flat surface with the feet fitted.',10.5)
group(464,457,333,'Tray 338 × 114, R6','Finish low carbon steel to 3.00 ±0.05. Locate all features from the middle, +Y toward the cable. Hold paired rail screw centres within ±0.04. Check the flatness of both mounting lands together to 0.10. Keep coatings out of precision fits.',10.5)
group(464,348,333,'Fasten on the centreline','At X ±161, Y0 use two Ø3 × 12 wood screws. At Y ±34 machine four 5.6 × 7.6 through slots, long axis Y. Recess each 8.8 × 11 by 1.50 from below. Install the shoulder bushes with four more wood screws. Check pilots in cherry scrap.',10.5)
group(464,239,333,'Cord saddle at X −124, Y44','Use two 22 × 12 blocks. Bottom 10 high, clear Ø3.3. Top 9 high, tap M3 through. Groove each for a Ø3.70 trial cable centred on the split. Ease the exits. Fix from below with M3 × 20 at 14 pitch. Fit against the real jacket.',10.5)
group(464,130,333,'Strain relief remains a test item','The model gives line contact only. Specify compression with the cable maker. Test tug, flex and insulation. Add a service disconnect inside the left bay so the shell can lift off.',10.5)
c.showPage()
page(13,'Materials    /    Wood selection and finish','Order clear black cherry heartwood')
tag(36,468,'AMERICAN BLACK CHERRY    /    PRUNUS SEROTINA    /    GRAIN ALONG 360')
c.drawImage('watch/prototype-F/closed-F.png',36,243,389,218.8)
group(36,216,390,'Ask the yard for one hand-selected piece','Request kiln-dried 12/4 stock, clear for at least 420 × 145 × 70 actual after rough flattening. Select quartered grain across the wide top with straight fibres along the carving face. Avoid sapwood stripes, gum pockets, pith, checks and grain reversal near the chips. Ask to see both faces and the end grain. Allow extra length for samples.',10.5)
url(36,86,'Woodworkers Source   /   12/4 cherry stock','https://www.woodworkerssource.com/shop/product/che124.html')
url(36,63,'Carving properties   /   The Sculpture Studio','https://www.thesculpturestudio.com/typesOfWood.html')
group(453,464,350,'Aim for warm amber brown','Cherry holds fine detail but takes more effort to carve than basswood. Fresh surfaces may look pink and will deepen with light. Reserve three offcuts from the same board. Compare bare, clear matte and a second fully cured test piece in the room under daylight and warm LEDs. The image is a colour reference only.',10.25)
group(453,337,350,'Finish test','Try Osmo Polyx-Oil Original 3062 clear matt. Sand flats to P180 or P220 before carving. Keep crisp facets clean. Apply two thin exterior coats to the test piece per label. Clear pools from recesses, ventilate and allow full cure. Treat oily cloths as a self-ignition risk and follow the product safety sheet. Keep glue faces clean.',10.25)
group(453,205,350,'Condition before machining','Rough mill and let the block stabilise again. At the 9% moisture reference, centre the deck flush. A 6 to 12% moisture swing can shift the deck about ±0.45 vertically. The radial-width estimate leaves 0.49 at the tight side at 6%, with 0.50 alignment error allowed. Check the finished assembly at room conditions.',10.25)
url(453,86,'USDA Forest Products Laboratory   /   Table 13-5','https://research.fs.usda.gov/download/treesearch/37419.pdf#page=16')
url(453,63,'Osmo   /   Application instructions','https://osmocolorusa.com/wp-content/uploads/2021/05/PI-DIY_PolyxOilOriginal.pdf')
c.showPage()
page(14,'Evidence    /    What changed in the two passes','Check real friction before adding a spring')
tag(36,468,'A    /    FOLDING GEOMETRY AND WEAR')
group(36,438,366,'Five X pairs per side','The former six-stage layout left 0.98 nominal between flat links during the press. Five stages and wider 6 mm drive links leave 1.80 at the closest pair. The case and 236.8 lift are unchanged. Use only the new rails, crank geometry and pivot kit together.',10.5)
group(36,325,366,'Hole variation','In 20,000 simulated five-stage banks at ±0.05 error on pitch and both centre coordinates, some links lost the 0.15 clearance target. With pitch ±0.02 and centres ±0.01, none did. This rigid planar screen ignores pin float and coupling between sides. Match-bore pairs and test the assembled banks.',10.5)
group(36,196,366,'Drive hole stress','A thin-plate model at 105% spring load and equal sharing predicted about 82 MPa near the 5.2 wide drive link recess. The 6 wide link gave 50 MPa. This excludes stops, fatigue, 3D shoulder stress and knocks. Ask the shop to inspect the recess and test a representative joint.',10.5)
tag(441,468,'B    /    PREDICTED LIFT RESERVE AT 95% SPRING LOAD')
for j,(label,val) in enumerate([('Friction coefficient','Minimum reserve'),('0.03','1.04 N'),('0.06','0.85 N'),('0.10','0.54 N'),('0.15','0.04 N'),('0.20','−0.61 N   /   STALL')]):
    y=433-j*24
    text(441,y,label,10.4,'b' if not j else 'r')
    text(795,y,val,10.4,'b',rust if j==5 else ink,'right')
    line(441,y-7,796,y-7,.45)
group(441,268,357,'Sensitivity, separate from the animation','This planar friction model uses 145 g equivalent mass plus 0.20 N other resistance. It assumes the same friction coefficient at all sliding and pivot contacts. At 0.10, the earlier six stages predicted −0.26 N. Dry-start friction and side loads can be worse. The animation uses a simpler assumed total drag of 0.36 N.',10.2)
group(441,143,357,'Measure the actual cap force','Remove the spring and damper. Disable the catch. Use a centred force gauge, pulling slowly up with the finished shade attached. Record breakaway and steady pull. Compare to bench-record.csv and allow at least 0.30 N screening margin before a guarded trial.',10.2)
c.showPage()
page(15,'First article   /   Purchasing and build order','Start with one pivot and a piece of scrap')
tag(36,466,'ORDER IN STAGES    /    BOM NUMBERS REFER TO ONE COMPLETE LAMP')
group(36,429,359,'01    Quote the sample first','Request one each of 01, 02, 07, 09 and 10. Assemble at the middle holes. Measure pin diameter, washer, grip and side play. Check free rotation after tightening. Ask for an inspection report and proposed tolerances for anything outside the shop’s capability.',10.6)
group(36,311,359,'02    Choose one machining supplier','Send the STEP files with the dimensional pages and quantities to PCBWay or JLCCNC for review. Confirm small turned parts, the 0.20 shim and post-finish bores separately. A specialist screw shop may be needed. Deduct accepted sample pieces from the balance.',10.6)
group(36,188,359,'03    Use one route for the tray','The CNC tray STEP defines the finished plate. The optional OSH Cut file is an outer profile with undersize pilots. Nominal 0.120 inch stock equals 3.048 mm. Confirm measured thickness. Jig-bore and finish the four slots and underside details in a second operation.',10.6)
group(440,429,361,'04    Trial assemblies','Use the actual switch and strike, oil unit, flexible shade sample and cord before finishing their mounts. Check mechanism travel by hand on the bare tray. Confirm the cap stays level and clear. Keep a physical restraint over the cap and contain the spring before any preload.',10.6)
group(440,311,361,'05    Install the wood last','Check the operating mechanism under a temporary deck. Fit the uncarved case and route the cord clear of all moving parts. Verify the opening and latch. Remove the internals before carving, sanding or applying finish. Fit the cured shell and repeat the full test.',10.6)
group(440,194,361,'06    Conditions for building another','Reject a unit if the pin screws shift, the shade binds, the cap falls or strikes the rim, or the switch misses. The current design still requires a proven guard, failure testing, pull relief, LED temperature measurements and electrical review.',10.6)
url(36,65,'OSH Cut   /   Material limits','https://www.oshcut.com/materialdetails/steel-a1008-cr')
url(440,65,'PCBWay   /   Tolerance drawings','https://www.pcbway.com/helpcenter/quality_control_for_cnc_machining/Why_do_tighter_tolerances_need_to_be_specified_within_a_2D_drawing_.html')
url(640,65,'JLCCNC   /   Design guide','https://jlccnc.com/help/article/cnc-machining-design-guideline')
c.showPage()
# Both home pages show the same full-size vector paths clipped to a 200 mm window.
def transfer(x0,y0,start,stop):
    def xy(x,z):return (x0+(x+180-start)*mm,y0+(z-2)*mm)
    c.saveState()
    clip=c.beginPath()
    clip.rect(x0-1,y0-1,(stop-start)*mm+2,64*mm+2)
    c.clipPath(clip,stroke=0)
    box(*xy(-180,2),360*mm,64*mm,6*mm,mut,None,.5)
    for pts,(px,pz),dpt in pattern_points():
        for a,b in zip(pts,pts[1:]+pts[:1]):
            line(*xy(*a),*xy(*b),.52,ink)
        dot(*xy(px,pz),.58,rust,rust,.2)
    c.restoreState()
    for x in [170,180,190]:
        for z in [-4,72]:
            xx,yy=xy(x-180,z)
            line(xx-4,yy,xx+4,yy,.6,mut)
            line(xx,yy-4,xx,yy+4,.6,mut)
def ruler(x,y):
    dim(x,y,x+100*mm,y,'100 mm   /   Check before transferring')
    for i in range(11):line(x+i*10*mm,y-4,x+i*10*mm,y+2,.55,mut)
for i,start in [(16,0),(17,160)]:
    c.setPageSize(landscape(letter))
    box(-1,-1,794,614,0,white,white)
    tag(36,566,'ORI 360   /   FRONT   /   ACTUAL SIZE   /   US LETTER LANDSCAPE')
    text(755,566,'F     /     %02d     OF     18'%i,9,'b',mut,'right')
    line(36,552,755,552)
    text(36,505,'Left half' if i==16 else 'Right half',31,'ser')
    text(755,509,('0 to 200 mm' if i==16 else '160 to 360 mm')+'    /    40 mm overlap',11,'b',ink,'right')
    tag(113,459,'TOP EDGE    /    KEEP THE GRAIN HORIZONTAL')
    transfer(113,235,start,start+200)
    ruler(113,174)
    text(680,175,'Print at 100%     /     No page scaling',10,'b',rust,'right')
    group(113,130,266,'Match the registration marks','Align all six crosses on the two sheets. Tape them together away from the pattern. Confirm a 360 × 64 outline before transferring.',10.1)
    group(417,130,267,'Transfer to the flat front','Use the wood bottom edge as the lower datum. Transfer only the diamonds and centre dots. Each dot marks the deepest point. Start on an offcut.',10.1)
    c.showPage()
c.setPageSize(landscape(A3))
tag(55,779,'ORI 360   /   FRONT    /    A3 LANDSCAPE    /    ACTUAL SIZE')
text(1131,779,'F     /     18     OF     18',10,'b',mut,'right')
line(55,761,1131,761)
text(55,701,'Hand-carving master',36,'ser')
text(1131,703,'360 × 64 mm    /    103 chips    /    100% print size',12,'b',ink,'right')
x=(landscape(A3)[0]-360*mm)/2
transfer(x,403,0,360)
tag(x,626,'TOP EDGE    /    LONG GRAIN LEFT TO RIGHT')
ruler(x,342)
text(1101,342,'Bottom edge of the wood, excluding the feet',10,'b',mut,'right')
group(x,270,307,'Preserve the ridges','The narrowest strip between chips is 2.15 mm. Work on the bare shell, supported inside against the carving face. Practise alternating grain directions on a matching offcut. Use a sharp chip-carving knife and clamp the work securely.',11)
group(x+362,270,307,'Use light cuts','The dot is the low point. Aim for four facets and a clean rim. Follow the depth list in carving.csv, counting from the lower left across each row. The deepest target is 1.27 mm. Stop by 1.4. Check depth on a practice cut first.',11)
group(x+726,270,288,'Leave the valleys clean','Sand the flats before carving. Brush the facets clean and test the finish on the sample first. A full outline DXF with apex points accompanies this sheet. Do not engrave the rectangle or registration marks.',11)
line(55,79,1131,79)
text(55,56,'If A3 paper is unavailable, use the two US Letter pages instead. Check both dimensions with a ruler.',10.5,'b',mut)
c.showPage()

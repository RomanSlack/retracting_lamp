"""Landscape A4 rev F prototype notes and print-at-size paper mechanism."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from motion import *
from math import degrees
import shutil
for tag,font in [('r','Regular'),('b','Bold'),('heavy','Heavy'),('light','Light')]:
    fm.registerFont(TTFont(tag,'/usr/share/fonts/truetype/lato/Lato-'+font+'.ttf'))
fm.registerFont(TTFont('ser','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'))
W,B=landscape(A4)
path='output/pdf/Ori-F-build.pdf'
c=Canvas(path,pagesize=(W,B))
c.setTitle('Ori 360   /   Retracting lantern   /   Prototype F')
ink='#222d2c';mut='#51625e';rust='#a55124';sand='#e9d5b7';rule='#b8b9ad';bg='#faf8f2';white='#ffffff';green='#336862'
def text(x,y,t,size=10,font='r',col=ink,align='left'):
    c.setFont(font,size);c.setFillColor(HexColor(col))
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,t)
def line(x,y,X,Y,w=.65,col=rule):
    c.setLineWidth(w);c.setStrokeColor(HexColor(col));c.line(x,y,X,Y)
def box(x,y,w,h,r=0,col=ink,fill=None,lw=.8):
    c.setLineWidth(lw);c.setStrokeColor(HexColor(col))
    if fill:c.setFillColor(HexColor(fill))
    c.roundRect(x,y,w,h,r,stroke=1,fill=bool(fill))
def dot(x,y,r,col=ink,fill=white,lw=.6):
    c.setStrokeColor(HexColor(col));c.setFillColor(HexColor(fill));c.setLineWidth(lw);c.circle(x,y,r,stroke=1,fill=1)
def para(x,y,w,t,size=11,lead=15,col=mut):
    for a in simpleSplit(t,'r',size,w):
        text(x,y,a,size,'r',col);y-=lead
    return y
def group(x,y,w,title,t,size=10.7):
    text(x,y,title,13,'b',ink)
    return para(x,y-18,w,t,size,14.3)
def tag(x,y,t):text(x,y,t,9,'heavy',rust)
def photo(f,x,y,w,h):
    c.drawImage('watch/'+f+'.png',x,y,w,h)
def page(i,section,title):
    box(-1,-1,W+2,B+2,0,white,white if i==8 else bg)
    tag(36,560,'O R I   /   3 6 0      +      PROTOTYPE   F')
    text(W-36,560,section.upper(),9,'heavy',mut,'right')
    line(36,548,W-36,548)
    text(36,503,title,34,'ser')
    line(36,38,W-36,38)
    text(36,21,'DESIGN STUDY     /     DIMENSIONS IN MILLIMETRES     /     PHYSICAL VALIDATION PENDING',8,'b',mut)
    text(W-36,21,'F     /     %02d     OF     18'%i,8,'heavy',mut,'right')
def dim(x,y,X,Y,t):
    line(x,y,X,Y,.55,mut)
    for i,j in [(x,y),(X,Y)]:line(i-2.5,j-3,i+2.5,j+3,.75,mut)
    c.saveState();c.translate((x+X)/2,(y+Y)/2)
    if X==x:c.rotate(90)
    text(0,4,t,9,'b',mut,'center');c.restoreState()
def url(x,y,title,u):
    text(x,y,title,9,'b',rust)
    w=fm.stringWidth(title,'b',9)
    line(x,y-2,x+w,y-2,.4,rust)
    c.linkURL(u,(x,y-4,x+w,y+10),relative=0)
assert OPEN==236.8
page(1,'Adjustable design    /    Workshop prototype','Ori 360   /   Hand-carved cherry')
c.drawImage('watch/prototype-F/Ori-80-F.jpg',36,77,526,394.5)
tag(586,449,'80%    /    OPEN SETTING')
for j,(name,value) in enumerate([('Base length','360 mm'),('Cap travel','236.8 mm'),('Wood to wood','300.8 mm'),('Table to top','302.8 mm')]):
    y=413-j*41
    text(586,y,name,11,'r',mut)
    text(803,y,value,17,'ser',ink,'right')
    line(586,y-11,803,y-11)
group(586,245,217,'Keep the base fixed','Only the lift changes. The closed case is 360 × 124 × 64, with 2 mm feet. Above 85%, use the alternate tray and catch support generated with the chosen height.')
group(586,129,217,'Build a test rig first','The STEP files define a prototype. Vendor parts, folded corners and safe release still require bench tests.')
text(36,56,'Build the paper model on page 8 first. Use pages 9 to 12 for the shop and pages 16 to 18 for hand carving.',10,'b',mut)
c.showPage()
page(2,'Envelope    /    True front elevations','Which height are you measuring?')
for x,pct in [(179,80),(500,100)]:
    sc=.69;bottom=152;lift=2.96*pct
    y=bottom+sc*(64+lift)
    tag(x-121,458,str(pct)+'%    /    '+str(round(lift,2))+' mm LIFT')
    c.setDash(2,3);line(x-124.2,bottom,x-124.2,bottom+248.4,.45);line(x+124.2,bottom,x+124.2,bottom+248.4,.45);line(x-124.2,bottom+248.4,x+124.2,bottom+248.4,.65);c.setDash()
    for j,((r,z),(r2,z2)) in enumerate(zip(ribs(lift),ribs(lift)[1:])):
        if z<66:continue
        line(x-r*sc,bottom+(z-2)*sc,x+r*sc,bottom+(z-2)*sc,.36)
        for d in (-1,1):line(x+d*r*sc,bottom+(z-2)*sc,x+d*r2*sc,bottom+(z2-2)*sc,.8,ink)
    box(x-55*sc,y-6*sc,110*sc,6*sc,1,ink,sand)
    box(x-180*sc,bottom,360*sc,64*sc,2,ink,sand)
    for d in (-1,1):box(x+(145*d-7)*sc,bottom-2*sc,14*sc,2*sc,0,ink,ink)
    dim(x-124.2,bottom-18,x+124.2,bottom-18,'360')
    dim(x+139,bottom,x+139,y,str(round(64+lift,2)))
    dim(x-65,bottom+64*sc,x-65,y,str(round(lift,2)))
tag(674,396,'WOOD DATUM')
para(674,375,126,'The bottom wood edge is Z2. The base deck is Z66. Measure to the top of the cap. The dotted square is 360 × 360.',10.5,14)
tag(674,238,'CAP')
para(674,217,126,'110 square, 6 thick. A 112.6 square opening leaves 1.3 nominal gap on all sides.',10.5,14)
line(36,106,805,106)
para(36,84,751,'For a setting p in percent, lift = 2.96p. Wood height = 64 + lift. Table height = 66 + lift. The exposed diffuser between the base deck and the underside of the cap measures 230.8 at the default. The cap accounts for the other 6.',11,15)
c.showPage()
page(3,'Cut list    /    All positions from tray centre','Start with the plate and rails')
tag(36,468,'TOP VIEW     /     CORD TO REAR (+Y)     /     COUNTERSINK FROM BELOW')
import csv
cx=420;cy=332;k=2.0
box(cx-169*k,cy-57*k,338*k,114*k,12,ink,'#e7e9e2')
for sign in (-1,1):
    box(cx-40*k,cy+(29*sign-2)*k,82*k,4*k,0,green,'#a1bbb0')
    box(cx-136*k,cy+(21*sign-3)*k,20*k,6*k,0,green,'#a1bbb0')
    box(cx-37.5*k,cy+(sign*39-4)*k,75*k,8*k,1,rust,sand)
    for a in (-145,145):dot(cx+a*k,cy+48*sign*k,14,rule,'#d4d5cc')
for x in (-161,161):
    for y in (-34,34):
        box(cx+2*x-8.8,cy+2*y-11,17.6,22,8.8,mut,white)
        box(cx+2*x-5.6,cy+2*y-7.6,11.2,15.2,5.6,ink,ink)
for row in list(csv.reader(open('cad/tray-drill.csv')))[1:]:
    x,y,diam,major=map(float,row[:4]);dot(cx+k*x,cy+k*y,major,ink,white);dot(cx+k*x,cy+k*y,diam,ink,ink)
c.setDash(3,4);line(cx,cy-116,cx,cy+116,.45,mut);line(cx-338,cy,cx+338,cy,.45,mut);c.setDash()
dim(cx-338,195,cx+338,195,'338');dim(776,218,776,446,'114')
group(36,159,240,'01    Drill from the CSV','3 steel. Use tray-drill.csv for 26 bores and tray-slots.csv for four sliding mounts. Countersink 90° on the underside. Check head size. Threads are simplified in STEP. See page 12.',10.2)
group(300,159,239,'02    Tap the rails','Both 82 long and 4 thick. Lower height 15, tap M2 from below at X −23, 0, 23. Upper height 9, tap from top at X −23, 39. Middle of thickness. Aim for 5 effective engagement. See page 11.',10.2)
group(565,159,235,'03    Match all four slots','Slot width 3.25, ends R1.625. X centres +8.222 and +35.003. Pivot X −35. Left edge X −40. Centreline 11 above lower rail bottom or 4 above upper rail bottom. Use the exact STEP.',10.2)
c.showPage()
page(4,'Linkage   /   Trial assembly','Pin one bank before building two')
def drawbank(x,y,k,s):
    h,w,a=geometry(s)
    def pt(xx,zz):return x+k*xx,y+k*zz
    for top in (0,1):
        z=16+5*h*top
        box(*pt(-40,z-(4 if top else 11)),82*k,(9 if top else 15)*k,0,ink,'#ced7d3')
        box(*pt(6.597267,z-1.625),30.03123*k,3.25*k,1.625*k,mut,white,.55)
    for j in range(5):
        for d in (0,1):
            c.setLineCap(1);line(*pt(X,16+h*(j+d)),*pt(X+w,16+h*(j+1-d)),(6 if j==d==0 else 5.2)*k,[rust,green][d]);c.setLineCap(0)
        dot(*pt(X+w/2,16+h*(j+.5)),1.5*k,ink,white,.35)
    for i in range(6):
        for xx in (X,X+w):dot(*pt(xx,16+i*h),1.5*k,ink,white,.35)
    box(*pt(-55,60+s),110*k,6*k,1,ink,sand)
    box(*pt(-60,2),120*k,3*k,0,ink,ink)
for x,s0,t in [(108,0,'LATCHED'),(255,118.4,'HALF'),(402,236.8,'OPEN')]:
    drawbank(x,105,1.15,s0)
    text(x,78,t,9,'heavy',rust,'center')
    text(x,60,'Slider X  %0.2f'%(X+geometry(s0)[1]),10,'r',mut,'center')
group(498,465,304,'Match-drill the links','Each bank has five X pairs. Use 2 mm aluminium, Ø3.04 running holes and Ø3 ground pins. End pitch 70, centre 35. Aim for ±0.02 on matched pivot positions. Finish bores after profiling. Confirm free motion on a coupon.')
group(498,369,304,'Keep the same link order','The rising arms are inboard at Y ±22, descending arms at ±24.2. Fit the two four-hole links at the bottom, with the extra hole towards the left. Use one 0.2 washer at each centre and each joined knee.')
group(498,273,304,'Retain the pivots','Use 4.36 grip shoulder barrels with M1.6 screws. The link and shim stack measures 4.20. Check endplay and pivot freedom after tightening. Qualify screw locking on samples, keeping all compound out of running fits.')
group(498,177,304,'Fit the end axles','Use 62.20 grip barrels. Rails at Y ±29. Inside sleeves at lower left, lower right, upper left and upper right are 35.16, 46.36, 46.36 and 41.96. Outer bushes are 3.96, 1.76, 1.76 and 3.96 respectively per side. Fit to the measured gap.')
url(498,61,'Henkel  /  222 for small screws, subject to bench trial','https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-222/BP000340/variation/231125.html')
c.showPage()
page(5,'Drive   /   Mounting and force targets','The crank pulls both sides together')
photo('prototype-F/drive-F',36,238,412,231.75)
para(36,216,410,'Drive detail with the case, shade and flange removed. The coil is illustrative. The mounting dimensions come from the eye centres.',10,13)
group(36,163,412,'Assemble without preload','Crank plates at Y ±18.6. Counterbores face outwards. At radius 14 fit the 44.60 grip drive barrel with the recessed screw. Place 1.36 shims between each crank and arm at both axes. On the 20 radius fit the eyes on the 37.60 grip barrel. Dry cycle and confirm each drive head remains clear of the next arm.',10.2)
group(475,465,327,'Rear support and eye stack','Anchor ears at Y ±21. Tap M3 at X −132 and −120 from below. Rear pin X −126, Z37. Fit two locknuts. Spring at Y −9, damper at +9. Fit a 5.35 sleeve, 6 eye, 11.8 sleeve, 6 eye, 5.35 sleeve. Add 0.5 each side at the rear.')
group(475,352,327,'Order against a measured load curve','Use spring-RFQ.txt. The design calls for 54.48 N at 97.50 between eye centres and 38.18 N at 81.98. Candidate damper travel is 75 to 100. Remove external coils. Measure eye widths, body ends and travel before machining.')
group(475,242,327,'Tune before fitting the wood','The simple model predicts 3.14 s at 145 g effective load with 0.36 N total drag. The target damper slope is 3.8 N per mm/s. Look for 16 to 22 N at 4.3 to 5.8 mm/s. The sample has no verified curve here. Measure both directions. See page 14.')
para(475,126,326,'Use a restrained fixture and a transparent guard. Proof-test pin retention and anchors independently. Do not load an exposed spring or put fingers in the links.',10.6,14,rust)
url(475,59,'INJORA  /  100 mm trial damper','https://www.injora.com/products/oil-adjustable-80-120mm-metal-shock-absorber-damper-for-1-10-rc-crawler')
c.showPage()
page(6,'Integration    /    Dry fit before preload','Align the catch, switch and light')
group(36,462,358,'Catch and cap','Fit the 2 mm deck to the two 45.6 posts at X −4, Y ±14. Clip the PR-4PK through its 7 × 8 opening. Install the wood strike with the screw pair at X −4, Y ±7. The cap underside is Z60 when flush. The deck top starts at Z52.6. Shim or shorten the posts to suit the sample. The receiver jaws and striker tongue are omitted from the STEP.')
group(36,337,358,'Check the click','Adjust against a temporary deck at Z66. The latch needs 1.5 release travel. The four press stops allow 1.8. Confirm the latch releases, then clicks back without bottoming the catch. Allow for the installed finish. The 0.3 overtravel margin is small. Test a central press and presses near each edge.')
group(36,222,358,'Switch on the slider','Fit the slotted bracket at X45, Y7, tapped M2 below. Face the D2F-L-D3 lever towards negative X, with the free end at Z16 and hole centres Z20.3 and 26.8. Use the two M2 through bolts. Set trip about 0.2 before the latched slider position. The Ø5 sleeve moves only 0.039 farther on full press. Check contact state with a meter at both limits and during slow closure.')
url(36,88,'Sugatsune  /  catch and strike dimensions','https://www.sugatsune.com/content/site-assets/201B_PDF/125.pdf')
url(36,64,'Omron  /  switch limits and mounting','https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2f.pdf')
tag(432,468,'EXTERNAL 5 V DC     /     TWO PARALLEL LED SEGMENTS')
for i,(label,xx,width) in enumerate([('5 V +',432,48),('Fuse',496,51),('Thermal',562,68),('COM   NC',645,78)]):
    box(xx,418,width,25,2,mut,white);text(xx+width/2,427,label,10,'b',ink,'center')
    if i<3:line(xx+width,430,xx+width+16,430,1,ink)
line(723,430,749,430,1,ink);line(749,430,749,404,1,ink);line(749,404,777,404,1,ink)
for x0 in (749,777):
    line(x0,404,x0,391,1,ink);box(x0-10,345,20,46,1,rust,sand)
    for yy in [353,364,375,386]:dot(x0,yy,2,rust,white)
    line(x0,345,x0,329,1,ink)
line(777,329,480,329,1,ink);text(433,325,'0 V',10,'b')
group(432,293,367,'Keep mains outside','Use a certified current-limited USB-A supply. Fit a 500 mA DC fuse and independent thermal cutoff on the tray. Send positive through COM and NC to both 5 V strips. Return both negatives to 0 V. Use 24 AWG flexible cable, a clamped cord entry and insulated joints. Keep wiring clear of every sweep. No live connection is shown in the CAD.')
group(432,164,367,'Test at low power first','Two 75 mm strips at 10 W/m draw about 0.30 A together. Position centres at Y ±39. Verify warm white colour, actual cut pitch, heat and shadows. Monitor temperatures under supervision, including a failed-on closure. Validate protection below the lowest material limit before normal use.')
url(432,64,'COB tape  /  voltage and cut spacing','https://www.tayire.com/en/8mm-cob-led-strip-light')
c.showPage()
page(7,'Case and shade    /    Verification','Dry-fit the wood after the rig passes')
group(36,466,356,'Case and service access','Use case_before_carving.step for the shop. Cherry spans Z2 to Z66. Mill a 339 × 117 rebate to Z5, R6. Pocket 308 × 112.8 to Z58, R12. Cut a 112.6 square opening R5.3. Check the rear lead passage. Leave hand work until the lift passes. See pages 12 and 13.')
group(36,342,356,'Fit the cap through the opening','Fit the 5 mm backed core with M2 × 10 screws. Use a 1 mm face and Ø6 × 1.1 brass dot. Check 1.3 clearance around it. Test flush at room conditions. Disconnect the cord and release six underside wood screws to lift the case over the aligned cap.')
group(36,218,356,'Mount the shade','Fit the 108 ring on four 41 posts at X ±48, Y ±40. The opening is 90. The top of the ring is Z48. Fit the ring over the linkage before attaching the cap. Test one face with the paper DXF. A functional lighting bellows needs flexible corner gussets. Require a 10.2 compressed stack including adhesive and a working length of 248.8 at 80%.')
para(36,79,356,'The separate shade brief defines sample acceptance. Keep paper trials unpowered.',10,13,rust)
tag(431,467,'ACCEPTANCE TESTS    /    PROPOSED FOR THE FIRST ARTICLE')
for j,(a,t) in enumerate([
('01    Hand travel','Check the unpowered bank, then the paired assembly. Jig rails parallel. Check for binding, pin walk and edge contact through the 1.8 press and 236.8 rise.'),
('02    Loads','Measure effective moving mass and opening drag. Use bench-record.csv before adding the spring. Check the full travel again after fitting the shade.'),
('03    Release','Test under restraint. Record time and skew over 100 cycles. Reject jams, impacts and cap rub. Confirm retention, pinch guarding and safe behavior if damping fails.'),
('04    Stability','At 1.5 kg centred and a 48 mm support arm, the estimated lateral tipping force at the cap is 2.33 N. Measure actual mass, cord pull, sliding and tip resistance.'),
('05    Scope of the CAD check','237 solids per STEP. The rigid sweep and shade endpoint checks use nominal geometry. They do not establish physical fit, fatigue life, lighting output or product safety.')]):
    group(431,438-79*j,367,a,t,10.25)
c.showPage()
page(8,'Paper jig   /   Print at 100% on A4','Full-size test for one scissor frame')
tag(36,466,'10 LINKS    /    CENTRE MARKS FOR PAPER FASTENERS')
for i in range(10):
    x=44+236*(i%2);y=432-(i//2)*35
    box(x-2.6*mm,y-2.6*mm,75.2*mm,5.2*mm,2.6*mm,ink,white,.75)
    for j in range(3):
        a=x+j*35*mm
        dot(a,y,1.55*mm,mut,white,.47)
        line(a-2,y,a+2,y,.5,mut);line(a,y-2,a,y+2,.5,mut)
tag(36,219,'RAILS    /    SLOT CENTRES  26.78  APART')
for i in range(2):
    x=36+236*i;y=164
    box(x,y,82*mm,(9 if i else 15)*mm,0,ink,white)
    py=y+(4 if i else 11)*mm
    dot(x+5*mm,py,1.55*mm,mut)
    box(x+46.597267*mm,py-1.625*mm,30.03123*mm,3.25*mm,1.625*mm,ink,white,.6)
    text(x,148,['LOWER RAIL','UPPER RAIL'][i],8,'b',mut)
dim(36,84,36+100*mm,84,'Measure this line before cutting     /     100 mm')
line(36,78,36,94,1,ink);line(36+100*mm,78,36+100*mm,94,1,ink)
x=542;w=258
group(x,460,w,'Make five X pairs','Mount this sheet on thin card. Cut around each outline and open both slots. Join pairs loosely through their centre marks. Keep all links that slope up to the right on the same face.')
group(x,344,w,'Stack the pairs','Join the two upper ends of each pair to the two lower ends of the pair above. Connect the bottom and top pairs to the rails. Both left ends pivot through round holes. Both right ends slide.')
group(x,229,w,'Move the rails apart','Guide the upper rail by hand. Aim for 39 between rail pivot centres when folded, then 275.8 when open. The slot limits assume 3 mm pins. Small paper fasteners will allow extra travel.')
para(x,112,w,'This model demonstrates motion only. Leave the spring, weight and lights off this jig.',10.5,14.3,rust)
c.showPage()
exec(open('design/plates.py').read())
c.save()
shutil.copyfile(path,'watch/Ori-F-build.pdf')
